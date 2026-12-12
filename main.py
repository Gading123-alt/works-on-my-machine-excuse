"""One-line excuse: why it only ever worked on exactly one laptop."""

import os
from pathlib import Path

# The confession is a single mechanism -- hardcoding -- mirrored three
# times by production: other users for the ID, tomorrow for the date,
# and a double-clicking CFO for the demo answer.
EXCUSE = (
    "It works on my machine because I hardcoded my user ID 4471, today's "
    "date, and the demo answer 42; at 3:07 a.m. production introduced "
    "other users, tomorrow, and a CFO who clicked 'Export' twice."
)

CHAR_LIMIT = 200


def main() -> None:
    assert 1 <= len(EXCUSE) <= CHAR_LIMIT, len(EXCUSE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    assert "\n" not in EXCUSE
    target.write_text(EXCUSE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
