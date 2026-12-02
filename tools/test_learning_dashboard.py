"""Regression checks for honest resume-state updates and safe offline rendering."""

import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

MODULE_PATH = Path(__file__).with_name("learning_dashboard.py")
SPEC = importlib.util.spec_from_file_location("learning_dashboard", MODULE_PATH)
dashboard = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(dashboard)


class LearningDashboardTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(dashboard.DATA.read_text())
        self.bookmark = copy.deepcopy(self.data["bookmarks"][0])
        self.bookmark.update({"reported_on": "2026-11-30", "position_observed_on": "2026-11-30"})
        self.data["bookmarks"][0] = self.bookmark

    def test_link_only_report_preserves_old_timestamp_and_evidence_date(self):
        result = dashboard.apply_report(self.data, self.bookmark["id"], {
            "reported_on": "2026-12-01", "url": self.bookmark["url"],
            "note": "Left off at the same lecture; no new timestamp supplied.",
        })
        current = result["bookmarks"][0]
        self.assertEqual(current["location"]["timestamp"], self.bookmark["location"]["timestamp"])
        self.assertEqual(current["position_observed_on"], "2026-11-30")
        self.assertEqual(current["reported_on"], "2026-12-01")
        self.assertEqual(self.data["bookmarks"][0], self.bookmark)
        self.assertEqual(result["history"][-1]["previous_location"], self.bookmark["location"])

    def test_new_lecture_never_inherits_previous_timestamp(self):
        result = dashboard.apply_report(self.data, self.bookmark["id"], {
            "reported_on": "2026-12-01", "url": "https://www.coursera.org/learn/example/lecture/new",
        })
        self.assertEqual(result["bookmarks"][0]["location"], {})
        self.assertIsNone(result["bookmarks"][0]["position_observed_on"])

    def test_chapter_change_clears_old_pages_and_preserves_separate_page_fields(self):
        self.data["bookmarks"][0]["location"] = {"chapter": "1", "printed_page": "8", "pdf_page": "20"}
        result = dashboard.apply_report(self.data, self.bookmark["id"], {
            "reported_on": "2026-12-01", "location": {"chapter": "2", "printed_page": "41"},
        })
        current = result["bookmarks"][0]
        self.assertEqual(current["location"], {"chapter": "2", "printed_page": "41"})
        self.assertEqual(current["location_dates"]["printed_page"], "2026-12-01")

    def test_rejects_unsafe_url_and_unknown_location(self):
        for report in ({"url": "javascript:alert(1)"}, {"location": {"score_invented": 100}}):
            with self.assertRaises(ValueError):
                dashboard.apply_report(self.data, self.bookmark["id"], report)

    def test_script_terminator_in_a_note_stays_inert_and_roundtrips(self):
        self.data["bookmarks"][0]["note"] = '</script><script>alert("test")</script>'
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "dashboard.html"
            result = dashboard.build(self.data, output=output)
            rendered = output.read_text()
        self.assertNotIn('</script><script>alert', rendered)
        payload = rendered.split('<script type="application/json" id="study-data">')[1].split('</script>')[0]
        parsed = json.loads(payload)
        self.assertEqual(parsed["bookmarks"][0]["note"], self.data["bookmarks"][0]["note"])
        self.assertGreater(len(result["paths"]), 0)
        self.assertTrue(all((dashboard.ROOT / p["record"]).exists() for p in result["paths"]))

    def test_specialization_grouping_preserves_all_learner_evidence(self):
        catalog = json.loads(dashboard.SPECIALIZATIONS.read_text())
        before = copy.deepcopy(self.data)
        result = dashboard.with_specializations(self.data, catalog)
        self.assertEqual(self.data, before)
        self.assertEqual(result["history"], before["history"])
        for original, enriched in zip(before["bookmarks"], result["bookmarks"]):
            self.assertEqual({k: enriched[k] for k in original}, original)
        group = result["specializations"][0]
        self.assertEqual(group["id"], "cu-probability-statistics")
        self.assertEqual(group["tracked_course_count"], 1)
        self.assertTrue(group["activity_recorded"])
        self.assertEqual(len(group["courses"]), 3)
        self.assertIn("probability-local-reading", group["supporting_bookmark_ids"])

    def test_invalid_or_duplicate_membership_fails_instead_of_misgrouping(self):
        catalog = json.loads(dashboard.SPECIALIZATIONS.read_text())
        duplicate = copy.deepcopy(catalog)
        duplicate["specializations"][0]["courses"][1]["id"] = duplicate["specializations"][0]["courses"][0]["id"]
        with self.assertRaises(ValueError):
            dashboard.specialization_index(duplicate)
        self.data["bookmarks"][0]["course_id"] = "unknown-course"
        with self.assertRaises(ValueError):
            dashboard.with_specializations(self.data, catalog)

    def test_full_path_requires_complete_course_sequence(self):
        catalog = json.loads(dashboard.SPECIALIZATIONS.read_text())
        catalog["specializations"][0]["courses"].pop()
        with self.assertRaises(ValueError):
            dashboard.specialization_index(catalog)

    def test_new_provider_course_requires_explicit_membership_review(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "external-courses").mkdir()
            (root / "external-courses/new.md").write_text(
                "# New course\n\nhttps://www.coursera.org/learn/new-course\n"
            )
            catalog = {"schema_version": 1, "specializations": []}
            with self.assertRaisesRegex(ValueError, "Classify specialization membership"):
                dashboard.specialization_index(catalog, root)
            catalog["unaffiliated_course_records"] = ["external-courses/new.md"]
            self.assertEqual(dashboard.specialization_index(catalog, root)["courses"], {})


if __name__ == "__main__":
    unittest.main()
