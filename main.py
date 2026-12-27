"""One line you say to your alarm clock: writes the line to
/output/entry.txt (one line, at most 160 characters)."""
import os

LINE = ("Five more minutes - I said it at 6:10, 6:20 and 6:30, but this "
        "time my pillow hired a lawyer, is suing for custody of me, and "
        "it is winning.")


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 160, len(LINE)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        path = out
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {path}")


if __name__ == "__main__":
    main()
