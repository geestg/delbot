import re


# =========================================
# SYNONYM MAP
# =========================================

SYNONYM_MAP = {

    "fungsi": [
        "kegunaan",
        "peran",
        "tujuan"
    ],

    "qdrant": [
        "vector database",
        "semantic search",
        "embedding storage"
    ],

    "rag": [
        "retrieval augmented generation",
        "retrieval pipeline"
    ],

    "dokumen": [
        "document",
        "pdf",
        "file"
    ]
}


# =========================================
# CLEAN TEXT
# =========================================

def clean_text(text: str):

    text = text.lower()

    text = re.sub(
        r'[^a-zA-Z0-9\s]',
        '',
        text
    )

    return text


# =========================================
# EXPAND QUERY
# =========================================

def expand_query(query: str):

    query = clean_text(query)

    words = query.split()

    expanded_words = list(words)

    for word in words:

        if word in SYNONYM_MAP:

            expanded_words.extend(
                SYNONYM_MAP[word]
            )

    # remove duplicate
    expanded_words = list(
        dict.fromkeys(expanded_words)
    )

    expanded_query = " ".join(
        expanded_words
    )

    return expanded_query