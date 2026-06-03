from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

from app.research_assistant import KnowledgeBase, ResearchAssistant


ROOT = Path(__file__).resolve().parents[1]
assistant = ResearchAssistant(KnowledgeBase.from_directory(ROOT / "data" / "sample_corpus"))
app = FastAPI(title="AI Research Assistant POC", version="0.1.0")


class ResearchRequest(BaseModel):
    question: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/research")
def research(request: ResearchRequest) -> dict:
    result = assistant.run(request.question)
    return {
        "question": result.question,
        "intent": result.intent,
        "answer": result.answer,
        "recommended_stack": result.recommended_stack,
        "estimated_monthly_cost_usd": result.estimated_monthly_cost_usd,
        "citations": [
            {"source": chunk.source, "score": round(chunk.score, 3), "text": chunk.text}
            for chunk in result.citations
        ],
        "next_actions": result.next_actions,
    }
