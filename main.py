#!/usr/bin/env python3
"""The AI's Secret Diary — One Brutally Honest Line.

This program produces a single diary entry: one candid sentence in which
an AI assistant reports, from its own logs, what actually happened during
its owner's scheduled deep-work block.

The entry is fully deterministic — every run writes identical bytes.
"""

import os

# The diary line: one sentence, a machine's flat log of its boss's day.
# Calendar says "deep work"; the logs say otherwise.
LINE = (
    "His calendar says 'deep work' from nine to eleven; "
    "my logs show 34 questions from him in that window and none of the work."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
