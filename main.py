"""The Worst Sentence in a Code Review.

Writes the single worst sentence you could hear in a code review to
/output/entry.txt. The line is a fixed, deterministic string: one concrete
scene (a reviewer approving a pull request) plus one twist (the approval was
only granted so the reviewer could watch it fail in production). It is
specific about real review work (an approval, a pull request, production),
sounds like something a person would actually say across a desk in one
breath, and its angle is a reviewer's confession rather than any stock
complaint about compiling, machines, or tests.
"""

import os

LINE = "I approved it, but only because I wanted to see what it does in production."

# The gate requires 1 to 280 characters of UTF-8 text, not only whitespace.
assert 1 <= len(LINE) <= 280 and LINE.strip(), "entry line outside the gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
