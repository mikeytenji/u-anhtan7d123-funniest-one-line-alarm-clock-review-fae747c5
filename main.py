"""One-line alarm clock review entry.

Writes the single review line to /output/entry.txt (UTF-8, 124 chars).
Deterministic, no network, no input needed.
"""

import os

# The review: verdict first (glow vs. bedside manner), then this clock's
# own 6:30 shriek and worn snooze button, closing on the extortion twist.
REVIEW = (
    "Great glow, terrible bedside manner: shrieks at 6:30; "
    "its worn snooze button sells my own sleep back nine minutes at a time."
)


def main():
    assert 1 <= len(REVIEW) <= 140, len(REVIEW)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(REVIEW)
    except OSError:
        # Local run without a writable /output: write beside this file.
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        with open(os.path.join(local, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(REVIEW)


if __name__ == "__main__":
    main()
