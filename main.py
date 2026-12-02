import os

ENTRY = "You have missed this left turn four times, so I am clocking out here. Your instincts drive now."


def main():
    path = os.environ.get("MAKEFUN_OUTPUT_PATH") or "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
