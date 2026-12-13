# The studio story method, with its sources

What the big animation studios do that a 20-60 s film can borrow, and what is only folklore. Read this
when a film feels structurally wrong and the but/therefore test has already passed.

## 1. The three pillars (Lasseter)

John Lasseter, in the Cooper Hewitt exhibition text for *Pixar: The Design of Story*: a film needs a
story that grips, characters you cannot forget and that are appealing, and a world you believe. The same
text says story sits at the centre of Pixar's design process, so every design decision is answerable to
it. https://collection.cooperhewitt.org/exhibitions/102147315/text/ [مصدر]

For this lane the useful part is the third pillar: a stick figure world is believable only if its rules
are consistent (one ground band, one light direction, one scale reference). A world that changes rule
between shots reads as cheap, not stylised.

## 2. The 22 Pixar rules are not Pixar's

Emma Coats, a story artist at Pixar at the time, posted 22 things she had learned from colleagues on
Twitter in 2011. They are her personal notes and she did not call them rules; the label was added by
everyone else. https://prolost.com/blog/2013/12/4/pixars-22-rules-of-story-analyzed.html [مصدر]
Full text in order: https://screencraft.org/blog/pixars-22-rules-storytelling-with-movie-stills/

The ones this lane actually uses, and where they land:

| Coats | Meaning | Where it is already applied |
| --- | --- | --- |
| 4 | Once upon a time / every day / one day / because of that / because of that / until finally | `story-and-hook` §3, but/therefore |
| 5 | Simplify, focus, combine characters, hop over the forks | one film, one idea |
| 6 | Give the character what he is good at, then put its opposite in front of him | the two poles (`virtue-staging`) |
| 7 | Decide the ending before the middle | the last beat is written first, then the echo |
| 13 | A character needs an opinion; passivity is poison | the counter panel argues a position |
| 16 | Stakes: what happens if he fails? | the number that does not move |
| 19 | Coincidence that gets a character into trouble is fine; coincidence that gets him out is cheating | the verdict must come from the counted behaviour |
| 22 | The essence of the story, in the most economical way | the one line |

The rest are about features and ensembles and do not earn a place in a 30 s film.

## 3. The process worth copying (Catmull)

Ed Catmull, *Creativity, Inc.* (2014): first drafts are ugly babies and must be tolerated, and the
Braintrust gives candid notes with no authority to mandate a change.
https://www.fastcompany.com/3027135/inside-the-pixar-braintrust [مصدر]

Two things transfer exactly:
1. A reviewer who is not the author, and who cannot order the fix. `production-skills`' `qa-review`
   already requires the same separation; this is its origin story.
2. The story reel: a timed storyboard with temporary voice, shown before production.
   https://commoncog.com/product-development-iterated-taste/ [مصدر ثانوي] Here the equivalent is the
   animatic pass on the spec before the render, and `build/spec_check.py` is what makes it cheap.

## 4. Motion (Disney, Lasseter 1987)

The eleven principles (squash and stretch, timing, anticipation, staging, follow-through,
straight-ahead / pose-to-pose, slow in and out, arcs, exaggeration, secondary action, appeal) come from
Thomas & Johnston's *The Illusion of Life* (1981) and were applied to 3D by Lasseter in 1987.
https://education.siggraph.org/static/HyperGraph/animation/character_animation/principles/prin_trad_anim.htm
[مصدر] `movement-and-animation` owns the mechanics; `references/acting.md` owns the performance.

## 5. What does not transfer

- Pixar makes 90-minute features with large teams. This lane makes 20-60 s films with one idea. The
  measure of success is different, and a rule justified only by Pixar doing it is `[ممارسة]` borrowed
  from another scale, not a law. [مصدر]
- Nobody outside Pixar has published their internal recipe. Everything above is public material.

## Origin

Adapted from `Roushdy-Hegazy/animation-studio` (MIT, forked 13 Dec 2026)
`02-story-authoring/skills/hollywood-story-craft/`. The source table and the Coats correction are kept;
the applications were rewritten against what this lane already does, so nothing here repeats
`story-and-hook`'s own rules.
