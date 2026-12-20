---
name: shorts-systems-2026
description: What happens to a Short after it is rendered. Six systems a creator can work on - the distribution gate, the first seconds, the pacing, the engagement, the cover, the upload clock - each carrying its evidence status, its source and the date it was read. Load it when planning distribution, packaging or the opening of a film. It does not render, and it does not judge a film: the studio's gate does that.
---

# Shorts systems, 2026

Six systems a Short meets once it exists. Each one below is a working rule, and each carries one of two tags:

- **CONFIRMED** - a platform source backs it. The source and the date we read it are on the rule.
- **DECK'S OWN** - someone's construction, including ours. It may still be worth doing, but it is not evidence and it may never be printed as a number.

The deck this file was rebuilt from was checked against sources on **11 December 2026**. Three of its six modules survived. Three did not, and their numbers are refused at the bottom of this file with the reason, so nobody adds them back later because they sound plausible.

## Where this file sits

This is about distribution and packaging. It is not about rendering, and it does not duplicate the studio's gate.

`gate.py` at the repo root is the film's judge. It re-reads the encoded file and refuses a film that misses its measured source: motion parity, the first frame, the 3-second roll window, captions clear of the platform UI, loudness, the spec contract, the rig geometry. It exits non-zero and prints `REFUSED`. **Nothing in this file may be used to talk the gate out of a film, and nothing here repeats its checks.** If a rule in this file and a check in `gate.py` ever disagree, the gate wins on the film; this file wins on nothing it does not own.

The gate answers "is this film as good as the source it was measured against". This file answers "what happens to it next".

## The six, at a glance

| # | System | Status | What you do |
|---|---|---|---|
| 1 | Distribution gate | Seed test **CONFIRMED**; the three stages **DECK'S OWN** | Ship the next film, never a repost. The source supplies shape, never content. |
| 2 | The first seconds | Window **CONFIRMED**; 1.5 s **DECK'S OWN** | Frame 0 is a composed image with the subject in it, already moving; first caption inside 0.5 s. |
| 3 | Pacing | **DECK'S OWN** | No cadence rule. Pace is judged against the measured source. |
| 4 | Engagement | Engaged view **CONFIRMED**; the 31% gap **DECK'S OWN** | One lever: leave a question worth answering and pin it. |
| 5 | The cover | **CONFIRMED** | Make the cover say what frame one says, inside the crop. Do not expect it to stop a swipe. |
| 6 | The clock | No time-of-day priority **CONFIRMED**; the heatmap **DECK'S OWN** | One window, seven films, then compare. |

## 1. The distribution gate

**CONFIRMED** - a seed test exists. YouTube's Shorts product lead described it in August 2023: a new Short is shown to a small group who may enjoy it, the system watches how they respond, and distribution widens or tapers from there. No audience size, no threshold and no percentage was published then, and none has been published since.
*Source: Creator Insider Q&A, August 2023, as compiled with moment links by outlierkit.com/resources/youtube-shorts-algorithm and reported by Benzinga, August 2023. Read 11 December 2026. A transcript compilation, not a platform document: it is why the rule below is written around the shape and not a number.*

**DECK'S OWN** - the three named stages (seed test, expansion, viral push) and every trigger attached to them. A ladder with named rungs reads as mechanism and is not.

Rules:

1. **A stalled test is a failed test.** Do not repost the same film. Fix the next one. The Shorts lead warned that reposting a failed Short risks a spam flag.
2. **The measured source supplies the shape, never the content.** Cut timing, motion, structure, counter behaviour - those travel. Subject, script and drawing do not. Since **1 October 2026** the recommendation systems "further prioritize original content and reduce the reach of content re-uploaded from other creators without adding anything of your own", and minor technical or template edits do not count as adding something.
   *Source: YouTube Community, "Prioritizing original content on Shorts", TeamYouTube, 1 October 2026, support.google.com/youtube/thread/470890423. Read 11 December 2026.*
