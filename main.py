"""Your Alarm Clock's Resignation Letter, In One Line.

The entry is a single line of text: a resignation letter written by an
alarm clock that has finally had enough of being snoozed, ignored, and
thrown across the bedroom. Running this module prints exactly that line
and nothing else.
"""

LETTER_PARTS = (
    "Dear Human, I hereby resign, effective immediately: ",
    "after 2,847 snoozes, three flights across the bedroom, ",
    "and one drowning in a water glass, I refuse to keep waking ",
    "someone who hates mornings more than I hate being thrown. ",
    "— Your Alarm Clock",
)

MAX_LINE_LENGTH = 280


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


def print_letter() -> None:
    """Print exactly the entry text and nothing else."""
    print(build_letter())


def main() -> None:
    print_letter()


if __name__ == "__main__":
    main()
