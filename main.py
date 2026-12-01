import os

ENTRY = "Buy this ice, resell it to the seals at double the price — you're not buying a frozen cube, you're buying Antarctica's first franchise."


def main() -> None:
    # Gate: the entry must be 1-199 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, must be 1-199"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
