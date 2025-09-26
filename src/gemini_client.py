"""Gemini API client wrapper for QA and summarization."""

from __future__ import annotations
import os
from typing import List
import google.generativeai as genai


class GeminiClient:
    def __init__(self, api_key: str | None = None, model: str = "gemini-1.5-pro"):
        self.api_key = (
            api_key or os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        )
        if not self.api_key:
            raise RuntimeError("Set GEMINI_API_KEY or pass api_key to GeminiClient")
        genai.configure(api_key=self.api_key)
        self.model_name = model
        self._model = genai.GenerativeModel(model)

    def ask(self, prompt: str, system: str | None = None) -> str:
        full_prompt = f"System: {system}\n\nUser: {prompt}" if system else prompt
        resp = self._model.generate_content(full_prompt)
        return getattr(resp, "text", "") or ""

    def extract_answer(self, question: str, context: str) -> str:
        prompt = (
            "You are a helpful assistant answering questions using the provided form text. "
            "Answer concisely. If unknown, say you cannot find it.\n\n"
            f"Form text:\n{context}\n\nQuestion: {question}\nAnswer:"
        )
        return self.ask(prompt)

    def summarize(self, context: str, style: str = "bullet") -> str:
        prompt = (
            "Summarize the following form. Highlight key entities, dates, amounts, and decisions. "
            f"Use a {style} style, 5-8 bullets, concise.\n\nText:\n{context}\n\nSummary:"
        )
        return self.ask(prompt)

    def holistic(self, question: str, documents: List[str]) -> str:
        joined = "\n\n---\n\n".join(documents)
        prompt = (
            "You are analyzing multiple forms. Provide an aggregated answer citing which form segments informed you.\n\n"
            f"Documents:\n{joined}\n\nQuestion: {question}\nAnswer:"
        )
        return self.ask(prompt)

