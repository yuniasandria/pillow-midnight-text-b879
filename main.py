import os

LINE = (
    "You flipped me 14 times tonight looking for the cold side. "
    "It's the same pillow. You're the warm part."
)


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
