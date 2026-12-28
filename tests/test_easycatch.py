import copy
import json
import tempfile
import runpy
import unittest
from pathlib import Path
from unittest.mock import patch
from test_site_assets import build


SKILL = build.ROOT / 'skills' / 'secpaper-easycatch'


def v5_content():
    ref = SKILL / 'references'
    pack = runpy.run_path(str(SKILL / 'scripts' / 'pack.py'))['pack']
    return pack((ref / 'cost-short.md').read_text(), (ref / 'cost-long.md').read_text())


class EasycatchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.payload = build.build_payload()
        cls.entries = build.load_json(build.EASYCATCH_PATH)['papers']

    def test_every_paper_has_complete_lazy_explanation(self):
        self.assertEqual(set(self.entries), {p['id'] for p in build.load_index()})
        self.assertTrue({p['id'] for p in self.payload['papers']} <= set(self.entries))
        for paper in self.payload['papers']:
            with self.subTest(paper=paper['id']):
                paragraphs = paper['details']['easycatch']
                entry = self.entries[paper['id']]
                self.assertEqual(len(paragraphs), 3 if entry['skill_version'] == 5 else 2)
                self.assertEqual(paper['details'].get('easycatch_dialogue'), entry.get('dialogue'))
                self.assertTrue(all(p.strip() for p in paragraphs))
                self.assertEqual(paragraphs, self.entries[paper['id']]['paragraphs'])

    def test_missing_or_empty_explanation_fails_build_validation(self):
        paper = self.payload['papers'][0]
        with self.assertRaisesRegex(ValueError, 'missing Easycatch'):
            build.validated_easycatch(paper['id'], paper['details'], {})
        entries = copy.deepcopy(self.entries)
        entries[paper['id']]['paragraphs'][1] = ' '
        with self.assertRaisesRegex(ValueError, 'nonempty paragraphs'):
            build.validated_easycatch(paper['id'], paper['details'], entries)

    def test_v5_example_loaded_in_detail_but_not_initial_catalog(self):
        paper = self.payload['papers'][0]
        key = paper['id']
        sample = v5_content()
        sample.update(revision=1, source_sha256=build.easycatch_source_hash(paper['details']))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'easycatch.json'
            path.write_text(json.dumps({'schema_version': 1, 'papers': {**self.entries, key: sample}}))
            with patch.object(build, 'EASYCATCH_PATH', path):
                payload = build.build_payload()
            out = Path(folder) / 'data.js'
            build.write_site_data(payload, out)
            catalog = json.loads(out.read_text().split('window.SECPAPER_DATA=')[1].rstrip(';\n'))
            stub = next(p for p in catalog['papers'] if p['id'] == key)
            self.assertNotIn('easycatch_dialogue', stub['details'])
            detail = json.loads((out.parent / stub['details_url']).read_text())
            self.assertEqual(detail['easycatch'], sample['paragraphs'])
            self.assertEqual(detail['easycatch_dialogue'], sample['dialogue'])
            search = json.loads((out.parent / catalog['assets']['search'][stub['week']]).read_text())
            self.assertEqual(json.loads(search[key])['details'], detail)

    def test_v5_rejects_incomplete_or_stale_dialogue(self):
        sample = v5_content()
        sample.update(revision=1, source_sha256=build.easycatch_source_hash({}))
        for changes in [
            dict(paragraphs=sample['paragraphs'][:2]), dict(dialogue=None), dict(dialogue=[]),
            dict(dialogue=sample['dialogue'][:1]), dict(dialogue=[*sample['dialogue'], {}]),
            dict(dialogue=[*sample['dialogue'], dict(speaker='小林', text='  ')]),
            dict(dialogue=[*sample['dialogue'], dict(speaker='冒名', text='test')]),
            dict(skill_version=4, paragraphs=sample['paragraphs'][:2]),
            dict(skill_version=6), dict(source_sha256='stale')
        ]:
            with self.subTest(field=next(iter(changes))), self.assertRaises(ValueError):
                build.validated_easycatch('test', {}, {'test': {**sample, **changes}})

    def test_generation_keeps_the_full_example_out_of_the_followup(self):
        prompt = runpy.run_path(str(SKILL / 'scripts' / 'prepare.py'))['prompt']
        opening = (SKILL / 'references' / 'opening.md').read_text()
        self.assertTrue(prompt('opening').endswith(opening))
        self.assertNotIn(opening, prompt('continue'))
        self.assertNotIn('GraphLab', prompt('opening') + prompt('continue'))

    def test_changed_source_requires_review_but_unrelated_metadata_does_not(self):
        paper = self.payload['papers'][0]
        for field in build.EASYCATCH_SOURCE_FIELDS:
            with self.subTest(field=field):
                changed = {**paper['details'], field: paper['details'][field] + ' 新证据'}
                with self.assertRaisesRegex(ValueError, 'stale Easycatch'):
                    build.validated_easycatch(paper['id'], changed, self.entries)
        changed = {**paper['details'], 'public_date': '2027-01-01 正式发表'}
        self.assertEqual(build.validated_easycatch(paper['id'], changed, self.entries),
                         paper['details']['easycatch'])


if __name__ == '__main__':
    unittest.main()