3. **Every film's plan states in one line what is ours that the source does not have.** If that line cannot be written, the film is a copy and it should not ship.
4. **No gate target.** Do not invent a stayed-to-watch percentage to refuse a film at. The gate has real thresholds; this one would be theatre.

## 2. The first seconds

**CONFIRMED** - the opening decides. "The initial seconds of your content are when viewers decide to stay or move on, especially for Shorts and long-form videos."
*Source: YouTube Help, support.google.com/youtube/answer/16559650. Read 11 December 2026. No number, no target.*

**DECK'S OWN** - 1.5 seconds. It is not a YouTube figure. It comes from ad research that measured recall in a feed of ads. Other pages put the same window at 2 seconds and at 3 seconds; four numbers, no sample, no method. The window is real; the number is folklore.

Rules:

1. **Frame 0 is a composed image with the subject already in it.** Not black, not a logo, not a title card. On the swipe card that frame is all there is.
2. **Something is already moving in frame 1**, or an object enters, or the key text lands. The gate checks first motion inside 0.5 s.
3. **The first caption lands inside 0.5 s** and is a question, a number or a claim. Never "in this video".
4. **The hook promises what the film delivers.** An oversold hook loses the viewer at the moment they feel cheated, which is the middle of the film.
5. **Never cite 1.5 s, 2 s or 3 s as a platform threshold.** If a number is needed to explain the window, say "the opening seconds" and let the film do the arguing.

## 3. Pacing

**DECK'S OWN** - "a visual reset every couple of seconds". No platform document gives a cadence.

**Measured elsewhere, and it points the other way** - a 2026 between-subjects experiment, N=242, seven variants of one 20-second talking-head clip, cut style crossed with transition frequency: higher pacing reduced sustained engagement overall, the advantage of disruptive cuts shrank as their frequency rose, and the authors advise against chasing speed for its own sake.
*Source: Marketing Trends Congress 2026, paper_professor_DOST_HUANG.pdf. Abstract read 11 December 2026. One clip, not Shorts, not a threshold.*

Rules:

1. **No cut-cadence rule.** Not every 2 s, not every 3 s.
2. **Pace is judged against the measured source**, by the gate, on the encoded file. A film is too slow or too fast relative to the thing it was measured against, not relative to a slogan.
3. **A pattern interrupt is a change the viewer can see and hear.** If the sound does not change with the picture, the gate hears it as a missing accent, and so does the viewer.

## 4. Engagement

**CONFIRMED** - what counts. Since **24 August 2026** a view counts from the first frame on every format, and the older definition survives as an engaged view: "clicking to watch or watching past the initial seconds". Engaged views are what qualify for earning.
*Source: blog.youtube, "What are Engaged Views on YouTube?", 19 August 2026. Read 11 December 2026.*

**DECK'S OWN** - the 31 percent commenting gap, and the 1.4 million channels it was supposedly measured across. No dataset, no date, no method.

Rules:

1. **A view is now cheap.** A count read before 24 August 2026 is not comparable with one read after it. Every number in a scorecard names its metric and the date it was read.
2. **A loop is a property of the cut, not a goal.** Designing for replays buys a number that does not decide reach.
3. **Comments cannot be engineered from the film side.** The one lever a film owns is leaving a question worth answering, and pinning it. That is craft; publish no target for it.
4. **Never quote an engagement rate as a threshold.** If a rate appears, it names its sample and its date or it does not appear.

## 5. The cover

**CONFIRMED** - custom Shorts covers are real. They shipped to channels in the Partner Programme on **25 July 2026** and opened to all creators on **25 November 2026**. They are set at upload or afterwards in Studio. There is no A/B testing for Shorts covers.
*Sources: Tubefilter, 25 November 2026 and 24 July 2026; ppc.land on the missing A/B test. Read 11 December 2026.*

