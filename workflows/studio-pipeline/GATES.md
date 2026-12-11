# The gates

Nine gates. Each one measures an artifact and returns a number or a refusal. A gate that only asserts
- "the plan looks good", "the film feels right" - is not a gate and does not belong here.

| gate | stage | owner | measures | command |
| --- | --- | --- | --- | --- |
| G0 | S1 | development-producer | the source is measured, not remembered | `build/deconstruct.py` |
| G1 | S2 | development-producer | plan cites a measured source and the details law | `check_pipeline.py --plan` |
| G2 | S3-S6 | director | AST, signatures, carriers, counter sync, caption limits, dead air | `build/spec_check.py` |
| G3 | S7 | lighting-render | the render exists, probes correctly and is reproducible | `build/<film>.py` + ffprobe |
| G4 | S8 | storyboard-previz | knees, slip, roll windows, asymmetry, panel stalls, and a human strip read | `build/motion_qa.py --strip` |
| G5 | S11 | production-designer | edge density, palette, character scale against the source baseline | `build/density_check.py` |
| G6 | S12 | assistant-editor | 31 measured checks on the encoded file, then the score | `gate.py` + `build/score.py` |
| G7 | S13 | marketing-manager | title scored, description asks, tags in both languages | `check_pipeline.py --packaging` |
| G8 | S14 | first-ad | every slot holds a verdict or a recorded refusal | `check_pipeline.py --slate` |

## G0 - the source is measured

**Measures:** that a source video has been deconstructed into numbers: length, panel layout, counter,
motion energy, first-frame content, payoff position.

**Command:** `python3 build/deconstruct.py --mp4 <ref>.mp4 --id <id> --scaffold-spec build/specs/<film>.spec.json --film <film>`

**Pass:** `profiles/<id>.json` exists with `views`, `views_measured` and `profile.length_s`.

**Catches:** a film built on a source somebody remembers rather than measured - the origin of invented
premises and invented view counts.

## G1 - the plan cites the library

**Measures:** source id and views against the profile; the four `details` fields; the cited rule ids.

**Command:** `python3 workflows/studio-pipeline/check_pipeline.py --plan build/plans/<film>.plan.json`

**Pass:** the profile exists, the view count agrees with it, `details` carries pressure, micro-action,
motif and a final image, and `cited` is not empty.

**Catches:** a plan built on taste with no rule behind it, and a promise with no measured source.

## G2 - the pre-render spec

**Measures:** Python AST and studio API signatures, motion carriers per panel, counter-to-diagram sync,
caption length and dwell, dead-air windows including the first three seconds.

**Command:** `python3 build/spec_check.py --spec build/specs/<film>.spec.json --profile profiles/<id>.json --script build/<film>.py`

**Pass:** zero errors, before a single frame is rendered.

**Catches:** the film that renders cleanly and is empty, or desynced, or silent in its first three
seconds.

## G3 - the render

**Measures:** the file exists, probes to the delivery spec, and re-renders identically.

**Command:** `python3 build/<film>.py` then `ffprobe`.

**Pass:** `out/<film>.mp4` at 1080x1920, yuv420p, sha256 recorded with the verdict.

**Catches:** a file that cannot be reproduced, so no verdict can be trusted against a shipped file.

## G4 - motion and strip

**Measures:** knee clearance, hip height, trailing leg, foot slip, roll per 3s window, encoded-MP4
asymmetry, per-panel stalls - plus twelve strip frames a human reads.

**Command:** `python3 build/motion_qa.py out/<film>.mp4 --strip`

**Pass:** zero kinematic errors and a written read of the strip's first, turn and end frames.

**Catches:** the kneeling pusher, the skating foot, the prop that will not turn, the panel that dies
while the other works.

## G5 - density

**Measures:** `edge_density`, `palette_bins`, `char_scale` against the source's measured baseline;
`label_scale` and `text_rate` from the draw log when one exists.

**Command:** `python3 build/density_check.py --film out/<film>.mp4 --source <id> --log out/<film>_labels.json`

**Pass:** each contract metric at or above its floor (85%, 85%, 90%). An unmeasured contract metric is
a refusal, never a pass.

**Catches:** the 2026-12-11 finding - structure matched the source, density did not - which passed
31/31 on the old gate and cost a design pass on three films.

## G6 - the gate and the score

**Measures:** 31 checks on the encoded file: length, first motion, stills, gaps, caption dwell and
length, safe areas, poster ink, subject and text contrast, loudness and true peak, clipped share,
accent ratio and share, letterbox, freeze, plan citation, details law, AI tells, LISTEN.md timestamps,
and the kinematic suite.

**Command:** `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` then `python3 build/score.py ...`

**Pass:** 100% of checks and `CLEAN` from the scorer.

**Catches:** a film that looks finished and measures wrong. This is the gate the studio trusts least and
checks most.

## G7 - packaging

**Measures:** titles scored, the shipped title's score, whether the description asks a question, tags in
both languages, category, poster frame.

**Command:** `python3 workflows/studio-pipeline/check_pipeline.py --packaging out/<film>.packaging.json`

**Pass:** at least 25 titles scored, the shipped one at 7/9 or better, every field filled.

**Catches:** a film that passes every gate and dies on a dead title - the cheapest failure to prevent.

## G8 - slate integrity

**Measures:** every slot in the day against its five verdicts, its approval, its wall time and its
window.

**Command:** `python3 workflows/studio-pipeline/check_pipeline.py --slate workflows/studio-pipeline/slate/<date>.json --capacity`

**Pass:** three slots each complete, or each holding a refusal with a gate and a number.

**Catches:** a day that looks busy and posts nothing.

## Adding a gate

1. It must measure something on an artifact, not on an intention.
2. It must fail with the number, not with an opinion.
3. It must refuse when it cannot measure.
4. Add it to `pipeline.json`, to this file, and to the stage it guards.
5. Run `python3 workflows/studio-pipeline/check_pipeline.py` - the pipeline validates itself against the
   repository, so a gate citing a script that does not exist fails the check.
