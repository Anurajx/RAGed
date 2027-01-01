import unittest
from unittest.mock import patch

from lib.keyword_search import search_logic


class KeywordSearchTests(unittest.TestCase):
    def test_kn_matches_non_stopword_title_tokens(self):
        results = search_logic("kn", 10)

        self.assertIn("Now You Know", results)
        self.assertIn("Before the Devil Knows You're Dead", results)

    def test_each_normalized_query_token_is_searched(self):
        movies = [
            {"title": "Alpha One"},
            {"title": "Gamma Two"},
        ]

        with patch("lib.keyword_search.load_dataset", return_value=movies):
            results = search_logic("alpha gamma", 5)

        self.assertEqual(results, ["Alpha One", "Gamma Two"])


if __name__ == "__main__":
    unittest.main()
