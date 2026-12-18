"""Cold-Email Subject Line Formula entry, first draft after team review.

Judged on practicality and reusability, so the formula slots are
fill-in ready and the example names a concrete, checkable problem.
Under the 40-word total cap.
"""

import os

LINE = (
    "Formula: [specific detail] + [costly problem] + [small fix]? "
    "Example: 'Saw 3 broken checkout links - want the 2-minute fix list?'"
)


def main() -> None:
    assert "\n" not in LINE and len(LINE.split()) < 40, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
