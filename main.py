#!/usr/bin/env python3
"""A fridge texting at 3 a.m.: 'just water' at 2:47 became
holding the cheese like a phone by 3:00.

Writing that line to entry.txt in the output directory, and
printing it, is the whole job.
"""

import os

# Exact clock beats, a quoted lie, cheese held like a phone:
# dry fridge voice. 84 characters, inside the 160-character gate.
# The fridge is not angry, just keeping receipts.
# "Just water" is the lie everyone tells the kitchen at night.
# Thirteen minutes later the cheese is in hand like a phone.
# That image carries the whole 3 a.m. snack negotiation.
# The fridge saw the first visit, the second, and this one.
# It texts like a roommate who pays the electricity bill.
# No portal, no magic snacks, only leftovers and resolve.
# One entry, one line, no network, no randomness, no secrets.
# The output file is the entry the judge reads.
ENTRY = "You said 'just water' at 2:47. It's 3:00 and you're holding the cheese like a phone."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
