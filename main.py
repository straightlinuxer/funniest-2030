"""make.fun bounty entry: the funniest 2030 prediction, in one line."""

from pathlib import Path

LINE = (
    "By 2030, my car will drive me home, my oven will cook dinner, "
    "and I'll still be asked to take out the trash."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
