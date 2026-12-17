#!/usr/bin/env python3
"""Writes exactly three steps to rescue rice with a scorched bottom.

The method never stirs the pot (stirring drags char and smoke through
every grain), never adds water or steam (that turns saved rice mushy),
and uses a plain bread slice as a disposable smoke sponge instead.
"""
import os
import pathlib

STEPS = [
    "1. Off the heat at once, do not stir: spoon the pale top two-thirds "
    "into a wide bowl in shallow layers, stopping a full 2 cm above the "
    "scorched crust so no dark grains ride along.",
    "2. Lay one plain white bread slice flat on the warm rice, cover the "
    "bowl with a plate for 8 minutes, then throw the bread away; it "
    "drinks up the burnt smell without wetting or steaming the grains.",
    "3. Fluff once with a fork, picking out any stray brown specks; if a "
    "whiff remains, repeat the bread for 5 minutes rather than rinsing. "
    "Rest uncovered 2 minutes, serve, and soak the crust in hot water.",
]


def main() -> None:
    assert len(STEPS) == 3
    entry = "\n".join(STEPS)
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(f"wrote {len(STEPS)} steps, {len(entry)} characters")


if __name__ == "__main__":
    main()
