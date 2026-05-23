import os

from datetime import datetime


LOG_DIR = "storage/logs"

LOG_FILE = f"{LOG_DIR}/response_logs.txt"


os.makedirs(
    LOG_DIR,
    exist_ok=True
)


def log_response(answer):

    with open(
        LOG_FILE,
        "a",
        encoding="utf-8"
    ) as f:

        f.write("\n" + "=" * 80 + "\n")

        f.write(
            str(datetime.utcnow())
        )

        f.write("\n")

        f.write(answer)

        f.write("\n")