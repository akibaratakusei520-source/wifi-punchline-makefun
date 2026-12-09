#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint.

Writes exactly one line -- a joke about Wi-Fi passwords -- to
/output/entry.txt.

The joke: the guest network still runs on the laziest password
imaginable, and the reason nobody fixes it is not security, it is
domestic peace. The punchline turns on the password itself: changing
it would break eleven devices and one marriage, so the password
stays, and the router keeps its terrible secret.
"""

import os

# One line, 110 characters: inside the 1-140 character gate.
LINE = (
    "The guest Wi-Fi password is still 'password123' — changing it "
    "now would break eleven devices and one marriage."
)

MAX_CHARS = 140


def main() -> None:
    text = " ".join(LINE.split())
    assert text, "one-liner must not be empty"
    assert text.strip(), "one-liner must not be only whitespace"
    assert "\n" not in text, "one-liner must be a single line"
    assert len(text) <= MAX_CHARS, (
        f"one-liner is {len(text)} chars, over the {MAX_CHARS} limit"
    )
    # The gate reads /output/entry.txt as UTF-8 text; write the line
    # with no trailing newline so the file holds exactly the line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()
