import unittest

from logmine import mine_templates, normalize_token, tokenize_line


class TestNormalize(unittest.TestCase):
    def test_variable_shapes(self):
        self.assertEqual(normalize_token("42"), "<*>")
        self.assertEqual(normalize_token("3.14"), "<*>")
        self.assertEqual(normalize_token("10.0.0.7"), "<*>")
        self.assertEqual(normalize_token("550e8400-e29b-41d4-a716-446655440000"), "<*>")
        self.assertEqual(normalize_token("deadbeefcafe1234"), "<*>")
        self.assertEqual(normalize_token("2026-11-29T10:00"), "<*>")

    def test_words_kept(self):
        self.assertEqual(normalize_token("login"), "login")
        self.assertEqual(normalize_token("user42x"), "user42x")


class TestMine(unittest.TestCase):
    LINES = [
        "user 42 logged in",
        "user 97 logged in",
        "user 7 logged in",
        "payment 100.50 failed",
        "payment 3.14 failed",
        "connection reset by peer",
    ]

    def test_similar_lines_collapse(self):
        templates = mine_templates(self.LINES)
        patterns = {t.pattern: t.count for t in templates}
        self.assertEqual(patterns["user <*> logged in"], 3)
        self.assertEqual(patterns["payment <*> failed"], 2)
        self.assertEqual(patterns["connection reset by peer"], 1)

    def test_sorted_by_count(self):
        templates = mine_templates(self.LINES)
        self.assertEqual(templates[0].count, 3)
        self.assertEqual(templates[0].pattern, "user <*> logged in")

    def test_differing_middle_tokens_generalize(self):
        templates = mine_templates([
            "job alpha finished ok",
            "job beta finished ok",
        ])
        self.assertEqual(len(templates), 1)
        self.assertEqual(templates[0].pattern, "job <*> finished ok")

    def test_different_lengths_stay_separate(self):
        templates = mine_templates(["a b c", "a b c d", "a b c"])
        self.assertEqual(len(templates), 2)
        counts = sorted(t.count for t in templates)
        self.assertEqual(counts, [1, 2])

    def test_specificity(self):
        templates = mine_templates(["a 1 c", "a 2 c"])
        self.assertAlmostEqual(templates[0].specificity(), 2 / 3)

    def test_examples_capped_and_blank_skipped(self):
        templates = mine_templates(["x 1", "", "   ", "x 2", "x 3"])
        self.assertEqual(len(templates), 1)
        self.assertEqual(templates[0].count, 3)
        self.assertEqual(len(templates[0].examples), 2)


if __name__ == "__main__":
    unittest.main()
