"""Your Dog's One-Line Yelp Review of Living With You.

Writes one Yelp-style review in the dog's own voice: a single English
line of 1 to 199 characters.

Craft, from the visible leaderboard titles of similar finished
one-line comedy bounties (The Printer Excuse Open, The Funniest
'Did You Run the Tests?' Excuse, Phone Dies at 1%) plus this
bounty's judge brief: the lines that rise let the animal confess in
first person, name a concrete number or object, stage a specific
small household disaster, and turn once, cleanly, at the end. The
judge brief also wants the rating up front and the joke landed
early, pinned to one household. Drafts about late dinners and a
named vacuum were cut as stock; the kept line opens with the
4-star rating, reheats fish at 1 a.m. under a smoke alarm the owner
calls the dinner bell, puts a 9-kilo dog in charge of security,
then turns on the heated lap and the $612 vet bill he cried at.
Revision after the first local check: the review text itself was
kept, since shortening it cut the security joke that carries it.
"""

import os
from pathlib import Path

MAX_CHARS = 199

REVIEW = (
    "4 stars. He reheats fish at 1 a.m., calls the smoke alarm "
    "'dinner bell,' then puts a 9-kilo dog in charge of security. "
    "Would rebook: heated lap, cried at my $612 vet bill."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= MAX_CHARS, "review must be 1 to 199 characters"
    assert "\n" not in REVIEW, "review must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
