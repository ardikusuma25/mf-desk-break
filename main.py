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
5-MINUTE DESK RESET - 7 days, no equipment, at your desk. Stop if anything hurts; gentle beats strong.
Day 1 (mid-morning) NECK + SHOULDERS: ear to shoulder, hold 15 sec, x2 each side; 10 shoulder rolls each way; 10 chin tucks. 3 min.
Day 2 (before lunch) EYES: look far away 20 sec, eyes closed 20 sec, x3; blink hard x10; cover closed eyes with warm palms 30 sec. 2 min.
Day 3 (mid-afternoon) BACK + CHEST: seated twist, hold the chair back, 20 sec each side; clasp hands behind back, lift gently, hold 15 sec x3. 3 min.
Day 4 (mid-morning) WRISTS + HANDS: prayer press, hold 15 sec x3; fists, then spread fingers wide, x10; shake hands out 10 sec. 2 min.
Day 5 (before lunch) STAND + WALK: stand, walk to the farthest tap and back; calf raises holding the desk edge, 15 reps. 4 min.
Day 6 (any quiet moment) BREATHING: sit tall; in 4 counts, hold 4, out 6; 6 rounds, shoulders drop on each out-breath. 3 min.
Day 7 (rest day) REPEAT your favourite day at half pace, or simply stand at a window and breathe for five minutes.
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
