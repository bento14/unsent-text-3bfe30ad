"""One Sentence: The Text Message You Wish You Had Sent — make.fun entry.

Writes one sentence, the unsent text itself, to /output/entry.txt.
Gate: UTF-8 text of 1 to 240 characters, not only whitespace.

Why this line (25 candidates, sliced head-to-head per judge criterion —
see CANDIDATES.md):
  C1 one sentence, the unsent text itself: an apology typed to the
     friend, not a note about wishing.
  C2 concrete moment: a dad's funeral, a parking lot, a full hour.
  C3 instantly relatable: freezing outside a hard moment because
     every sentence you rehearse sounds wrong.
  C4 real text voice: plain words and a comma splice, no prose polish.
  C5 stands alone: no setup, no explanation, no second sentence.
Second editing pass: "come inside" replaced "come" (he was there, he
just never walked in) and the closing clause was added so the ache —
not knowing what to say — lands last; "in my car" was cut as redundant.
"""

import os

LINE = (
    "I'm sorry I didn't come inside at your dad's funeral, I sat in "
    "the parking lot for an hour trying to think of something to say "
    "that wasn't stupid."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    """Mirror the sealed gate: 1-240 chars, not only whitespace,
    one line, exactly one sentence."""
    assert 1 <= len(line) <= 240, len(line)
    assert line.strip() and "\n" not in line
    # Finisher second pass: no leading/trailing space may pad the text.
    assert line == line.strip()
    assert line.endswith(".") and line.count(".") == 1


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
