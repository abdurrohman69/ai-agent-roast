"""Write the one-line roast to /output/entry.txt."""

import os

LINE = "Your 'autonomous' AI agent didn't replace you \u2014 it promoted you to its unpaid babysitter, on call around the clock to approve its every move."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
