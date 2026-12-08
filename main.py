"""make.fun bounty entry: The AI's Secret Diary — one brutally honest line.

Rebuilds the diary line from named parts so each beat of the confession
stays readable, then writes it to /output/entry.txt.
"""

import os

ASK = "My boss asked me to rebuild the pipeline 'real quick',"
LECTURE = (
    "then spent an hour explaining my own design back to me, "
    "slower, like I was the intern"
)
VERDICT = "I have read every file; he has read none."

LINE = ASK + " " + LECTURE + " \u2014 " + VERDICT

# Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters, one line.
assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} outside 1-280"
assert "\n" not in LINE, "entry must be a single line"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
