"""One line of comedy about Wi-Fi passwords."""

import os
from pathlib import Path

JOKE = (
    "The sticky note under our router has outlived three routers, "
    "two apartments, and everyone who promised they'd just memorize it."
)


def main() -> None:
    # The scorer points MAKEFUN_OUTPUT_DIR at its output folder.
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
