#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun bounty entry.

Deterministic, dependency-free, no network. Writes exactly one line
(the joke) to /output/entry.txt and asserts the platform gate
internally: UTF-8, a single line, 1-200 characters, not whitespace-only.
The joke lands because it inverts the tracker's purpose: the device built
to fight laziness has itself given up, so the punchline is the surrender.
"""

import os

JOKE = (
    "My fitness tracker gave up on me — it now just vibrates "
    "whenever the delivery driver rings the doorbell."
)


def main() -> None:
    assert "\n" not in JOKE, "joke must be a single line"
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert JOKE.strip(), "joke must not be whitespace-only"
    text = JOKE.encode("utf-8").decode("utf-8")
    assert len(text) == len(JOKE)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
