# Skills library - one library, one standard

Version: 1.1.12
Changelog: `skills/CHANGELOG.md`

Path: `skills/<name>/SKILL.md`, relative to the repository root. This is the only copy of the skills.
Every lesson inside carries its source video id and view count. A rule with no source is not a rule.

Manifest generated 2026-12-11 23:09 in the builder's local time. The digest below does not depend on it: it is sha256 over relative paths and file contents only, so the same library gives the same digest on any machine.

**Library digest: `a7a4352671caeca7e4e8f56b77a1be61e1b0454c02d2a818b6d30b4c81f7200f`**

Digest = sha256 over the sorted `<path> <sha256>` lines of the 85 files below. It changes whenever any file in the library changes. A gate verdict that cites a different digest was gated on a different library.

Every file in every skill directory is hashed, helper scripts included (`qa-gate/check.py` and anything beside it). Compiled artifacts (`__pycache__/`, `*.pyc`) are skipped.

## Skills (23)

| skill | files | lines | skill sha256 | last changed | what it covers |
| --- | --- | --- | --- | --- | --- |
| agent-design | 1 | 78 | `f5bf1fb86dea` | 2026-12-11 19:28 | Design the production crew as agents: who owns what artifact, in what order, with what input and output format, and how the work is checked between st |
| art-direction | 1 | 104 | `-` | 2026-12-11 22:35 |  |
| character-design | 2 | 102 | `56fec20abbaf` | 2026-12-11 19:28 | Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it befor |
| cinematography | 3 | 144 | `1187d33aad64` | 2026-12-11 19:28 | Decide where the camera stands, what it sees and how it moves, for every shot of a 2D or code-rendered film. Load it when writing a shot list or when  |
| colour-and-grade | 1 | 70 | `b0db2d5dd528` | 2026-12-11 19:28 | Choose the palette, assign meaning to each colour, and grade the film so it reads on a phone. Load it at the start of any film, when a frame looks mud |
| costume-and-wardrobe | 1 | 54 | `5f678435e351` | 2026-12-11 19:28 | Decide what each character wears and what it says before they speak, for stickman, icon or drawn casts. Load it when a film has recurring characters,  |
| creative-script | 5 | 217 | `fed19a68e356` | 2026-12-11 19:28 | Idea generation and line writing. Every film starts from a named, proven video with its view count and reuses that video's idea structure - the same t |
| drawing-and-colour | 1 | 105 | `0f0efb67af0e` | 2026-12-11 23:06 | Draw the frame itself, before any grade: the layer stack, the single ground band, the cast's colour budget, the staging sizes that survive a muted pho |
| edit-and-rhythm | 4 | 247 | `215e7f32f71b` | 2026-12-11 19:28 | Assemble the cut: where cuts land, how long shots hold, what transitions mean, and how the film breathes. Load it when joining shots, when a film feel |
| lighting | 1 | 56 | `7dd7198cb495` | 2026-12-11 19:28 | Decide what is lit, from where, and how much, in every shot of a code-rendered or drawn film. Load it when a frame looks flat, muddy, or when the subj |
| marketing-and-distribution | 1 | 33 | `23cfa8c126ff` | 2026-12-11 19:28 | Title, thumbnail frame, description, hashtags, channel handle and posting packaging for a short. Load it after the film is cut and before anything is  |
| movement-and-animation | 4 | 226 | `61b6df094ed0` | 2026-12-11 19:28 | Make motion believable and correct: pose to pose, contacts, weight, easing, anticipation, follow-through, and how a body moves when it is tired, heavy |
| production-design | 2 | 95 | `2fc8d0d72c3f` | 2026-12-11 19:28 | Build the world of the film: the set, the props, the scale, the layout and where the eye lands. Load it after the script and before the shot list, and |
| qa-gate | 4 | 123 | `8ab5fc8dd73f` | 2026-12-11 19:28 | The last gate before a film goes to the client. Load it before every delivery and after any change to a film. It runs the measured checks on the encod |
| references | 18 | 788 | `-` | 2026-12-11 19:28 |  |
| render-pipeline | 1 | 94 | `da0db949324a` | 2026-12-11 19:28 | Build the film file: deterministic frames from a single timeline, Arabic-correct captions, audio mux, encode and delivery specs. Load it when writing  |
| scene-description | 1 | 85 | `b7df3fb36256` | 2026-12-11 19:28 | The shot spec. Write every shot so a renderer or another person can build it without guessing: what is on screen, where every figure and prop is, the  |
| sound-and-music | 3 | 145 | `3fb78f4fe477` | 2026-12-11 19:28 | Design the sound of a film: the bed, the foley on every visible action, the silences, and the mix levels. Load it for every film with sound, and when  |
| story-and-hook | 4 | 268 | `536c35b1dd07` | 2026-12-11 19:28 | Write the idea, the hook, the beat sheet and the caption script for a short film, and rewrite a film that a viewer did not understand. Load it before  |
| studio-standard | 4 | 210 | `335cc246d9ff` | 2026-12-11 23:06 | The house bar for every video this studio makes, for any topic, length or channel. Load it first, before any other studio skill. It holds the clarity  |
| success-factors | 3 | 229 | `6160df84f974` | 2026-12-11 19:28 | The hundred factors that make short videos succeed, each written as a rule with the check that proves it. Load it when planning a film and again befor |
| titan-business-growth | 12 | 2007 | `689604fc43cb` | 2026-12-11 19:28 | Turn a business brief into a marketing plan and the film plan that goes with it. Runs five phases in order - market and business model, offer architec |
| virality-and-algorithm | 3 | 93 | `000e0b9d0eaa` | 2026-12-11 19:28 | The critic role. Reads a finished film against measured patterns from videos above 13M views and can fail a film that the technical gate and the grade |

