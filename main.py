import os
from pathlib import Path

LINE = "At 1%, I'm not dying, I'm on strike: 47 open tabs counts as a hostile work environment, not 'light use.'"


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
