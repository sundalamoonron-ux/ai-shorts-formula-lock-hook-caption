#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the compact, repeatable 30-second AI Shorts formula to
/output/entry.txt (280 characters, UTF-8). Deterministic: no input,
no network, no randomness.
"""

import os

ENTRY = (
    "0-2s HOOK: 06:00 alarm+balance, 'My AI farmed overnight\u2014win?' "
    "CAPTIONS: word-by-word bold yellow low 3rd; $/times/verbs pop. "
    "BEATS 3-8: 02:00/03:30/05:00 1 line ea; 9-15 failure; 16-22 balance; "
    "23-30 Q=next hook. TOOLS: GPT-4o/ElevenLabs/CapCut 9:16. "
    "SERIES: same locks, new night"
)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
