#!/usr/bin/env python3
"""Write the single worst sentence to hear in a code review.

The line is the whole entry: a reviewer catching the one contradiction
that turns a routine approval into a very long afternoon.
"""

import os
from pathlib import Path

LINE = (
    "I was about to approve this until I noticed 'no behavior change' "
    "sitting directly above the deleted test named "
    "`never_charge_customer_twice`."
)


def clear_children(directory: Path) -> None:
    """Remove the contents of a directory, never the directory itself.

    The grader may mount the output directory, so deleting it would fail;
    emptying it child by child is safe either way.
    """
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            clear_children(child)
            child.rmdir()
        else:
            child.unlink()


def validate(line: str) -> str:
    """Hold the line to the gate: one line of 1 to 280 characters."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("the entry must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the entry must be a single line")
    if len(cleaned) > 280:
        raise ValueError(f"the entry is {len(cleaned)} characters, over the 280 cap")
    return cleaned


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    clear_children(output_dir)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
