"""One-line excuse entry (190/200 chars): writes the line to /output/entry.txt.

Anchors: one seeded user, October feature flag, Jakarta clock locally;
2:47 a.m., 40,000 strangers and the CFO watching in production.
"""

import os

LINE = (
    "Localhost trusted me: one seeded user, an October feature flag, "
    "and a clock set to Jakarta; production at 2:47 a.m. had 40,000 "
    "strangers, no flag, and our CFO watching checkout spin forever."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
