#!/usr/bin/env python3
"""Write a two-line reusable image prompt to /output/entry.txt.

Line one is a prompt template any subject can be dropped into: a fixed
camera, backdrop and light, so only the subject changes between uses.
Line two names the one concrete detail the prompt forces, a child's
chalk arrow on the floor, which points the eye at whatever the subject
is and makes the scene read as found rather than staged. The gate
allows 1 to 140 characters in total, so both lines together, newline
included, stay under that.
"""

import os

PROMPT = (
    "[subject] on 35mm, eye level, plain wall, left window light, "
    "child's white chalk arrow on the floor pointing at it"
)
DETAIL = "a child's chalk arrow"
BANNED = ("stunning", "beautiful", "realistic", "8k", "masterpiece",
          "highly detailed")


def build_entry() -> str:
    """Assemble the entry and check it against the competition gate."""
    text = PROMPT + "\n" + DETAIL
    lines = text.split("\n")
    assert len(lines) == 2, lines
    assert len(PROMPT) <= 140, len(PROMPT)
    assert 1 <= len(text) <= 140, len(text)
    assert "[subject]" in PROMPT
    lowered = text.lower()
    for word in BANNED:
        assert word not in lowered, word
    return text


def main() -> None:
    text = build_entry()
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {out}")
    print(text)


if __name__ == "__main__":
    main()
