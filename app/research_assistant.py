from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


STOP_WORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "by",
    "for",
    "from",
    "how",
    "in",
    "is",
    "it",
    "of",
    "on",
    "or",
    "that",
    "the",
    "to",
    "use",
    "we",
    "with",
    "what",
    "which",
}


@dataclass(frozen=True)
class DocumentChunk:
    source: str
    text: str
    tokens: Counter[str]


@dataclass(frozen=True)
class RetrievedChunk:
    source: str
    text: str
    score: float


@dataclass(frozen=True)
class ResearchResult:
    question: str
    intent: str
    answer: str
    recommended_stack: list[str]
    estimated_monthly_cost_usd: float
    citations: list[RetrievedChunk]
    next_actions: list[str]


def tokenize(text: str) -> list[str]:
    return [
        token
        for token in re.findall(r"[a-z0-9][a-z0-9\-]+", text.lower())
        if token not in STOP_WORDS and len(token) > 2
    ]


def chunk_text(text: str, max_words: int = 90) -> Iterable[str]:
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    for paragraph in paragraphs:
        words = paragraph.split()
        if len(words) <= max_words:
            yield paragraph
            continue
        for start in range(0, len(words), max_words):
            yield " ".join(words[start : start + max_words])


class KnowledgeBase:
    def __init__(self, chunks: list[DocumentChunk]):
        self.chunks = chunks

    @classmethod
    def from_directory(cls, directory: Path) -> "KnowledgeBase":
        chunks: list[DocumentChunk] = []
        for path in sorted(directory.glob("*.md")):
            for text in chunk_text(path.read_text(encoding="utf-8")):
                chunks.append(DocumentChunk(path.name, text, Counter(tokenize(text))))
        if not chunks:
            raise ValueError(f"No markdown documents found in {directory}")
        return cls(chunks)

    def search(self, query: str, limit: int = 4) -> list[RetrievedChunk]:
        query_tokens = Counter(tokenize(query))
        if not query_tokens:
            return []
        scored = []
        for chunk in self.chunks:
            score = cosine_similarity(query_tokens, chunk.tokens)
            if score > 0:
                scored.append(RetrievedChunk(chunk.source, chunk.text, score))
        return sorted(scored, key=lambda item: item.score, reverse=True)[:limit]


def cosine_similarity(left: Counter[str], right: Counter[str]) -> float:
    shared = set(left) & set(right)
    numerator = sum(left[token] * right[token] for token in shared)
    left_norm = math.sqrt(sum(value * value for value in left.values()))
    right_norm = math.sqrt(sum(value * value for value in right.values()))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return numerator / (left_norm * right_norm)


class LocalSynthesisModel:
    """Deterministic stand-in for an LLM so the POC runs without API keys."""

    def synthesize(self, question: str, chunks: list[RetrievedChunk]) -> str:
        if not chunks:
            return "No relevant source material was found. Add documents or broaden the query."

        bullets = []
        for chunk in chunks[:3]:
            first_sentence = re.split(r"(?<=[.!?])\s+", chunk.text)[0]
            bullets.append(f"- {first_sentence} [{chunk.source}]")
        return "\n".join(
            [
                f"Research brief for: {question}",
                "",
                "Key findings:",
                *bullets,
                "",
                "Recommendation: start with a retrieval-backed workflow, keep a human approval step for externally delivered briefs, and log every run for evaluation.",
            ]
        )


class ResearchAssistant:
    def __init__(self, knowledge_base: KnowledgeBase, model: LocalSynthesisModel | None = None):
        self.knowledge_base = knowledge_base
        self.model = model or LocalSynthesisModel()

    def run(self, question: str) -> ResearchResult:
        citations = self.knowledge_base.search(question)
        intent = classify_intent(question)
        answer = self.model.synthesize(question, citations)
        stack = recommend_stack(intent, question)
        cost = estimate_monthly_cost(question_count=3000, avg_input_tokens=1800, avg_output_tokens=600)
        next_actions = [
            "Connect production document sources such as Notion, Drive, Slack, or Jira.",
            "Replace local synthesis with a provider router and structured JSON outputs.",
            "Add eval cases for citation accuracy, answer completeness, and cost per workflow.",
        ]
        return ResearchResult(question, intent, answer, stack, cost, citations, next_actions)


def classify_intent(question: str) -> str:
    text = question.lower()
    if any(term in text for term in ["cost", "price", "budget", "infrastructure"]):
        return "cost_analysis"
    if any(term in text for term in ["architecture", "scale", "production", "workflow"]):
        return "architecture_recommendation"
    if any(term in text for term in ["compare", "tool", "model", "platform"]):
        return "tool_evaluation"
    return "research_brief"


def recommend_stack(intent: str, question: str) -> list[str]:
    base = ["OpenAI GPT-5.4 mini", "Pinecone Serverless", "LangGraph", "n8n", "LangSmith"]
    if intent == "cost_analysis":
        return ["Gemini 3.1 Flash-Lite", "OpenAI GPT-5.4 mini", "local cache", "n8n"]
    if intent == "tool_evaluation":
        return ["OpenAI GPT-5.4 mini", "Claude Sonnet 4.6", "Gemini 3.1 Flash-Lite", "LangSmith"]
    if "regulated" in question.lower() or "private" in question.lower():
        return ["Claude via enterprise cloud", "Pinecone Enterprise/BYOC", "LangSmith Enterprise", "n8n self-hosted"]
    return base


def estimate_monthly_cost(
    question_count: int,
    avg_input_tokens: int,
    avg_output_tokens: int,
    input_price_per_million: float = 0.75,
    output_price_per_million: float = 4.50,
    pinecone_monthly_minimum: float = 20.0,
    n8n_monthly: float = 54.0,
) -> float:
    input_cost = question_count * avg_input_tokens / 1_000_000 * input_price_per_million
    output_cost = question_count * avg_output_tokens / 1_000_000 * output_price_per_million
    return round(input_cost + output_cost + pinecone_monthly_minimum + n8n_monthly, 2)
