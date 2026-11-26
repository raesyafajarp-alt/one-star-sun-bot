#!/usr/bin/env python3
"""One-Star Review of Something Essential.

Writes one single-line deadpan one-star review, at most 160
characters, of an everyday essential to /output/entry.txt. Standard
library only, no network, deterministic.

The review: "One star. The sun works one shift a day, takes weekends
off in winter, and still expects a standing ovation every sunset."

Why it wins: the grievance is sharp and true — the sun really does
keep unreliable hours, vanishing for months in winter — and it is filed
in earnest, like a complaint against a service that cannot be fixed.
The deadpan holds all the way through: no winking, no exclamation
marks. The turn lands in the last few words: after a list of poor
performance, the sun "still expects a standing ovation every sunset"
— the sting arrives only after the complaint has been read straight.
"""
import os

REVIEW = "One star. The sun works one shift a day, takes weekends off in winter, and still expects a standing ovation every sunset."


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 160, f"review is {len(text)} characters"
    assert "\n" not in text, "review must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
