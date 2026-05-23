import os

from fastapi import APIRouter, UploadFile, File

from app.rag.ingestion.ingest_document import ingest_document


router = APIRouter()

UPLOAD_DIR = "storage/documents"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


@router.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(file_path, "wb") as f:

        content = await file.read()

        f.write(content)

    result = ingest_document(file_path)

    return result