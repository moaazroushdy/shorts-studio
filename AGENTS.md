# AGENTS.md

`INDEX.json` is the source of truth for this repository's map. `INDEX.md` and `INDEX.ar.md` are generated from it by `python3 docs/build_index.py`; never hand-edit them. Every directory holding a `SKILL.md` under a library root is listed in the map even when nobody wrote it into the JSON.

**Skills are not only in `skills/`.** A skill is any directory holding a `SKILL.md` under one of the library roots, at any depth: `skills/`, `docs/`, `agents/`, `tools/`, `workflows/` (`skills/library_roots.py`). `build/check_skill_roots.py` fails the build when a `SKILL.md` appears anywhere else. The manifest, `skills/rules.json` and the two index maps all read those three roots, so a skill written into `docs/` or `agents/` is in the library and in the gate's library digest. A directory without a `SKILL.md` is not a skill, so a plain document under `docs/` never counts. Never move a skill to `skills/` to make a tool see it: fix the tool.

This repo builds short vertical films (1080x1920, 15-60 s) and refuses to ship one that does not measure up to a source video that already worked. Read this file top to bottom before touching anything.

## 1. What a film is

One idea, one line, one source. A film is built from a measured reference video: the shape is reused, the content is ours. An invented premise, or a source the library has never measured, is refused by `build/plan.py`.

## 2. The flow, in order. Do not reorder it.

| # | stage | command | passes when |
|---|---|---|---|
| 1 | measure the source | `python3 build/deconstruct.py --mp4 <ref>.mp4 --id <id> --scaffold-spec build/specs/<film>.spec.json --film <film>` | `profiles/<id>.json` exists with `views`, `views_measured`, `length_s` |
| 1b | pull today's demand | `python3 skills/keyword-trends/pull.py --seeds skills/keyword-trends/seeds.json --niche skills/keyword-trends/niche.json --geo EG --out signals/keywords/<date>.json` | the file exists, and every source in it is `measured` or carries the reason it is not |
| 2 | plan | `python3 build/plan.py --film <film> --idea "..." --hook "..." --source-video <id> --source-views <n> --source-structure "..." --cite <skill>/L<n>,...` | `build/plans/<film>.plan.json` names a measured source and the rule ids it used |
| 3 | author the spec | write `build/specs/<film>.spec.json` (see `skills/scene-description/SKILL.md`) | every shot has every number; nothing left to improvise |
| 4 | check the spec | `python3 build/spec_check.py --spec build/specs/<film>.spec.json --profile profiles/<id>.json --script build/<film>.py` | 0 errors |
| 5 | render | `python3 build/<film>.py --lang ar` | `out/<film>_ar.mp4` exists |
| 6 | audit motion | `python3 build/motion_qa.py out/<film>.mp4 --strip` | 0 knee/slip/roll/asymmetry/stall errors, and you looked at the strip |
| 7 | gate | `python3 gate.py out/<film>.mp4 --source build/<film>.py --plan build/plans/<film>.plan.json` | exit 0, not `REFUSED` |
| 8 | score | `python3 build/score.py --profile profiles/<id>.json --film out/<film>.mp4 --captions <n> --payoff <s> --end-card-text "..."` | the scorecard, read out loud |
| 9 | density | `python3 build/density_check.py` | edge density and palette at or above the source baseline; bright-run reported |
| 10 | package | `skills/marketing-and-distribution/SKILL.md` | title, thumbnail frame, description, tags, each citing a teardown |

**The demand file is the only evidence a title or a hook may stand on.** `--hook` uses a phrase that appears in `signals/keywords/<date>.json`, spelled as it appears there, and the plan says which source measured it. A phrase no source measured is refused at review; `skills/keyword-trends/SKILL.md` says what each source measures and what it cannot. Copy `seeds.example.json` and `niche.example.json` to `seeds.json` and `niche.json` and set them for the lane before the first run.

A check that cannot run is not a pass. If a gate has no baseline or no input, it returns a refusal that says what it could not measure.

## 3. Mandatory defaults

These are inherited, not decided per film. They live in the kit and the rules, not in prose:

- The figure is one filled silhouette: `cmplib.solid_figure()`. `BULK = 1.35` in `stick()`. A contact shadow under the feet. Tapered limbs, one outline around the mass, arms keeping their own edge. A thicker capsule is still a capsule: do not raise BULK to make a body read.
- The set is three planes, not one wall: back, mid, ground, each able to hold or move alone.
- Type is one family, two weights (Noto Sans Arabic). Floors live in `skills/gate_rules.src.json`.
- The bright-run measure is the figure measure. `char_scale` is not: it latches onto HUD type. Do not quote `char_scale` as evidence about a figure.

