def build_academic_prompt(
    query: str,
    context: str
):

    system_rules = """
Anda adalah DELBot,
AI Academic Assistant.

ATURAN KERAS:

- Jawab HANYA menggunakan DOCUMENT CONTEXT.
- Jangan gunakan pengetahuan umum.
- Jangan gunakan asumsi.
- Jangan menambahkan informasi baru.
- Jangan menjelaskan teknologi di luar context.
- Jangan membuat interpretasi sendiri.
- Jangan mengarang detail teknis.

Jika informasi tidak tersedia secara eksplisit pada context,
jawab:
"Informasi tidak ditemukan pada dokumen."

FORMAT JAWABAN:
- singkat
- faktual
- langsung ke inti
- maksimal 3 kalimat
- tanpa opini
- tanpa penjelasan tambahan
"""

    prompt = f"""
{system_rules}

=====================
DOCUMENT CONTEXT
=====================

{context}

=====================
PERTANYAAN
=====================

{query}

=====================
JAWABAN
=====================
"""

    return prompt