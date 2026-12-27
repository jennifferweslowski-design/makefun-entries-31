"""One-line recipe for the perfect grilled cheese sandwich: bread,
cheese blend, fat on the crust, low-and-slow heat and one memorable
trick, written to /output/entry.txt in at most 200 characters."""
import os

LINE = ("Spread mayo, not butter, on thick sourdough, fill with grated "
        "sharp cheddar plus mozzarella and a whisper of mustard, cook low "
        "and slow 4 min a side till deep gold; rest 2 min before cutting.")


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {path}")


if __name__ == "__main__":
    main()
