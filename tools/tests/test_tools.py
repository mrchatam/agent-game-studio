#!/usr/bin/env python3
"""Tests for the kit tools. Run: python3 -m unittest discover -s tools/tests -v"""
import importlib.util
import os
import sys
import tempfile
import unittest

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(TOOLS)


def load(name):
    spec = importlib.util.spec_from_file_location(
        name, os.path.join(TOOLS, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


audit_score = load("audit_score")
wishlist_math = load("wishlist_math")
scaffold_game = load("scaffold_game")
validate_repo = load("validate_repo")


class TestAuditScore(unittest.TestCase):
    def test_perfect_score(self):
        result = audit_score.score({i: 2 for i in range(1, 26)})
        self.assertEqual(result["total"], 50)
        self.assertIn("Ready", result["grade"])
        self.assertEqual(result["zeros"], [])

    def test_low_score_and_zeros(self):
        scores = {i: 1 for i in range(1, 26)}
        scores[3] = 0
        result = audit_score.score(scores)
        self.assertEqual(result["total"], 24)
        self.assertEqual(result["zeros"], [3])
        self.assertIn("Pause", result["grade"])

    def test_category_subtotals(self):
        scores = {i: 2 for i in range(1, 26)}
        for i in range(1, 6):
            scores[i] = 0
        result = audit_score.score(scores)
        self.assertEqual(result["categories"]["First 60 Seconds"], 0)
        self.assertEqual(result["weakest_categories"][0], "First 60 Seconds")

    def test_missing_and_invalid(self):
        with self.assertRaises(ValueError):
            audit_score.score({1: 2})
        with self.assertRaises(ValueError):
            audit_score.score({i: 3 for i in range(1, 26)})

    def test_parse_formats(self):
        as_json = audit_score.parse_input('{"scores": {"1": 2, "2": 1}}')
        self.assertEqual(as_json, {1: 2, 2: 1})
        as_list = audit_score.parse_input("[2, 1, 0]")
        self.assertEqual(as_list, {1: 2, 2: 1, 3: 0})
        as_lines = audit_score.parse_input("1: 2\n2: 1\n# comment\n")
        self.assertEqual(as_lines, {1: 2, 2: 1})


class TestWishlistMath(unittest.TestCase):
    def test_net_per_copy(self):
        # 19.99 * 0.9 * 0.7 = 12.5937
        self.assertAlmostEqual(
            wishlist_math.net_per_copy(19.99, 0.10, 0.30), 12.5937, places=3)

    def test_wishlists_needed(self):
        needed = wishlist_math.wishlists_needed(30000, 19.99, 0.105)
        self.assertTrue(22000 < needed < 23500)

    def test_expected_outcome(self):
        out = wishlist_math.expected_outcome(10000, 19.99, 0.10)
        self.assertAlmostEqual(out["expected_sales"], 1000)
        self.assertAlmostEqual(out["expected_net"], 12593.7, places=0)

    def test_invalid_conversion(self):
        with self.assertRaises(ValueError):
            wishlist_math.wishlists_needed(1000, 10, 0)


class TestScaffold(unittest.TestCase):
    def test_scaffold_creates_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "my-game")
            created = scaffold_game.scaffold("My Game", "godot", out,
                                             kit_root=ROOT)
            for rel in ("AGENTS.md", "README.md", ".gitignore",
                        os.path.join("assets", "provenance.csv"),
                        os.path.join("docs", "one-page-pitch.md"),
                        os.path.join("docs", "decision-log.md")):
                self.assertTrue(os.path.isfile(os.path.join(out, rel)), rel)
                self.assertIn(rel, created)
            with open(os.path.join(out, "AGENTS.md")) as fh:
                self.assertIn("godot", fh.read())

    def test_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "keep.txt"), "w") as fh:
                fh.write("keep")
            with self.assertRaises(FileExistsError):
                scaffold_game.scaffold("X", "web", tmp, kit_root=ROOT)


class TestValidateRepo(unittest.TestCase):
    def test_this_repo_is_valid(self):
        errors, stats = validate_repo.validate(ROOT)
        self.assertEqual(errors, [])
        self.assertGreaterEqual(stats["skills"], 16)

    def test_detects_broken_link_and_frontmatter(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "skills", "demo"))
            with open(os.path.join(tmp, "README.md"), "w") as fh:
                fh.write("[gone](nope.md)\n")
            with open(os.path.join(tmp, "skills", "demo", "SKILL.md"), "w") as fh:
                fh.write("# no frontmatter\n")
            errors, _ = validate_repo.validate(tmp)
            joined = "\n".join(errors)
            self.assertIn("broken internal link", joined)
            self.assertIn("missing frontmatter", joined)
            self.assertIn("missing required file", joined)


if __name__ == "__main__":
    unittest.main()
