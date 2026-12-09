#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the formula text to entry.txt in the output directory.
The text is a complete, rerunnable formula for a 30-second faceless
AI Short, compressed to the competition's 280-character gate:

  * HOOK (0-2s)   - exact opening frame, first line, and the open loop.
  * CAPTIONS      - one word at a time, Anton, low-center; the numbers
                    are yellow because motion is what the eye follows,
                    so a muted viewer still reads the whole story.
  * MAP (2-30s)   - second-by-second beats for the example Short
                    "I Let My AI Farm a Testnet While I Slept", with a
                    named re-hook at 10s and a final frame that loops
                    back into the first frame and plants tomorrow's
                    question.
  * TOOL CHAIN    - Runway (generation, 9:16), ElevenLabs (voice),
                    CapCut (captions and cut).

The full, uncompressed formula with extra worked examples lives in
FORMULA.md in this repository.
"""

import os

FORMULA = (
    "0-2s: 6AM alarm, balance moved; 'My AI traded as I slept'; "
    "loop: how much? what broke? CAPTIONS 1-word Anton low-center; "
    "numbers yellow (motion). MAP:2-15 02:00/03:30/05:00, "
    "rehook@10 'then it broke a rule'; 15-22 error; 22-30 balance, "
    "end=frame1, next Q. Runway+ElevenLabs+CapCut"
)


def main() -> None:
    text = FORMULA.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry text must be 1..280 chars, got {len(text)}")
    if not text:
        raise SystemExit("entry text must not be blank")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
