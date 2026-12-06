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

    ORIGINAL_IDS = (
        "ffmpeg-skill",
        "anidoodle",
        "emilkowalski-skills",
        "guiji-renoise-remake",
        "open-game-skills",
        "coderskills-video-bundle",
        "mcp-for-blender",
        "hyperframes",
        "openscreen",
        "open-design",
        "money-printer-turbo",
        "remotion",
        "threejs",
        "real-esrgan",
        "unslop",
        "impeccable",
        "taste-skill",
        "hallmark",
    )

    def test_original_eighteen_still_present(self):
        ids = {e["id"] for e in self.data["entries"]}
        self.assertGreaterEqual(len(self.data["entries"]), 18)
        for oid in self.ORIGINAL_IDS:
            self.assertIn(oid, ids)

    def test_real_list_passes(self):
        self.assertEqual(check_list.run(), [])

    def test_counts_by_table(self):
        counts = {}
        by_id = {e["id"]: e for e in self.data["entries"]}
        for e in self.data["entries"]:
            counts[e["table"]] = counts.get(e["table"], 0) + 1
        self.assertGreaterEqual(counts.get("skill", 0), 6)
        self.assertGreaterEqual(counts.get("mcp", 0), 1)
        self.assertGreaterEqual(counts.get("app-tool", 0), 4)
        self.assertGreaterEqual(counts.get("library", 0), 2)
        self.assertGreaterEqual(counts.get("model", 0), 1)
        self.assertEqual(counts.get("design-adjacent", 0), 4)
        self.assertEqual(by_id["ffmpeg-skill"]["table"], "skill")
        self.assertEqual(by_id["mcp-for-blender"]["table"], "mcp")
        self.assertEqual(by_id["hyperframes"]["table"], "app-tool")
        self.assertEqual(by_id["shinyobjectz-raea"]["table"], "app-tool")
        self.assertEqual(by_id["shinyobjectz-raea"]["type"], "app")
        self.assertEqual(by_id["remotion"]["table"], "library")
        self.assertEqual(by_id["real-esrgan"]["table"], "model")
        self.assertEqual(by_id["unslop"]["table"], "design-adjacent")

    def test_libraries_are_not_skills(self):
        for e in self.data["entries"]:
            if e["id"] in {"remotion", "threejs"}:
                self.assertEqual(e["type"], "library")
                self.assertEqual(e["table"], "library")

    def test_raea_is_app_with_real_skill_package_path(self):
        raea = next(e for e in self.data["entries"] if e["id"] == "shinyobjectz-raea")
        self.assertEqual(raea["type"], "app")
        self.assertEqual(raea["table"], "app-tool")
        self.assertIn("skills/raea/SKILL.md", raea["skill_paths"])
        self.assertNotIn("docs/manual/reference/cli/skill.md", raea["skill_paths"])
        self.assertIn("not a skill", raea["en"].lower())

    def test_moviepy_is_clear_mit_library(self):
        moviepy = next(e for e in self.data["entries"] if e["id"] == "zulko-moviepy")
        self.assertEqual(moviepy["type"], "library")
        self.assertEqual(moviepy["table"], "library")
        self.assertEqual(moviepy["license_status"], "clear")
        self.assertEqual(moviepy["license_spdx"], "MIT")
        self.assertFalse(moviepy.get("link_note"))
        blob = " ".join(
            str(moviepy.get(k) or "")
            for k in ("en", "zh", "notes", "license_status")
        ).lower()
        self.assertNotIn("api-only", blob)
        self.assertNotIn("paid account", blob)
        self.assertNotIn("付费账号", blob)

    def test_design_adjacent_not_in_skill_table(self):
        ids = {e["id"] for e in self.data["entries"] if e["table"] == "design-adjacent"}
        self.assertEqual(ids, {"unslop", "impeccable", "taste-skill", "hallmark"})
        self.assertFalse(any(e["table"] == "skill" and "adjacent" in e.get("categories", []) for e in self.data["entries"]))

    def test_preview_column_hotlinks_official_github_cards(self):
        en = render_readme.render("en")
        zh = render_readme.render("zh")
        self.assertIn("| Preview | Project | License | What it is |", en)
        self.assertIn("| 封面 | 项目 | 许可证 | 是什么 |", zh)
        self.assertIn(f'width="{render_readme.PREVIEW_IMG_WIDTH}"', en)
        self.assertGreater(render_readme.PREVIEW_IMG_WIDTH, 160)
        self.assertLess(render_readme.PREVIEW_IMG_WIDTH, 400)
        self.assertNotIn('width="160"', en)
        self.assertIn("private source, no public preview", en.lower())
        hosts = ("opengraph.githubassets.com", "repository-images.githubusercontent.com")
        self.assertTrue(any(h in en for h in hosts))
        for e in self.data["entries"]:
            preview = e.get("preview") or {}
            if e["id"] == "coderskills-video-bundle":
                self.assertEqual(preview.get("kind"), "private-none")
                self.assertIsNone(preview.get("url"))
            else:
                self.assertEqual(preview.get("kind"), "github-og")
                url = preview.get("url") or ""
                self.assertTrue(url.startswith("https://"))
                self.assertTrue(any(h in url for h in hosts))
        guiji = next(e for e in self.data["entries"] if e["id"] == "guiji-renoise-remake")
        self.assertIn("opengraph.githubassets.com", guiji["preview"]["url"])
        self.assertNotIn("raw.githubusercontent.com", guiji["preview"]["url"])
        self.assertNotIn("raw.githubusercontent.com/10291124jcjc-dotcom/guiji-renoise-remake", en)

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
