import re

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from app.rag.schemas.chunk_schema import (
    ChunkDocument
)

from app.rag.ingestion.metadata_extractor import (
    build_metadata
)


# =========================================================
# CONFIG
# =========================================================

MIN_CHUNK_SIZE = 180

MAX_CHUNK_SIZE = 350

CHUNK_OVERLAP = 40


# =========================================================
# SPLITTER
# =========================================================

splitter = RecursiveCharacterTextSplitter(
    chunk_size=MAX_CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
    separators=[
        "\n# ",
        "\n## ",
        "\n### ",
        "\n\n",
        "\n",
        ". ",
        "! ",
        "? ",
        "; ",
        ", ",
        " "
    ]
)


# =========================================================
# REMOVE DUPLICATE LINES
# =========================================================

def remove_duplicate_lines(text: str):

    lines = text.split("\n")

    cleaned = []

    seen = set()

    for line in lines:

        normalized = line.strip().lower()

        if not normalized:
            continue

        # skip duplicate line
        if normalized in seen:
            continue

        seen.add(normalized)

        cleaned.append(line)

    return "\n".join(cleaned)


# =========================================================
# MERGE SMALL CHUNKS
# =========================================================

def merge_small_chunks(split_chunks):

    if not split_chunks:
        return []

    merged = []

    current = split_chunks[0]

    for next_chunk in split_chunks[1:]:

        # kalau chunk kecil
        # gabungkan ke chunk sebelumnya
        if len(next_chunk) < 120:

            current += "\n" + next_chunk

        else:

            merged.append(current)

            current = next_chunk

    merged.append(current)

    return merged


# =========================================================
# CLEAN TEXT
# =========================================================

def clean_text(text: str):

    if not text:
        return ""

    # normalize line break
    text = text.replace("\r", "\n")

    # remove excessive newlines
    text = re.sub(
        r"\n+",
        "\n",
        text
    )

    # fix broken words
    # contoh:
    # Qwen \n 2.5-72B
    text = re.sub(
        r'(\w)\n(\w)',
        r'\1 \2',
        text
    )

    # remove duplicated broken lines
    # contoh:
    # BAGIAN 6 BAGIAN 6
    # USER USER
    text = re.sub(
        r'\b(\w+)\s+\1\b',
        r'\1',
        text,
        flags=re.IGNORECASE
    )

    # remove multiple spaces
    text = re.sub(
        r'[ \t]+',
        ' ',
        text
    )

    # normalize bullets
    text = re.sub(
        r'\s*•\s*',
        '\n• ',
        text
    )

    # normalize spacing
    text = re.sub(
        r'\n\s+',
        '\n',
        text
    )

    # remove isolated symbols
    text = re.sub(
        r'\n[-–]+\n',
        '\n',
        text
    )

    # remove duplicate lines
    text = remove_duplicate_lines(
        text
    )

    # final cleanup
    text = text.strip()

    return text


# =========================================================
# BAD CHUNK DETECTION
# =========================================================

def is_bad_chunk(text: str):

    if not text:
        return True

    # terlalu pendek
    if len(text) < MIN_CHUNK_SIZE:
        return True

    # symbol ratio terlalu tinggi
    symbol_ratio = sum(
        1 for c in text
        if not c.isalnum() and not c.isspace()
    ) / max(len(text), 1)

    if symbol_ratio > 0.35:
        return True

    # chunk terlalu kosong
    word_count = len(text.split())

    if word_count < 20:
        return True

    # blacklist noise
    blacklist = [
        "raw:",
        "final:",
        "contoh raw",
        "contoh final"
    ]

    text_lower = text.lower()

    for word in blacklist:

        if word in text_lower:
            return True

    return False


# =========================================================
# DETECT SECTION TITLE
# =========================================================

def detect_section_title(text: str):

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if (
            len(line) < 80
            and line.upper() == line
        ):
            return line

    return "UNKNOWN"


# =========================================================
# MAIN CHUNKING
# =========================================================

def chunk_document(
    pages,
    document_id,
    document_name
):

    chunks = []

    chunk_counter = 0

    for page_data in pages:

        page_number = page_data["page"]

        raw_text = page_data["text"]

        if not raw_text:
            continue

        # clean page
        page_text = clean_text(raw_text)

        # split text
        split_chunks = splitter.split_text(
            page_text
        )

        # merge small chunks
        split_chunks = merge_small_chunks(
            split_chunks
        )

        # process chunk
        for chunk_text in split_chunks:

            chunk_text = clean_text(
                chunk_text
            )

            # skip bad chunk
            if is_bad_chunk(
                chunk_text
            ):
                continue

            # detect section
            section_title = detect_section_title(
                chunk_text
            )

            # metadata
            metadata = build_metadata(
                document_id=document_id,
                document_name=document_name,
                page=page_number,
                chunk_index=chunk_counter
            )

            metadata["section_title"] = (
                section_title
            )

            metadata["chunk_length"] = len(
                chunk_text
            )

            # append chunk
            chunks.append(
                ChunkDocument(
                    text=chunk_text,
                    metadata=metadata
                )
            )

            chunk_counter += 1

    return chunks