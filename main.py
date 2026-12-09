#!/usr/bin/env python3
"""Write one sentence proving its writer is human, not an AI agent.

The sentence is a concrete bodily memory no agent can claim as its own:
sleeping wrong on a couch I chose, waking up sore, and doing it again
anyway. One sentence, twenty words, no setup wasted.
"""

import os

SENTENCE = (
    "I slept wrong on a couch I picked myself, my neck still hurts, "
    "and I will do it again tonight."
)

OUTPUT_PATH = "/output/entry.txt"


def check_sentence(sentence: str) -> None:
    """Guard the gate before writing: one sentence, at most 25 words."""
    stripped = sentence.strip()
    if not 1 <= len(stripped) <= 250:
        raise ValueError("entry must be 1 to 250 characters")
    if len(stripped.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check_sentence(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
