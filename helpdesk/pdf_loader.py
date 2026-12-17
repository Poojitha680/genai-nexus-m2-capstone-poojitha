from dataclasses import dataclass
from pathlib import Path

from pypdf import PdfReader


DOCUMENTS_DIR = Path(__file__).resolve().parents[1] / "data" / "documents"


@dataclass(frozen=True)
class Page:
    doc: str
    page: int
    text: str


def load_pages(documents_dir: Path = DOCUMENTS_DIR) -> list[Page]:
    pdf_paths = sorted(documents_dir.glob("*.pdf"))
    if not pdf_paths:
        raise FileNotFoundError(f"No PDFs found in {documents_dir}")

    pages = []

    for pdf_path in pdf_paths:
        reader = PdfReader(pdf_path)

        for page_number, pdf_page in enumerate(reader.pages, start=1):
            text = pdf_page.extract_text(extraction_mode="layout").strip()
            if not text:
                raise ValueError(f"No text extracted from {pdf_path.name}, page {page_number}")

            pages.append(Page(doc=pdf_path.name, page=page_number, text=text))

    return pages