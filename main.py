"""The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun entry.

Writes one line (1-280 characters) to /output/entry.txt: the funniest
excuse for replying "k" to a three-paragraph heartfelt message.

The line maps the three paragraphs onto a three-act physical collapse:
paragraph one read standing, paragraph two sitting, paragraph three flat
on the kitchen floor at 2 a.m. — and the reply, k, is upgraded by the
situation itself: from down there, one letter counts as a full sentence.
The form mirrors the premise (one beat per paragraph), the details are
concrete and vivid (kitchen floor, 2 a.m.), and the last clause lands as
the punchline, reframing k from inadequate to sufficient. It avoids the
crowded angles in the field (cat/dog on the keyboard, phone autocorrect
or AI summary, 1% battery, "my thumb filed it under k") and needs no
setup to parse.
"""

from pathlib import Path

EXCUSE = (
    "I read paragraph one standing, paragraph two sitting, and paragraph "
    "three lying on the kitchen floor at 2 a.m. — from down there, k "
    "counts as a full sentence."
)


def main() -> None:
    # Gate: 1-280 characters, a single non-blank line of UTF-8 text.
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    assert "\n" not in EXCUSE and EXCUSE.strip(), "must be one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")
    print(f"Wrote {len(EXCUSE)} characters to {out}")


if __name__ == "__main__":
    main()
