#!/usr/bin/env python3
# Entry: "Buffered: frozen while life streams around you" — Wi-Fi so slow everything else flows smoothly past it
"""One word for our Wi-Fi speed right now — buffering, of course."""

import pathlib

OUTPUT_DIR = pathlib.Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    # One word: the Wi-Fi speed. Followed by a punchy note. All in one line.
    text = "Buffered: frozen while life streams around you"
    assert 1 <= len(text.encode("utf-8")) <= 180
    OUTPUT_FILE.write_text(text, encoding="utf-8")
    print(f"entry.txt written: {len(text)} chars -> {text!r}")


if __name__ == "__main__":
    main()
