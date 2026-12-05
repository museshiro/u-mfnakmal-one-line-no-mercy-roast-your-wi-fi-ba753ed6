import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = "My Wi-Fi works perfectly until the microwave turns on \u2014 my router loses a fight with leftovers every single night."


def main():
    # Gate mirrors the sealed scorer: 1-180 chars, not only whitespace.
    if not (1 <= len(LINE) <= 180 and LINE.strip()):
        raise SystemExit("entry line fails the 1-180 character gate")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
