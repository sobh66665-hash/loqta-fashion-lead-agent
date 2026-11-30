import unittest

from scripts.build_report import normalize_branch_part


class BranchWhitespaceNormalizationTests(unittest.TestCase):
    def test_collapses_repeated_whitespace(self):
        self.assertEqual(
            normalize_branch_part("Brand   -   Branch"),
            normalize_branch_part("Brand - Branch"),
        )


if __name__ == "__main__":
    unittest.main()
