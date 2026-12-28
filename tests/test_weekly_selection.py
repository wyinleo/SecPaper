import datetime as dt
import unittest

from test_site_assets import build, ROOT


class WeeklySelectionTest(unittest.TestCase):
    def setUp(self):
        self.policy = build.load_json(ROOT / "papers/weekly_conferences.json")
        self.catalog = build.load_json(ROOT / "papers/ccf_a_sources.json")
        self.search = {"security": {"eligible": [6]},
                       "software_systems": {"eligible": [1, 1, 1]},
                       "ai": {"eligible": [2, 2]}}
        self.window = {"start": "2026-12-22", "end": "2026-12-28",
                       "group_search": self.search}
        venues = ["NDSS", "ACM CCS", "IEEE S&P", "USENIX Security",
                  "ICSE", "USENIX OSDI", "ACM SOSP", "ICML", "ACL", "ICLR"]
        self.entries = [{"id": str(i), "venues": [venue + " 2026"],
                         "ccf_publication_type": "full-paper"}
                        for i, venue in enumerate(venues)]
        for i, date in [(5, "2025-12-28"), (6, "2024-12-28"), (9, "2026-05")]:
            self.entries[i]["weekly_selection"] = {"kind": "supplement", "published_at": date}

    def validate(self):
        build.validate_weekly_selection("2026-W53", self.window, self.entries,
                                        self.policy, self.catalog)

    def test_scope_is_fixed_and_matches_reviewed_venues(self):
        groups = self.policy["groups"]
        self.assertEqual(self.policy["effective_week"], "2026-W53")
        self.assertEqual({k: v["quota"] for k, v in groups.items()},
                         {"security": 4, "software_systems": 3, "ai": 3})
        venues = [(v, name) for name, group in groups.items() for v in group["venues"]]
        self.assertEqual(len(dict(venues)), 21)
        self.assertCountEqual(venues, [(v["id"], v["group"]) for v in self.catalog["venues"]
                                      if v.get("group") and v["kind"] == "conference"])

    def test_independent_tiers_and_calendar_anniversaries(self):
        self.validate()
        self.assertEqual(build.years_before(dt.date(2028, 2, 29), 1), dt.date(2027, 2, 28))
        self.entries[6]["weekly_selection"]["published_at"] = "2024-12-27"
        with self.assertRaisesRegex(ValueError, "outside supplement"):
            self.validate()

    def test_month_spanning_two_tiers_needs_exact_date(self):
        self.entries[5]["weekly_selection"]["published_at"] = "2025-12"
        with self.assertRaisesRegex(ValueError, "exact date"):
            self.validate()

    def test_journals_non_listed_conferences_and_tracks_cannot_fill_seats(self):
        for venue, kind in [("TOSEM", "journal-article"), ("SIGMOD 2026", "full-paper"),
                            ("OSDI Workshop", "full-paper"), ("OSDI", "short-paper")]:
            with self.subTest(venue=venue):
                self.entries[5].update(venues=[venue], ccf_publication_type=kind)
                with self.assertRaisesRegex(ValueError, "21 weekly conferences"):
                    self.validate()

    def test_ten_with_wrong_mix_fails(self):
        self.entries[4]["venues"] = ["NDSS"]
        with self.assertRaisesRegex(ValueError, "security selected"):
            self.validate()

    def test_cannot_skip_nearer_candidates_or_expand_full_group(self):
        self.search["software_systems"]["eligible"] = [1, 2]
        with self.assertRaisesRegex(ValueError, "software_systems selected"):
            self.validate()
        self.search["security"]["eligible"] = [4, 0]
        with self.assertRaisesRegex(ValueError, "expanded after"):
            self.validate()

    def test_shortfall_requires_second_year_and_reason(self):
        self.entries.pop(6)
        for counts in [[1, 1], [1, 1, 0]]:
            self.search["software_systems"]["eligible"] = counts
            with self.assertRaisesRegex(ValueError, "exhaust both years"):
                self.validate()
        self.search["software_systems"]["shortfall"] = "第二年其余候选均已收录"
        self.validate()

    def test_search_record_required_only_from_first_new_issue(self):
        build.validate_weekly_selection("2026-W52", {}, [], self.policy, self.catalog)
        self.window.pop("group_search")
        with self.assertRaisesRegex(ValueError, "group_search"):
            self.validate()
