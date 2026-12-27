"""Typing dots, then nothing: one line (at most 140 characters) with
the funniest thought at that moment plus one believable personal
detail, written to /output/entry.txt."""
import os

LINE = ("Dots for a full minute, then nothing: I reheated my coffee "
        "twice for a message that chickened out at the finish line.")


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 140, len(LINE)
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
