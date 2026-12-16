"""A tiny 2 a.m. bank-text joke, printed and saved."""

from pathlib import Path

OPENING_HALF = "My bank texted at 2:14 a.m. to say I have $13.06 left, "
CLOSING_HALF = (
    "which would've been fine to learn at literally any hour "
    "when I could do something about the $15 gym charge coming at 6."
)


def assemble_the_line():
    return OPENING_HALF + CLOSING_HALF


def stash_a_copy(text):
    target_folder = Path("/output")
    try:
        target_folder.mkdir(parents=True, exist_ok=True)
        (target_folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    joke = assemble_the_line()
    print(joke)
    stash_a_copy(joke)
