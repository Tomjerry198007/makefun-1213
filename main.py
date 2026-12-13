# Game character Yelp review entry, printed exactly as drafted.
# The hero speaks; the player takes the blame.
from pathlib import Path

REVIEW = (
    "★★☆☆☆ He looted my corpse for a hat, ignored my tragic backstory, "
    "then blamed me for the boss fight he started while eating noodles. "
    "Would respawn for someone else."
)


def deliver() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    deliver()
