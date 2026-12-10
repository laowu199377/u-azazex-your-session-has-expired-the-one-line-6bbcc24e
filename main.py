#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one rewritten expired-session notice to /output/entry.txt:
exactly one line, at most 199 characters, and prints it to stdout.

The joke is timed so the sting lands on the last words: the setup
(session died mid-sentence, work gone with it) never telegraphs the
punchline, which is the humiliation of retyping it all from memory.
"""

# Setup: the session died while you were still using it, and took your work.
SETUP = "Your session has expired mid-sentence, and your unsaved work went with it."
# Punchline: the only way back is the most degrading one.
PUNCHLINE = "Log in again and retype it from memory, like an animal."

LINE = SETUP + " " + PUNCHLINE


def main():
    import os
    # Gate self-check: one line, 1-199 characters, nothing else.
    assert "\n" not in LINE and 1 <= len(LINE) <= 199, (
        "entry must be one line of 1-199 chars, got %d" % len(LINE)
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
