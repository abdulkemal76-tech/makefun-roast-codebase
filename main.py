"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of MallSound, the user's music web app, to
/output/entry.txt. The roast names a real flaw: the live site reached v104
while its GitHub repo is older than the deployed source, so the repo still
lists Sephia as two different songs. Python 3.13, standard library only.
"""

import os

ENTRY = "MallSound hit v104 before its GitHub repo learned Sephia is one song, not two."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
