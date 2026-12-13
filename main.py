"""The line to a boss that was typed, stared at, and deleted.

I wrote this entry for the make.fun bounty asking for one
line, at most 200 characters, that you would say to your
boss if there were no consequences. The brief is blunt
about what wins: name the exact moment, because one true
detail beats a generic 'my boss is annoying' every time.

My moment is the renamed deck. Everyone who has made slides
knows the file called final_v7_REAL, and everyone knows the
2 a.m. version of it — the one that comes back in the
all-hands with somebody else's name on the title slide.

So the line is addressed to that boss, in that moment. It
does not complain about meetings or workload in general; it
accuses one specific act, the quiet renaming, and then
translates the theft into the corporate word that laundered
it the next morning: 'alignment', said out loud to everyone.

Keeping it to a single sentence matters. A rant would sound
like a resignation letter, but one composed, specific line
sounds like the message that sat in the draft box for an
hour — which is exactly the message this bounty is about.

A final pass kept 'stealing slides in the dark' over softer
wording, because the renaming happened quietly, at night,
and the line should say so plainly instead of hiding behind
the same corporate softness it is accusing the boss of.
"""

from pathlib import Path

ENTRY = (
    "When you renamed my deck final_v7_REAL at 2 a.m. and presented it as yours, "
    "I learned leadership means stealing slides in the dark and calling the theft "
    "'alignment' in the all-hands."
)


def names_the_exact_moment(line: str) -> bool:
    """Confirm the line names the specific moment it answers.

    The brief rewards specificity over generic work jokes,
    so this helper requires the renamed file and the 2 a.m.
    hour to both appear, anchoring the accusation in one
    real, recognisable night of slide theft.
    """
    lowered = line.lower()
    return "final_v7_real" in lowered and "2 a.m." in lowered


def calls_out_the_renaming(line: str) -> bool:
    """Confirm the boss's act itself is named, not implied.

    The line only lands if the renaming and the presenting
    are stated outright, so this helper requires both verbs
    of the theft to appear in the single sentence.
    """
    lowered = line.lower()
    return "renamed my deck" in lowered and "presented it as yours" in lowered


def lands_the_alignment_punch(line: str) -> bool:
    """Confirm the corporate laundering word closes the line.

    The joke's sting is the all-hands word 'alignment' used
    to bless the theft, so this helper requires the sentence
    to end on that meeting, with the word quoted.
    """
    return line.rstrip().endswith("'alignment' in the all-hands.")


def fits_the_never_send_budget(line: str) -> bool:
    """Check the line stays within 200 characters, one line.

    The unsent message must fit the bounty's cap, so this
    helper rejects line breaks and any draft that runs
    past two hundred characters of composed accusation.
    """
    stripped = line.strip()
    return "\n" not in stripped and 1 <= len(stripped) <= 200


# Signature helper: tags the unsent line by its own shape.
def unsent_line_signature(line: str = ENTRY) -> str:
    """Build a short signature string from the line's shape.

    The signature counts what a deleted draft cannot hide:
    its character total, its word total and whether the
    renamed file is named, then stamps them into a tag
    that belongs to this one unsent message alone.
    """
    char_count = len(line)
    word_count = len(line.split())
    anchored = names_the_exact_moment(line)
    return f"unsent-{char_count}c-{word_count}w-moment{int(anchored)}"


def main() -> None:
    assert names_the_exact_moment(ENTRY), "the exact moment must be named"
    assert calls_out_the_renaming(ENTRY), "the renaming act must be stated"
    assert lands_the_alignment_punch(line=ENTRY), "the alignment punch must close the line"
    assert fits_the_never_send_budget(ENTRY), "the line must fit 200 characters on one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
