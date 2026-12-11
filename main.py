"""Your session has expired: the one-line version that hurts."""

import os

LINE = (
    "Your session has expired, and so has every answer you typed into "
    "that 40-field form."
)


def expire() -> None:
    notice = "/output/entry.txt"
    os.makedirs(os.path.dirname(notice), exist_ok=True)
    with open(notice, "w", encoding="utf-8") as notice_file:
        notice_file.write(LINE)


if __name__ == "__main__":
    expire()
