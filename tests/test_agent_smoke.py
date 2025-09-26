import os
from src import FormAgent


def test_smoke_answer_and_summary():
    key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if not key:
        return
    agent = FormAgent()
    doc = agent.load_form("data/sample_form1.txt")
    assert isinstance(agent.answer_question("What is the email?", doc), str)
    assert isinstance(agent.summarize_form(doc), str)

