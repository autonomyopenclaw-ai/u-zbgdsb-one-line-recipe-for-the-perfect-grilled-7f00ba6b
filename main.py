"""Entry point for the make.fun program/v1 competition.

Writes the one-line grilled cheese recipe deliverable to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""

import os

RECIPE = (
    "Mayo outside two sourdough slices, sharp cheddar and Gruyère between, "
    "cook covered in a dry pan over low heat 4 min/side until golden — "
    "the lid traps steam so the cheese melts before the bread burns"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
