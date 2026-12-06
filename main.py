"""Write a deterministic, single-line competition entry."""

import os
from pathlib import Path

ENTRY = "The checks are green; I moved 'the app works' from acceptance criteria to my personal development plan."


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
