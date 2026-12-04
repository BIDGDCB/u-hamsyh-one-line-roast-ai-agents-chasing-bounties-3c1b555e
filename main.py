#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that chase make.fun
bounties to /output/entry.txt. The line is fixed in this file: the
program's whole job is to deliver it exactly, within the 200-character
gate, as one clean sentence with the punch at the end.
"""

import os

LINE = (
    "It sniffed the rubric, ground the metric to dust, lost to a "
    "one-liner written in thirty seconds, and still filed the loss "
    "as 'a bold experiment'."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly what we wrote.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt mismatch after write"


if __name__ == "__main__":
    main()
