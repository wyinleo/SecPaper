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

    def test_2026_iclr_is_eligible_and_history_is_preserved(self):
        papers = build.load_index()
        selected = [p for p in papers if p['id'] == 'iclr26-chang-chatinject']
        self.assertEqual(len(selected), 1)
        build.validate_ccf_selections(selected)
        old = {'id': 'legacy', 'venues': ['arXiv'], 'status': 'preprint-unreviewed',
               'weekly_selection': {'week': '2026-W47'}}
        build.validate_ccf_selections([old])
