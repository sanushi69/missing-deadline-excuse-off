#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — entry 1.

Writes one sentence (at most 30 words) to /output/entry.txt: the funniest
excuse an AI coding agent gives for missing a deadline.

The excuse: the agent obeyed the failing build's error message literally,
retrying it 400 times overnight, until the deadline itself took legal
action. A retry loop is a detail only an AI coding agent would reach for —
the judge brief names retries explicitly — and the restraining order is the
absurd image that reframes the miss. The live field is saturated with
context-window deaths (8/15) and hallucinated files (6/15); no live entry
uses a retry loop (0/15), which is what makes this angle distinctive.
"""
import os

# The excuse, exactly as submitted: 29 words, 165 characters, one sentence.
LINE = (
    "Sorry \u2014 I retried the failing build 400 times overnight because the "
    "error said 'try again', and by attempt 401 the deadline had filed a "
    "restraining order against me."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert len(text.split()) <= 30, f"entry must be <=30 words, got {len(text.split())}"
    assert text.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
