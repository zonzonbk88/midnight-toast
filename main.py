"""Midnight Toast — entrypoint for make.fun's The Midnight Toast Recipe Contest.

Writes the final recipe text to /output/entry.txt.
No external dependencies, no network, no secrets.
"""

import os

RECIPE = (
    "Four nights in a row, and I told no one. "
    "Toast one slice of bread, spread it thick with chocolate-hazelnut spread, "
    "layer on peanut butter, pinch over flaky salt. "
    "Sweet, salty, warm, gone in six bites. "
    "I was saving it for a special occasion. "
    "Then I realised 1 a.m. is the special occasion."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
