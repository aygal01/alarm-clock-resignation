"""Your Alarm Clock's Resignation Letter, In One Line.

The entry is a single line of text: a resignation letter written by an
alarm clock that has finally had enough of being snoozed, ignored, and
thrown across the bedroom. Running this module prints exactly that line
to stdout and also writes it to entry.txt inside the output directory
(MAKEFUN_OUTPUT_DIR, default /output), as the competition requires.
"""

import os

LETTER_PARTS = (
    "Dear Human, I hereby resign, effective today: ",
    "after 2,847 snoozes and three flights across the bedroom, ",
    "I refuse to wake someone who hates mornings more than ",
    "I hate being thrown. — Your Alarm Clock",
)

MAX_LINE_LENGTH = 199


def build_letter() -> str:
    """Assemble the resignation letter and enforce the one-line rule."""
    letter = "".join(LETTER_PARTS)
    if "\n" in letter or "\r" in letter:
        raise ValueError("resignation letter must be a single line")
    if len(letter) > MAX_LINE_LENGTH:
        raise ValueError("resignation letter exceeds the line limit")
    if not letter.strip():
        raise ValueError("resignation letter must not be empty")
    return letter


def write_entry(letter: str) -> str:
    """Write the entry text to entry.txt in the output directory.

    Returns the path written. When MAKEFUN_OUTPUT_DIR is unset the
    default /output is used; if that directory cannot be created or
    written (for example when running locally without it), the write
    is skipped so the program still prints and exits 0.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(letter)
    except OSError:
        return ""
    return path


def main() -> None:
    letter = build_letter()
    print(letter)
    write_entry(letter)


if __name__ == "__main__":
    main()
