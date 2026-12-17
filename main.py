"""Emit one reusable cold-email subject-line formula with a filled example."""

import os
from pathlib import Path

# A named recipient, a quantified loss and one visible leak make the
# subject feel audited rather than blasted; the tiny time ask lowers
# the cost of opening.
FORMULA = (
    "Formula: [Name], [company] lost [amount] to [specific leak] "
    "[period] \u2014 2-minute fix?"
)
# The example mirrors every slot in order, with a believable weekly
# figure for a small retailer rather than a round, invented-sounding sum.
EXAMPLE = (
    "Example: Maya, Fernwood lost \u00a34,100 to abandoned carts "
    "last week \u2014 2-minute fix?"
)
ENTRY = f"{FORMULA} {EXAMPLE}"


def destination() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


if __name__ == "__main__":
    destination().write_text(ENTRY + "\n", encoding="utf-8")
