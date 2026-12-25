"""Toaster excuse one line, 124 of 160 characters (make.fun entry)."""

import os

ENTRY = "I panicked, okay? The sourdough got stuck halfway and you came at me with a fork. A metal one. While I was still plugged in."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
