"""Tiny nocturnal confession, filed from just above the baseboard."""

from pathlib import Path

# The culprit narrates; the fridge light is his stage cue.
whine_at = "3:07 a.m."
ambush_spot = "kitchen doorway"
calling_card = "signed my name on your left ankle"

confession = (
    f"{whine_at}, {ambush_spot}: I waited for the fridge light, "
    f"then {calling_card}."
)


def leave_the_note(text: str) -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    # One whine only: a single line, and short enough to fit the contest.
    if "\n" in confession or len(confession) > 100:
        raise ValueError("confession must be one line of at most 100 characters")
    leave_the_note(confession)
