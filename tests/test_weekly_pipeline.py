import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import weekly_writer as w, weekly_issue as i


def listed(name, priority=1, efforts=("high",)):
    return dict(slug=name, visibility="list", priority=priority,
                supported_reasoning_levels=[{"effort":v} for v in efforts])


class ModelPolicy(unittest.TestCase):
    def test_numeric_order_and_stable_variant(self):
        self.assertEqual(w.latest_gpt([listed("gpt-6.9"),listed("gpt-6.10-small", 3),
                                       listed("gpt-6.10"),listed("gpt-7-preview"),
                                       dict(listed("gpt-8"), visibility="hidden")]), "gpt-6.10")

    def test_no_implicit_effort_change(self):
        with self.assertRaises(ValueError):
            w.latest_gpt([listed("gpt-7", efforts=("low","medium")), listed("other-8")])

    def test_stage_isolation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            record = dict(thread="one", model="gpt-test", effort="high", sha256="same", text="ok")
            row = {"id":"p", "body_sha256":"same"}
            for k in ("opening","continue","card"):
                i.save(root/(k+".json"),record)
            used = set()
            i.stage_inputs(row, root, "gpt-test", used)
            with self.assertRaises(ValueError):
                i.stage_inputs(row, root, "gpt-test", used)
            for diff in (dict(effort="low"),dict(thread="two"),dict(model="other"),dict(sha256="old")):
                i.save(root/"card.json", {**record,**diff})
                with self.assertRaises(ValueError):
                    i.stage_inputs(row, root, "gpt-test", set())

    def test_only_known_cli_warnings_are_ignored(self):
        events = [dict(type="thread.started", thread_id="s"),
                  dict(type="item.completed",item=dict(type="error",severity="warning")),
                  dict(type="item.completed",item=dict(type="agent_message",text="稿")),
                  dict(type="turn.completed",usage={"input_tokens":20})]
        with patch.object(w.subprocess, "run") as run, patch.object(w, "routing",return_value=("gpt-test","high")):
            run.return_value.returncode = 0
            run.return_value.stderr = "Logged in using ChatGPT"
            run.return_value.stdout = "\n".join(map(json.dumps,events))
            self.assertEqual(w.call("cli","gpt-test","msg")["text"],"稿")
            events[1]["item"]["severity"]="error"
            run.return_value.stdout = "\n".join(map(json.dumps,events))
            with self.assertRaises(ValueError):
                w.call("cli","gpt-test","msg")


class WeeklyGate(unittest.TestCase):
    def test_evidence_and_question(self):
        d = {k:k for k in i.b.READING_FIELDS}
        d.update(intro="intro",original_links=[{"url":"https://example.org/a"}],
                 evidence_links=[dict(label="结果",url="https://example.org/a#page=4")])
        entry = dict(skill_version=5,paragraphs=["过去","为什么？","答案"])
        i.b.validate_reader_card("p", d, entry)
        for bad in ("https://example.org/b#page=4","https://example.org/a#page=0"):
            with self.assertRaises(ValueError):
                i.b.validate_reader_card("p",{**d,"evidence_links":[dict(label="结果",url=bad)]},entry)
        with self.assertRaises(ValueError):
            i.b.validate_reader_card("p",{**d,"intro":"答案"}, entry)

    def test_duplicate_papers_match_across_versions(self):
        a = dict(title="Test",id="one",urls=["https://a/"],doi="10.1/Ab",arxiv_id="1234.01234")
        c = dict(title="New",id="two",urls=["https://a"],doi="10.1/ab",arxiv_id="1234.01234v2")
        self.assertEqual(len(set(i.identities(a)) & set(i.identities(c))),3)

    def test_history_cannot_be_reassigned(self):
        with self.assertRaises(ValueError):
            i.add_new({"old":1},{"old":2})
