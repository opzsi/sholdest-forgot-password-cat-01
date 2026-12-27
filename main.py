"""One-line excuse for the make.fun forgotten-password bounty.

Writes the exact entry to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I changed it after my cat walked on the keyboard, "
    "and now even the cat is locked out of the account."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 140:
        raise ValueError(f"entry must be 1 to 140 characters, got {len(EXCUSE)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    staging = output_dir / ".entry.txt.tmp"
    staging.write_text(EXCUSE, encoding="utf-8")
    staging.replace(target)
    print(EXCUSE)


if __name__ == "__main__":
    main()
