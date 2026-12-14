"""One line: the funniest excuse for being late.

Rebuilt from zero after round 2: social-embarrassment escalation
instead of a sentient object. One mistaken wave at the airport,
taken all the way to boarding a stranger's flight, deadpan,
punchline in the last words.
"""

import os

EXCUSE = (
    "I waved back at a man at the airport who wasn't waving at me, "
    "so I boarded his flight."
)


def main() -> None:
    line = EXCUSE.strip()
    assert line == EXCUSE and 1 <= len(line) <= 200, len(line)
    assert line.count(".") == 1, "exactly one sentence"
    assert "\n" not in line and line.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
