"""Write the one-line smoke detector restaurant review to the output directory."""

# The entry below is a single-line restaurant review told by the kitchen
# smoke detector, kept to exactly 177 characters including punctuation.

import os

ENTRY = (
    "One star. 2:14 a.m., he microwaved instant noodles without water, "
    "set the cup smoking, then ate the crunchy remains over the sink. "
    "Management responded at once. I am management."
)


def main():
    # Validation: entry.txt holds one line only, with no trailing newline.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
