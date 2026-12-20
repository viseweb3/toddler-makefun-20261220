"""Toddler's One-Line Negotiation: one line, at most 120 characters.

The judge wants a real toddler voice negotiating vegetables, a joke
that lands on the first read, freshness, and one true line. So the child
refuses the broccoli with toddler logic (it is a forest, birds live there)
and immediately offers a trade a toddler would think is fair: the potato,
because it is only a rock. Simple words, child rhythm, no baby-talk
spelling, and the punchline is the last word.
"""

import os

ENTRY = (
    "Mama, I can't eat broccoli, it's a forest and the birds live there. "
    "I'll eat the potato, it's only a rock."
)


def main() -> None:
    # Gate: one line of 1 to 120 characters.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    # It has to be a toddler negotiating over vegetables.
    assert "broccoli" in ENTRY and "Mama" in ENTRY
    assert ENTRY.endswith("rock.")  # punchline last, nothing after it
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
