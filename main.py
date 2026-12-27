"""Hired by an AI Boss - make.fun entry."""

import os

ENTRY = "I bring the one skill you can't patch in: knowing which of your confident answers is wrong."


# Length check: one-liner stays under 140 characters.
assert len(ENTRY) < 140


def main():
    print(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
