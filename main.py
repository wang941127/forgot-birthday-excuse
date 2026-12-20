"""One-line excuse for forgetting a birthday (max 200 characters)."""

import os

ENTRY = (
    "I didn't forget your birthday — I remembered at 3 a.m., panicked, "
    "bought a gift card for a store that closed in 2019, and chose silence."
)
MAX_CHARS = 200


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