## Library-level files

| file | lines | sha256 | last changed |
| --- | --- | --- | --- |
| CHANGELOG.md | 197 | `0f8f81768bf92ee4af1dbc0e5204712427e5add88f9f915412d6219364376467` | 2026-12-11 23:09 |
| build_rules.py | 114 | `a851c77778bfaa0c8768db8135d2e52f27109a35340e46ea7a196cff58cbdc0a` | 2026-12-11 19:45 |
| build_manifest.py | 154 | `14d42e70d9e9662e09f646eb294e884fded0d3f97687402e6dbadd37ab44ef98` | 2026-12-11 23:09 |
| gate_rules.src.json | 356 | `a2b3b1817b34f36b6ceec340481599cdb24f630e781a061a2f4b0c2f9e035e2e` | 2026-12-11 19:45 |
| rules.json | 1656 | `fa7839f4ff8d7e65fb918633e44a4da907c4988a29924a7f0ffeed21b53d6425` | 2026-12-11 19:45 |

## Every file, with its hash

| file | lines | bytes | sha256 | last changed |
| --- | --- | --- | --- | --- |
| CHANGELOG.md | 197 | 24889 | `0f8f81768bf92ee4af1dbc0e5204712427e5add88f9f915412d6219364376467` | 2026-12-11 23:09 |
| agent-design/SKILL.md | 78 | 4040 | `f5bf1fb86dea0b6ca8c865f8cd8e6bed1b1099d6a777cdcf4b717633dd5b5e31` | 2026-12-11 19:28 |
| art-direction/GAP-STUDY.md | 104 | 6332 | `8dff709da0f097e81a8e51d9b7872f481c2abb726de37c38eb4c7a22ac2060b2` | 2026-12-11 22:35 |
| build_manifest.py | 154 | 6386 | `14d42e70d9e9662e09f646eb294e884fded0d3f97687402e6dbadd37ab44ef98` | 2026-12-11 23:09 |
| build_rules.py | 114 | 5086 | `a851c77778bfaa0c8768db8135d2e52f27109a35340e46ea7a196cff58cbdc0a` | 2026-12-11 19:45 |
| character-design/SKILL.md | 48 | 4649 | `56fec20abbaf726e4f25d634efba64db4b3072b869834bf8ece0b439fa605703` | 2026-12-11 19:28 |
| character-design/references/trait-readability.md | 54 | 3321 | `0970575542f3344c04353cd4a309e07977ec7fcbbe1f7a3920e088edb4f11967` | 2026-12-11 19:28 |
| cinematography/SKILL.md | 77 | 7953 | `1187d33aad64123098adb82586bc7aa728f1b8ca3c00780ac4858f24aaf5b922` | 2026-12-11 19:28 |
| cinematography/evals/evals.json | 24 | 1073 | `f74fa3213e1f18459f54a8d1a47534f5c7ba9d2d9a9008c8fac68c5bab254521` | 2026-12-11 19:28 |
| cinematography/references/details-law.md | 43 | 2234 | `8e9acbcfe4585c3813d2c869314eb8a03731add9f68c0bc5ce1e79db60c5980a` | 2026-12-11 19:28 |
| colour-and-grade/SKILL.md | 70 | 4175 | `b0db2d5dd528dfe6dbe414e8ce107db05e9b1ab0ef82d06d52431eb48d8f517a` | 2026-12-11 19:28 |
| costume-and-wardrobe/SKILL.md | 54 | 3075 | `5f678435e35152c7a6e51f2a858d6b2cbd45fc0338886eb3c8cc4d07e356a36a` | 2026-12-11 19:28 |
| creative-script/SKILL.md | 65 | 6370 | `fed19a68e3564149c1db72132e31fc6253f38fd25734f2dda7ffb5a4913e3e4b` | 2026-12-11 19:28 |
| creative-script/evals/evals.json | 25 | 1180 | `8710e52166abd5a54555e6ac3b671d3269016abff6bc56bd371cd5469dd66242` | 2026-12-11 19:28 |
| creative-script/references/ar-ai-tells.md | 63 | 3456 | `71e740d3042a3e21fa3f0346ff450ba792c6a532e37502943d7cb02ee26daa47` | 2026-12-11 19:28 |
| creative-script/references/ar-ai-tells.src.json | 35 | 757 | `5df18291d871d1ab217b03e2205a61b87ca90bf5eca11047b0d1d6d7a3ed9dce` | 2026-12-11 19:28 |
| creative-script/references/localization-parity.md | 29 | 1474 | `6632362e070325ff2b43d114af9320dad6fc4a6a0b2a2a794459c803cbc60c17` | 2026-12-11 19:28 |
| drawing-and-colour/SKILL.md | 105 | 9905 | `0f0efb67af0ecc80ddb4821df01a70a99108caac5b0fb6f5d4a912e833c7a045` | 2026-12-11 23:06 |
| edit-and-rhythm/SKILL.md | 117 | 11732 | `215e7f32f71be1699901aa9d5652ccfe9a73d6c82b43c6760376bc1966bebec1` | 2026-12-11 19:28 |
| edit-and-rhythm/evals/evals.json | 24 | 997 | `c439076d36391ead8885a5c050159711e0b72da0ea8a13cb1ec98a3005a8098d` | 2026-12-11 19:28 |
| edit-and-rhythm/references/cut-templates.md | 38 | 2010 | `e6b3f9fa6837e6a5b92a34a582827ec1099d6428e8ca9c6c624307f6cd934daf` | 2026-12-11 19:28 |
| edit-and-rhythm/references/motion-escalation.md | 68 | 3664 | `b1f11e448d271853abb9ec3ce2407701c8b94d1dff19c212550cfe73f351d2b8` | 2026-12-11 19:28 |
| gate_rules.src.json | 356 | 15240 | `a2b3b1817b34f36b6ceec340481599cdb24f630e781a061a2f4b0c2f9e035e2e` | 2026-12-11 19:45 |
| lighting/SKILL.md | 56 | 4905 | `7dd7198cb49574b5b07794c16c156b37fe3d7df9cd1f8d3c1fe488be21d0134d` | 2026-12-11 19:28 |
| marketing-and-distribution/SKILL.md | 33 | 6599 | `23cfa8c126ff4633ccd81ee10bb7746e280517f20a3df3a8f0bec32791e5ff29` | 2026-12-11 19:28 |
| movement-and-animation/SKILL.md | 146 | 14485 | `61b6df094ed0e80d04422f1ea30a99a11dfe9b145dda258bc7c96c366aafc63c` | 2026-12-11 19:28 |
| movement-and-animation/evals/evals.json | 24 | 966 | `bbe248bdbf80effeb3466024437eabcfbd2c15e4053e9cd777ea93f64b8bf3b7` | 2026-12-11 19:28 |
| movement-and-animation/references/idle-and-contact.md | 33 | 1728 | `9ba08c9e9ec463561230d844475287389ddc2c69be81a46ba2b4820150834f50` | 2026-12-11 19:28 |
| movement-and-animation/references/motion-escalation.md | 23 | 1417 | `584e6b07cce74c3016943beb372fb6a2c0ea2093262139b76bab5edb6c360d67` | 2026-12-11 19:28 |
| production-design/SKILL.md | 50 | 4567 | `2fc8d0d72c3f4b707c4949dc9724af789c216add06d937dfa0f046855cf21ba6` | 2026-12-11 19:28 |
| production-design/references/depth-layers.md | 45 | 2653 | `7fdc817fb883f907500613b5a916924e97f0aafed404cfd465b940b87d779c64` | 2026-12-11 19:28 |
| qa-gate/SKILL.md | 8 | 562 | `8ab5fc8dd73f76f7590628a551425ace24be8d88582702b13bb8feb8b40bb078` | 2026-12-11 19:28 |
| qa-gate/check.py | 60 | 2736 | `e8f41e27ab4670d2b9e40d6be82c252d6f38a1e432f78daef2dfe37826fd4d6b` | 2026-12-11 19:28 |
| qa-gate/evals/evals.json | 24 | 890 | `d92e38027c42b4329e77b7b2db85b956605205a233b1dee2ec0df2ac82b90145` | 2026-12-11 19:28 |
| qa-gate/references/readability-tests.md | 31 | 1934 | `6ca857506c198489474ce2c7c070f8bbb902ee2a3ba1b48952cb2253b20a338d` | 2026-12-11 19:28 |
| references/ar-ai-tells.md | 63 | 3456 | `71e740d3042a3e21fa3f0346ff450ba792c6a532e37502943d7cb02ee26daa47` | 2026-12-11 19:28 |
| references/ar-ai-tells.src.json | 35 | 757 | `5df18291d871d1ab217b03e2205a61b87ca90bf5eca11047b0d1d6d7a3ed9dce` | 2026-12-11 19:28 |
| references/audio-by-number.md | 60 | 2897 | `a45e32a1f0dd6fb30f673099a4c8c13ad1bfdb0959da2025dd49748f249b5d29` | 2026-12-11 19:28 |
| references/brand-context.md | 47 | 2404 | `b010cb5d1b041b0a7ce920a915e9e509fe48a736ec158ad382fdaefaa1451140` | 2026-12-11 19:28 |
| references/cut-templates.md | 38 | 2010 | `e6b3f9fa6837e6a5b92a34a582827ec1099d6428e8ca9c6c624307f6cd934daf` | 2026-12-11 19:28 |
| references/depth-layers.md | 45 | 2653 | `7fdc817fb883f907500613b5a916924e97f0aafed404cfd465b940b87d779c64` | 2026-12-11 19:28 |
| references/details-law.md | 43 | 2234 | `8e9acbcfe4585c3813d2c869314eb8a03731add9f68c0bc5ce1e79db60c5980a` | 2026-12-11 19:28 |
| references/hooks-and-titles.md | 57 | 2852 | `c3431bedac295cc82bd857e43b76a143bbf4a1c762319f389eb3242ed2000058` | 2026-12-11 19:28 |
| references/idle-and-contact.md | 33 | 1728 | `9ba08c9e9ec463561230d844475287389ddc2c69be81a46ba2b4820150834f50` | 2026-12-11 19:28 |
| references/localization-parity.md | 29 | 1474 | `6632362e070325ff2b43d114af9320dad6fc4a6a0b2a2a794459c803cbc60c17` | 2026-12-11 19:28 |
| references/motion-escalation.md | 68 | 3664 | `b1f11e448d271853abb9ec3ce2407701c8b94d1dff19c212550cfe73f351d2b8` | 2026-12-11 19:28 |
| references/readability-tests.md | 31 | 1934 | `6ca857506c198489474ce2c7c070f8bbb902ee2a3ba1b48952cb2253b20a338d` | 2026-12-11 19:28 |
| references/refusal-list.md | 25 | 1750 | `9bbca390f9523fcb1a3ccb2eb7253f647f4e993df12545219377151c8fc993ce` | 2026-12-11 19:28 |
| references/retro-loop.md | 43 | 1881 | `dd85cd9695c25a9818167f81d8d0ae2b3c45b58ce56a9dabfc1a725d0004f97f` | 2026-12-11 19:28 |
| references/shorts-algorithm-2026-12.md | 53 | 3311 | `d437ae19bf9487b36b391e48ca037383b745a6030456fdd0400aa542b46adccc` | 2026-12-11 19:28 |
| references/shorts-metrics.md | 35 | 1736 | `c75ee63b5dcdfd379701fd4c06f81c4d96594333d1946ce8074a9c390c96231f` | 2026-12-11 19:28 |
| references/trait-readability.md | 54 | 3321 | `0970575542f3344c04353cd4a309e07977ec7fcbbe1f7a3920e088edb4f11967` | 2026-12-11 19:28 |
| references/turn-test.md | 29 | 1689 | `8fb44bc6fc08274906fc5a692cb2cbffe250277613ec64f9dbab3220fcd59aa1` | 2026-12-11 19:28 |
| render-pipeline/SKILL.md | 94 | 4229 | `da0db949324aa871fdea6f29385424b88e0c5f0574743883f71bcccb4ce3c30c` | 2026-12-11 19:28 |
| rules.json | 1656 | 75861 | `fa7839f4ff8d7e65fb918633e44a4da907c4988a29924a7f0ffeed21b53d6425` | 2026-12-11 19:45 |
| scene-description/SKILL.md | 85 | 6938 | `b7df3fb36256584e4cb80b9b78aec67d0a7f6cf27c5255f9501048c0f026e190` | 2026-12-11 19:28 |
| sound-and-music/SKILL.md | 61 | 4856 | `3fb78f4fe4777cf346e0aec65a3446833aa7c34fd106245f57d4a6c86ded6791` | 2026-12-11 19:28 |
| sound-and-music/evals/evals.json | 24 | 1002 | `79e1fb1def6d73fc49eeae0244414f7725265439329533146ec74287e53c866e` | 2026-12-11 19:28 |
| sound-and-music/references/audio-by-number.md | 60 | 2897 | `a45e32a1f0dd6fb30f673099a4c8c13ad1bfdb0959da2025dd49748f249b5d29` | 2026-12-11 19:28 |
| story-and-hook/SKILL.md | 158 | 24541 | `536c35b1dd0714b02890c6e137f361327783f5173d3640d7866456f04014a8b9` | 2026-12-11 19:28 |
| story-and-hook/evals/evals.json | 24 | 1028 | `52d8367dca855e70a06e538936b145656ccf2b2cdcd1a0033478ec65fd9d0585` | 2026-12-11 19:28 |
| story-and-hook/references/hooks-and-titles.md | 57 | 2852 | `c3431bedac295cc82bd857e43b76a143bbf4a1c762319f389eb3242ed2000058` | 2026-12-11 19:28 |
| story-and-hook/references/turn-test.md | 29 | 1689 | `8fb44bc6fc08274906fc5a692cb2cbffe250277613ec64f9dbab3220fcd59aa1` | 2026-12-11 19:28 |
| studio-standard/SKILL.md | 114 | 20656 | `335cc246d9ff3fe884c9f627e7d94b7e9d94698241bf125c094fd88292fabd11` | 2026-12-11 23:06 |
| studio-standard/evals/evals.json | 24 | 1151 | `34f908a0f877ecf79f3ad88111ea639bcdfffaa86c346c2e3a41e47387135785` | 2026-12-11 19:28 |
| studio-standard/references/brand-context.md | 47 | 2404 | `b010cb5d1b041b0a7ce920a915e9e509fe48a736ec158ad382fdaefaa1451140` | 2026-12-11 19:28 |
| studio-standard/references/refusal-list.md | 25 | 1750 | `9bbca390f9523fcb1a3ccb2eb7253f647f4e993df12545219377151c8fc993ce` | 2026-12-11 19:28 |
| success-factors/SKILL.md | 162 | 11354 | `6160df84f97424ea2095837c64b9cb5a31cc151b165bb24ede0075511b2f9795` | 2026-12-11 19:28 |
| success-factors/evals/evals.json | 24 | 961 | `da1774bf55493f38c744f172e66253817daf457a9abc575e97d4a7bd9f965e6e` | 2026-12-11 19:28 |
| success-factors/references/retro-loop.md | 43 | 1881 | `dd85cd9695c25a9818167f81d8d0ae2b3c45b58ce56a9dabfc1a725d0004f97f` | 2026-12-11 19:28 |
| titan-business-growth/SKILL.md | 177 | 13733 | `689604fc43cb44c3f2639ac634b60a42457ab85eeb5b702b60d5ab9f14e7d822` | 2026-12-11 19:28 |
| titan-business-growth/briefs/shorts-studio.brief.json | 325 | 16295 | `14a4b916cede2298520c9714d424affb79093abcf5705ea051ea625f6329490b` | 2026-12-11 19:28 |
| titan-business-growth/film_handoff.py | 101 | 4616 | `b019e8a8c4ef08e4bcb143e0c9c7b6c38f2fdc5f11b099436a6df63a5781122c` | 2026-12-11 19:28 |
| titan-business-growth/generate.py | 614 | 27702 | `f22e67e9bcd049900ca470b8c5e4def4ea2ab8503c1933514d530f7fec59b91c` | 2026-12-11 19:28 |
| titan-business-growth/references/attention-and-content.md | 98 | 5946 | `7736bf96db8741ec710a06ee9fe21722d0b9c6e552b900062acb4128c51dd5d7` | 2026-12-11 19:28 |
| titan-business-growth/references/hooks-and-angles.md | 84 | 5232 | `8286608a0bc9920081d5a483cf8bf50538c0cd784b88ae00a51003f0094e8b3a` | 2026-12-11 19:28 |
| titan-business-growth/references/landing-page-copy.md | 81 | 4984 | `86c5e88c6cf2d22c72c2e71f2d0d5e895c6326f14bcfb7340dc81865ffeccc44` | 2026-12-11 19:28 |
| titan-business-growth/references/market-and-competitor-audit.md | 123 | 6167 | `9b0d45be6854914c95249f6c24e0250b0af4457d21eaff7a7822dc6d5f353611` | 2026-12-11 19:28 |
| titan-business-growth/references/objection-handling.md | 71 | 4942 | `c45aafd7ac415e53fedbe61dbbd9bf2a1dfb8a3db9ff6d933beb628c6bf0cad7` | 2026-12-11 19:28 |
| titan-business-growth/references/offer-construction.md | 112 | 6725 | `a0489f257b48d9dc138d960b5f6da365db469a4adf1052927252263bb3ca5ee0` | 2026-12-11 19:28 |
| titan-business-growth/references/output-format.md | 127 | 6303 | `ee6889d50b9c4ddcbde174514d46768d7a7adf3ea9086260dcf179f1ea254cb6` | 2026-12-11 19:28 |
| titan-business-growth/references/pricing-and-guarantees.md | 94 | 6315 | `4fa525b88a78c07040130728fb94574b47b37f24903ba682f5b74d275c85729c` | 2026-12-11 19:28 |
| virality-and-algorithm/SKILL.md | 34 | 4352 | `000e0b9d0eaad6bcaf6c4a264b9d9820f9a0934679d257b453997142b9edb734` | 2026-12-11 19:28 |
| virality-and-algorithm/evals/evals.json | 24 | 962 | `539be666c9e41384a3561f810d9affe0df396263761b226d667a9618fb25a147` | 2026-12-11 19:28 |
| virality-and-algorithm/references/shorts-metrics.md | 35 | 1736 | `c75ee63b5dcdfd379701fd4c06f81c4d96594333d1946ce8074a9c390c96231f` | 2026-12-11 19:28 |

## Verify

```
cd skills && python3 build_manifest.py --check
```

`--check` recomputes every hash and the digest, and exits non-zero if any file on disk differs from this manifest.
