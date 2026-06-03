import unittest
from pathlib import Path

from app.research_assistant import KnowledgeBase, ResearchAssistant, classify_intent, estimate_monthly_cost


ROOT = Path(__file__).resolve().parents[1]


class ResearchAssistantTest(unittest.TestCase):
    def test_retrieves_relevant_architecture_context(self):
        kb = KnowledgeBase.from_directory(ROOT / "data" / "sample_corpus")
        results = kb.search("production architecture retrieval augmented vector database")

        self.assertGreater(len(results), 0)
        self.assertEqual(results[0].source, "architecture_notes.md")

    def test_classifies_architecture_request(self):
        self.assertEqual(classify_intent("How should this scale in production?"), "architecture_recommendation")

    def test_cost_estimate_is_positive(self):
        self.assertGreater(estimate_monthly_cost(100, 1000, 500), 0)

    def test_assistant_returns_recommendation(self):
        kb = KnowledgeBase.from_directory(ROOT / "data" / "sample_corpus")
        result = ResearchAssistant(kb).run("Compare tools for a weekly research workflow")

        self.assertEqual(result.intent, "architecture_recommendation")
        self.assertTrue(result.recommended_stack)
        self.assertTrue(result.citations)


if __name__ == "__main__":
    unittest.main()
