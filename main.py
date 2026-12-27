"""Write the smoke detector's one-line restaurant review to the entry file.

The competition gate is exactly one line of 1-180 characters, not only
white space; this entry is 157 characters with no leading or trailing
white space. The output path comes from argv[1] if given, else the
OUTPUT_PATH environment variable, else /output/entry.txt.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Ceiling smoke detector, on duty, 19:40: the duck breasts vanished "
    "into a rolling grey cloud the chef called 'smoked tableside'; "
    "verdict: fine fog, lost duck."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE
    target = Path(
        sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    )
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
