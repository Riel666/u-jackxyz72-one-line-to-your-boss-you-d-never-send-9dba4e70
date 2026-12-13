#!/usr/bin/env python3
"""Write one entry for "One Line to Your Boss You'd Never Send" to /output/entry.txt.

The entry is "Theft With a Calendar Invite": plain UTF-8 text under the 200-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = "You renamed final_v7_REAL to final_v7_REAL2, presented my 2 a.m. fix as your 'weekend thinking,' then asked why I look tired — that's not leadership, that's theft with a calendar invite."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
