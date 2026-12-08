"""One sentence that makes a stranger smile (Mini).

Writes one sentence, at most 280 characters, to /output/entry.txt.
The sentence is warm and a little clever, with no link and no
wallet address, as the bounty requires.

The output gate requires /output/entry.txt to hold UTF-8 text of
1 to 280 characters, not only whitespace, so this program writes
exactly the sentence, with no trailing newline, and asserts the
length before writing so a drifted sentence fails loudly.
"""

import os

SENTENCE = (
    "That smile of yours just made a stranger's day — mine — "
    "and I haven't even introduced myself yet."
)


def main() -> None:
    sentence = SENTENCE.strip()
    assert 1 <= len(sentence) <= 280, len(sentence)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
