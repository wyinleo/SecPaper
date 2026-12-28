"""Validate a locked selection, then assemble reviewed drafts in a fresh local copy."""
import argparse
from datetime import date, datetime
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from zoneinfo import ZoneInfo

if __package__:
    from . import build_site as b, weekly_writer as writer
else:
    import build_site as b
    import weekly_writer as writer

ROOT = b.ROOT
sys.path.insert(0, str(ROOT / "skills/secpaper-easycatch/scripts"))
from pack import pack


def save(path, content):
    path.write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def identities(p):
    yield "id", p["id"]
    yield "title", b.normalize_title(p["title"])
    if p.get("doi"):
        yield "doi", p["doi"].lower().removeprefix("https://doi.org/")
    if p.get("arxiv_id"):
        yield "arxiv", re.sub(r"v\d+$", "", p["arxiv_id"])
    for url in p["urls"]:
        yield "url", url.split("#")[0].rstrip("/")


def preflight(data, raw):
    w = data["window"]
    week = b.iso_week(w["end"])
    policy = b.load_json(ROOT / "papers/weekly_conferences.json")
    catalog = b.load_json(ROOT / "papers/ccf_a_sources.json")
    if (week < policy["effective_week"] or week in b.load_json(ROOT / "papers/weekly_windows.json")
            or date.fromisoformat(w["start"]) > date.fromisoformat(w["end"])):
        raise ValueError(f"Invalid or already merged week {week}")
    window = dict(start=w["start"], end=w["end"], group_search=data["group_search"])
    seen = {v for p in b.load_index() for v in identities(p)}
    papers = []
    for row in data["selection"]:
        pid = row["id"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", pid):
            raise ValueError(f"Invalid id {pid}")
        urls = [row["source"], row["body_url"]]
        if not all(re.fullmatch(r"https://[^\s#]+", url) for url in urls):
            raise ValueError(f"{pid}: invalid source or PDF URL")
        p = dict(id=pid, title=row["title"], normalized_title=b.normalize_title(row["title"]),
                 venues=[row["venue"]], status="accepted", doi=row.get("doi"),
                 arxiv_id=row.get("arxiv_id"), urls=urls, collection="weekly",
                 ccf_publication_type="full-paper", first_seen=w["end"], last_updated=w["end"],
                 weekly_notes=[f"weekly/{week[:4]}/{week}.md"])
        keys = set(identities(p))
        if seen & keys:
            raise ValueError(f"{pid}: duplicate {seen & keys}")
        seen.update(keys)
        venues = b.matching_ccf_venues(p, catalog)
        if len(venues) != 1 or venues[0]["id"] not in policy["groups"][row["group"]]["venues"]:
            raise ValueError(f"{pid}: venue/group mismatch")
        if row["kind"] == "supplement":
            p["weekly_selection"] = dict(week=week, kind="supplement", published_at=row["date"],
                                         source=row["source"])
        else:
            events = row.get("discovery_events")
            if not events or any(e["week"] != week or not w["start"] <= e["date"] <= w["end"]
                                 or e["kind"] not in ("first-public","accepted","published","substantive-update")
                                 or not e["source"].startswith("https://")
                                 or (e["kind"] == "substantive-update" and
                                     not (e.get("change") and e.get("version"))) for e in events):
                raise ValueError(f"{pid}: missing in-window evidence")
            p["discovery_events"] = events
        path = (raw / row["body_file"]).resolve()
        if raw.resolve() not in path.parents or row["pages"] < 1 or sha256(path.read_bytes()).hexdigest() != row["body_sha256"]:
            raise ValueError(f"{pid}: invalid PDF or hash")
        papers.append(p)
    if not papers:
        raise ValueError("Empty selection")
    b.validate_weekly_selection(week, window, papers, policy, catalog)
    return week, window, papers


def stage_inputs(row, folder, model, used):
    stages = [b.load_json(folder / (k + ".json")) for k in ("opening", "continue", "card")]
    thread = stages[0]["thread"]
    if not thread or thread in used or any(
        d["thread"] != thread or d["model"] != model or d["effort"] != "high"
        or d["sha256"] != row["body_sha256"] or not d["text"].strip() for d in stages
    ):
        raise ValueError(f"{row['id']}: mixed, stale or incomplete author session")
    used.add(thread)
    return stages


def render_card(row, p, info, card, taxonomy, number):
    if len(card["body"]) != 7 or len(set(card["body"])) != 7 or len(card["paragraphs"]) != 3:
        raise ValueError(f"{p['id']}: missing or repeated writing")
    if not isinstance(card["glossary"], dict) or not 1 <= len(card["glossary"]) <= 5:
        raise ValueError(f"{p['id']}: invalid glossary")
    if set(p["authors"]) != {a for group in info["affiliations"].values() for a in group}:
        raise ValueError(f"{p['id']}: incomplete affiliations")
    evidence = card["evidence"]
    if len(evidence) < 2 or any(type(e["page"]) != int or not 1 <= e["page"] <= row["pages"]
                                or not e["label"].strip() or not e["claim"].strip() for e in evidence):
        raise ValueError(f"{p['id']}: missing or out-of-range evidence")
    for text in (card["intro"], *card["body"], *card["paragraphs"]):
        if not text.strip() or "\n" in text or re.search(r"(?:图|表)\s*[0-9]|\b(?:Fig(?:ure)?\.?|Table)\s*\d", text):
            raise ValueError(f"{p['id']}: check standalone text {text[:32]}")
    def field(label, value):
        return f"- **{label}**：{value}"
    def bullets(values):
        return "".join(f"\n  - {k}：{v}" for k, v in values.items())
    dates = ([info["preprint_date"]+" 预印版本"] if info.get("preprint_date") else []) + [row["date"]+" 正式发表"]
    labels = {val: key for key, val in b.FIELD_ALIASES.items()}
    lines = [f"### {number}. {p['title']}\n", field("列表导读", card["intro"]),
             field("方向", b.choose_theme(p, taxonomy)[1]),
             field("关键词", "、".join(taxonomy["topics"][k]["label"] for k in p["topics"])),
             field("名词解释", bullets(card["glossary"])),
             field("单位与作者", bullets({k:"、".join(v) for k,v in info["affiliations"].items()})),
             field("出处与状态", row["venue"]+"｜接收"), field("公开或更新时间", "；".join(dates)),
             field("原文链接", f"[正式记录]({row['source']})　[已读全文]({row['body_url']})"),
             *[field(labels[k], value) for k, value in zip(b.READING_FIELDS, card["body"])],
             field("证据出处", "　".join(f"[{e['label']}]({row['body_url']}#page={e['page']})" for e in evidence))]
    return "\n".join(lines)


def add_new(target, extra):
    if target.keys() & extra.keys():
        raise ValueError(f"Refusing to overwrite historical keys {target.keys() & extra.keys()}")
    target.update(extra)


def draft_hash(stages):
    body = json.dumps([d["text"] for d in stages], ensure_ascii=False)
    return sha256(body.encode()).hexdigest()


def assemble(data, raw, writers, edit, dest, model):
    week, window, papers = preflight(data, raw)
    ids = {p["id"] for p in papers}
    if ids != set(edit["papers"]) or ids != {f.name for f in writers.iterdir() if f.is_dir()}:
        raise ValueError("Selection, writers and editorial roster differ")
    registry = b.load_json(b.ENTITY_REGISTRY_PATH)
    taxonomy = b.load_json(b.TAXONOMY_PATH)
    easy = b.load_json(b.EASYCATCH_PATH)
    industry = b.load_json(b.VIEWPOINTS_PATH)
    windows = b.load_json(ROOT/"papers/weekly_windows.json")
    window["note"] = edit["scope"]
    windows[week] = window
    add_new(taxonomy["topics"], edit.get("topics", {}))
    for section in ("institutions","scholars","paper_scholar_overrides"):
        extra = edit.get(section, {})
        if section == "paper_scholar_overrides" and not extra.keys() <= ids:
            raise ValueError("Only new papers can get overrides")
        add_new(registry[section], extra)
    b.validate_entity_registry(registry)
    for item in edit["industry"]:
        if any(old["id"] == item["id"] or old["url"] == item["url"] for old in industry):
            raise ValueError("Duplicate industry report")
        industry.append(item)
    sections = [f"# 安全论文动态｜{week}", f"> 检索窗口：{window['start']} 至 {window['end']}（北京时间）",
                "> 生成时间：" + datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%Y-%m-%d %H:%M") + "（北京时间）",
                "## 本周概览", *edit["overview"], "## 精选论文"]
    expected = [writer.prompt_hash(writer.writing_prompt(k)) for k in ("opening","continue","card")]
    used, review = set(), {}
    for number, (row, p) in enumerate(zip(data["selection"], papers), 1):
        pid = p["id"]
        info = edit["papers"][pid]
        p.update(authors=info["authors"], topics=info["topics"])
        add_new(taxonomy["primary_domain_overrides"], {pid: info["domain"]})
        opening, continuation, final = stage_inputs(row, writers/pid, model, used)
        if [d["prompt_sha256"] for d in (opening,continuation,final)] != expected:
            raise ValueError(f"{pid}: writing instructions changed since review")
        fingerprint = draft_hash((opening, continuation, final))
        if info.get("reviewed_sha256") != fingerprint:
            raise ValueError(f"{pid}: review this exact draft before merging ({fingerprint})")
        card = json.loads(final["text"])
        card.update(info.get("corrections", {}))
        sections.append(render_card(row,p,info,card,taxonomy,number))
        long = info.get("dialogue", opening["text"]+"\n\n"+continuation["text"])
        entry = pack("\n\n".join(card["paragraphs"]), long)
        details = dict(zip(b.READING_FIELDS, map(b.text_only, card["body"])))
        entry.update(revision=1, source_sha256=b.easycatch_source_hash(details))
        b.validated_easycatch(pid, details, {pid:entry})
        add_new(easy["papers"], {pid:entry})
        review[pid] = dict(model=model, effort="high", pdf_sha256=row["body_sha256"],
                           reviewed_sha256=fingerprint, evidence=card["evidence"],
                           thread_usage=final["usage"])
    sections.extend(["## 值得追踪", edit["tracking"], *[f"[{v['source']}]({v['url']})　{v['summary']}" for v in edit["industry"]],
                     "## 与既有论文的关系",edit["related"],"## 检索与筛选说明",edit["scope"]])
    dest.mkdir(parents=True, exist_ok=False)
    for name in ("papers","weekly","industry","foundations","assets","site"):
        shutil.copytree(ROOT/name, dest/name, ignore=shutil.ignore_patterns("data","data.js") if name=="site" else None)
    shutil.copy(ROOT/"README.md", dest)
    (dest/"scripts").mkdir()
    build = dest/"scripts/build_site.py"
    shutil.copy(ROOT/"scripts/build_site.py", build)
    note = dest / papers[0]["weekly_notes"][0]
    note.parent.mkdir(exist_ok=True)
    with note.open("x", encoding="utf-8") as f:
        f.write("\n\n".join(sections)+"\n")
    with (dest/"papers/index.jsonl").open("a", encoding="utf-8") as f:
        for p in papers:
            f.write(json.dumps(p, ensure_ascii=False, separators=(",",":"))+"\n")
    for name, value in [("topic_taxonomy",taxonomy),("entity_registry",registry),
                        ("easycatch",easy),("weekly_windows",windows)]:
        save(dest/f"papers/{name}.json",value)
    save(dest/"industry/viewpoints.json",industry)
    subprocess.run([sys.executable, str(build)],check=True)
    subprocess.run([sys.executable, str(build),"--check"],check=True)
    import importlib.util
    spec = importlib.util.spec_from_file_location("staged_build", build)
    staged = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(staged)
    payload = staged.build_payload()
    historical = {p["id"]:p for p in b.build_payload()["papers"]}
    full = {p["id"]:p for p in payload["papers"]}
    if set(full) != historical.keys() | ids or any(full[k]!=v for k,v in historical.items()):
        raise ValueError("Unexpected changes to historical cards or issue membership")
    save(dest/"review.json",review)
    save(dest/"issue.json", [full[row["id"]] for row in data["selection"]])
    reading = [f"# EasyCatch · {week}"]
    for n,p in enumerate(papers,1):
        d = full[p["id"]]["details"]
        reading.extend([f"## {n:02d}　{p['title']}", *d["easycatch"], "### 完整对话"])
        reading.extend(f"**{t['speaker']}**　{t['text']}" for t in d["easycatch_dialogue"])
        reading.append(f"[阅读原文]({p['urls'][1]})")
    (dest/"easycatch.md").write_text("\n\n".join(reading)+"\n",encoding="utf-8")
    print(f"{week}: {len(used)} independent papers, {len(historical)} unchanged public cards")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fingerprints", type=Path)
    keys = ("selection","raw","writers","editorial","out")
    for key in keys:
        parser.add_argument("--"+key, type=Path)
    args = parser.parse_args()
    if args.fingerprints:
        for folder in sorted(args.fingerprints.iterdir()):
            if folder.is_dir():
                print(folder.name, draft_hash(b.load_json(folder/(k+".json"))
                                              for k in ("opening","continue","card")))
        return
    if not all(getattr(args,k) for k in keys):
        parser.error("require --selection --raw --writers --editorial --out")
    assemble(b.load_json(args.selection), args.raw, args.writers, b.load_json(args.editorial),
             args.out, writer.current_model())


if __name__ == "__main__":
    main()
