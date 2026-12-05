"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal line (at most 180 characters) roasting my own
Wi-Fi network and the way it keeps betraying me, to /output/entry.txt.
"""

from pathlib import Path

# Final: the heart-monitor angle beat the lighthouse draft head to
# head. Five full bars against a flatline is the precise, recognisable
# lie; every call dying mid-sentence is the repeated betrayal; the
# monitor insisting I am thriving is the surprise turn, and the line
# fits one breath and ends on the punch word.
ENTRY = (
    "My Wi-Fi keeps five full bars while every call dies mid-sentence: "
    "a heart monitor flatlining while insisting I am thriving."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.isascii() and "\n" not in ENTRY
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
