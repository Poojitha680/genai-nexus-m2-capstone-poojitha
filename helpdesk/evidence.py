import json

from .chunker import Chunk


def build_evidence(hits: list[Chunk]) -> dict[str, Chunk]:
    return {
        f"E{number}": chunk
        for number, chunk in enumerate(hits, start=1)
    }


def format_evidence(evidence: dict[str, Chunk]) -> str:
    records = []

    for evidence_id, chunk in evidence.items():
        records.append({
            "id": evidence_id,
            "doc": chunk.doc,
            "page": chunk.page,
            "document_intro": chunk.document_intro,
            "text": chunk.text,
        })

    return json.dumps(records, ensure_ascii=False, indent=2)