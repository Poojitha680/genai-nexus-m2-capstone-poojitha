import re
from dataclasses import dataclass

from .pdf_loader import Page


SECTION_START = re.compile(r"(?m)(?=^[ \t]*\d+\.[ \t]+\S)")


@dataclass(frozen=True)
class Chunk:
    doc: str
    page: int
    text: str
    document_intro: str


def chunk_pages(pages: list[Page]) -> list[Chunk]:
    introductions = {}

    for page in pages:
        if page.page == 1:
            introductions[page.doc] = SECTION_START.split(page.text, maxsplit=1)[0].strip()

    chunks = []

    for page in pages:
        for section in SECTION_START.split(page.text):
            text = section.strip()
            if text:
                chunks.append(
                    Chunk(
                        doc=page.doc,
                        page=page.page,
                        text=text,
                        document_intro=introductions.get(page.doc, ""),
                    )
                )

    return chunks