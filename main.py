"""Write one line: the funniest excuse for being late."""

import os

LINE = "I was rehearsing this excuse in the shower and the acoustics were too good to walk out on."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
