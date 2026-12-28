from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from test_site_assets import build


class WeeklyParserTest(unittest.TestCase):
    def test_close_card_at_section_boundary_and_keep_real_continuations(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            weekly = root / "weekly"
            (weekly / "2026").mkdir(parents=True)
            report = weekly / "2026/2026-W51.md"
            for heading in ("## 历史回查", "  ## 值得追踪", "### 其他材料", "# 附录"):
                with self.subTest(heading=heading), patch.multiple(
                    build, ROOT=root, WEEKLY_ROOT=weekly
                ):
                    report.write_text(f"""### 1. First
- **公开或更新时间**：2026-12 正式发表
- **推荐理由**：第一句。
合法续行。

{heading}
维护记录。
  - 附注
- **推荐理由**：其他对象的推荐。

### 2. Second
- **公开或更新时间**：2026-11 正式发表
- **推荐理由**：第二篇。
""", encoding="utf-8")
                    cache = build.parse_weekly_cache()
                    self.assertEqual(cache[build.normalize_title("First")]["recommendation"],
                                     "第一句。 合法续行。")
                    self.assertEqual(cache[build.normalize_title("Second")]["recommendation"],
                                     "第二篇。")

    def test_last_recommendation_ends_before_weekly_notes(self):
        expected = {
            "usenix-sec26-merget-opossum": "协议组合与状态机语义仍会破坏认证保证。",
            "usenix-sec25-ayzenshteyn-cheat": "也适合用来讨论主动防御的安全边界。",
            "icml26-yu-bkdattr": "同时学习如何区分最佳案例和总体效果。",
        }
        cards = {p["id"]: p["details"] for p in build.build_payload()["papers"]}
        for paper_id, ending in expected.items():
            with self.subTest(paper_id=paper_id):
                self.assertTrue(cards[paper_id]["recommendation"].endswith(ending))
