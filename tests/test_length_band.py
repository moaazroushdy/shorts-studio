#!/usr/bin/env python3
"""tests/test_length_band.py - the length band, checked BOTH ways.

A rule with only a passing fixture is a rule nobody has proved refuses anything. This one pins the
story lane (60-120 s, the owner's one-minute floor and a two-minute ceiling so the film stays a
Short) and the default lane (15-60 s, unchanged), and it checks the refusals as carefully as the
passes.

    python3 tests/test_length_band.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import gate  # noqa: E402

T = gate.T

CASES = [
    # lane, duration, should_pass, what the case proves
    ("story", 70.0, True, "a 70 s story film is inside the story band"),
    ("story", 60.0, True, "the story floor is inclusive"),
    ("story", 120.0, True, "the story ceiling is inclusive"),
    ("story", 40.0, False, "a 40 s story film is under the story floor"),
    ("story", 59.9, False, "just under the floor is still a refusal"),
    ("story", 121.0, False, "past two minutes is not a Short"),
    ("comparison", 70.0, False, "the default lane did not move: 70 s still fails it"),
    ("comparison", 40.0, True, "a 40 s film in a default lane still passes"),
    ("", 40.0, True, "an unset lane uses the default band"),
    ("", 70.0, False, "an unset lane does not inherit the story band"),
]


def main():
    # the pre-render contract reads the same rule, so a lane cannot pass spec_check and fail the gate
    import spec_check
    bands = spec_check._length_bands()
    for lane, want in (("push", (15.0, 60.0)), ("comparison", (10.0, 60.0)), ("story", (60.0, 120.0))):
        assert lane in bands, f"spec_check does not know the {lane} lane"
        assert tuple(bands[lane]) == want, f"spec_check's {lane} band is {bands[lane]}, expected {want}"
    band_story = gate.length_band(T, "story")
    band_default = gate.length_band(T, "default")
    assert band_story == (60.0, 120.0), f"story band is {band_story}, expected (60, 120)"
    assert band_default == (15.0, 60.0), f"default band is {band_default}, expected (15, 60)"
    bad = []
    for lane, dur, want, why in CASES:
        got = gate.length_ok(T, lane, dur)
        mark = "ok  " if got == want else "FAIL"
        print(f"  {mark} {lane or '(unset)':<11} {dur:>6.1f}s -> {'pass' if got else 'refused':<8} {why}")
        if got != want:
            bad.append(f"{lane or '(unset)'} {dur}s: got {got}, wanted {want}")
    if bad:
        print("\nlength band: FAILED\n  " + "\n  ".join(bad))
        return 1
    print(f"\nlength band: {len(CASES)} cases pass, story {band_story[0]:g}-{band_story[1]:g}s, "
          f"default {band_default[0]:g}-{band_default[1]:g}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
