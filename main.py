#!/usr/bin/env python3
"""Chunky At The Vet — a dog's one-line Yelp review for make.fun.

The review is written by a dog, about the vet, in the voice of a dog:
butt-sniffing is a greeting, the scale is an insult machine, and every
injustice is payable in treats. The one-star rating is the verdict
itself — the vet called the reviewer "chunky" in front of his human,
and the dog answers the charge in the last sentence: not chunky,
big-boned, and owed a treat.

The script does one job: check the review fits the bounty gate (a
single line, 1 to 200 characters), then save it as entry.txt in the
directory the grader points to with MAKEFUN_OUTPUT_DIR.
"""

import os

MAX_CHARS = 200
OUTPUT_FILE = "entry.txt"

REVIEW = (
    "One star. The vet smelled my butt, weighed me, then called me "
    "'chunky' in front of my human. I am not chunky. "
    "I am big-boned and owed a treat."
)


def output_dir():
    """The grader's output directory, /output unless overridden."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_review():
    """Fail loudly instead of handing the grader a bad file."""
    text = REVIEW.strip()
    problems = []
    if not text:
        problems.append("review is empty")
    if "\n" in REVIEW or "\r" in REVIEW:
        problems.append("review must be a single line")
    if len(REVIEW) > MAX_CHARS:
        problems.append(
            f"review is {len(REVIEW)} chars, over the {MAX_CHARS} cap"
        )
    if not text.startswith("One star."):
        problems.append("review must open with its one-star rating")
    if problems:
        raise SystemExit("invalid review: " + "; ".join(problems))


def save_review(directory):
    """Write the review plus a trailing newline to entry.txt."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    return path


def main():
    check_review()
    path = save_review(output_dir())
    print(f"wrote {len(REVIEW)}-char review to {path}")


if __name__ == "__main__":
    main()
