"""One-line excuse for the make.fun forgotten-password bounty."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I changed it after my cat walked on the keyboard, "
    "and now even the cat is locked out of the account."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
