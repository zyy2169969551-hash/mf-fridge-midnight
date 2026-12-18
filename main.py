import os

LINE = "I opened the fridge at midnight for water and somehow left with cheese, three olives, and a new life philosophy: tomorrow's me can deal with it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
