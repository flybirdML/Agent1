"""Field extractors using regex and lightweight heuristics."""

from __future__ import annotations
import re
from dataclasses import dataclass
from typing import Optional


@dataclass
class ExtractedFields:
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    date: Optional[str] = None
    address: Optional[str] = None


EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(
    r"(?:(?:\+?\d{1,3})?[\s-]?)?(?:\(?\d{3}\)?[\s-]?)?\d{3}[\s-]?\d{4}"
)
DATE_RE = re.compile(
    r"\b(\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{4}[/-]\d{1,2}[/-]\d{1,2}|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},\s*\d{4})\b",
    re.IGNORECASE,
)
NAME_RE = re.compile(r"\b(Name|Applicant|Full Name)\s*[:\-]\s*(.+)")
ADDRESS_RE = re.compile(r"\b(Address|Location|Street)\s*[:\-]\s*(.+)")


def extract_fields(text: str) -> ExtractedFields:
    fields = ExtractedFields()
    if m := EMAIL_RE.search(text):
        fields.email = m.group(0)
    if m := PHONE_RE.search(text):
        fields.phone = m.group(0)
    if m := DATE_RE.search(text):
        fields.date = m.group(0)
    if m := NAME_RE.search(text):
        fields.name = m.group(2).strip()
    if m := ADDRESS_RE.search(text):
        fields.address = m.group(2).strip()
    return fields

