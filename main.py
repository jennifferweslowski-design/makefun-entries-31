"""Your umbrella broke in the rain: one sentence, its funniest excuse,
written to /output/entry.txt (1-200 characters, a single sentence)."""
import os

SENTENCE = ("I survived a hundred drizzles on pure professionalism, but "
            "one gust hit me sideways, I panicked and tried to become a "
            "parachute, and nobody trains me for that in umbrella school.")


def main():
    assert "\n" not in SENTENCE and 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(f"{len(SENTENCE)} chars -> {path}")


if __name__ == "__main__":
    main()