Thresholds are not copied here, because a copy drifts. The authority is `skills/gate_rules.src.json`, compiled into `skills/rules.json`; `gate.py` and `build/plan.py` read only the compiled file and refuse to run when a rule they need is missing. Read the value there, not from a doc.

## 4. Who owns what

| stage | owner file |
|---|---|
| the bar | `skills/studio-standard/SKILL.md` |
| idea, hook, beats, captions | `skills/story-and-hook/SKILL.md` |
| where the premise comes from | `skills/creative-script/SKILL.md` |
| the shot spec | `skills/scene-description/SKILL.md` |
| the frame, the cast, the set, the camera, the light | `skills/drawing-and-colour`, `character-design`, `production-design`, `cinematography`, `lighting`, `colour-and-grade` |
| motion | `skills/movement-and-animation/SKILL.md` |
| the code path | `skills/render-pipeline/SKILL.md`, `build/studio.py`, `build/cmplib.py` |
| the cut and the sound | `skills/edit-and-rhythm`, `skills/sound-and-music` |
| the verdict | `skills/qa-gate/SKILL.md`, `gate.py`, `build/density_check.py`, `build/score.py` |
| the packaging | `skills/marketing-and-distribution/SKILL.md` |
| the crew | `agents/README.md`, `workflows/studio-pipeline/PIPELINE.md`, `workflows/studio-pipeline/GATES.md` |

One artifact, one owner. Two writers on one file is the most expensive mistake in this repo.

## 5. What a change must not break

- **Never lower a rule to let a film through.** If a rule is wrong for a lane, change the rule, write down why in `skills/CHANGELOG.md`, and let it show in the library digest.
- **After any change inside `skills/`:** `python3 skills/build_rules.py` then `python3 skills/build_manifest.py`. CI runs `build_manifest.py --check` and fails on a stale manifest.
- **After anything that changes a count:** `python3 build/make_stats.py` (it writes `site/stats.json` and the README block; `--check` fails CI on drift).
- **After adding, renaming or removing a skill, workflow, script or doc:** update `INDEX.json`, then `python3 docs/build_index.py`.
- **A green run does not prove the generators were run.** On a push to `main`, ci runs `build/regen.py` before the manifest check and commits the generated files itself when they are stale, so a push that forgot them still ends green - the evidence is the warning annotation on that run and the `regen:` commit naming the commit it repaired.
- **Never edit generated files by hand:** `skills/rules.json`, `skills/MANIFEST.md`, `INDEX.md`, `INDEX.ar.md`, the README stats block, `site/stats.json`.
- **Nothing publishes.** No upload, no post, no message to a client without the owner's word.
- **No number without a measurement**, and no claim of "matches" before the measurement exists.
- **Before every push, whatever you changed:** `python3 build/stats_guard.py --base origin/main --head HEAD`.
  It is not a `skills/` check and it is not filed under any folder, which is how it gets missed: it
  refuses any commit that moves `site/stats.json` while nothing it is generated from moved, and it runs
  on every push in CI as "The generated numbers may only move with their inputs". Its inputs are
  `skills/`, `build/make_stats.py` and `build/gates/`, so a commit that records a verdict moves the
  verdict into `build/gates/` and passes honestly.

## 6. When something fails

Read the refusal, not the summary. `gate.py` names the check and the file it failed against. `build/motion_qa.py` names the joint. `build/density_check.py` names the axis. The gap between our films and their sources is measured in `skills/art-direction/GAP-STUDY.md`; the current guarantee is the top entry of `skills/CHANGELOG.md`.

## 7. Where the rest is

`INDEX.json` is the full list: every entry with what it does, its inputs, its outputs, when to use it and when not, and which one wins where two overlap. `INDEX.md` is the same map for a person, in English; `INDEX.ar.md` in Arabic. `AGENT_PLAYBOOK.md` is the engineering memory behind the rules.

## Closa Animation-Only (standing rule, added 2026-12-17)
Skill: `skills/closa-animation-only/SKILL.md` — user order: ALL Closa Studio videos are animation. Character animation in every shot, motion reset ~2s, no static slides/talking-head-only/text-card-only, style lock per series, animation QC gate (muted-readable story, longest still <=3s, no style drift). Pipeline: idea/script (seeable animated beats) -> plan/look (style+cast locks) -> render (animated lanes only) -> QC/gate (`closa.animation_required`, `closa.max_still_s`, `closa.motion_reset_s` in `skills/gate_rules.src.json`) -> publish. Never lowers existing rules.

