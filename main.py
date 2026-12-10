from os import chmod, makedirs

PARTS = [
    "Tomorrow SOL prints $64.25: the $58.88 low held twice, ",
    "dip-buyers reload, shorts above $62.40 cover into them, ",
    "and the squeeze writes the close.",
]

TEXT = "".join(PARTS)

OUT = "/output/entry.txt"

MAX_LEN = 160


def build():
    assert 1 <= len(TEXT) <= MAX_LEN
    assert TEXT == TEXT.strip()
    assert TEXT.endswith("close.")
    assert TEXT == (
        "Tomorrow SOL prints $64.25: the $58.88 low held twice, "
        "dip-buyers reload, shorts above $62.40 cover into them, "
        "and the squeeze writes the close."
    )
    return TEXT


def run():
    target = build()
    try:
        makedirs("/output", exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as handle:
            handle.write(target)
        chmod(OUT, 0o644)
    except OSError:
        print(target)


if __name__ == "__main__":
    run()
