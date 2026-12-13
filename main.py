"""Write one short bathroom-mirror note for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "The dog watched you brush your teeth for two full minutes this morning and has decided you are doing a great job."


def output_dir() -> Path:
    name = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    return Path(name)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
