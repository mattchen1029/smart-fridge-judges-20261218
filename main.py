"""Smart fridge 2 AM group-chat line entry.

Writes exactly one short sentence (<=180 chars) to /output/entry.txt,
falling back to ./entry.txt when /output is not available locally.
"""

import os

ENTRY = (
    "2 AM, fourth opening: nothing new has moved in since 1:58, "
    "but please, keep auditioning the leftovers."
)


def main() -> None:
    # One sentence only: a single terminal period, no line breaks.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.endswith(".") and "\n" not in ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
