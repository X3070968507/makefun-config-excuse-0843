#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt and print it.

Drafting notes (economy pass):
  Draft 1: "I added a 400-line configuration file because hello world
            needed emotional support and enterprise-grade reassurance."
            -> too explanatory; the joke arrives late and twice.
  Draft 2: "Hello world needed emotional support YAML, so I gave it
            a 400-line config file."
            -> sharper, but the punchline is buried mid-sentence.
  Final:   move the punchline to the end after a colon, cut every
            word that does not set up "400-line config file" or
            land "emotional support YAML".
"""

import os

LINE = "I gave hello world a 400-line config file: emotional support YAML."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