## Fine-Arts Character Drawing wiring (2026-12-17)
Skill: `skills/fine-arts-character-drawing/SKILL.md` — user conditional order ("ولو طلعت حلوة حطها فى البايبلاين بتاع كل الفيديو ريبوز واعمل كومييت"), condition MET: v3 character art passed the beauty rubric (Sami avg ~8.8, Leila ~8.9; appeal/anatomy/silhouette/expression/color/consistency all ≥8). **Character-art QC gate — mandatory whenever a film/explainer has drawn or generated characters, before render/publish:** the character sheet is scored on the beauty rubric (appeal / anatomy / silhouette / expression / color / consistency), **avg ≥8 and no axis <7**, else regenerate/rework — no publish below the bar. **Kindergarten Figure ban:** crude code-drawn figures are banned as final art; generated/painted art at the beauty bar is mandatory (code may composite, rig and animate approved art, never originate final character drawing below the bar). Never lowers existing rules.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill Climbing — every stage + final whole

Core: [skills/bounded-hill-climbing/SKILL.md](skills/bounded-hill-climbing/SKILL.md). This repo uses bounded
candidate tournaments at every meaningful stage and again on the final whole:
diverse candidates → frozen objective + hard gates → cheap screening → diverse
beam/Pareto → one-lever refinement → keep only measured improvement above noise →
ledger → final-whole climb. Micro budget = 3 candidates/beam 2/1+1 rounds.
Standard = 5–8 screened to beam 3, max 2 refinement rounds/stage + max 3 final
rounds. Deep only by explicit owner order. Stop on target, 2 no-keep rounds,
marginal gain/noise, evaluator disagreement, or cap — never very long loops.

- **Domain:** video
- **Stage map:** Stage 0 Viral Front Gate → idea → seed/persona → packaging → hook/script → storyboard/art → voice → edit/transition → final whole → publish/measure
- **Every existing skill** carries a skill-specific Bounded Hill-Climb Contract.
- **Ledger:** `docs/hill-climb-ledger.md`.

**Stage 0 Viral Front Gate is mandatory before script/render:** seed viewer/persona,
demand evidence, one promise, packaging candidates, presentation/process opening,
hook, retention architecture, share/save/comment triggers, emotion arc, and
calibrated score/gate. No production before pass or logged owner override.

## First-Time-Right Art (owner order 2026-12-19)
Mandatory before any art/visual production in this repo: read and apply
`docs/FIRST_TIME_RIGHT_ART.md` — style bible + proof frame, 5–8 art-direction
candidates screened to beam 3, blind pairwise finalists, beauty rubric
avg>=8/no axis<7, Docker-terminal golden anchor, no full render/build before
proof frame passes, predicted-vs-owner-verdict ledger. Openings: 5–8 candidates,
muted first-2s topic+stakes+open question. Every transition declares intentional
SFX or deliberate silence with reason in the SFX ledger; QC fails missing declarations.
Stickman guard: white-figure identity kept; glossy 3D-kid thumbnails; process-first/seed/presentation-opening mandatory. NOTE: skills/ files intentionally not edited here to avoid stale generated rules/manifest; wiring lives in pipeline/gates/agents/docs.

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

<!-- virality-analyzer-gates:v1 -->
## Virality Analyzer gates — BEFORE advice + AFTER final test (owner order 2026-12-19)

Every video in this repo passes the measuring instrument twice. Analyzer:
https://github.com/moaazroushdy/virality-analyzer-pipeline (embedded copy in
viral-video-system `tools/virality-analyzer/`). This adds measurement; it
never lowers any existing rule/gate in this repo — stricter rule wins.

### BEFORE production (Stage 0 / packaging / script lock — advice loop)
Once title + thumbnail concept + script/plan exist, BEFORE render or
generation spend:
```bash
python3 -m virality analyze --script script.txt --title "<title>" \
  --thumb-text "<=4 words>" --platform shorts --out <package>/before/
```
Apply ranked fixes one lever at a time (bounded hill-climbing: micro
3 candidates/1+1 rounds, standard beam 3, max 2 rounds/stage), re-score
each lever, keep only gains above noise (~3 pts). Target >=75; 60-74 fix
loop; <60 redesign premise/packaging before spending. Record BEFORE score
+ levers changed in the plan/brief.

### AFTER production (final gate before publish — test)
On the final mp4 with real title/thumbnail/transcript:
```bash
python3 -m virality analyze final.mp4 --title "<title>" \
  --thumbnail thumb.png --thumb-text "<hook>" --transcript captions.srt \
  --platform shorts --out <package>/after/
```
Exit code = gate: >=75 publish-eligible; 60-74 fix the ONE named lever,
re-score once (max 3 final-whole rounds); <60 reject/rework; garbled
Arabic veto at any score. Save report.md/json + contact sheet beside the
video package. No publish without an AFTER report or a recorded owner
override. After publishing, log predicted vs real (48h/7d) in the
viral-video-system calibration log; weights change only above the
500-view sample floor.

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

