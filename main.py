#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes one sharp one-sentence BTC call for tomorrow to /output/entry.txt.
No network, no secrets, no randomness: the same call on every run.
"""

import os

CALL = (
    "Bitcoin fades to $45,000 tomorrow as the Fed's December 9 25bp hike "
    "lands with hawkish 2027 dots that drain risk appetite, and a daily "
    "close above $48,700 kills this call."
)


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= 400, "call must be 1-400 characters"
    assert text.count(".") == 1, "call must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)
    print(text)


if __name__ == "__main__":
    main()
