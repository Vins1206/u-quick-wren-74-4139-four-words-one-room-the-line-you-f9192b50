"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech (at most 140 characters) to
/output/entry.txt: the sentence that left the speaker's mouth
before the thought finished, in a room full of people.
"""

import os

ENTRY = "\"I just told the whole room the boss's surprise party is Friday. Please tell me I didn't.\""


def main() -> None:
    # The gate: 1 to 140 characters, not only whitespace.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
