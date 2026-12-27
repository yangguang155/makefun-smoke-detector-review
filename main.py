"""One line from the ceiling: a smoke detector reviews the restaurant below.

This entry was prepared for a make.fun bounty that asks for a very
specific little artefact -- a single-line restaurant review, no longer
than 180 characters, written in the voice of the kitchen smoke detector.
Not the cook. Not the customer. The patient round witness screwed to the
ceiling, who has watched every late-night decision from above and who,
on the night in question, finally had to say something about it.

That constraint shapes the voice. A smoke detector does not do flowery
food writing; it does incident reports. So the review reads the way a
detector would file one: a star rating first, a timestamp second, then
the plain sequence of events -- dry instant noodles in the microwave, a
smoking cup, the crunchy remains eaten standing over the sink -- and
finally the response from management, which in this kitchen is the
detector itself. The joke and the review are the same sentence: the only
staff member who reacted to the fire hazard is the one whose whole job
is reacting to fire hazards, and it would like to leave one star.

The program itself is deliberately boring, which is as it should be.
It holds that one line exactly as written and, when run, drops it into
``entry.txt`` in the output directory. Nothing is generated, sampled, or
reformatted at runtime; what was authored here is what gets judged.
"""

# The entry below is a single-line restaurant review told by the kitchen
# smoke detector, kept to exactly 177 characters including punctuation.

import os

ENTRY = (
    "One star. 2:14 a.m., he microwaved instant noodles without water, "
    "set the cup smoking, then ate the crunchy remains over the sink. "
    "Management responded at once. I am management."
)


def output_file_path():
    """Work out where the review should be written.

    The runner tells us where to put things through the
    MAKEFUN_OUTPUT_DIR environment variable; when it says nothing we
    fall back to /output, which is where a bare local run would expect
    to find the result anyway. The directory is created here rather
    than in main() so that the path this returns is always a path that
    is actually ready to be opened -- callers never have to wonder
    whether the folder exists yet.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    # One file, one line, nothing else. ENTRY is written exactly as it
    # stands above -- no trailing newline is appended, because the
    # bounty counts characters and a stray "\n" would be a character
    # the detector never said. Validation wants entry.txt to hold that
    # single line and only that single line, so we open, write, close.
    with open(output_file_path(), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
