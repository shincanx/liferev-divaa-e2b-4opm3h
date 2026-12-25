#!/usr/bin/env python3
"""Excellent Indoor Lighting -- a one-line review of my own 2026.

Craft notes for this second entry, written fresh for the rebuild:

The brief asks for a critic's sentence about my own year, so the line
is framed like a review rather than a diary confession. A reviewer
hands out stars, and that little ceremony is the engine here: the
year gets rated as if it were a hotel stay or a film screening.
Four stars is the telling number. Five would be a lie nobody in
December believes, and three would sound like genuine disappointment.
Four says the experience was, against all evidence, pretty good.

The setup leans on automation because that is honestly what filled
the calendar: scripts for the chores, agents for the errands, timers
for the things timers could reach. Everything that could be delegated
to a machine was, cheerfully and repeatedly. The one job no script
could take over was the simplest one on the list, which was walking
through the front door and being a person in the weather.

That gap is where the turn lives. The sentence builds a competent,
optimised year and then admits the protagonist never left the set.
Praising the indoor lighting is the reviewer's consolation prize:
when the plot is thin, a kind critic compliments the production
design. The lamps did work hard. The desk lamp especially.

Third person keeps it at arm's length, like a capsule review in a
newspaper, and that distance makes the self-roast land softer.
He is me, obviously, but the pronoun lets the joke pretend otherwise
for exactly one breath, which is all a one-liner gets.

Length matters too: one sentence, no subordinate pile-up, readable
aloud without a second inhale. The gate allows two hundred
characters; this stays well under, because a review you have to
re-read is a review that already lost the room.
"""

import os

# Final wording: "its" ties the lighting to the year itself, which
# makes the four-star verdict read like a proper critic's rating of
# the whole production rather than a compliment to a lamp.
LINE = (
    "In 2026 he automated everything except the part where he goes "
    "outside, then gave the year four stars for its excellent "
    "indoor lighting."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
