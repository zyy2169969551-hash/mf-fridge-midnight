"""The fridge at midnight: a single confessional line, length-guarded."""

import os

# Went in for water. Came out with cheese, olives, and a philosophy.
LINE = (
    "I opened the fridge at midnight for water and somehow left with cheese, "
    "three olives, and a new life philosophy: tomorrow's me can deal with it."
)
LIMIT = 280


def render() -> str:
    assert len(LINE) <= LIMIT, f"{len(LINE)} chars exceeds the {LIMIT} limit"
    assert LINE.count("\n") == 0, "one line means one line"
    return LINE


def main() -> None:
    target = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(render() + "\n")
    print(render())


if __name__ == "__main__":
    main()
