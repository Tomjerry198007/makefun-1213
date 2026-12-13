# Fridge light confession entry, kept exactly as written.
# The pickles remember everything too.
from pathlib import Path

CONFESSION = (
    "I watched you eat cold dumplings straight from the box, whisper "
    "'just one,' then return twice for pickles like I wouldn't remember."
)


def glow() -> None:
    shelf = Path("/output/entry.txt")
    shelf.parent.mkdir(parents=True, exist_ok=True)
    shelf.write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    glow()
