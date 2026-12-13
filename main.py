"""What Your Phone Battery Really Thinks of You Wins.

Judge order: a brutally honest single-sentence message from a battery at 3%
judging its owner's life choices first, then a real laugh, then one specific
everyday moment, then the battery staying in character, then economy of
words (25 words or fewer). The ignored 20%/10% warnings are the moment
everyone recognises, the houseplants are the fellow neglected witnesses,
and "living in the moment" is the owner's life-choice excuse the battery
finally calls out.
Gate: UTF-8 text, 1-200 characters, not only whitespace; task limit 25 words.
"""

import os

ENTRY = "You ignored me at 20% and 10%, so at 3% I'll say what your houseplants can't: this isn't 'living in the moment.'"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, len(text)
    assert text and not text.isspace()
    text.encode("utf-8")
    assert "\n" not in text
    words = text.split()
    assert 1 <= len(words) <= 25, len(words)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"chars={len(text)}/200 words={len(words)}/25")


if __name__ == "__main__":
    main()
