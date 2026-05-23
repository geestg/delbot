import re

from app.rag.schemas.chunk_schema import (
    ChunkDocument
)

from app.rag.ingestion.metadata_extractor import (
    build_metadata
)


# =========================================
# CONFIG
# =========================================

MAX_CHUNK_LENGTH = 1200


# =========================================
# DETECT HEADING
# =========================================

def is_heading(
    line: str
):

    line = line.strip()

    if not line:
        return False

    # ALL CAPS TITLE
    if line.isupper() and len(line) < 80:
        return True

    # BAGIAN X
    if re.match(
        r"^BAGIAN\s+\d+",
        line
    ):
        return True

    # STEP X
    if re.match(
        r"^STEP\s+\d+",
        line
    ):
        return True

    return False


# =========================================
# CLEAN TEXT
# =========================================

def clean_text(
    text: str
):

    text = text.replace("\x00", "")

    text = re.sub(
        r"\n{3,}",
        "\n\n",
        text
    )

    return text.strip()


# =========================================
# BUILD SEMANTIC CHUNKS
# =========================================

def semantic_chunk_document(
    pages,
    document_id,
    document_name
):

    chunks = []

    chunk_counter = 0

    for page_data in pages:

        page_number = page_data["page"]

        page_text = clean_text(
            page_data["text"]
        )

        lines = page_text.splitlines()

        current_chunk = []

        current_length = 0

        current_heading = ""

        for line in lines:

            line = line.strip()

            if not line:
                continue

            # =================================
            # DETECT HEADING
            # =================================

            if is_heading(line):

                # SAVE PREVIOUS CHUNK
                if current_chunk:

                    chunk_text = "\n".join(
                        current_chunk
                    )

                    metadata = build_metadata(
                        document_id=document_id,
                        document_name=document_name,
                        page=page_number,
                        chunk_index=chunk_counter
                    )

                    chunks.append(
                        ChunkDocument(
                            text=chunk_text,
                            metadata=metadata
                        )
                    )

                    chunk_counter += 1

                    current_chunk = []

                    current_length = 0

                current_heading = line

                current_chunk.append(line)

                current_length += len(line)

                continue

            # =================================
            # START NEW CHUNK IF TOO LONG
            # =================================

            if current_length + len(line) > MAX_CHUNK_LENGTH:

                chunk_text = "\n".join(
                    current_chunk
                )

                metadata = build_metadata(
                    document_id=document_id,
                    document_name=document_name,
                    page=page_number,
                    chunk_index=chunk_counter
                )

                chunks.append(
                    ChunkDocument(
                        text=chunk_text,
                        metadata=metadata
                    )
                )

                chunk_counter += 1

                current_chunk = []

                current_length = 0

                # PRESERVE HEADING
                if current_heading:

                    current_chunk.append(
                        current_heading
                    )

                    current_length += len(
                        current_heading
                    )

            # =================================
            # ADD LINE
            # =================================

            current_chunk.append(line)

            current_length += len(line)

        # =====================================
        # SAVE LAST CHUNK
        # =====================================

        if current_chunk:

            chunk_text = "\n".join(
                current_chunk
            )

            metadata = build_metadata(
                document_id=document_id,
                document_name=document_name,
                page=page_number,
                chunk_index=chunk_counter
            )

            chunks.append(
                ChunkDocument(
                    text=chunk_text,
                    metadata=metadata
                )
            )

            chunk_counter += 1

    return chunks