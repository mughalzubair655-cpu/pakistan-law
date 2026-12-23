"""Read the law PDFs, split their text into chunks, and index them."""
import hashlib
from pypdf import PdfReader

from config import DATA_DIR, CHUNK_SIZE, CHUNK_OVERLAP
from vector_store import reset_collection, add_chunks


def split_text(text: str):
    """Simple character-based chunking with overlap."""
    text = " ".join(text.split())
    if not text:
        return []

    chunks = []
    start = 0

    while start < len(text):
        end = min(start + CHUNK_SIZE, len(text))

        # Prefer ending at a sentence or word boundary.
        if end < len(text):
            boundary = max(
                text.rfind(". ", start, end),
                text.rfind("; ", start, end),
                text.rfind(" ", start, end),
            )
            if boundary > start + CHUNK_SIZE // 2:
                end = boundary + 1

        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = max(end - CHUNK_OVERLAP, start + 1)

    return chunks


def read_pdfs():
    """Extract text page-by-page and preserve source/page metadata."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    pdf_paths = sorted(DATA_DIR.glob("*.pdf"))

    if not pdf_paths:
        raise FileNotFoundError(
            f"No PDF files found. Put your law PDFs inside: {DATA_DIR}"
        )

    all_chunks = []

    for pdf_path in pdf_paths:
        print(f"Reading: {pdf_path.name}")
        reader = PdfReader(str(pdf_path))

        for page_number, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text() or ""
            page_chunks = split_text(page_text)

            for chunk_number, chunk_text in enumerate(page_chunks, start=1):
                unique_text = (
                    f"{pdf_path.name}|{page_number}|{chunk_number}|{chunk_text}"
                )
                chunk_id = hashlib.sha256(
                    unique_text.encode("utf-8")
                ).hexdigest()

                all_chunks.append({
                    "id": chunk_id,
                    "text": chunk_text,
                    "metadata": {
                        "source": pdf_path.name,
                        "page": page_number,
                        "chunk": chunk_number,
                    }
                })

    return all_chunks


def main():
    chunks = read_pdfs()
    if not chunks:
        print("No readable text was found in the PDFs.")
        return

    reset_collection()
    add_chunks(chunks)

    print("\nIndexing completed successfully.")
    print(f"PDF chunks indexed: {len(chunks)}")


if __name__ == "__main__":
    main()
