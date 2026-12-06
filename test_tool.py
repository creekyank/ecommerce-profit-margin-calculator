import unittest
from pathlib import Path


class TestEcommerceProfitCalculator(unittest.TestCase):
    def setUp(self):
        self.html = (Path(__file__).resolve().parent / "index.html").read_text(encoding="utf-8")

    def test_zero_external_runtime_deps(self):
        lower = self.html.lower()
        self.assertNotIn("<script src=", lower)
        self.assertNotIn('rel="stylesheet"', lower)
        self.assertNotIn("fetch(", lower)

    def test_core_calculators_present(self):
        for token in ("applyPreset", "computeRow", "exportScenarioCsv", "toggleLang", "https://ko-fi.com/creekyank"):
            self.assertIn(token, self.html)


if __name__ == "__main__":
    unittest.main()
