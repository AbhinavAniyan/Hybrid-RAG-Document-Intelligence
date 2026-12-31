
import pymupdf


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract text from all pages of a PDF document.
    """

    extracted_text = ""

    try:
        document = pymupdf.open(file_path)

        for page_number, page in enumerate(document, start=1):
            page_text = page.get_text()

            extracted_text += (
                f"\n--- Page {page_number} ---\n"
                f"{page_text}"
            )

        document.close()

        return extracted_text.strip()

    except Exception as error:
        raise ValueError(
            f"Could not extract text from PDF: {error}"
        )
