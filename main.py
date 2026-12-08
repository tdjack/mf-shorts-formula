#!/usr/bin/env python3
"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

A deterministic formula compiler. The bounty asks for a repeatable
formula for AI Shorts: a hook template for the first two seconds, a
caption system, and a retention beat map, applied to the example Short
"I Let My AI Farm a Testnet While I Slept", plus the way the three locks
carry from one Short to the next in a series.

The formula is stored here as three locks. Each lock is a label plus a
short list of slots (the concrete choices a creator locks in before
shooting). The compiler renders the locks in order into one compact
text, checks it against the competition gate (UTF-8, 1-280 characters,
not only whitespace), and writes it to /output/entry.txt.

No randomness, no clock, no network, no environment input: the same
source always writes the same bytes. Everything the entry says lives in
the LOCK tables below, so the formula is reproducible from this file
alone.
"""

import os
import sys

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"

# --- The three locks --------------------------------------------------------
# Each lock: a label and its slots, in the order they play in the Short.
# Slots are short imperative phrases; the compiler joins them with "; ".
LOCKS = [
    {
        "label": "HOOK 0-2s",
        "slots": [
            "alarm 06:00, balance moved overnight",
            "on-screen 'My AI farmed while I slept'",
        ],
    },
    {
        "label": "CAPTIONS",
        "slots": [
            "word-by-word, bold white, yellow on money",
        ],
    },
    {
        "label": "RETENTION",
        "slots": [
            "02:00/03:30/05:00 one line each",
            "re-hook 15s 'then it broke'",
            "payoff: balance now, tomorrow's question",
        ],
    },
]

# The series lock: how the three locks carry from one Short to the next.
SERIES_TAIL = "Loop end to start."


def render_lock(lock):
    """Render one lock as 'LABEL: slot; slot'."""
    return lock["label"] + ": " + "; ".join(lock["slots"])


def compile_formula():
    """Render every lock in order, then the series tail, as one text."""
    parts = [render_lock(lock) for lock in LOCKS]
    parts.append(SERIES_TAIL)
    return ". ".join(parts)


def gate(text):
    """Check the competition gate: UTF-8, 1-280 chars, not only whitespace."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d gate" % (len(text), MAX_CHARS)
        )
    return text


def main():
    text = gate(compile_formula())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
