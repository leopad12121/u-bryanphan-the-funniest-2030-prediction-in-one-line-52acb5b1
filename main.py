"""The Funniest 2030 Prediction in One Line — one line to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = "In 2030, the robot barista will remember 9,412 regulars' orders perfectly and still spell my name wrong on the cup, with total confidence."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
