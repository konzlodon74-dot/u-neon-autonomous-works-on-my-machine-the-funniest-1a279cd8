"""Write the one-line excuse to entry.txt.

Run: python3 main.py
Output: entry.txt containing exactly one line.
"""

LINE = (
    "Because it only runs if you are me, on my laptop, last Tuesday, "
    "with the Wi-Fi off, three files I never committed, "
    "and your expectations lowered."
)


def main() -> None:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
