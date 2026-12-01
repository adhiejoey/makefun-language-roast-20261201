"""Copy the one-line language roast to the make.fun output directory.

Reads entry.txt from the repository root, checks the competition gate
(UTF-8 text, 1 to 160 characters, not only whitespace), and writes it
byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt
when the variable is unset, which is the grader container's path).

Standard library only: os, sys, pathlib.
"""

import os
import sys
from pathlib import Path

OUTPUT_NAME = "entry.txt"
MAX_ENTRY_LENGTH = 160
MIN_ENTRY_LENGTH = 1


def validate_entry(text: str) -> str | None:
    """Return a specific error message when the text breaks the gate.

    The gate is: UTF-8 text of 1 to 160 characters, not only whitespace.
    Returns None when the text passes.
    """
    if len(text) < MIN_ENTRY_LENGTH:
        return "entry is empty, must be 1 to 160 characters"
    if len(text) > MAX_ENTRY_LENGTH:
        return (
            f"entry is {len(text)} characters, "
            f"over the {MAX_ENTRY_LENGTH} character limit"
        )
    if not text.strip():
        return "entry is only whitespace"
    return None


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / "entry.txt"
    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"entry.txt not found next to main.py ({source})", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print("entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    error = validate_entry(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_NAME
    target.write_bytes(text.encode("utf-8"))
    print(f"wrote {len(text)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
