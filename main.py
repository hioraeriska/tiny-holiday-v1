import os
from pathlib import Path

HOLIDAY = (
    "Extra Chair for Almost-You Day: set one empty chair at lunch for "
    "the you who nearly quit; serve her first, then sit down proud."
)


def main() -> None:
    assert 1 <= len(HOLIDAY) <= 140, "holiday must fit the 140-character gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(HOLIDAY, encoding="utf-8")


if __name__ == "__main__":
    main()
