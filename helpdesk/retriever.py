import re
from collections import Counter
from math import log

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

WORD_ALIASES = {
    "exams": "exam",
    "examination": "exam",
    "examinations": "exam",
    "seats": "seat",
    "seated": "seat",
}


def keywords(text: str) -> set[str]:
    words = set(WORD_PATTERN.findall(text.lower())) - STOP_WORDS
    return {WORD_ALIASES.get(word, word) for word in words}


def retrieve(question: str, chunks: list[Chunk], limit: int = 3) -> list[Chunk]:
    search_text = SEMESTER_LABEL_PATTERN.sub(" ", question)
    query_words = keywords(search_text)
    clause_numbers = set(CLAUSE_PATTERN.findall(question))

    indexed_chunks = [(chunk, keywords(chunk.text)) for chunk in chunks]
    term_counts = Counter(
        word
        for _, chunk_words in indexed_chunks
        for word in chunk_words & query_words
    )
    term_weights = {
        word: 1 + log((len(chunks) + 1) / (count + 1))
        for word, count in term_counts.items()
    }

    ranked_chunks = []
    for chunk, chunk_words in indexed_chunks:
        clause_matches = sum(
            bool(
                re.search(
                    rf"^[ \t]*{re.escape(number)}[ \t]+",
                    chunk.text,
                    re.MULTILINE,
                )
            )
            for number in clause_numbers
        )
        keyword_score = sum(
            term_weights[word] for word in sorted(query_words & chunk_words)
        )

        if clause_matches or keyword_score:
            ranked_chunks.append((clause_matches, keyword_score, chunk))

    ranked_chunks.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return [chunk for _, _, chunk in ranked_chunks[:limit]]