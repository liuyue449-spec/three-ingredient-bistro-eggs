"""Entry program: emit one 3-ingredient recipe line (at most 160 chars).

The dish uses exactly three ingredients -- eggs, salted butter and
Parmesan. The elevating trick is browning the butter to nut-brown,
cooking the eggs low and slow into glossy ribbons, and folding the
cheese in off the heat so it melts silkily instead of splitting.
"""

import os
from pathlib import Path

# Three ingredients, exact amounts, one technique, one result.
RECIPE_LINE = (
    "Whisk 3 eggs smooth, pour into 45g foaming nut-brown salted "
    "butter, stir low 90s to glossy ribbons, fold in 25g Parmesan off "
    "heat: bistro-silk, nutty, rich."
)

MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def check_line(line: str) -> str:
    """Return the line unchanged if it satisfies the gate, else raise."""
    if not line.strip():
        raise ValueError("recipe line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("recipe must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"recipe is {len(line)} chars, over {MAX_CHARS}")
    return line


def output_path() -> Path:
    """Where the harness expects the entry; overridable for local runs."""
    return Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT))


def write_entry() -> Path:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(check_line(RECIPE_LINE), encoding="utf-8")
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {len(RECIPE_LINE)} chars to {written}")
