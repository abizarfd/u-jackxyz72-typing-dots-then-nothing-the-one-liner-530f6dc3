"""Typing Dots, Then Nothing: The One-Liner Contest.

Three candidate one-liners are audited locally against the contest gate
(one line, 1-140 characters, about watching someone type then stop, with
one believable personal detail). The strongest candidate is written to
OUTPUT_PATH, falling back to /output/entry.txt.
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


def validate(text):
    """Return a list of gate violations for one candidate (empty = valid)."""
    problems = []
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(f"length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        problems.append("not a single line")
    if not text.strip():
        problems.append("only whitespace")
    if text != text.strip():
        problems.append("leading/trailing whitespace")
    lowered = text.lower()
    if "typed" not in lowered and "typing" not in lowered and "dots" not in lowered:
        problems.append("no typing signal")
    if not any(word in lowered for word in ("stopped", "nothing", "vanished", "silence")):
        problems.append("no stop/nothing beat")
    if not re.search(r"\d", text):
        problems.append("no concrete personal detail")
    return problems


def audit(text):
    """Score a valid candidate: specificity, reversal, and a punchy close."""
    lowered = text.lower()
    score = 0
    # Concrete, believable detail beats vague duration.
    if re.search(r"\b\d+\s+(minutes|years)\b", lowered):
        score += 3
    if re.search(r"\b(19|20)\d\d\b", text):
        score += 2
    # The typing-dots image itself, named outright.
    if "dots" in lowered:
        score += 3
    # A verdict/reversal turn after the dots stop.
    if any(word in lowered for word in ("confession", "silence said", "conscience")):
        score += 2
    # Short final sentence lands harder than a trailing explanation.
    last_sentence = text.rstrip(".").rsplit(". ", 1)[-1]
    if len(last_sentence.split()) <= 4:
        score += 2
    # Prefer the fuller 90-135 character band over a thin line.
    if 90 <= len(text) <= 135:
        score += 2
    return score


def choose(candidates):
    valid = [text for text in candidates if not validate(text)]
    if not valid:
        raise ValueError("no candidate passes the contest gate")
    # Deterministic: highest audit score, earliest candidate breaks ties.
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
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
