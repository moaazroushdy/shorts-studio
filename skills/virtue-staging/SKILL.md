---
name: virtue-staging
description: Stage a value as a contest between two poles a viewer can count, instead of a slogan. The golden mean with its sources, the test that tells a stageable value from a poster, and how it lands in a silent film with a counter. Load it when the film's idea is a virtue or a behaviour ("discipline", "patience", "leadership") rather than an event.
---
# A value is a contest, not a slogan

## 1. Why this skill exists

`production-skills` has a rule that is right and is also a trap: *"If it is a virtue ('be consistent'),
it is a poster."* Correct, as written. A film whose idea is a noun has nothing to watch.

But most of this channel's subjects are exactly those nouns: discipline, patience, leadership, hope.
The way out is not to avoid them. It is to make the value **two behaviours that can be counted against
each other**, so the film argues instead of instructing. This studio already measures that shape as its
strongest: two stacked panels, one counter running to 100, the same unit on both sides. [ممارسة]
(source: jpj3u8o8pv0, 13,932,201 views, read 11 Dec 2026)

## 2. The idea and its sources

- **Aristotle, Nicomachean Ethics, Book II**: a virtue is a mean between excess and deficiency
  (courage between cowardice and recklessness), and the mean is "relative to us", fixed by the
  situation, not by arithmetic. https://plato.stanford.edu/entries/aristotle-ethics/ [مصدر]
- **Aristotle, Book IV ch. 7**: truthfulness is the mean between boastfulness and mock-modesty.
  https://standardebooks.org/ebooks/aristotle/nicomachean-ethics/f-h-peters/text/book-4 [مصدر]
- **Miskawayh, Tahdhib al-Akhlaq**: character is acquired by habit, the virtues are means between two
  vices, and justice holds the rest together. https://www.muslimphilosophy.com/ip/rep/H042 [مصدر: مدخل]
- **Al-Ghazali, Ihya'**: good character is a mean between two extremes, and training the self corrects
  an excess. https://www.ghazali.org/ihya/english/ihya-vol3-C2.htm [مصدر]

**One honesty note carried over from the source repo:** "honest, not a liar and not naive" is the
owner's working definition of a virtue, not Aristotle's. Where a pole pair comes from the owner rather
than from a text, the skill says so. [ممارسة]

## 3. The test that separates a film from a poster

A value is stageable only if all four are true:

1. **Two behaviours, not two adjectives.** "Discipline vs motivation" is two adjectives. "Trains on the
   days he does not feel it vs waits to feel it" is two behaviours, and each one can be shown in a frame.
2. **One countable unit.** Reps, days, tries, calls, minutes. The same unit on both panels. If you cannot
   name the unit, the film has no argument and will become a voiceover.
3. **A cost that is visible on the object or the body.** The pile of unopened mail, the empty row on the
   calendar, the body that gives out. Not a face that looks sad, and never a narrator saying "he was
   tired". [ممارسة]
4. **The middle is situational.** The film shows the two poles; the winning behaviour is the one that
   fits this situation, not the halfway point on a number line. "Half the training" is not the mean.

If a value fails test 1 or 2, it is a poster: put it on the end card, not in the film.

## 4. How it lands in a silent film

- **The counter is the argument.** Two panels, one unit, numbers moving. No caption line needed to say
  which side is which. [ممارسة]
- **One line at most, and it is the echo, not the lesson.** "The days you don't feel it, those are the
  days" works. "Discipline is the key to success" is a poster line and belongs nowhere.
- **No sentence that names the virtue.** If the word appears on screen, the film has stopped showing it.
  The end card may carry it, once, as a verdict.
- **The loser is not a villain.** The pole the film argues against must be a behaviour the viewer
  recognises in himself, or the film is smug and gets scrolled.
- **The three-beat shape:** pole A in action, pole B in action, the count that separates them. Then the
  verdict. That is 20-30 s and it is the same shape as `story-and-hook`'s but/therefore, with the
  numbers doing the "therefore".

## 5. Where it plugs in

| Skill | What it takes from here |
| --- | --- |
| `story-and-hook` | The one line becomes `<behaviour A> vs <behaviour B>, and the count says which one pays`. |
| `creative-script` | The premise still comes from a named, measured source video, never from a proverb. A virtue is the subject, not the premise. |
| `scene-description` | Two panels, one unit, counter start and end per panel, in frames. |
| `gate.py` | Nothing yet. A preaching-line check on the caption would be the honest addition; it does not exist and is not claimed. [فرضية] |

## 6. The failure this prevents

The measured failure on this channel is a film he could not follow: *"عجبنى شوية بس برده مافهمتش حاجة"*.
A virtue film fails the same way when the value is asserted in text and nothing is counted. The counter
is what makes it legible muted, at phone size, in one viewing. That is the bar in `studio-standard` §1,
not a new one.

## Origin

Adapted from `Roushdy-Hegazy/animation-studio` (MIT, forked 13 Dec 2026)
`02-story-authoring/skills/virtues-golden-mean/`, which was written for children's episodes with age
bands, a ten-virtue table and a `story_check.py`. The philosophy sources are kept; the children's
material, the age bands and the sketch references are not, because this lane makes silent films for
adults and has its own gate. Rewritten around the counter, which is this lane's measured structure.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **virtue-staging** — Stage a value as a contest between two poles a viewer can count, instead of a slogan. The golden mean with its sources, the test that tells a stageable value from a poster, and how it lands in a silent film with a counte
- **Candidates:** generate diverse offer/message candidates differing by audience pain, angle, proof, price framing, guarantee/risk reversal, and CTA; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** qualified response 30, value clarity 25, trust/proof 20, margin/unit economics 15, shareability 10.
- **Hard gates:** truthful claims; product/price accuracy; no unsupported cure/proof claims; economics survive CAC/margin math.
- **Evidence:** offer sheet, unit-economics check, creative contact sheet, bounded lead/spend test where authorised; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge creative + landing + follow-up + economics as one funnel; then run the repo final-whole climb before ship/publish.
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
