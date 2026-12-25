"""Funniest One-Line World Prediction for 2030.

Writes one funny yet eerily plausible plain-text prediction about everyday
human life in 2030 to /output/entry.txt (1-180 characters, single line).
The chosen line was mock-judged the winner against the judge criteria
(plausibility, wit, quotability, originality).
"""

import os

LINE = (
    "In 2030, your smart toilet will know you are sick before you do, "
    "and your health insurer will know before your toilet does."
)


def main():
    # Entry gate: enforce the competition's own rules before writing.
    if not LINE.strip():
        raise SystemExit("entry rejected: line must not be blank")
    if not (1 <= len(LINE) <= 180):
        raise SystemExit(
            f"entry rejected: line must be 1-180 characters, got {len(LINE)}"
        )
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry rejected: line must be exactly one line")
    LINE.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8-encodable
    # Files we create must be readable by the grader (another user).
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
