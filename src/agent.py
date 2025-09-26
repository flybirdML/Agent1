"""Form Agent orchestrating loading, extraction, QA, and summarization."""

from __future__ import annotations
from dataclasses import dataclass
from typing import List, Optional
from pathlib import Path

from loaders import load_any
from extractors import extract_fields, ExtractedFields
from gemini_client import GeminiClient


@dataclass
class FormDocument:
    path: Path
    text: str
    extracted: ExtractedFields


class FormAgent:
    def __init__(self, api_key: Optional[str] = None, model: str = "gemini-1.5-pro"):
        self.client = GeminiClient(api_key=api_key, model=model)

    def load_form(self, path: str | Path) -> FormDocument:
        p = Path(path)
        text = load_any(p)
        extracted = extract_fields(text)
        return FormDocument(path=p, text=text, extracted=extracted)

    def answer_question(self, question: str, doc: FormDocument) -> str:
        return self.client.extract_answer(question, doc.text)

    def summarize_form(self, doc: FormDocument) -> str:
        return self.client.summarize(doc.text)

    def holistic_answer(self, question: str, docs: List[FormDocument]) -> str:
        return self.client.holistic(question, [d.text for d in docs])
