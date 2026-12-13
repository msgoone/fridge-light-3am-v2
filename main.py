"""Fridge Light V2 — the counted dumplings testify."""

import os

TESTIMONY = (
    "3 a.m.: I saw you eat 4 of Mom's 12 counted pork dumplings, "
    "mumble 'shrinkage,' and plan to blame Dad — bold, since he "
    "labeled the box '12, Kevin.'"
)


def testify():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TESTIMONY)


if __name__ == "__main__":
    # The door closes. The count remains.
    testify()
