import os
import sys
from pathlib import Path

TEXT = "You said I was breaking up. I let you finish. Then I did."

def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")

def main():
    text = TEXT
    assert 1 <= len(text) <= 280
    directory = Path(output_dir())
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)

if __name__ == "__main__":
    main()
