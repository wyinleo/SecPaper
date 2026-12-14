import copy
import unittest
from unittest.mock import patch
from test_site_assets import build


class CcfEligibilityTest(unittest.TestCase):
    def test_corrected_issue_has_ten_full_papers(self):
        payload = build.build_payload()
        papers = [p for p in payload['papers'] if p['week'] == '2026-W50']
        self.assertEqual(len(papers), 10)
        self.assertTrue(all(p['weekly_selection']['kind'] == 'supplement' for p in papers))
        ids = {p['id'] for p in papers}
        self.assertIn('issta26-bendrissou-repairfuzz', ids)
        self.assertIn('icml26-kim-causalarmor', ids)
        self.assertNotIn('dlt26-sakib-ownership', ids)
        self.assertNotIn('tops26-tassa-distributed-mpc', ids)

    def test_rejects_non_a_and_non_main_tracks_in_build(self):
        for venue in ['Distributed Ledger Technologies: Research and Practice', 'TOPS',
                      'ICML Workshop 2026', 'Findings of ACL 2026']:
            with self.subTest(venue=venue):
                papers = copy.deepcopy(build.load_index())
                paper = next(p for p in papers if p['id'] == 'icml26-kim-causalarmor')
                paper['venues'] = [venue]
                with patch.object(build, 'load_index', return_value=papers):
                    with self.assertRaisesRegex(ValueError, 'CCF A catalog'):
                        build.build_payload()

    def test_requires_formal_status_and_full_paper(self):
        original = next(p for p in build.load_index() if p['id'] == 'icml26-kim-causalarmor')
        for field, value in [('status', 'preprint-unreviewed'),
                             ('ccf_publication_type', 'short-paper'),
                             ('ccf_publication_type', 'journal-article')]:
            with self.subTest(field=field, value=value):
                paper = copy.deepcopy(original)
                paper[field] = value
                with self.assertRaises(ValueError):
                    build.validate_ccf_selections([paper])

    def test_2026_iclr_is_eligible_and_history_has_no_exemption(self):
        papers = build.load_index()
        selected = [p for p in papers if p['id'] == 'iclr26-chang-chatinject']
        self.assertEqual(len(selected), 1)
        build.validate_ccf_selections(selected)
        old = {'id': 'legacy', 'venues': ['arXiv'], 'status': 'preprint-unreviewed',
               'weekly_selection': {'week': '2026-W47'}}
        with self.assertRaisesRegex(ValueError, "formal CCF A"):
            build.validate_ccf_selections([old])

    def test_exclusions_are_absent_from_all_public_assets(self):
        import json
        import tempfile
        from pathlib import Path
        index = build.load_index()
        excluded = {p['id'] for p in index if p.get('ccf_exclusion')}
        self.assertEqual(len(excluded), 41)
        payload = build.build_payload()
        public = {p['id'] for p in payload['papers']}
        self.assertEqual(public, {p['id'] for p in index} - excluded)
        # The W50 correction established this baseline; later issues may grow it.
        self.assertGreaterEqual(len(public), 197)
        self.assertEqual({p['id'] for p in payload['academic']['publications']}, public)
        self.assertGreaterEqual(payload['academic']['coverage']['scored_top_venue_papers'], 194)
        for week in payload['weeks']:
            self.assertEqual(week['count'], sum(p['week'] == week['id'] for p in payload['papers']))
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / 'data.js'
            build.write_site_data(payload, target)
            catalog = json.loads(target.read_text().split('window.SECPAPER_DATA=')[1].rstrip(';\n'))
            for asset in (target.parent / 'data').glob('*.json'):
                body = asset.read_text()
                self.assertFalse(any(paper_id in body for paper_id in excluded), asset.name)
            self.assertEqual({p['id'] for p in catalog['papers']}, public)

    def test_changed_exclusion_requires_review(self):
        paper = copy.deepcopy(next(p for p in build.load_index() if p['id'] == 'satml26-debenedetti-camel'))
        self.assertEqual(build.validate_ccf_selections([paper]), set())
        paper['venues'] = ['ICML 2026']
        with self.assertRaisesRegex(ValueError, 'stale or incomplete CCF exclusion'):
            build.validate_ccf_selections([paper])
        paper.pop('ccf_exclusion')
        paper['ccf_publication_type'] = 'full-paper'
        self.assertEqual(build.validate_ccf_selections([paper]), {paper['id']})

    def test_historical_non_a_cannot_be_reintroduced(self):
        for paper in build.load_index():
            if not paper.get('ccf_exclusion'):
                continue
            candidate = copy.deepcopy(paper)
            candidate.pop('ccf_exclusion')
            with self.subTest(paper=paper['id']):
                with self.assertRaises(ValueError):
                    build.validate_ccf_selections([candidate])

    def test_catalog_rank_and_conference_score_share_eligibility(self):
        paper = next(p for p in build.load_index() if p['id'] == 'icml26-kim-causalarmor')
        catalog = build.load_json(build.ROOT / 'papers/ccf_a_sources.json')
        for venue in catalog['venues']:
            if venue['id'] == 'ICML':
                venue['rank'] = 'B'
        with self.assertRaisesRegex(ValueError, 'CCF A catalog'):
            build.validate_ccf_selections([paper], catalog)
        self.assertIsNone(build.accepted_venue_group({'status': 'accepted-workshop', 'venues': ['NeurIPS 2026']}))
        self.assertIsNone(build.accepted_venue_group({'status': 'accepted', 'venues': ['Findings of ACL 2026']}))
        self.assertEqual(build.accepted_venue_group({'status': 'accepted', 'venues': ['USENIX OSDI 2026']}), 'software')
        # SIGMOD is eligible for publication but outside the three scored groups.
        self.assertIsNone(build.accepted_venue_group({'status': 'accepted', 'venues': ['SIGMOD 2027']}))
