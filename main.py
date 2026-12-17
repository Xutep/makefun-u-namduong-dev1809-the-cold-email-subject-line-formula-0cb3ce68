import os

ENTRY = (
    "Formula: [Name], [result] for [peer] in [time]?\n"
    "Example: Maya, 23% fewer cart drop-offs for Loopwear in 30 days?\n"
)


def main():
    assert len(ENTRY.split()) < 40
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
