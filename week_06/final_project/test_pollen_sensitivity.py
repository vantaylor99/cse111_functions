import unittest
from unittest.mock import mock_open, patch
from pollen_sensitivity import get_csv
from pollen_sensitivity import check_tree_sensitivity
from pollen_sensitivity import check_grass_sensitivity
from pollen_sensitivity import check_weed_sensitivity

class TestPollenFunctions(unittest.TestCase):

    def setUp(self):
        self.fake_csv = """date,tree,grass,weed
2025-04-01,100,50,30
2025-04-02,200,75,10
2025-04-03,50,60,80
"""

    def test_get_csv(self):
        with patch("pollen_sensitivity.open", mock_open(read_data=self.fake_csv), create=True):
            result = get_csv("fakefile.csv")
            self.assertEqual(result["2025-04-01"]["tree"], 100)
            self.assertEqual(result["2025-04-02"]["grass"], 75)
            self.assertEqual(result["2025-04-03"]["weed"], 80)

    def test_check_tree_sensitivity(self):
        with patch("pollen_sensitivity.open", mock_open(read_data=self.fake_csv), create=True):
            result = check_tree_sensitivity(150)
            self.assertIn("2025-04-02", result)
            self.assertNotIn("2025-04-01", result)
            self.assertNotIn("2025-04-03", result)

    def test_check_grass_sensitivity(self):
        with patch("pollen_sensitivity.open", mock_open(read_data=self.fake_csv), create=True):
            result = check_grass_sensitivity(55)
            self.assertIn("2025-04-02", result)
            self.assertIn("2025-04-03", result)
            self.assertNotIn("2025-04-01", result)

    def test_check_weed_sensitivity(self):
        with patch("pollen_sensitivity.open", mock_open(read_data=self.fake_csv), create=True):
            result = check_weed_sensitivity(60)
            self.assertIn("2025-04-03", result)
            self.assertNotIn("2025-04-01", result)
            self.assertNotIn("2025-04-02", result)


if __name__ == "__main__":
    unittest.main(verbosity=2)
