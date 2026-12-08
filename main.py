"""Office joke entry: write the line to /output/entry.txt for the judge."""

import os

LINE = "The office printer only jams when the document is urgent — it is not broken, it is management's most loyal employee."
LIMIT = 199


def entry_text():
    line = LINE.strip()
    assert 1 <= len(line) <= LIMIT
    return line


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(entry_text())


def main():
    try:
        write_entry()
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as out:
            out.write(entry_text())


if __name__ == "__main__":
    main()
