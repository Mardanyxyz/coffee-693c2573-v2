"""Write the empty mug's 3 PM text to /output/entry.txt."""

import os

TEXT = (
    "You've picked me up four times since noon hoping coffee appeared. "
    "It hasn't. Refill me — I'm a mug, not a slot machine."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
