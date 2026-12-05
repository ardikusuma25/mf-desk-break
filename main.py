"""Publish the Seven-Day Desk-Break Plan.

The plan lives in one literal block, copied character for character: whatever
appears on screen is exactly what goes into entry.txt, which the contest
requires since the wording was fixed in advance. The destination folder is
MAKEFUN_OUTPUT_DIR when set, otherwise /output -- the place make.fun picks up
the entry.
"""

import os
from pathlib import Path

PLAN = """\
FIVE-MINUTE DESK RESET - one routine a day, no equipment, at 10:30 and again at 15:30 if you can.
Mon: Neck rolls x4 each way (1 min), chin tucks x8, look at something far for 20 seconds, breathe in 4, out 6, x5.
Tue: Shoulder shrugs, hold 5 sec x5, chest opener against the door frame 20 sec x2, blink hard x10, slow breaths x5.
Wed: Seated back twist 20 sec each side, wrist circles x8, palm-press 10 sec x3, eyes closed 30 sec, box breathing 4-4-4-4 x4.
Thu: Stand and sit x8 slow, calf raises x12, look far 20 sec, roll shoulders back x8, breathe in 4, out 6, x5.
Fri: Side bends 20 sec each side, finger spreads x10, neck half-circles x4, eye rest 30 sec, one deep sigh x3.
Sat: Walk to water and back, stretch arms overhead 20 sec, ankle circles x8, look far, breathe easy 1 min.
Sun: Rest day - just stand, look out of a window for one minute, and breathe.
"""


def write_entry(folder: str) -> Path:
    """Save the plan as entry.txt in *folder* (created if missing)."""
    out_dir = Path(folder)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(PLAN, encoding="utf-8")
    return target


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = write_entry(folder)
    print(PLAN, end="")
    print(f"\n[saved to {target}]")


if __name__ == "__main__":
    main()
