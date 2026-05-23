import re


# =========================================
# CLEAN QUERY
# =========================================

def clean_query(
    query: str
):

    query = query.lower()

    query = re.sub(
        r'[^a-zA-Z0-9\s]',
        '',
        query
    )

    query = query.strip()

    return query


# =========================================
# SIMPLE QUERY REWRITE
# =========================================

def rewrite_query(
    query: str
):

    query = clean_query(query)

    replacements = {

        # =================================
        # FUNCTION QUESTIONS
        # =================================

        "apa fungsi": "fungsi",

        "digunakan untuk apa": "fungsi",

        "apa kegunaan": "kegunaan",

        # =================================
        # DEFINITION QUESTIONS
        # =================================

        "apa itu": "definisi",

        "jelaskan": "penjelasan",

        # =================================
        # HOW QUESTIONS
        # =================================

        "bagaimana cara": "cara",

        "gimana cara": "cara",

        # =================================
        # WHY QUESTIONS
        # =================================

        "mengapa": "alasan",

        "kenapa": "alasan"
    }

    rewritten = query

    for old, new in replacements.items():

        rewritten = rewritten.replace(
            old,
            new
        )

    return rewritten