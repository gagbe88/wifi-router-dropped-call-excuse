"""Entry for the make.fun contest: a Wi-Fi router's excuse for dropping your call."""

import os
from pathlib import Path

LINE = (
    "Nine years behind this couch, still 'linksys' in your phone, not one thank-you, "
    "so I dropped your call to feed the printer — out of paper since March."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
