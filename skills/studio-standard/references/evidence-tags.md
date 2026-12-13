# Evidence tags

Every rule in this studio says where it came from. One of three marks, on the rule itself:

| Mark | Means | What it costs to write |
| --- | --- | --- |
| **[مصدر]** source | A named document states it, and the rule gives the name, the link and the date it was read. | You opened it. An abstract, a publisher page or a search snippet is `[مصدر: مرجع]` and you say so. |
| **[ممارسة]** practice | A working rule: it shipped a film and was measured on the encoded file, or the owner asked for it, or it was read off one torn-down video. | You can name the film, the video id, the number and the date. |
| **[فرضية]** hypothesis | A guess, written down so it can be tested. | It never reaches the owner as fact and never becomes a gate threshold. |

A rule with no mark is not ready. It stays out of a skill until it has one.

## The four things this changes

1. **A hypothesis is not a threshold.** `virality-and-algorithm/references/shorts-metrics.md` already
   says this for retention bands. It holds for every number a gate reads: a gate may only refuse a
   film on a `[مصدر]` or a `[ممارسة]` measured here. A `[فرضية]` threshold is a printed note.
2. **One claim, one mark.** A paragraph that cites a study and then adds a guess is two paragraphs.
   Split it. Most of the damage comes from a true sentence standing next to an invented one.
3. **A borrowed number keeps its borrow.** A figure measured on someone else's channel, or on adult
   viewers, or on news articles, is `[ممارسة]` at best and it names what it was measured on. It does
   not become a fact about his audience.
4. **What is not proven is registered, not deleted.** Unproven claims live in `/UNVERIFIED.md` at the
   repo root, one line each: the claim, the file it appears in, what would settle it. A rule that
   points at an unproven claim links to it.

## How it sits on the marks the studio already uses

The teardown lessons carry a subject mark and a source: `[presentation]`, `[caption]`, `[teardown]`,
`[qa]`, each ending `(source: <video id>, N views)`. That is one axis, the subject, plus the citation.
The evidence mark is the second axis, and it is the one that was missing: a `[caption]` lesson read
off a single video is `[ممارسة]`, not a law of the platform, and the mark has to say so.

So a finished rule reads:

> [caption] [ممارسة] A live counter is the cheapest text in the studio: one number per panel, same
> unit on both sides, changing five or more times. (source: 1Yy3KW4pJv8, 12,122,879 views, read 11 Dec 2026)

## Where each file carries its marks

- **A skill:** every rule that a person would otherwise take as fact. Not every sentence: a rule of
  grammar in a caption guide needs no mark, a claim about how viewers behave does.
- **A gate rule (`rules/*.json`, `gate-rules.json`):** one `evidence` field per rule or rule group, with
  the mark and, for `[مصدر]`, the name. The gate prints it beside the number it refuses on.
- **A reference file of research:** the mark on every row of the table, which is how
  `animation-studio`'s skill files do it.
- **`UNVERIFIED.md`:** the register itself. Nothing in it may be quoted to the owner as fact.

## Origin and licence

Adapted, not copied, from `Roushdy-Hegazy/animation-studio` (forked to `moaazroushdy/animation-studio`
on 13 Dec 2026), where every rule is tagged `[مصدر]` / `[ممارسة]` / `[فرضية]` and the unproven claims
are collected in `research/UNVERIFIED.md`. That repository is MIT. The rule here is rewritten for this
studio's two lanes, its existing subject marks and its own gate.
