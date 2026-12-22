"""Reading resume / job description files (.txt and .pdf)."""

from pathlib import Path

from pypdf import PdfReader


def read_text_file(path: str | Path) -> str:
    """Read a .txt or .pdf file and return its text."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    suffix = path.suffix.lower()
    if suffix == ".txt":
        return path.read_text(encoding="utf-8", errors="ignore")
    if suffix == ".pdf":
        reader = PdfReader(str(path))
        pages = [page.extract_text() or "" for page in reader.pages]
        text = "\n".join(pages).strip()
        if not text:
            raise ValueError(
                f"No text could be read from {path}. "
                "It may be a scanned PDF, which this tool cannot read."
            )
        return text

    raise ValueError(f"Unsupported file type '{suffix}'. Please use a .txt or .pdf file.")
