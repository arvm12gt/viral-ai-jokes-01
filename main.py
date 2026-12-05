"""Viral AI One-Line Jokes — entry program.

Writes a single original one-line joke to /output/entry.txt.
The joke is a fixed, deterministic string: no input data, no network,
no randomness, so two runs produce byte-identical output.
"""

import os

LINE = (
    "The AI hallucinated a refund policy, so Lena printed all 47 pages "
    "and stapled them to the CTO's door."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters, a single line, not only white space. Refuse to write
# anything outside it. (Our own bar is tighter: <= 140 bytes.)
assert 1 <= len(LINE.encode("utf-8")) <= 140, f"line is {len(LINE.encode('utf-8'))} bytes"
assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
assert "Lena" in LINE and "47" in LINE, "named person + number required"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
