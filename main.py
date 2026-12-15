"""The Funniest Reason You Are Running Late Today -- one excuse, one line.

Drafting notes
--------------
The brief asks for an excuse that is funny first, then unexpected,
memorable, vivid and tight, and it warns against the usual traffic,
oversleeping and broken-alarm material. So the draft had to start from
an obstacle nobody puts in a late excuse, paint it in a few concrete
words, and land the twist in the final clause.

Candidates considered and set aside:

* Sitting down "for one second" in a chair with gravitational
  ambitions -- relatable, but it is really the oversleeping joke in a
  nicer coat, and the brief explicitly discounts that family.
* A neighbour's toddler demanding the full diplomatic wave-back
  ceremony through a fence -- vivid, but the scene needs too much
  staging before the punchline can arrive.
* House keys staging a hide-and-seek championship in the coat already
  being worn -- specific, yet lost-keys is nearly as stock as traffic.

The spider won because the obstacle is tiny, visual and faintly
absurd: an overnight web across the front door, treated as a sealed
entrance. "Webbed my front door shut" gives the reader the whole
picture in five words and makes the delay physically plausible enough
to sell the excuse.

The turn is moral rather than mechanical. Instead of tearing through
the web, the speaker refuses on principle, and the spider is promoted
from pest to tenant. "Evicting a tenant during a housing crisis"
borrows the language of landlords and news headlines, which is what
makes the line quotable: it sounds like a stance, not an accident.
Ending on "housing crisis" puts the biggest, most repeatable phrase
last, where a one-liner wants its punch.

"Sorry I'm late" opens the line so it reads as an offered excuse from
the first word, with no setup needed. One sentence, no stacked
excuses, and every word either builds the scene or sharpens the joke.
"""

import os

LINE = (
    "Sorry I'm late \u2014 a spider had webbed my front door shut "
    "overnight, and I wasn't starting my day by evicting a tenant "
    "during a housing crisis."
)

def check_gate(line: str) -> None:
    """Enforce the competition gate before anything is written.

    The gate wants a single line of 1-200 UTF-8 characters, never
    blank. Fail loudly here rather than write an entry the grader
    would reject, and keep the checks explicit so a future edit to
    LINE cannot silently break the entry.
    """
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry is one line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} characters"
    line.encode("utf-8")  # must be valid UTF-8 text


check_gate(LINE)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
