import copy
import datetime as dt
import unittest
from unittest.mock import patch
from test_site_assets import build

class WeeklyFreshnessTest(unittest.TestCase):
    def test_issue_includes_supplements_with_original_dates(self):
        payload = build.build_payload()
        for week, count, supplement_count in [('2026-W48', 8, 5), ('2026-W49', 8, 8), ('2026-W50', 10, 10)]:
            papers = [p for p in payload['papers'] if p['week'] == week]
            self.assertEqual(len(papers), count)
            self.assertEqual(next(w['count'] for w in payload['weeks'] if w['id'] == week), count)
            supplements = [p for p in papers if p.get('weekly_selection', {}).get('kind') == 'supplement']
            self.assertEqual(len(supplements), supplement_count)
            for paper in supplements:
                self.assertEqual(paper['collection'], 'weekly')
                self.assertEqual(paper['card_date']['value'], paper['weekly_selection']['published_at'])
                self.assertEqual(paper['details']['cache_path'], f'weekly/2026/{week}.md')

    def test_supplement_requires_formal_status_date_and_source(self):
        for field, value in [('status', 'preprint-unreviewed'),
                             ('published_at', '2020-01-01'),
                             ('published_at', '2026-11-28'),
                             ('published_at', '2026-99-99'),
                             ('source', ''), ('week', '2026-W48')]:
            with self.subTest(field=field, value=value):
                papers = copy.deepcopy(build.load_index())
                paper = next(p for p in papers if p['id'] == 'ccs26-lee-tantrum')
                target = paper if field == 'status' else paper['weekly_selection']
                target[field] = value
                with patch.object(build, 'load_index', return_value=papers):
                    with self.assertRaisesRegex(ValueError, 'supplement|formal CCF A'):
                        build.build_payload()

    def test_foundations_do_not_appear_in_week_calendar(self):
        payload = build.build_payload()
        foundations = [p for p in payload['papers'] if p.get('collection') == 'foundation']
        self.assertGreaterEqual(len(foundations), 10)
        self.assertNotIn('security-foundations', {w['id'] for w in payload['weeks']})
        self.assertTrue(all(p['cached'] and len(p['details']['easycatch']) in (2, 3) for p in foundations))

    def test_missing_window_event_fails_build(self):
        papers = copy.deepcopy(build.load_index())
        paper = next(p for p in papers if p['id'] == 'arxiv-2610-38438-rolefuzzer')
        paper.pop('discovery_events')
        with patch.object(build, 'load_index', return_value=papers):
            with self.assertRaisesRegex(ValueError, 'missing verified in-window'):
                build.build_payload()

    def test_old_date_cannot_fill_a_current_week(self):
        papers = copy.deepcopy(build.load_index())
        paper = next(p for p in papers if p['id'] == 'arxiv-2610-38438-rolefuzzer')
        paper['discovery_events'][0]['date'] = '2024-10-28'
        with patch.object(build, 'load_index', return_value=papers):
            with self.assertRaisesRegex(ValueError, 'missing verified in-window'):
                build.build_payload()

    def test_substantive_update_needs_concrete_change(self):
        papers = copy.deepcopy(build.load_index())
        paper = next(p for p in papers if p['id'] == 'arxiv-2611-10099-enmo-safety')
        paper['discovery_events'][0].pop('change')
        with patch.object(build, 'load_index', return_value=papers):
            with self.assertRaisesRegex(ValueError, 'substantive update needs'):
                build.build_payload()

    def test_future_issue_requires_a_declared_window(self):
        papers = copy.deepcopy(build.load_index())
        paper = next(p for p in papers if p['id'] == 'arxiv-2610-38438-rolefuzzer')
        windows = build.load_json(build.ROOT / 'papers' / 'weekly_windows.json')
        next_date = dt.date.fromisoformat(max(w['end'] for w in windows.values())) + dt.timedelta(days=7)
        future_week = build.iso_week(next_date.isoformat())
        paper['weekly_notes'] = [f'weekly/{next_date.year}/{future_week}.md']
        with patch.object(build, 'load_index', return_value=papers):
            with self.assertRaisesRegex(ValueError, f'declare {future_week}'):
                build.build_payload()
