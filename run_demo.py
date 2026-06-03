from pathlib import Path

from app.research_assistant import KnowledgeBase, ResearchAssistant


QUESTION = "Which architecture should we use for a weekly competitor research assistant?"


def main() -> None:
    root = Path(__file__).resolve().parent
    assistant = ResearchAssistant(KnowledgeBase.from_directory(root / "data" / "sample_corpus"))
    result = assistant.run(QUESTION)

    print("QUESTION")
    print(result.question)
    print()
    print("INTENT")
    print(result.intent)
    print()
    print("ANSWER")
    print(result.answer)
    print()
    print("RECOMMENDED STACK")
    for tool in result.recommended_stack:
        print(f"- {tool}")
    print()
    print("ESTIMATED MONTHLY COST")
    print(f"${result.estimated_monthly_cost_usd}")
    print()
    print("CITATIONS")
    for citation in result.citations:
        print(f"- {citation.source} score={citation.score:.3f}")
    print()
    print("NEXT ACTIONS")
    for action in result.next_actions:
        print(f"- {action}")


if __name__ == "__main__":
    main()
