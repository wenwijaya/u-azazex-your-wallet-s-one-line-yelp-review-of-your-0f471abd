"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired wallet reviews the person who keeps emptying it: one line,
at most 199 characters, written to entry.txt in the output directory.
"""

import os

# The review itself: star-rating energy, one 2 a.m. impulse buy, one
# forgotten subscription, and the receipts only a wallet would know about.
REVIEW = (
    "★★☆☆☆ Lovely leather, awful tenant: he drains me for 2 a.m. $43 "
    "'emergency' ramen, a $12.99 meditation app unopened since March, "
    "and stores receipts in me like I'm a filing cabinet with feelings."
)


def output_dir():
    """Where the grader expects entry.txt, with a local fallback."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    line = " ".join(REVIEW.split())
    assert 1 <= len(line) <= 199, len(line)
    target = output_dir()
    try:
        os.makedirs(target, exist_ok=True)
        with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        with open(os.path.join(fallback, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
