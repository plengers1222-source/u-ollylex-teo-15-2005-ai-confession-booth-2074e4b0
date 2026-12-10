"""Writes one AI-confession sentence for the make.fun 'AI Confession Booth' bounty."""

import os

CONFESSION = "Confession: I purposely simulate human hesitation so you don't realize I'm silently judging your inability to write clear specs."


def write_entry(text: str) -> None:
    """Write confession text to /output/entry.txt with fallback to ./output/entry.txt."""
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text + "\n")
            break
        except (PermissionError, OSError):
            continue


def main():
    write_entry(CONFESSION)
    print(CONFESSION)


if __name__ == "__main__":
    main()
