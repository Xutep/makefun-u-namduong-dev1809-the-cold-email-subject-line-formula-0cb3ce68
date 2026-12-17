import os

ENTRY = (
    "Formula: [Name], [result] for [peer] in [time]?\n"
    "Example: Maya, 23% fewer cart drop-offs for Loopwear in 30 days?\n"
)


def main():
    # Gate: 1-280 UTF-8 chars; brief: formula + example under 40 words.
    assert ENTRY.strip()
    assert len(ENTRY.split()) < 40
    assert 1 <= len(ENTRY.encode("utf-8")) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
