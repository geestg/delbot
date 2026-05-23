from app.rag.ingestion.pdf_loader import load_pdf

text = load_pdf(
    "../storage/documents/delbot.pdf"
)

print(text[:2000])