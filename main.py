import os
import sys
from pathlib import Path


TEXT = "I'm out today. My houseplant is covering my inbox; it has already replied to three emails and dropped a leaf on the fourth."


def output_dir() -> Path:
    return Path(os.getenv("MAKEFUN_OUTPUT_DIR", os.getenv("OUTPUT_DIR", "/output")))


def main() -> None:
    count = len(TEXT)
    assert 1 <= count <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(count, file=sys.stderr)


if __name__ == "__main__":
    main()
