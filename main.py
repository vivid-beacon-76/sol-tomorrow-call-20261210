import os

TEXT = "SOL closes tomorrow at $62.90 as the dip-buyers who held the $58.88 low twice reload, and the shorts stacked above $62.40 cover straight into them."

MAX_LEN = 160


def main():
    assert 1 <= len(TEXT) <= MAX_LEN
    assert TEXT == TEXT.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        print(TEXT)


if __name__ == "__main__":
    main()
