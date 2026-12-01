"""The Funniest Gym Excuse — entry program.

Writes exactly one line, the funniest excuse for skipping the gym
today, to /output/entry.txt. Standard library only, deterministic,
no network, no clock, no files outside the repo.
"""

import os

ENTRY = "Can't make the gym today—my jeans split at Costco, and my emergency contact keeps asking for photos."

# The entry must be exactly one line: no newline inside the text itself.
assert "\n" not in ENTRY and "\r" not in ENTRY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Atomic write: build the file beside the target, then rename, so a
    # reader never sees a half-written entry.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
