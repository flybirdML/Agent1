"""Document loaders for PDFs, DOCX, TXT, CSV, JSON."""

from __future__ import annotations
import json
import csv
from pathlib import Path
from typing import List
import pdfplumber
from docx import Document


def load_text(path: str | Path) -> str:
    p = Path(path)
    return p.read_text(encoding="utf-8", errors="ignore")


def load_pdf(path: str | Path) -> str:
    text_parts: List[str] = []
    with pdfplumber.open(str(path)) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ""
            text_parts.append(text)
    return "\n".join(text_parts)


def load_docx(path: str | Path) -> str:
    doc = Document(str(path))
    return "\n".join(p.text for p in doc.paragraphs)


def load_csv(path: str | Path, delimiter: str = ",") -> str:
    rows: List[str] = []
    with open(path, newline="", encoding="utf-8", errors="ignore") as f:
        reader = csv.reader(f, delimiter=delimiter)
        for row in reader:
            rows.append("\t".join(row))
    return "\n".join(rows)


def load_json(path: str | Path) -> str:
    with open(path, encoding="utf-8", errors="ignore") as f:
        obj = json.load(f)
    return json.dumps(obj, indent=2, ensure_ascii=False)


def load_any(path: str | Path) -> str:
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix in {".txt", ".md"}:
        return load_text(path)
    if suffix == ".pdf":
        return load_pdf(path)
    if suffix in {".docx"}:
        return load_docx(path)
    if suffix in {".csv"}:
        return load_csv(path)
    if suffix in {".json"}:
        return load_json(path)
    return load_text(path)

