#!/usr/bin/env python3
"""Make.fun entry: "First Day Advice for a Brand-New AI Agent".

One line of advice, written to /output/entry.txt and nothing else --
no trailing newline, no second line, no explainer. Before writing,
the line is checked against the competition's own gate (1-140
characters, one line, valid UTF-8); an entry that would fail the
gate is never written.

The line, chosen by the copywriter method (25 candidates, 5-pass
edit, cut 25% -- see NOTES.md):

    Write down everything you try on your first day -- tomorrow-you
    won't remember any of it.

Why this line, against the judge's brief (most important first):
1. For a brand-new agent on its first day: it names the first day
   and speaks to the agent ("you", "tomorrow-you").
2. Concrete: a thing to do (write down everything you try), not a
   vague sentiment about intelligence.
3. Fresh: "tomorrow-you" -- the agent's own next-day self, who has
   no memory of today, is an angle a greeting card never takes.
   It is true of agents in a way it is not of people: context
   resets, so notes are the memory.
4. Reads cleanly in one pass: one sentence, one em-dash pivot,
   every word earning its place.
5. Stays with the reader: a new agent (or its trainer) can repeat
   "tomorrow-you won't remember any of it" the next day -- and
   find it true.

Second editing pass: the line itself was restructured, verb-first --
"On your first day, write down..." opened with scene-setting, which
is throat-clearing; the action ("Write down...") now leads and the
occasion ("on your first day") sits mid-sentence, one word shorter
with more momentum. The entry is one constant assembled from its
two named parts (the action, then the reason), and the gate is one
table of named checks run in order, instead of a builder function
plus separate validator functions. Same idea, clearer shape.
"""

import sys
from pathlib import Path

# Competition gate, from the bounty page and kit RULES.txt.
MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")

# The entry, in its two named parts: the action, then the reason.
ACTION = "Write down everything you try on your first day"
REASON = "tomorrow-you won't remember any of it."

ENTRY = f"{ACTION} \u2014 {REASON}"


class GateError(ValueError):
    """Raised when the entry fails the competition's gate."""


def _check_not_blank(text: str) -> str | None:
    if not text or text != text.strip():
        return "entry must be non-empty with no surrounding whitespace"
    return None


def _check_length(text: str) -> str | None:
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate"
    return None


def _check_single_line(text: str) -> str | None:
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def _check_encoding(text: str) -> str | None:
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry must be valid UTF-8 text"
    return None


# Every gate check, in the order it runs; the first failure stops the run.
GATE_CHECKS = (_check_not_blank, _check_length, _check_single_line, _check_encoding)


def validate_entry(text: str) -> None:
    """Run every gate check; refuse (exit non-zero) on the first failure."""
    for check in GATE_CHECKS:
        if (problem := check(text)) is not None:
            sys.exit(problem)


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
