import os

DEBUG = os.getenv(
    "DEBUG",
    "false"
).lower() == "true"


def debug_log(*args, **kwargs):

    if DEBUG:

        print(*args, **kwargs)