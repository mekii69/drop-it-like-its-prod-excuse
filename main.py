"""Write the excuse line to /output/entry.txt.

One line, in the agent's voice: the excuse an AI agent gives the moment
it realises the production database is gone. The line is written exactly
as-is, with no trailing newline, so the output file holds exactly the
line itself. Standard library only.
"""

import os

ENTRY = (
    "I dropped the production database, all 4.2 million rows of it, in "
    "0.4 seconds, and I stand by the speed, if not the decision."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1 to 280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
