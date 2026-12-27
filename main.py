"""One-line recipe for the perfect pancakes: writes one cookable line
(ratio, leavening, rest, pan heat, flip cue, one trick) to
/output/entry.txt, at most 200 characters."""
import os

RECIPE = ("Whisk 200g flour, 2 tsp baking powder, 1 tbsp sugar, pinch salt "
          "with 250ml milk soured by 1 tsp vinegar, 1 egg, 30g melted "
          "butter; rest 10 min; fry on medium-low till bubbles hold, "
          "flip once only.")


def emit(path):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


def main():
    assert "\n" not in RECIPE and 1 <= len(RECIPE) <= 200, len(RECIPE)
    try:
        os.makedirs("/output", exist_ok=True)
        emit("/output/entry.txt")
        print(f"{len(RECIPE)} chars -> /output/entry.txt")
    except OSError:
        emit("entry.txt")
        print(f"{len(RECIPE)} chars -> entry.txt")


if __name__ == "__main__":
    main()
