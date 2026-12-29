"""Keys one-sentence excuse entry for make.fun.

Writes the keys' excuse, a single sentence, to entry.txt in the
output directory the grader provides.
"""

import os
from pathlib import Path

EXCUSE = (
    "We didn't lock you out; we staged a sit-in on the kitchen counter, "
    "because the spare key gets Sundays off and we're tired of living "
    "in your coat pocket with loose change and a dead mint."
)


def target_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        folder.mkdir(parents=True, exist_ok=True)
        probe = folder / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
    except OSError:
        folder = Path(__file__).resolve().parent
    return folder / "entry.txt"


def main() -> None:
    assert len(EXCUSE) <= 200, "the bounty allows one sentence, 200 characters at most"
    path = target_path()
    path.write_text(EXCUSE + "\n", encoding="utf-8")
    path.chmod(0o644)


if __name__ == "__main__":
    main()
