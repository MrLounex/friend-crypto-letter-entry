"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A short, warm letter for a friend who bought the top of a hyped coin
on borrowed confidence. It names the mistake, what is still worth
keeping, calm encouragement, and one honest lesson — in under 700
characters, written to entry.txt.
"""

import os

ENTRY = (
    "Hey, I know staring at that red -82% hurts more because you bought "
    "the top after the group chat swore it couldn't fall. You didn't lose "
    "your intelligence; you rented someone else's confidence. Keep the "
    "tiny remainder, not as hope, but as a receipt: it proves you can "
    "survive being wrong. Keep your curiosity too — it brought you here "
    "before greed sped it up. You are still the friend I trust with real "
    "things, not just tickers. My honest lesson: if I can't explain in "
    "one calm sentence why I'm buying, I'm not investing, I'm asking "
    "strangers to decide for me. Breathe. You paid tuition, not a "
    "verdict — we'll laugh, carefully, later."
)


def validate(entry: str = ENTRY) -> None:
    """Raise ValueError unless entry is 1-700 chars and not only whitespace."""
    if not isinstance(entry, str):
        raise ValueError(f"ENTRY must be a string, got {type(entry).__name__}")
    if not 1 <= len(entry) <= 700:
        raise ValueError(f"ENTRY is {len(entry)} characters; must be 1-700")
    if not entry.strip():
        raise ValueError("ENTRY must not be only whitespace")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError as exc:
        print(f"Warning: could not write entry.txt: {exc}")
    print(ENTRY)


if __name__ == "__main__":
    main()
