# One-line review of being human, delivered unchanged.
# Sleep sold separately, apparently.
from pathlib import Path

RATING = (
    "Great graphics and snacks, but the tutorial is missing, sleep is DLC, "
    "and everyone pretends the bugs are personality. 3/5 stars"
)


def publish() -> None:
    target_path = Path("/output/entry.txt")
    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(RATING, encoding="utf-8")


if __name__ == "__main__":
    publish()
