# The stickman studio

A studio for making short vertical films that argue one idea in under 30 seconds.

It works from a measured reference. You give it a source video that already works, it measures that
video - length, cut count and cut times, motion energy, where the payoff lands, how the counter
behaves, the panel layout, the first frame - and it writes a profile. Then it builds a film of your
own against that profile and refuses to release it until the film measures up to the source.

The point is not the animation. The point is the gate: a film either matches what you measured or it
does not ship, and every number in the scorecard was read off the encoded file.

## See it

Seven stages a film has to clear, each one labelled with the failure it stops.

![The pipeline: measure, plan, spec check, render, motion QA, gate, score](docs/architecture.gif)

Six seconds of the cut that is live now: the stone turning, the day counter running, the board filling.

![The film: the stone turning and the whiteboard filling](docs/film-preview.gif)

The live page, at [moaazroushdy.github.io/shorts-studio](https://moaazroushdy.github.io/shorts-studio).

![The landing page](docs/landing-page.png)

## The systems page

What happens to a film after it is rendered: six interactive simulators, each one carrying its evidence status.

[Open the page](https://moaazroushdy.github.io/shorts-studio/workflows/shorts-systems-2026/) - one self-contained file, no external requests - and the [working rules](workflows/shorts-systems-2026/SKILL.md) behind it.

The deck those six came from was checked against platform sources on 11 December 2026, and three of its six modules did not survive the check, so the page says so on every module instead of in a footnote.

## What this is honest about

The gate currently refuses the studio's own reference film. Run on the last English cut, it returns
34 of 35 checks passed, and the one that fails is the one that matters most:

- **Motion at parity with the source.** The film moves 0.054 of the picture against the source's
  0.113, a ratio of 0.48. Recipe, one function applied to both films: 180x320 grey at 30 fps, per-pixel
  frame difference, threshold at the larger of 3x the film's own temporal noise floor or 4 grey
  levels, averaged over the film. Top panel 0.45, bottom panel 0.67. The source also builds across the
  film, from 0.078 to 0.129 per second; this cut sits flat between 0.04 and 0.07.

Two checks that used to fail here are now fixed at the level they belong: the film carries its own
pre-render spec scaffolded from its own source, and the 3-second rolling window is asked only of
windows where the prop actually travels, with a no-slip test where it does.

Four instruments were also wrong today and are now fixed, each in the same way - by measuring the
same thing somewhere else: a motion ratio that was really measuring film grain (0.77, withdrawn), a
still-frame test that averaged a whole dark frame and called a working panel frozen, a rolling window
that asked a stationary prop to turn, and a trailing-leg target computed for a leg 7.5 px shorter than
the rig's. The rules did not move. The questions did.

So: the pipeline runs end to end, the gate works, and the film in `out/` is not good enough. That is
the honest state. A studio that only shows you its passing numbers is worth nothing.

## What it does

1. **Measure a source.** `build/deconstruct.py` turns a reference video into `profiles/<id>.json`:
   length, hard cuts, panel layout, and a calibrated motion baseline measured the same way the film
   will later be measured.
2. **Lock a plan.** `build/plan.py` writes `build/plans/<film>.json`: which rules the film obeys,
   which source it replicates, and the view count of that source with the date it was read.
3. **Author a spec.** `build/deconstruct.py --scaffold-spec` writes `build/specs/<film>.spec.json`:
   the pre-render contract - counter start and end, diagram progression, which panel carries motion
   in which window, which prop rolls and how far.
4. **Check before rendering.** `build/spec_check.py` refuses the spec if a panel has an uncovered
   window, if the counter and the diagram do not finish together, or if the build script calls the
   drawing library with arguments it does not have.
5. **Render.** `build/<film>.py` draws every frame from `frame(t)`, deterministically, with no wall
   clock and no unseeded random. `build/studio.py` is the rig: figures, stone, stage, camera.
6. **Audit the motion.** `build/motion_qa.py` reads the joint log the render wrote and checks knees,
   limb reach, contact, stride, planted feet, and rolling rotation in 3-second windows.
7. **Gate it.** `gate.py` re-reads the encoded file and runs 34 checks.
8. **Score it.** `build/score.py` compares the film to its source element by element.

## Install from zero

Needs Python 3.10+, `ffmpeg` and `ffprobe` on the path.

```
python3 -m pip install -r requirements.txt
ffmpeg -version
```

Fonts are read from the system, not bundled. For Arabic install Noto Sans Arabic; Latin falls back to
DejaVu Sans. On Debian/Ubuntu: `sudo apt install fonts-noto-core fonts-dejavu`. Check the licence
that ships with your distribution's font package before redistributing a font file.

Check the rule library is intact before you trust a verdict:

```
python3 skills/build_rules.py     # rebuilds skills/rules.json from skills/gate_rules.src.json
```

## Make your own film

```
# 1. measure your source
python3 build/deconstruct.py --mp4 ref/my-source.mp4 --id mysrc \
    --profile profiles/mysrc.json --scaffold-spec build/specs/film1.spec.json --film film1

# 2. read the profile and decide your own subject, script and drawing
#    (the source gives you shape and timing, never content)

# 3. plan and spec
python3 build/plan.py --film film1 --source mysrc
python3 build/spec_check.py --spec build/specs/film1.spec.json \
    --profile profiles/mysrc.json --script build/film1.py

# 4. render, audit, gate, score
python3 build/film1.py
python3 build/motion_qa.py out/film1.mp4 --strip
python3 gate.py out/film1.mp4 --source build/film1.py
python3 build/score.py --profile profiles/mysrc.json --film out/film1.mp4
```

`gate.py` exits non-zero and prints `REFUSED` when a check fails. It does not warn and continue.

## What each check protects against

| Check | What it protects against |
|---|---|
| vertical 9:16, phone-native | a film that is letterboxed or built for the wrong surface |
| length 15-60s | a Short that is too short to argue or too long to hold |
| picture moving within 0.5s | a title card opening, which loses the viewer before anything happens |
| no still picture over 3.0s | dead air in the middle |
| motion at parity with the source | a film that looks like its source but is asleep compared with it |
| frame 0 is not an empty stage | a first frame with nothing in it |
| captions clear of the platform UI band | text hidden under the app's own controls |
| subject separates from the stage | a figure the viewer cannot pick out |
| loudness in band, no clipping | audio that is quiet, loud, or distorted on a phone speaker |
| every picture change is heard | a cut or a state change with no sound on it |
| not letterboxed | black bars eating the frame |
| freezedetect, whole frame and picture-only | a frozen frame the eye reads as a broken player |
| no label/text overlap or prop collision | text printed over text, or a prop through a body |
| kinematic, 3s roll window, encoded-MP4 asymmetry | a knee through the floor, a foot skating, a prop that slides without turning, a texture symmetric enough that a 90-degree turn looks like no turn |
| pre-render spec contract | a film that renders without a plan for where its motion lives |
| plan cites the library rules it used | a film built on taste with no rule behind it |
| plan names a proven source with views and read date | an invented premise, or a number with no date |
| plan carries the details law | a diagram with no pressure, no micro-action and no motif |
| on-screen Arabic passes the AI-tell list | machine-sounding Arabic on a native channel |
| LISTEN.md carries three timestamps | sound nobody listened to |
| rig geometry: knees, hip, trailing leg, slip, stride, spin | the kneeling pusher, the skating foot, the frozen leg, the stone that will not turn |

When a check fires, the film does not ship. If a rule is wrong for a lane, change the rule and write
down why - do not lower it to let a film through.

## Licences

- **Fonts** are not included. The studio reads them from the system; see the install note above.
- **Audio** is not included. `audio-library/LICENCES.md` and `licences.csv` in the working tree record
  the licence and the required credit line for each track and sound effect used in production; that
  library is not redistributed here because the licence position has to be checked per file before it
  travels with a repo.
- **Source videos** are not included. Profiles in `profiles/` are measurements of public videos, each
  naming the video id it came from. A profile is a set of numbers, not a copy of anyone's work.
- **Your own films** are yours. Nothing in this tree publishes anything anywhere.

## What it does not do

- It does not generate a script or an idea. You bring the idea; the studio measures the shape and
  holds the quality bar.
- It does not judge whether a film is good. It judges whether it matches a measured source and clears
  a set of physical and craft checks.
- It does not measure word-level caption timing, and it has no OCR. Caption timing is read at 0.25 s
  resolution from the draw log, not from pixels.
- It does not replicate a source's content, subject or script, and should not be used that way.
- It does not handle publishing, uploads, or accounts. It renders a file.
- It has no test suite beyond the gate itself. The gate is the test.
