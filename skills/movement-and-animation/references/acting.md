# Acting: body, then eye, then mouth

The performance layer under `../SKILL.md`. `movement-and-animation` owns the mechanics (contacts,
weight, easing). This file owns what the figure is feeling, and how little of it a stick figure can
carry.

## 1. Sources

| Source | What it lets us say | Mark |
| --- | --- | --- |
| Ed Hooks, *Acting for Animators* (Routledge, 5th ed. 2023). https://www.routledge.com/Acting-for-Animators/Hooks/p/book/9781032266473 | Acting is a process of exposing, not hiding. Thinking leads to a decision, emotion leads to an action. "Animate the thought": the idea in the character's head moves the body. | [مصدر] |
| Lasseter, 1996 lecture (via AWN). https://www.awn.com/animationworld/performance-and-acting-animators | The order is body, then eyes, then mouth. | [مصدر] |
| Thomas & Johnston, *The Illusion of Life* (1981). https://www.frankanollie.com/PhysicalAnimation.html | Staging, anticipation, follow-through, exaggeration, appeal. Appeal means a design or a movement the audience enjoys watching, not a pretty one. | [مصدر: مرجع] |
| Richard Williams, *The Animator's Survival Kit*. https://www.faber.co.uk/9780571238347-the-animators-survival-kit/ | Weight, timing, spacing. A movement is the relationship between two poses, not a picture. | [مصدر: مرجع] |
| Preston Blair, *Cartoon Animation*. https://walterfoster.com/walter-foster-book/cartoon-animation-with-preston-blair-revised-edition/ | The animator's work is the actor's work; the body and the pose are the tools. | [مصدر] |
| Sherri Widen & Russell. https://pubmed.ncbi.nlm.nih.gov/21038948/ | Children start with two broad categories (positive / negative) and differentiate gradually. | [مصدر] |
| Lisa Feldman Barrett 2019. https://pmc.ncbi.nlm.nih.gov/articles/PMC6640856/ | Reading an emotion from a face alone is unreliable; context supplies the meaning. | [مصدر] |
| Ekman & Friesen, FACS. https://www.paulekman.com/facial-action-coding-system/ | A vocabulary for describing facial movement in action units. We use it as words, never as a measurement. | [مصدر] |

## 2. The order, and what each step means for a stick figure

1. Body first: the line of action. One line describes the state. A stick figure has no shoulders and no
   mouth, so the spine curve and the tilt of the head are the whole performance. Get this wrong and no
   amount of eye work saves the shot. [مصدر + ممارسة]
2. Anticipation. A small move the wrong way before the main move. On a two-pixel limb it must be
   exaggerated or it does not exist on screen. [مصدر: Illusion of Life]
3. The eye. Two dots carry the direction of attention: where the figure looks is what it thinks about,
   and a blink is a change of mind. This is the most legible acting tool the figure has.
   [مصدر: Lasseter + ممارسة]
4. The brow, if the rig has one. Fastest-changing element, smallest travel. If the design has no brow,
   skip it rather than invent one: a floating eyebrow on a stick figure reads as a bug.
5. The mouth last, and lightly. Speech comes from the body and the mouth completes it. In a silent film
   there is no mouth, so the film supplies the sound of a thought through timing instead: the hold, the
   pause, the too-quick exit. [ممارسة]
6. The hold. A deliberate stillness after a movement is what makes the feeling land. Without a hold
   everything reads as fussy. One hold per beat, never two stacked. [مصدر: Illusion of Life]
7. Appeal. Even the sad beat is enjoyable to watch. If a shot is unpleasant without being funny or
   moving, redesign the shot rather than the emotion.

## 3. What not to ask of this figure

- Do not write a facial emotion into the spec that the design cannot hold (shame, embarrassment,
  irony). Ask for the pose instead: the turned back, the dropped hand, the step back. Barrett's point
  applies twice here: the context carries the meaning, so the object and the situation do the work.
- Do not animate a sad face. Animate what the figure does about being sad: sits down, stops, puts the
  object back.
- Do not use a frozen frame as a hold. A hold has breath in it: a one-frame settle, a small drift. A
  literal still is the static-image failure the gate already refuses.

## 4. How it is checked

- The spec's `motion` per shot names body / prop / camera, and the gate refuses a shot whose only motion
  is the camera.
- The motion strip is read frame by frame: is the line of action different at the start and the end of
  the beat? If the silhouette is the same, the shot has no performance.

## Origin

Adapted from `Roushdy-Hegazy/animation-studio` (MIT, forked 13 Dec 2026)
`02-story-authoring/skills/performance-and-emotion/`. That file is written for a designed character with
a face, for children 3-10; the study table is kept, the application is rewritten for a faceless figure
and an adult viewer. Its children's rules (broad emotion categories, "shiny eyes are enough at 3-6")
were not carried over.
