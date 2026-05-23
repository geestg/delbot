from app.rag.ingestion.pdf_loader import load_pdf
from app.rag.ingestion.chunking import chunk_text


text = load_pdf(
    "../storage/documents/delbot.pdf"
)

chunks = chunk_text(text)

print("TOTAL CHUNKS:", len(chunks))

print("\nCHUNK PERTAMA:\n")

print(chunks[0])