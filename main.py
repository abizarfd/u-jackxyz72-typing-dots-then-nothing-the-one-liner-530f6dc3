"""Typing Dots, Then Nothing: The One-Liner Contest.

Three candidate one-liners are checked locally against the contest gate:
a single line of 1-140 characters about watching someone type and then
stop, carrying one believable personal detail. Each valid candidate is
audited for specificity, reversal, and a short closing beat; the highest
scoring line is written to OUTPUT_PATH, falling back to /output/entry.txt.
"""

import os
import re

CANDIDATES = [
    (
        "Maya ghosted me in 2021; today her dots typed for 47 minutes, "
        "then stopped. Confession received. Now she waits."
    ),
    (
        "Dad typed for nine minutes after my apology, then vanished; "
        "the silence said he read it twice."
    ),
    (
        "My ex typed at 2:13 a.m., stopped, typed again, then nothing; "
        "I slept better than her conscience."
    ),
]

MIN_CHARS = 1
MAX_CHARS = 140
TYPING_SIGNALS = ("typed", "typing", "dots")
STOP_BEATS = ("stopped", "nothing", "vanished", "silence")


def validate(text):
    """Return gate violations for one candidate; an empty list means valid."""
    problems = []
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(f"length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        problems.append("not a single line")
    if not text.strip():
        problems.append("only whitespace")
    if text != text.strip():
        problems.append("leading/trailing whitespace")
    lowered = text.lower()
    if not any(signal in lowered for signal in TYPING_SIGNALS):
        problems.append("no typing signal")
    if not any(beat in lowered for beat in STOP_BEATS):
        problems.append("no stop/nothing beat")
    if not re.search(r"\d", text):
        problems.append("no concrete personal detail")
    return problems


def audit(text):
    """Score a valid candidate on specificity, reversal, and close."""
    lowered = text.lower()
    score = 0
    # A precise duration reads as lived experience, not invention.
    if re.search(r"\b\d+\s+(minutes|years)\b", lowered):
        score += 3
    # A dated history gives the dots a past to answer for.
    if re.search(r"\b(19|20)\d\d\b", text):
        score += 2
    # Naming the dots themselves is the contest image.
    if "dots" in lowered:
        score += 3
    # The silence is interpreted, not merely reported.
    if any(word in lowered for word in ("confession", "silence said", "conscience")):
        score += 2
    # A short final sentence lands like a door closing.
    last_sentence = text.rstrip(".").rsplit(". ", 1)[-1]
    if len(last_sentence.split()) <= 4:
        score += 2
    # The fuller 90-135 band uses the allowance without crowding it.
    if 90 <= len(text) <= 135:
        score += 2
    return score


def choose(candidates):
    """Pick the highest-scoring valid candidate; earliest wins ties."""
    valid = [text for text in candidates if not validate(text)]
    if not valid:
        raise ValueError("no candidate passes the contest gate")
    return max(valid, key=audit)


def main():
    line = choose(CANDIDATES)
    problems = validate(line)
    if problems:
        raise ValueError(f"chosen line invalid: {problems}")
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
