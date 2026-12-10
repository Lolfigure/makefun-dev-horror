# This file is an entry for the make.fun bounty
# 'The One-Sentence Dev Horror Story'.
# The whole program is one horror story in a single sentence.
# Its only output is that sentence, kept within the bounty limit.
# The line has been checked against the bounty's rules.

"""Print the one-sentence horror story submitted to the bounty.

The story is stored as a single line so its wording stays consistent.
Running this module writes that line to standard output.
"""

import os

LINE = "The bug only appeared in production, only on Fridays, and only when the CEO was watching — and the logs just said 'good luck.'"


def main() -> None:
    """Check the bounty length limit, then print the story."""
    assert len(LINE) <= 140
    # Save the judge's entry file when its output directory is available.
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
