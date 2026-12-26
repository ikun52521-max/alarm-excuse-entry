"""Your Alarm Clock Writes Your Excuse Note.

Writes one funny line (at most 200 characters) in the alarm
clock's own voice to /output/entry.txt, as the competition
gate requires. The clock pleads not guilty: it rang, it was
snoozed like a subscription, and it alone kept its dignity.
"""

import os

# The clock's defence, filed in one breath.
LINE = (
    "Excuse note: I rang at 7, he snoozed me like a "
    "subscription, so we both agreed to be late — I just had "
    "the decency to beep about it."
)

MAX_CHARS = 200


def main():
    # Mirror the sealed gate locally: one line, within the cap.
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"{len(LINE)} chars, over {MAX_CHARS}"

    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
