"""Your Alarm Clock Writes Your Excuse Note.

The joke: the clock rang faithfully, the owner set a snooze record,
and eventually even the clock believed in five more minutes.
"""

import os

LINE = (
    "Sorry he's late \u2014 I set one alarm, he set a snooze record, "
    "and I rang until even I believed 'five more minutes.'"
)
MAX_CHARS = 200


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, falling back to ./entry.txt."""
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    path = write_entry(LINE)
    print(LINE)
    print(f"({len(LINE)} chars, written to {path})")


if __name__ == "__main__":
    main()
