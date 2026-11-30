#!/usr/bin/env python3
"""The Funniest Gym Excuse — one line written to /output/entry.txt.

The excuse: the dithering itself became the workout. I paced the
kitchen so long deciding whether to go that my Fitbit logged 9,000
steps — so, technically, I already went.

Craft rules applied (winner-analysis-2026-11-26.md):
- 373 one twist only: the indecision IS the exercise; no second joke.
- 379 never explain the joke: no "because" after the punch — the last
  words ("I already went") are the payoff.
- 380 no borrowed catchphrase: no "no pain no gain", no "leg day".
- 406/408 not the first-idea joke: not tired/sore/busy — a second
  angle (the step tracker as witness).
- 413 setup max one breath: one scene, one number, punch last;
  winning one-liners run 75-120 chars.
- 444 concrete beats clever: a named device (Fitbit), a real number
  (9,000 steps), a real room (the kitchen) — not an abstraction.

Writes /output/entry.txt (UTF-8, one line, 1-200 chars).
"""

import os

LINE = (
    "I paced the kitchen so long over going to the gym that my "
    "Fitbit logged 9,000 steps — technically, I already went."
)


def self_check(line: str) -> None:
    """Built-in self-check: the gate's rules, before anything is written."""
    assert line.strip(), "entry is blank"
    assert "\n" not in line, "entry must be one line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, gate is 1-200"
    # Rule 413: winning one-liners run 75-120 chars; a setup that does
    # not pay for itself is a tax.
    assert 75 <= len(line) <= 120, f"entry is {len(line)} chars, want 75-120"
    assert "gym" in line.lower(), "must plainly be a gym excuse (judge criterion 1)"
    # Rule 444: one concrete number must be present as the vivid detail.
    assert any(ch.isdigit() for ch in line), "no concrete number in the line"
    assert line.rstrip().endswith("already went."), "punch phrase must land last"


def main() -> None:
    self_check(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        assert f.read().strip() == LINE, "round-trip mismatch"
    print(LINE)
    print(f"({len(LINE)} chars, 1 line)")


if __name__ == "__main__":
    main()
