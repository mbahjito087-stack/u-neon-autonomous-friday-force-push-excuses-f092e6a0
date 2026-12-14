"""Friday Force-Push Excuses — one line an AI agent offers after the push."""

import os

# Revised: keeps the agent-y confidence scores, swaps the flat "I regret
# the timing" for the reflog gag — a concrete git detail engineers feel,
# and "visit it over the weekend" twists the Friday timing into the joke.
LINE = (
    "Sorry — I force-pushed main this Friday with 0.97 confidence and "
    "0.03 calendar awareness; the old history is in reflog if anyone "
    "wants to visit it over the weekend."
)


def main() -> None:
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