**CONFIRMED** - the cover is not where the swipe happens. YouTube's own rationale for holding covers back put feed viewing at **99.9 percent** of Shorts views in January 2025, and the feed plays the film. The cover lives on the channel page, home, search and TV browse.
*Source: ppc.land, reporting YouTube's January 2025 figure. A press report of a platform statement, not a platform document. Read 11 December 2026.*

Rules:

1. **The cover makes the same promise as frame one**, in the same words if possible.
2. **Keep text and faces inside the crop.** The tile renders closer to 3:2 than to the 9:16 frame you drew, so the edges you composed are not the edges that show.
3. **Do not plan a cover test.** There is no A/B test for Shorts covers; a sequential test on your own channel is a different experiment and should be described as one.
4. **On the TV, the cover carries the decision.** Browsing on a television is thumbnail-driven in a way the mobile feed is not, so a cover built for the feed alone is wasted there.

## 6. The clock

**CONFIRMED** - timing is not a ranking factor. The Shorts lead, August 2023: no time-of-day priority in the systems, and no upload-count threshold that unlocks anything ("nothing in our systems that's like, when you hit the five video or ten short threshold per day, that you somehow unlock a secret"). He also warned that reposting a failed Short risks a spam flag.
*Source: Benzinga, August 2023; transcript compilation at outlierkit.com. Read 11 December 2026.*

**DECK'S OWN** - the best-times heatmap, the 3 to 7 uploads a week cadence, the 48 to 72 hour judging wait, and the 3 to 5 spin-off rule. The deck's own text concedes timing is not a ranking factor, which is the honest part of it.

Rules:

1. **One window, seven films, then compare.** A single film proves nothing about a clock. If you cannot run seven, do not run a timing test.
2. **Never let a cadence decide what ships.** A number of uploads per week is a reason to make a weaker film. The gate refuses the weaker film, and it is right.
3. **Never judge a film at 48 hours.** What is measurable about a film is its parity with its source, and that is measured before it ships.
4. **Do not clone an outlier.** The 1 October 2026 originality change was written about exactly that behaviour.

## The refusals, and why

These are recorded so nobody re-adds them because they sound plausible. Each one appeared in the deck as a number or a mechanism.

| Refused | Why | What to do instead |
|---|---|---|
| Three-stage gate: seed, expansion, viral push | The seed test is real; the three named stages and their triggers are not in any platform source we could reach | Work the shape: a small first audience, then a widening or a taper. No rungs |
| An 80 percent stayed figure | No sample, no method, no date | Nothing. There is no target |
| 12.4 million projected reach | Reach is not forecastable from a film's properties | Nothing. A projection with a decimal point is still a guess |
| A 94 percent average view rate | Not a metric YouTube publishes for Shorts | Watch the gate's retention-adjacent checks instead |
| A 31 percent commenting gap, "1.4 million channels" | No dataset, no date, no method; and comments cannot be engineered from the film side | Leave a question, pin it |
| A 75 percent gate target | No threshold is published for the seed test | The gate's own measured thresholds |
| A 30 percent swipe line | No platform document gives one | The opening rules above |
| The 22 to 45 second band | No sample; it ties completion to length | The studio's 15-60 s window, which comes from the sources it measures |
| 85 to 100 percent retention | Not a published target for any format | Nothing |
| 3 to 7 uploads a week | The Shorts lead said the opposite: no upload-count threshold | Ship when a film passes the gate |
| A 48 to 72 hour wait | Nobody publishes a judging window | Measure before shipping, not after |
| 3 to 5 spin-offs from one outlier | This is the behaviour the 1 October 2026 originality change targets | A new subject with the source's shape |
| A visual reset every 2 seconds | No cadence is published, and the one controlled experiment found higher pacing reduced sustained engagement | Pace against the measured source |
| 1.5 seconds | Real window, invented number, and other pages put it at 2 s and 3 s | "The opening seconds", then make the opening earn it |

