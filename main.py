# Wallet Yelp review entry, emitted word for word.
# Empty, allegedly, until sneakers appear.
from pathlib import Path

VERDICT = (
    "★★☆☆☆ Owner calls me empty, then finds money for limited-edition "
    "sneakers, three streaming apps, and a 'small' 2 a.m. snack order. "
    "I am not a wallet; I am evidence."
)


def hand_over() -> None:
    out_file = Path("/output/entry.txt")
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(VERDICT, encoding="utf-8")


if __name__ == "__main__":
    hand_over()
