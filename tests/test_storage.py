"""
Unit tests for StorageManager and Data Exporters.
"""

import unittest
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from engine.storage import StorageManager


class TestStorage(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_storage_unit.json"
        self.storage = StorageManager(self.test_file)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
        if os.path.exists("test_export.csv"):
            os.remove("test_export.csv")
        if os.path.exists("test_report.md"):
            os.remove("test_report.md")

    def test_profile_creation_and_switch(self):
        p_id = self.storage.create_profile("Alice Explorer")
        self.assertEqual(self.storage.data["active_profile"], p_id)
        active = self.storage.get_active_profile()
        self.assertEqual(active["name"], "Alice Explorer")

    def test_xp_coins_and_level_up(self):
        self.storage.create_profile("Hero")
        leveled_up, new_lvl, title = self.storage.add_xp_and_coins(1000, 250)
        self.assertTrue(leveled_up)
        self.assertGreater(new_lvl, 1)

    def test_csv_and_markdown_export(self):
        self.storage.record_match({
            "mode": "classic",
            "difficulty": "medium",
            "won": True,
            "guesses": 4,
            "score": 1200,
            "time_seconds": 12.5,
            "answer": 42
        })

        csv_res = self.storage.export_csv("test_export.csv")
        self.assertIn("Successfully exported", csv_res)
        self.assertTrue(os.path.exists("test_export.csv"))

        md_res = self.storage.export_markdown_report("test_report.md")
        self.assertIn("Exported", md_res)
        self.assertTrue(os.path.exists("test_report.md"))


if __name__ == "__main__":
    unittest.main()
