import re
import fitz


def normalize_pdf_text(text: str):

    text = text.replace("\r", "\n")

    # heading preservation
    text = re.sub(
        r"\n([A-Z][A-Z\s]{4,})\n",
        r"\n\n\1\n\n",
        text
    )

    # bullet preservation
    text = re.sub(
        r"•",
        r"\n•",
        text
    )

    # numbered list preservation
    text = re.sub(
        r"(\d+\.)",
        r"\n\1",
        text
    )

    # important keyword sections
    text = re.sub(
        r"(ALURNYA:)",
        r"\n\n\1\n",
        text
    )

    text = re.sub(
        r"(VECTOR DATABASE)",
        r"\n\n\1\n",
        text
    )

    # normalize spaces
    text = re.sub(
        r"[ \t]+",
        " ",
        text
    )

    # normalize excessive newlines
    text = re.sub(
        r"\n{3,}",
        "\n\n",
        text
    )

    return text.strip()


def load_pdf_pages(file_path: str):

    doc = fitz.open(file_path)

    pages = []

    for page_number, page in enumerate(doc):

        raw_text = page.get_text("text")

        if not raw_text:
            continue

        cleaned_text = normalize_pdf_text(
            raw_text
        )

        print("\n")
        print("=" * 80)
        print(f"PAGE {page_number + 1}")
        print("=" * 80)

        print("\nRAW TEXT:\n")
        print(raw_text[:2000])

        print("\nCLEANED TEXT:\n")
        print(cleaned_text[:2000])

        pages.append({
            "page": page_number + 1,
            "text": cleaned_text
        })

    return pages