<!-- text-placement-reel-2026-12-21 -->
## Text Placement — أماكن الكتابة (owner order 2026-12-21, reel عبدالرحمن خالد)
Mandatory at plan + QC via `skills/platform-text-safe-zones/SKILL.md` (all video repos EXCEPT explainer;
reel gave positions qualitatively, pixels = measured MASTER 1080x1920):
- TEXT HOOK at TOP: pill/banner x140-760, y300-420; 2-line hook may extend
  to y560 only if pill zone insufficient — declare which; never below eye line.
- EYE-LINE LOCK: eyes y≈640 (band y600-700, face y560-900), eye y within
  ±20px across cuts AND zoom/punch-in; zoom scales around the eye line.
- CAPTIONS lower-middle: x140-760, y990-1240, word-by-word synced.
- GREEN SAFE ZONE: MASTER x120-888, y288-1248 (below y840 x120-780).
- RED ERROR ZONE = HARD VETO / QC hard fail: top y<288, bottom y1248-1920,
  right rail x780-1080 below y840 — no text, no eyes/face-critical, no
  product-critical content there under any circumstances.
Source: https://www.facebook.com/reel/1546305397326050/ (2026-12-14 as shown).

<!-- raw-to-edited-layers:v1 -->
## Raw-to-Edited Layers — طبقات من الخام للممنتج (owner order 2026-12-26)
Mandatory at edit/QC/pre-publish: load `skills/raw-to-edited-layers/SKILL.md`.
5-layer gate Raw story → Captions → Zoom/pattern interrupts (visual change
≤2-3s, no still >3s) → Graphics (purpose test, ≤3 elements) → BGM&SFX
(music ONLY when owner ordered; Arabic veto stands). Raw-vs-edited
before/after proof strip in package; one-variable 24/48h measurement.
Never lowers captions-artistry/trending-caption-motion/hollywood-camera/
sound-library-sfx/professional-montage rules.

<!-- visual-opening-moves:v1 -->
## Visual Opening Moves — افتتاحيات بصرية توقف الإصبع (owner order 2026-12-26)
Mandatory at Stage 0 / hook declaration: load `skills/visual-opening-moves/SKILL.md`.
Every hook declaration adds `opening_move:` — Hand Reveal / Turn Around /
Floor Shot / Prop in Motion (or `none` + declared reason). Frame 0 already
in motion, first change ≤300ms, resolve ≤1.2s, eyes y≈640±20, hook pill
x140–760 y300–420 never covered, red error zone hard veto. Move is a lever
inside the hook tournament; one-variable 24/48h measurement, <500 views =
no conclusion. Source reel weak engagement (130 likes) = hypothesis, not
proof. Never lowers hook-taxonomy-mandatory / دخلة جامدة / safe-zones.

<!-- kienobi-content-system:v1 -->
## Kienobi Content System (owner order 2026-12-26)
Mandatory umbrella at EVERY stage: load `skills/kienobi-content-system/SKILL.md`.
Stage 0/idea: `outlier_source:` + multiple (5x rule, small creators <200K) or declared none, structure stolen named, `e_type:` (Entertaining/Emotional/Educational, weekly 3-2-1). Hook: taxonomy type + `opening_move:` (visual-opening-moves) + visual-hook way (difference/show-first/pattern-break/result-first/craft) + specificity+outcome+tension text; audio feeling declared, silence/SFX default. Script: dance context/conflict loops, rhythm varied, tone one-person, ending-first loop line, lens named, Big Proof->Exact Process->Actionable Numbers where proof exists. Plan/render: B-roll/asset bank with declared jobs, Wide/Medium/Tight coverage, location/light declared, AI-angle prompts name the move, credits declared. Edit: raw-to-edited-layers 5-layer gate, interrupts <=3s, cut list before cut, every correction becomes a written rule. Captions: word sync, hook text = spoken idea, E-reframe caption. Thumbnail/STILL IMAGE/cover/carousel: skill S8 checklist mandatory (difference/result/pattern-break, <=4-word specific tension, E-type, stamp test, bank asset) - owner: his advice executes in images too. Publish: funnel look/stay/act, SEO topic keywords, CTA only if deliverable, variant declared if testing. Measure: 24h read/48h verdict one variable, <500 = no conclusion, loser never deleted, double-down lever from data. Evidence = hypotheses (61 items studied of claimed 1,288; ledger in study package). Never lowers Arabic veto, music-only-when-ordered, safe zones, beauty gate, hook taxonomy, Stage 0, report-only virality score.


<!-- abdulrhman-cinematic-system -->
## AbdUlrh Man Cinematic System (2026-12-26)
Skill: `skills/abdulrhman-cinematic-system/SKILL.md`. Routed here: Silent §1 memory hook §6. Owner laws win; measure 24/48h.
