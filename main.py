"""One-sentence excuse, spoken by the keys themselves."""

import os
from pathlib import Path

EXCUSE = (
    "In our defense, we're chained to a bottle opener and three loyalty "
    "cards, not a brain — we saw the couch, felt the radiator, and "
    "decided we live here now."
)


def output_path() -> Path:
    # The harness reads /output/entry.txt; fall back to a local file so the
    # program also runs cleanly outside the sandbox.
    root = Path("/output")
    if root.is_dir() and os.access(root, os.W_OK):
        return root / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, "excuse must fit the 200-character gate"
    assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1, "one sentence only"
    assert "\n" not in EXCUSE, "single line"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
