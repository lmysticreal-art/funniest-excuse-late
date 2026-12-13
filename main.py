"""One-line excuse for being late (make.fun entry).

Writes a single funny excuse to /output/entry.txt and prints it.
Deterministic: the same line every run.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 a goose stole my left shoe at 7:04, "
    "and I spent 20 minutes negotiating its return with a sandwich."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