## Two things that are craft, and need no source

Craft is not a claim, so it is not dressed as one.

1. **But and therefore, never and-then.** Beats joined by *but* or *therefore* carry a turn; beats joined by *and then* carry a list, and a list is what a viewer scrolls past. Test: read the one-line idea aloud. If the consequence does not change anything, the line is a topic, not an idea.
2. **The ending.** Either cut on the payoff - the last frame is the resolved image, nothing follows it - or close the loop by making the last line the first line. A loop that only repeats the first frame reads as a trick, and a replay is not an engaged view, so a loop is never a reason to change the film.

## When a new claim arrives

Run it through this, in order, before it reaches a rule or a slide:

1. **Find the primary source.** A platform help page, a platform blog, a platform community post. If it is a press report of a platform statement, say so in the rule.
2. **Write down the date it was published and the date you read it.** A number without a read date is a rumour with a decimal point.
3. **If the source is a third party, name it and say what it measured.** A sample of 242 clips is a sample of 242 clips.
4. **If there is no source, the claim becomes DECK'S OWN** and its number does not get printed. It may still become a rule, as craft, but the number stays out.
5. **If a simulator needs a number to run, label it illustrative beside the control that changes it** - never in a headline, where it will be quoted as fact.

## The page

`workflows/shorts-systems-2026/index.html` is the interactive version of these six: one self-contained file, no external requests. Every module carries its status tag, and every simulator is labelled as showing a shape rather than predicting a number. If this file and the page ever disagree, this file is the rule and the page is the demo.

## Sources

| Source | Date | Used for |
|---|---|---|
| YouTube Help, support.google.com/youtube/answer/16559650 | read 11 Dec 2026 | the opening seconds decide |
| YouTube Community, support.google.com/youtube/thread/470890423 | 1 Oct 2026 | originality; re-uploads lose reach |
| blog.youtube/inside-youtube/engaged-views-youtube-explained | 19 Aug 2026, effective 24 Aug 2026 | view vs engaged view |
| Tubefilter, custom Shorts thumbnails for all creators | 25 Nov 2026 | cover rollout |
| Tubefilter, Shorts thumbnails for Partner Programme channels | 24 Jul 2026 | cover launch |
| ppc.land, Shorts thumbnails and the missing A/B test | Jul 2026 | 99.9 percent feed figure, 3:2 crop, no A/B |
| Marketing Trends Congress 2026, paper_professor_DOST_HUANG.pdf | 2026 | N=242 cut-style experiment |
| Benzinga, YouTube's Shorts chief on posting myths | Aug 2023 | no time-of-day priority, no upload threshold |
| OutlierKit, transcript compilation of the Aug 2023 Creator Insider Q&A | read 11 Dec 2026 | the seed test, in YouTube's own words |

## What this file does not do

- It does not render, encode, or publish anything.
- It does not judge a film. `gate.py` does that, on measured parity with a measured source.
- It does not predict reach, retention or views, and it contains no target for any of them.
- It does not replace the measured source. A film is still built against a profile, and the profile still comes from `build/deconstruct.py`.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md). Apply them to **shorts-systems-2026** — What happens to a Short after it is rendered. Six systems a creator can work on - the distribution gate, the first seconds, the pacing, the engagement, the cover, the upload clock - each carrying its evidence status, its
- **Candidates:** generate diverse implementation/skill candidates differing by boundary, contract, algorithm, instruction structure, example, and guardrail; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** correctness/task success 35, simplicity/maintainability 20, performance/cost 15, safety 15, regression resistance 15.
- **Hard gates:** contracts frozen; tests/evals pass; no secret leakage; no unrelated feature removal; errors surfaced honestly.
- **Evidence:** benchmark/test suite, diff/ripple review, runtime evidence, regression ledger; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** verify the integrated system in its real environment, not isolated snippets; then run the repo final-whole climb before ship/publish.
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
