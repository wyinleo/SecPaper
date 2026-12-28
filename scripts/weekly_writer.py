"""One private Codex subscription session per paper. Only write inside the staging area."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import uuid

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/secpaper-easycatch"
HOME = Path(os.environ.get("CODEX_HOME", Path.home()/".codex"))
DEFAULT_CLI = "/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def latest_gpt(models):
    """Pick the newest numbered GPT release, preferring the first listed variant."""
    eligible = []
    for i, model in enumerate(models):
        name = model["slug"]
        match = re.fullmatch(r"gpt-(\d+(?:\.\d+)*)(?:-[a-z][a-z0-9]*)?", name)
        if (not match or model.get("visibility") != "list"
                or re.search(r"preview|experimental|beta|alpha|legacy|snapshot|reserve", name)
                or not any(e["effort"] == "high" for e in model["supported_reasoning_levels"])):
            continue
        eligible.append((tuple(map(int, match[1].split("."))), -model.get("priority", i), -i, name))
    if not eligible:
        raise ValueError("No listed, numbered GPT release supporting high reasoning")
    return max(eligible)[-1]


def current_model():
    return latest_gpt(read(HOME/"models_cache.json")["models"])


def writing_prompt(stage):
    if stage == "card":
        return card_prompt()
    return subprocess.check_output(
        [sys.executable, str(SKILL/"scripts/prepare.py"), stage], text=True)


def prompt_hash(message):
    return hashlib.sha256(message.encode()).hexdigest()


def routing(tid):
    # Only check the newly created session's model and effort.
    records = list((HOME/"sessions").glob(f"*/*/*/*-{uuid.UUID(tid)}.jsonl"))
    if len(records) != 1:
        raise ValueError("Cannot verify the writing session")
    with records[0].open() as stream:
        actual = None
        for line in stream:
            item = json.loads(line)
            p = item.get("payload", {})
            if p.get("type") in ("model_reroute", "model_changed"):
                raise ValueError("Model change detected")
            if item["type"] == "turn_context":
                actual = (p.get("model"), p.get("effort"))
    return actual


def call(cli, model, msg, tid=None, images=()):
    env = os.environ.copy()
    for k in ("OPENAI_API_KEY", "CODEX_API_KEY", "CODEX_THREAD_ID"):
        env.pop(k, None)
    auth = subprocess.run([cli, "login", "status"], env=env, text=True, capture_output=True)
    if auth.returncode or "using ChatGPT" not in auth.stderr + auth.stdout:
        raise ValueError("ChatGPT subscription login required")
    args = [cli, "exec"] + (["resume"] if tid else [])
    args += ["--ignore-user-config", "--enable", "skip_host_skill_discovery",
             "--disable", "shell_tool", "--disable", "plugins", "-c", "project_doc_max_bytes=0",
             "--skip-git-repo-check", "--json", "--web-search", "disabled",
             "--effort", "high", "-m", model]
    if tid:
        args += [str(uuid.UUID(tid))]
    else:
        args += ["-s", "read-only", "--no-read-memories", "--no-subagents"]
        for img in images:
            args += ["-i", str(img.resolve())]
    with tempfile.TemporaryDirectory() as empty:
        result = subprocess.run(args + ["-"], cwd=empty, env=env, input=msg, text=True,
                                capture_output=True, timeout=600)
    sid = usage = output = None
    for line in result.stdout.splitlines():
        event = json.loads(line)
        if event["type"] == "thread.started":
            sid = event["thread_id"]
        elif event["type"] == "turn.completed":
            usage = event["usage"]
        elif event["type"] == "turn.failed":
            raise RuntimeError(str(event["error"])[:350])
        elif event["type"] == "item.completed":
            item = event["item"]
            if item["type"] == "error" and item.get("severity") == "warning":
                continue
            if item["type"] not in ("agent_message", "reasoning"):
                raise ValueError("Unexpected writing-session action: " + item["type"])
            if item["type"] == "agent_message" and item.get("phase") != "commentary":
                output = item["text"]
    if result.returncode or not output or not sid or usage is None or (tid and tid != sid):
        raise RuntimeError(result.stderr[-450:] or "Incomplete response")
    actual = routing(sid)
    if actual != (model, "high"):
        raise ValueError(f"Unexpected routing {actual}")
    return dict(thread=sid, model=model, effort="high", usage=usage, text=output)


def write_paper(row, raw, out, model, cli):
    folder = out / row["id"]
    folder.mkdir(parents=True, exist_ok=True)
    src = raw / row["body_file"]
    content = src.read_bytes()
    sha = hashlib.sha256(content).hexdigest()
    if sha != row["body_sha256"]:
        raise ValueError("PDF changed after selection")
    tid = None
    for stage in ["opening", "continue", "card"]:
        target = folder / (stage + ".json")
        msg = writing_prompt(stage)
        msg_sha = prompt_hash(msg)
        if target.exists():
            res = read(target)
            if (res["sha256"] != sha or res["model"] != model or res["effort"] != "high"
                    or res["prompt_sha256"] != msg_sha or tid and res["thread"] != tid):
                raise ValueError(f"Stale or mixed run: {target}")
        else:
            print(row["id"], model, "high", stage, flush=True)
            with tempfile.TemporaryDirectory() as tmp:
                images = []
                if not tid:
                    import pymupdf
                    with pymupdf.open(stream=content, filetype="pdf") as pdf:
                        if len(pdf) != row["pages"]:
                            raise ValueError("Incomplete PDF")
                        for n, page in enumerate(pdf):
                            img = Path(tmp) / f"{n}.png"
                            page.get_pixmap(dpi=118).save(img)
                            images.append(img)
                res = call(cli, model, msg, tid, images)
            res.update(sha256=sha, prompt_sha256=msg_sha)
            tmpfile = target.with_suffix(".part")
            tmpfile.write_text(json.dumps(res, ensure_ascii=False))
            tmpfile.replace(target)
        tid = res["thread"]


def card_prompt():
    return (ROOT/"templates/individual-writing.md").read_text() + "\n\n" + (
        SKILL/"references/cost-short.md").read_text() + "\n\n" + (
        ROOT/"roundtable/examples/card-review/round-4/cards.md").read_text()


def main():
    os.umask(0o077)
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cli", default=DEFAULT_CLI)
    p.add_argument("--selection", type=Path)
    p.add_argument("--raw", type=Path)
    p.add_argument("--out", type=Path)
    p.add_argument("--id", action="append")
    p.add_argument("--jobs", type=int, choices=[1,2,3], default=1)
    args = p.parse_args()
    model = current_model()
    print(model, "high", flush=True)
    if args.selection is None:
        return
    if not args.out or not args.raw:
        p.error("--out and --raw are required for writing")
    from weekly_issue import preflight
    data = read(args.selection)
    preflight(data, args.raw)
    rows = data["selection"]
    if args.id:
        rows = [r for r in rows if r["id"] in args.id]
        if len(rows) != len(args.id) or len(args.id) != len(set(args.id)):
            p.error("unknown or duplicate paper")
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(args.jobs) as pool:
        from concurrent.futures import as_completed
        jobs = {pool.submit(write_paper, r, args.raw, args.out, model, args.cli):r["id"] for r in rows}
        for job in as_completed(jobs):
            if job.exception():
                for other in jobs:
                    other.cancel()
                raise RuntimeError(f"Check author session for {jobs[job]} before resuming") from job.exception()


if __name__ == "__main__":
    main()
