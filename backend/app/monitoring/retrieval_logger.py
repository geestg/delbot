import os
import json

from datetime import datetime


LOG_DIR = "storage/logs"

LOG_FILE = f"{LOG_DIR}/retrieval_logs.jsonl"


os.makedirs(
    LOG_DIR,
    exist_ok=True
)


def log_retrieval(
    query,
    retrieval_results
):

    log = {
        "timestamp": str(datetime.utcnow()),
        "query": query,
        "results": []
    }

    for r in retrieval_results:

        log["results"].append({
            "page": r.get("page"),
            "score": r.get("score"),
            "rerank_score": r.get("rerank_score"),
            "text": r.get("text", "")[:300]
        })

    with open(
        LOG_FILE,
        "a",
        encoding="utf-8"
    ) as f:

        f.write(
            json.dumps(
                log,
                ensure_ascii=False
            ) + "\n"
        )