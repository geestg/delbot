# =========================================
# BUILD MEMORY CONTEXT
# =========================================

def build_memory_context(
    memory: list,
    max_messages: int = 4
):

    if not memory:

        return "No conversation memory."

    formatted = []

    recent_memory = memory[-max_messages:]

    for msg in recent_memory:

        role = msg["role"].upper()

        content = msg["content"].strip()

        # =====================================
        # CLEAN MEMORY CONTENT
        # =====================================

        content = (
            content
            .replace("Jawaban:", "")
            .replace("Sumber:", "")
            .strip()
        )

        # =====================================
        # LIMIT MEMORY LENGTH
        # =====================================

        content = content[:500]

        formatted.append(
            f"{role}: {content}"
        )

    return "\n\n".join(formatted)