---
name: 3d-to-ai-pipeline
description: Lock pose, camera and light in a block-out before any image is generated, then let the generation follow it. The technique behind 3D-guided image generation (ControlNet depth, canny and pose, IP-Adapter identity, LoRA), the per-shot checklist, and an honest table of what runs on this machine today and what needs a GPU, Blender or a paid service. Load it for any shot that is generated rather than drawn.
---
# From 3D to AI: fix the shot before you generate it

**The rule.** A frame is never generated from a prompt and a hope. A block-out fixes the figure, the
pose, the camera, the lens, the light and the place first, and the generation follows the block-out.
That is what stops the character drifting between shot 1 and shot 7, which is the failure this studio
already lost time to. [ممارسة]

This skill is not about making the film look 3D. It is about spending the cheap decision (a grey box
in the right place) before the expensive one (a generated frame that has to be thrown away).

## 1. What the technique actually is

| Tool | What it does | Source |
| --- | --- | --- |
| **ControlNet** | Adds a spatial condition to a text-to-image model: depth, edges (canny), pose (openpose). It copies the base model's blocks into a locked copy and a trainable copy. | Zhang, Rao & Agrawala 2023, https://arxiv.org/abs/2302.05543 [مصدر] |
| **IP-Adapter** | Makes an image act as a prompt beside the text, which is what holds a character's identity across shots. | Ye et al. 2023, https://arxiv.org/abs/2308.06721 [مصدر] |
| **LoRA** | A light training pass that shifts a model toward a style or a character. | Hu et al. 2021, https://arxiv.org/abs/2106.09685 [مصدر] |
| **Blender block-out to depth** | Build the shot in Blender, render depth, feed it to ControlNet, render the frame. | https://tenitsky.com/guides/blockout-to-render-blender-stable-diffusion/ [مصدر: مرجع] |
| **ComfyUI** | Preprocessors for depth, edges and pose, and the graph that wires them to the models. | https://docs.comfy.org/tutorials/controlnet/controlnet [مصدر: مرجع] |

What the reference product does, and what to take from it: Reallusion AI Studio runs the same order,
3D first and generation second, with a multi-angle character sheet as the identity reference, a 3D
previs camera, and a first/last frame for motion. https://manual.reallusion.com/ai-studio/workflow.htm
[مصدر] It is a cloud service on paid plans, so the technique is what we take, not the product.

## 2. The checklist, per shot

- [ ] The character sheet is approved and current (`character-design`, `art-direction`).
- [ ] A block-out JSON exists for the shot: figure, pose, camera, lens, light, place. It is written in
      the same numbers the spec uses (`scene-description`): frames, not seconds; coordinates, not words.
- [ ] Control images are generated: `layout.png` for review, `depth.png`, `edges.png`, `pose.png`.
- [ ] Camera and lens are written down and match the previous shot in the same scene.
- [ ] The light is written down: key direction, height, softness. It does not change inside a scene.
- [ ] The generation takes (sheet + block-out + prompt) and returns one frame.
- [ ] **Look at it.** Same figure? Pose as blocked? Light as written?
- [ ] If the figure changed, reject and regenerate. "Close enough" is how a film ends up with two
      different characters in it.
- [ ] The frame is recorded with the hash of the images it came from, so a later change can be traced.

## 3. What runs here today, without flattering ourselves

| Thing | State in this repo |
| --- | --- |
| A block-out as data, drawn to control images | Doable and cheap: the block-out is a JSON of boxes and a small script draws it. It gives layout, depth order and edges. It is **2D depth, not a 3D scene**: no real lens, no shadows, no turning. [ممارسة] |
| ControlNet depth / canny / pose, IP-Adapter, LoRA | **Not available here.** No GPU, no torch, no ComfyUI, no A1111. Needs a machine with a GPU or a paid API. [ممارسة] |
| Blender | Not installed, and the scripted-rig work is not finished. Until it is, the block-out is drawn, not built. [فرضية] |
| Image-to-video | **No video model in this stack.** Motion comes from the timeline and the render (`render-pipeline`), not from a generated clip. [ممارسة] |
| A guided still from a sheet plus a layout | Available and used: image edit with the sheet as the single reference. It follows the layout by prompt and reference, **not pixel for pixel**, so the pose is checked by eye on every frame. [ممارسة] |

## 4. Why this matters more for this lane than for a photographic one

A stick figure is a silhouette and a line of action. When the block-out is right, the generation has
almost nothing left to invent, and the two failures this studio keeps meeting (a figure that reads as
a different figure, a pose that reads as the wrong action) mostly disappear. Where a photographic lane
needs IP-Adapter for a face, this lane needs the block-out for the **pose and the scale**; identity is
carried by the sheet and by the silhouette. [فرضية] Test it on the next film: same film, three shots
blocked and three not, and count the rejects.

## 5. Limits that must be said out loud

- A generated frame is not a 3D render. Do not describe a film as 3D because its frames were guided by
  a block-out.
- A 2D block-out fixes pose and composition. It cannot solve a turn: if the figure turns, the block-out
  is rebuilt from the new angle.
- Identity held on two frames is not proof it holds on a hundred. The check is per shot, by eye, always.
- No number in this file is a measurement of our own output. The capability table is `[ممارسة]` because
  it was tried here; the effect on reject rate is `[فرضية]` until the test in §4 runs.

## Origin

Adapted from `Roushdy-Hegazy/animation-studio` (MIT, forked 13 Dec 2026) `06-3d-to-ai-blockout/`, which
was written for kids episodes and its own tool set. Rewritten here for a silent stick-figure film, this
repo's spec format and this machine's real limits. Nothing was copied.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **3d-to-ai-pipeline** — Lock pose, camera and light in a block-out before any image is generated, then let the generation follow it. The technique behind 3D-guided image generation ControlNet depth, canny and pose, IP-Adapter identity, LoRA, th
- **Candidates:** generate diverse art/visual candidates differing by silhouette, composition, palette, lighting, camera, pose, and motion language; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** beauty/appeal 25, story clarity 25, character consistency 20, motion readability 15, production feasibility 15.
- **Hard gates:** no crude placeholder as final; character/style locks preserved; anatomy/hands/text checked; safe zones respected.
- **Evidence:** contact sheet, character/style lock comparison, motion strip, mobile-size review, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge art inside the timed sequence with voice, captions, and platform UI; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
