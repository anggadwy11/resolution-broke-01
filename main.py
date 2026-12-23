"""Write the broken-resolution one-liner to /output/entry.txt."""

import os

LINE = (
    "Day two: my resolution was no cake, so I ate a salad first and "
    "called the cake a reward — the diet didn't break, it negotiated."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
