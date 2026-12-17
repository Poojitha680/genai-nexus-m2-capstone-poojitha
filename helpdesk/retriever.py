import re

from .chunker import Chunk


WORD_PATTERN = re.compile(r"[a-z0-9]+")
CLAUSE_PATTERN = re.compile(r"\b\d+\.\d+\b")
SEMESTER_LABEL_PATTERN = re.compile(
    r"\b(?:odd|even)\s+semester\s+\d{4}\s*[-–]\s*\d{2,4}\b",
    re.IGNORECASE,
)
STOP_WORDS = {
    "a", "an", "and", "are", "can", "do", "for", "how", "i", "in",
    "is", "me", "my", "of", "the", "to", "what", "when", "where",
}


def keywords(text: str) -> set[str]:
    return set(WORD_PATTERN.findall(text.lower())) - STOP_WORDS


def retrieve(question: str, chunks: list[Chunk], limit: int = 3) -> list[Chunk]:
    search_text = SEMESTER_LABEL_PATTERN.sub(" ", question)
    query_words = keywords(search_text)
    clause_numbers = set(CLAUSE_PATTERN.findall(question))
    ranked_chunks = []

    for chunk in chunks:
        clause_matches = sum(
            bool(re.search(rf"^[ \t]*{re.escape(number)}[ \t]+", chunk.text, re.MULTILINE))
            for number in clause_numbers
        )
        word_matches = len(query_words & keywords(chunk.text))

        if clause_matches or word_matches:
            ranked_chunks.append((clause_matches, word_matches, chunk))

    ranked_chunks.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return [chunk for _, _, chunk in ranked_chunks[:limit]]