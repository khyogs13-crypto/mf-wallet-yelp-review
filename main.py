"""Would Not Be Carried Again: a wallet's one-star Yelp review of its owner."""

from pathlib import Path

REVIEW = (
    "★☆☆☆☆ Nine hours sat on, then opened at 11:47 p.m. for $38 of 'free' "
    "trial, my laundry quarters spent on gum, and a lecture on why I'm flat. "
    "14 loyalty cards, no cash. Would not be carried again."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
