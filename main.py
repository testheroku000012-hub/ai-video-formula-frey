#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Entry for make.fun bounty u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.
The program writes one compact, repeatable AI-animation formula (999 chars)
to /output/entry.txt. The formula locks one character, one sound and one look
across every scene, and applies itself scene by scene to the published example
story: Milo the Orange Cat and the Rain Lantern.
"""

import os
import sys

ENTRY = """THE MILO FORMULA \u2014 one character, one sound, one look.
CHARACTER: Sheet pasted verbatim every scene: 'Milo, small orange tabby, big green eyes, blue knitted scarf, pink nose.' Seed 424242. Same front-3/4 ref image in every prompt. Check eyes+scarf; regen on drift.
SOUND: One voice per character: Milo = warm soft meow, voice ID M1, same clip. Rain -18dB, piano 72 BPM, SFX on beats. One piano motif, one key.
QUALITY: 9:16, 24fps, Pixar-style 3D, warm light, motion 0.4, no shake, one grade.
TEMPLATE: '[STYLE] [SHEET] [ACTION] [SETTING] [LIGHT] [CAMERA] seed 424242'
WORKFLOW: beats > storyboard > stills > scene 1 > lock-check > scenes 2-3 > voice+SFX+music > grade+export.
TOOLS: Midjourney + Runway Gen-4 + ElevenLabs + CapCut.
SCENES: S1 Milo walks in rain, lantern unlit, wide. S2 lantern glows gold, rain turns to sparkles, close-up. S3 Milo shares the light with friends under one big umbrella, warm wide.
CARRY: last frame = first frame of next; re-paste sheet, seed, voice ID every scene."""


def main() -> int:
    """Write the formula to /output/entry.txt and validate the gate."""
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 1000:
        print(f"entry is {len(text)} chars, must be 1-1000", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
