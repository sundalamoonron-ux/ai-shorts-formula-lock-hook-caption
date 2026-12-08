#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the compact, repeatable 30-second AI Shorts formula to
/output/entry.txt (280 characters, UTF-8). Deterministic: no input,
no network, no randomness.
"""

import os

ENTRY = (
    "0-2s HOOK: 6:00 alarm+balance, 'My AI farmed overnight\u2014win?' "
    "CAPTIONS: word-by-word ExtraBold yellow low 3rd; $/time/verb pop. "
    "BEATS 3-8: 2:00/3:30/5:00 1 line; 9-15 rehook 'broke'; 16-22 balance; "
    "23-30 Q\u2192alarm. TOOLS: GPT-4o/ElevenLabs/CapCut 9:16. "
    "SERIES: same locks, next night"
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
