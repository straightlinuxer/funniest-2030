"""make.fun bounty entry: the funniest 2030 prediction, in one line."""

from pathlib import Path

LINE = (
    "In 2030, my robot vacuum will have mapped every corner of the house "
    "— except wherever the Lego is."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
