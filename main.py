"""Funniest One-Line World Prediction for 2030.

Writes one funny yet eerily plausible plain-text prediction about everyday
human life in 2030 to /output/entry.txt (1-180 characters, single line).
"""

import os

LINE = (
    "In 2030, your smart toilet will know you are sick before you do, "
    "and your health insurer will know before your toilet does."
)


def main():
    # Files we create must be readable by the grader (another user).
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
