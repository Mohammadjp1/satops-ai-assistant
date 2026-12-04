"""Unit tests for the SatOps AI Assistant retrieval engine.

Run from the project root:
    python3 -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine import answer_question, tokenize  # noqa: E402
from knowledge import ENTRIES  # noqa: E402


class TestKnowledgeBase(unittest.TestCase):
    def test_has_at_least_20_entries(self):
        self.assertGreaterEqual(len(ENTRIES), 20)

    def test_entries_are_complete(self):
        for entry in ENTRIES:
            for field in ("id", "topic", "question", "keywords", "answer"):
                self.assertTrue(entry[field], "entry %r missing %s" % (entry.get("id"), field))


class TestTokenize(unittest.TestCase):
    def test_compound_terms_stay_together(self):
        self.assertIn("esno", tokenize("What is Es/No?"))
        self.assertIn("crosspol", tokenize("cross-pol isolation"))

    def test_stopwords_removed(self):
        self.assertNotIn("what", tokenize("What is a link budget?"))


class TestRetrieval(unittest.TestCase):
    def test_link_budget_question(self):
        result = answer_question("What is a link budget and what does it include?")
        self.assertEqual(result["entry_id"], "link-budget-basics")
        self.assertEqual(result["confidence"], "high")
        self.assertIn("link budget", result["answer"].lower())

    def test_rain_fade_question(self):
        result = answer_question("How can we mitigate rain fade on a Ku-band link?")
        self.assertEqual(result["entry_id"], "rain-fade")
        self.assertEqual(result["confidence"], "high")

    def test_geo_vs_leo_question(self):
        result = answer_question("What is the difference between GEO and LEO satellites?")
        self.assertEqual(result["entry_id"], "geo-vs-leo")
        self.assertEqual(result["confidence"], "high")

    def test_esno_question(self):
        result = answer_question("What is the difference between Es/No and Eb/N0?")
        self.assertEqual(result["entry_id"], "esno-vs-ebno")
        self.assertEqual(result["confidence"], "high")

    def test_acm_question(self):
        result = answer_question("How does ACM adapt to changing channel conditions?")
        self.assertEqual(result["entry_id"], "acm")
        self.assertEqual(result["confidence"], "high")

    def test_low_confidence_question(self):
        result = answer_question("How do I bake a chocolate cake at home?")
        self.assertEqual(result["confidence"], "low")
        self.assertIsNone(result["entry_id"])
        self.assertIn("knowledge base", result["answer"])

    def test_empty_question(self):
        result = answer_question("   ")
        self.assertEqual(result["confidence"], "low")


if __name__ == "__main__":
    unittest.main()
