import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import check_list  # noqa: E402
import check_locales  # noqa: E402
import next_plan  # noqa: E402
import render_readme  # noqa: E402
from common import ROOT, load_entries, load_excluded, load_locale  # noqa: E402


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = load_entries()

    def test_eighteen_include_entries(self):
        self.assertEqual(len(self.data["entries"]), 18)

    def test_real_list_passes(self):
        self.assertEqual(check_list.run(), [])

    def test_counts_by_table(self):
        counts = {}
        for e in self.data["entries"]:
            counts[e["table"]] = counts.get(e["table"], 0) + 1
        self.assertEqual(counts["skill"], 6)
        self.assertEqual(counts["mcp"], 1)
        self.assertEqual(counts["app-tool"], 4)
        self.assertEqual(counts["library"], 2)
        self.assertEqual(counts["model"], 1)
        self.assertEqual(counts["design-adjacent"], 4)

    def test_libraries_are_not_skills(self):
        for e in self.data["entries"]:
            if e["id"] in {"remotion", "threejs"}:
                self.assertEqual(e["type"], "library")
                self.assertEqual(e["table"], "library")

    def test_design_adjacent_not_in_skill_table(self):
        ids = {e["id"] for e in self.data["entries"] if e["table"] == "design-adjacent"}
        self.assertEqual(ids, {"unslop", "impeccable", "taste-skill", "hallmark"})
        self.assertFalse(any(e["table"] == "skill" and "adjacent" in e.get("categories", []) for e in self.data["entries"]))

    def test_unknown_license_stays_unknown(self):
        guiji = next(e for e in self.data["entries"] if e["id"] == "guiji-renoise-remake")
        self.assertEqual(guiji["license_status"], "unknown")
        self.assertEqual(guiji["license"], "NO LICENSE")
        en = render_readme.render("en")
        zh = render_readme.render("zh")
        self.assertIn("unknown / 存疑", en)
        self.assertIn("存疑 / unknown", zh)
        self.assertIn("no LICENSE", load_locale("en")["license_summaries"][guiji["license"]])
        d = copy.deepcopy(self.data)
        target = next(e for e in d["entries"] if e["id"] == "guiji-renoise-remake")
        target["license_status"] = "clear"
        target["license"] = "MIT"
        errs = []
        check_list.check_entries(d, errs)
        self.assertTrue(any("guiji-renoise-remake" in e for e in errs))

    def test_unknown_status_is_not_clear_copy(self):
        for lang in ("en", "zh", "zh-TW", "ja", "ko"):
            label = load_locale(lang)["ui"]["status_unknown"].lower()
            self.assertNotIn("clear", label)
            self.assertNotIn("已核 spdx", label)

    def test_remotion_restrictive_and_gpl_copyleft(self):
        remotion = next(e for e in self.data["entries"] if e["id"] == "remotion")
        blender = next(e for e in self.data["entries"] if e["id"] == "mcp-for-blender")
        self.assertEqual(remotion["license_status"], "restrictive")
        self.assertTrue(blender["copyleft"])
        text = render_readme.render("en")
        self.assertIn("restrictive", text.lower())
        self.assertIn("copyleft", text.lower())

    def test_private_and_excluded_stay_out_of_install_targets(self):
        excluded_ids = {e["id"] for e in load_excluded()["entries"]}
        self.assertIn("punchbox-video-studio", excluded_ids)
        self.assertIn("vercel-labs-skills", excluded_ids)
        self.assertIn("anthropics-skills", excluded_ids)
        self.assertIn("ffmpeg-upstream", excluded_ids)
        main_urls = {e["url"] for e in self.data["entries"]}
        self.assertNotIn("https://github.com/jammyfu/punchbox-video-studio", main_urls)
        bundle = next(e for e in self.data["entries"] if e["id"] == "coderskills-video-bundle")
        self.assertEqual(bundle["repo_visibility"], "private")
        self.assertTrue(any(p.startswith("skills/") for p in bundle["skill_paths"]))
        readme = render_readme.render("en")
        self.assertNotIn("](https://github.com/jammyfu/punchbox-video-studio)", readme)
        self.assertIn("private", readme.lower())

    def test_missing_license_fails(self):
        d = copy.deepcopy(self.data)
        d["entries"][0]["license"] = ""
        errs = []
        check_list.check_entries(d, errs)
        self.assertTrue(any("missing license" in e for e in errs))

    def test_library_typed_as_skill_fails(self):
        d = copy.deepcopy(self.data)
        target = next(e for e in d["entries"] if e["id"] == "threejs")
        target["type"] = "skill"
        errs = []
        check_list.check_entries(d, errs)
        self.assertTrue(any("threejs" in e and "does not belong" in e for e in errs))

    def test_current_plan_structure(self):
        self.assertFalse(next_plan.check((ROOT / "CURRENT_PLAN.md").read_text(encoding="utf-8")))

    def test_generated_readme_contains_all_urls(self):
        text = render_readme.render("en")
        for e in self.data["entries"]:
            self.assertIn(e["url"], text)

    def test_locale_digest_helper_stable(self):
        self.assertEqual(len(check_locales.source_digest()), 64)

    def test_desc_cell_reads_entry_en_zh_not_locale_copies(self):
        entry = copy.deepcopy(self.data["entries"][0])
        entry["en"] = "Edited English description for source of truth."
        entry["zh"] = "已修改的简体中文说明作为真源。"
        self.assertEqual(render_readme.desc_cell(entry, "en"), entry["en"])
        self.assertEqual(render_readme.desc_cell(entry, "zh"), entry["zh"])
        stale_en = load_locale("en")["entries"][entry["id"]]
        stale_zh = load_locale("zh")["entries"][entry["id"]]
        self.assertNotEqual(stale_en, entry["en"])
        self.assertNotEqual(stale_zh, entry["zh"])

    def test_link_note_reads_entry_en_zh(self):
        entry = next(e for e in self.data["entries"] if e.get("link_note"))
        edited = copy.deepcopy(entry)
        edited["link_note"] = {
            "en": "Edited unknown-license warning.",
            "zh": "已修改的存疑许可警告。",
        }
        self.assertEqual(render_readme.link_note_text(edited, "en"), "Edited unknown-license warning.")
        self.assertEqual(render_readme.link_note_text(edited, "zh"), "已修改的存疑许可警告。")


if __name__ == "__main__":
    unittest.main()
