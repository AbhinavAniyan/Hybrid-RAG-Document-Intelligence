
import re


def chunk_text(
    extracted_text: str,
    chunk_size: int = 1000,
    chunk_overlap: int = 150
) -> list[dict]:

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than 0.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size.")

    if not extracted_text.strip():
        return []

    # Separate text based on PDF page numbers
    page_sections = re.split(
        r"--- Page (\d+) ---",
        extracted_text
    )

    # Handle text without page markers
    if len(page_sections) == 1:
        page_sections = ["", "1", page_sections[0]]

    chunks = []
    chunk_id = 1

    step = chunk_size - chunk_overlap

    for index in range(1, len(page_sections), 2):

        page_number = int(page_sections[index])
        page_text = page_sections[index + 1].strip()

        start = 0

        while start < len(page_text):

            chunk = page_text[start:start + chunk_size].strip()

            if chunk:
                chunks.append({
                    "chunk_id": chunk_id,
                    "page_number": page_number,
                    "text": chunk
                })

                chunk_id += 1

            if start + chunk_size >= len(page_text):
                break

            start += step

    return chunks
