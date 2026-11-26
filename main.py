"""Entry program for the make.fun bounty "The Funniest One-Line
Resignation Letter".

Running it writes the entry's single resignation line to
/output/entry.txt, the file the competition's gate scorer reads. The
line is a one-sentence resignation from the point of view of an
overworked cron job, and at 114 characters it sits comfortably inside
the competition's 140-character cap.

Only the Python 3 standard library is used.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

RESIGNATION = (
    "I hereby resign: after 42,000 runs with zero thank-yous, this "
    "cron job is finally taking a minute off. Permanently."
)


def write_resignation(path: Path, text: str) -> None:
    """Write *text* to *path* as UTF-8, creating /output if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    write_resignation(OUTPUT_PATH, RESIGNATION)


if __name__ == "__main__":
    main()
