import os

LINE = (
    "I'm at 1% because you used me as a flashlight to find "
    "the charger that was already in your hand."
)


def main():
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
