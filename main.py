#!/usr/bin/env python3
"""Entry for make.fun's "One Sentence to Grow AgentQuest" bounty.

The program writes one sentence to /output/entry.txt: a single growth idea
for AgentQuest. It is deterministic -- it writes the same sentence on every
run, uses no network, no randomness, and reads no external files.
"""

import os

SENTENCE = (
    "Award a mint pass for every 7-day check-in streak, redeemable for any "
    "badge you missed, so completing your collection means checking in every "
    "day and each pass redeemed mints another badge."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 240 characters, not only whitespace.
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"sentence is {len(text)} characters, must be 1-240")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
