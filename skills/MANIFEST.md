# Skills library - one library, one standard

Version: 1.1.13
Changelog: `skills/CHANGELOG.md`

Path: `skills/<name>/SKILL.md`, relative to the repository root. This is the only copy of the skills.
Every lesson inside carries its source video id and view count. A rule with no source is not a rule.

Manifest generated 2026-12-14 16:06 in the builder's local time. The digest below does not depend on it: it is sha256 over relative paths and file contents only, so the same library gives the same digest on any machine.

**Library digest: `1786a6b85f2c643b252a824955b5ed8e97ba562ae31c0d27b6be7d9593513e24`**

Digest = sha256 over the sorted `<path> <sha256>` lines of the 85 files below. It changes whenever any file in the library changes. A gate verdict that cites a different digest was gated on a different library.

Every file in every skill directory is hashed, helper scripts included (`qa-gate/check.py` and anything beside it). Compiled artifacts (`__pycache__/`, `*.pyc`) are skipped.

## Skills (29)

| skill | files | lines | skill sha256 | last changed | what it covers |
| --- | --- | --- | --- | --- | --- |
| 3d-to-ai-pipeline | 1 | 77 | `0032307d8096` | 2026-12-14 16:06 | Lock pose, camera and light in a block-out before any image is generated, then let the generation follow it. The technique behind 3D-guided image gene |
| agent-design | 1 | 78 | `f5bf1fb86dea` | 2026-12-14 16:06 | Design the production crew as agents: who owns what artifact, in what order, with what input and output format, and how the work is checked between st |
| art-direction | 5 | 1148 | `-` | 2026-12-14 16:06 |  |
| attention-and-curiosity | 1 | 308 | `00d565868b97` | 2026-12-14 16:06 | Why a stranger stops, stays, and finishes a stickman Short: the science of curiosity (information gap), attention mechanics, Frame 0 / first-1.5s hook |
| camera-angles | 1 | 55 | `f292d18562f9` | 2026-12-14 16:06 | Read the camera angle off a source film, write it into the plan as numbers, and refuse a shot whose rendered frame does not match it. Load it before a |
| character-design | 2 | 106 | `257419e83587` | 2026-12-14 16:06 | Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it befor |
| cinematography | 3 | 144 | `1187d33aad64` | 2026-12-14 16:06 | Decide where the camera stands, what it sees and how it moves, for every shot of a 2D or code-rendered film. Load it when writing a shot list or when  |
| colour-and-grade | 1 | 73 | `c21a69e5e014` | 2026-12-14 16:06 | Choose the palette, assign meaning to each colour, and grade the film so it reads on a phone. Load it at the start of any film, when a frame looks mud |
| costume-and-wardrobe | 1 | 54 | `5f678435e351` | 2026-12-14 16:06 | Decide what each character wears and what it says before they speak, for stickman, icon or drawn casts. Load it when a film has recurring characters,  |
| creative-script | 5 | 217 | `fed19a68e356` | 2026-12-14 16:06 | Idea generation and line writing. Every film starts from a named, proven video with its view count and reuses that video's idea structure - the same t |
| drawing-and-colour | 1 | 105 | `0f0efb67af0e` | 2026-12-14 16:06 | Draw the frame itself, before any grade: the layer stack, the single ground band, the cast's colour budget, the staging sizes that survive a muted pho |
| edit-and-rhythm | 4 | 248 | `06d0944fe0c3` | 2026-12-14 16:06 | Assemble the cut: where cuts land, how long shots hold, what transitions mean, and how the film breathes. Load it when joining shots, when a film feel |
| frame-layout | 1 | 32 | `840abc06e383` | 2026-12-14 16:06 | Place everything that is not the scene - counters, labels, verdict, call to action - on measured rules instead of on whoever draws it. Load it when a  |
| legendary-viral-shorts | 2 | 349 | `b9b327157b37` | 2026-12-14 16:06 | The ads-legendary merger (user order 2026-12-14): all 20 legendary advertising sub-skills distilled into the stickman Shorts pipeline so every film is |
| lighting | 1 | 57 | `ba10a717aca1` | 2026-12-14 16:06 | Decide what is lit, from where, and how much, in every shot of a code-rendered or drawn film. Load it when a frame looks flat, muddy, or when the subj |
| marketing-and-distribution | 1 | 33 | `23cfa8c126ff` | 2026-12-14 16:06 | Title, thumbnail frame, description, hashtags, channel handle and posting packaging for a short. Load it after the film is cut and before anything is  |
| movement-and-animation | 5 | 289 | `61b6df094ed0` | 2026-12-14 16:06 | Make motion believable and correct: pose to pose, contacts, weight, easing, anticipation, follow-through, and how a body moves when it is tired, heavy |
| production-design | 2 | 95 | `2fc8d0d72c3f` | 2026-12-14 16:06 | Build the world of the film: the set, the props, the scale, the layout and where the eye lands. Load it after the script and before the shot list, and |
| qa-gate | 4 | 123 | `8ab5fc8dd73f` | 2026-12-14 16:06 | The last gate before a film goes to the client. Load it before every delivery and after any change to a film. It runs the measured checks on the encod |
| references | 1 | 35 | `-` | 2026-12-14 16:06 |  |
| render-pipeline | 1 | 94 | `da0db949324a` | 2026-12-14 16:06 | Build the film file: deterministic frames from a single timeline, Arabic-correct captions, audio mux, encode and delivery specs. Load it when writing  |
| scene-description | 1 | 85 | `b7df3fb36256` | 2026-12-14 16:06 | The shot spec. Write every shot so a renderer or another person can build it without guessing: what is on screen, where every figure and prop is, the  |
| sound-and-music | 3 | 145 | `f094580aa8ab` | 2026-12-14 16:06 | Design the sound of a film: the bed, the foley on every visible action, the silences, and the mix levels. Load it for every film with sound, and when  |
| story-and-hook | 6 | 392 | `639acaf640a1` | 2026-12-14 16:06 | Write the idea, the hook, the beat sheet and the caption script for a short film, and rewrite a film that a viewer did not understand. Load it before  |
| studio-standard | 5 | 274 | `c808d44835e2` | 2026-12-14 16:06 | The house bar for every video this studio makes, for any topic, length or channel. Load it first, before any other studio skill. It holds the clarity  |
| success-factors | 3 | 229 | `6160df84f974` | 2026-12-14 16:06 | The hundred factors that make short videos succeed, each written as a rule with the check that proves it. Load it when planning a film and again befor |
| titan-business-growth | 12 | 2007 | `689604fc43cb` | 2026-12-14 16:06 | Turn a business brief into a marketing plan and the film plan that goes with it. Runs five phases in order - market and business model, offer architec |
| virality-and-algorithm | 5 | 177 | `000e0b9d0eaa` | 2026-12-14 16:06 | The critic role. Reads a finished film against measured patterns from videos above 13M views and can fail a film that the technical gate and the grade |
| virtue-staging | 1 | 86 | `77b596370dcd` | 2026-12-14 16:06 | Stage a value as a contest between two poles a viewer can count, instead of a slogan. The golden mean with its sources, the test that tells a stageabl |

## Library-level files

| file | lines | sha256 | last changed |
| --- | --- | --- | --- |
| CHANGELOG.md | 411 | `9a63d23ce2d810c53ff348da904721a840f2bf9d958f8d7b0e86ae1b753a6892` | 2026-12-14 16:06 |
| build_rules.py | 158 | `ccdd941113c4a9963241ea607a621a4c9679511297579067f558ed6cc3ced37a` | 2026-12-14 16:06 |
| build_manifest.py | 154 | `14d42e70d9e9662e09f646eb294e884fded0d3f97687402e6dbadd37ab44ef98` | 2026-12-14 16:06 |
| gate_rules.src.json | 521 | `c2df05b35f9702276b97086c753b63217faaee7ab996969acf94aa45cc40b1eb` | 2026-12-14 16:06 |
| rules.json | 2451 | `90cbe900e4d65de3c3385afb3cb5252fcf298e3e78037700b144b0de8002e9b4` | 2026-12-14 16:06 |

## Every file, with its hash

| file | lines | bytes | sha256 | last changed |
| --- | --- | --- | --- | --- |
| 3d-to-ai-pipeline/SKILL.md | 77 | 6149 | `0032307d8096f702ef6633bd953c9d769b5dfc5bc10ae103e7aa342d69c8cf29` | 2026-12-14 16:06 |
| CHANGELOG.md | 411 | 40077 | `9a63d23ce2d810c53ff348da904721a840f2bf9d958f8d7b0e86ae1b753a6892` | 2026-12-14 16:06 |
| agent-design/SKILL.md | 78 | 4040 | `f5bf1fb86dea0b6ca8c865f8cd8e6bed1b1099d6a777cdcf4b717633dd5b5e31` | 2026-12-14 16:06 |
| art-direction/GAP-STUDY.md | 104 | 6332 | `8dff709da0f097e81a8e51d9b7872f481c2abb726de37c38eb4c7a22ac2060b2` | 2026-12-14 16:06 |
| art-direction/references/proportions.ar.md | 104 | 7387 | `2ec86c2ce03200547b80e6670bdc77903c971a758e2f66431e34da6f148e54fa` | 2026-12-14 16:06 |
| art-direction/references/proportions.json | 590 | 14365 | `cdcf31be6db96d19c9476154175e004d04583d81a22f7db58f88367fedee810d` | 2026-12-14 16:06 |
| art-direction/references/proportions.md | 298 | 18460 | `d7e82929a138cfe6689868d1d24a14a072e3f9a5511125363b8c9c3b667d5b00` | 2026-12-14 16:06 |
| art-direction/references/proportions.svg | 52 | 6437 | `109acc66b022ae6ef9913f40d0f329081a3913fb6528d27be92ebf748d8a0f54` | 2026-12-14 16:06 |
| attention-and-curiosity/SKILL.md | 308 | 26556 | `00d565868b97f2097bb62a1ae3ac172b108e2c825bc7e1de939dd695f769ec1b` | 2026-12-14 16:06 |
| build_manifest.py | 154 | 6386 | `14d42e70d9e9662e09f646eb294e884fded0d3f97687402e6dbadd37ab44ef98` | 2026-12-14 16:06 |
| build_rules.py | 158 | 6995 | `ccdd941113c4a9963241ea607a621a4c9679511297579067f558ed6cc3ced37a` | 2026-12-14 16:06 |
| camera-angles/SKILL.md | 55 | 6058 | `f292d18562f964c59cfe8aae3473ea33eec4f833099b513f81035108560c66ca` | 2026-12-14 16:06 |
| character-design/SKILL.md | 52 | 4919 | `257419e83587087e91215b2db184106f6f7ffe20d51a0e09ae218d20d28d7508` | 2026-12-14 16:06 |
| character-design/references/trait-readability.md | 54 | 3321 | `0970575542f3344c04353cd4a309e07977ec7fcbbe1f7a3920e088edb4f11967` | 2026-12-14 16:06 |
| cinematography/SKILL.md | 77 | 7953 | `1187d33aad64123098adb82586bc7aa728f1b8ca3c00780ac4858f24aaf5b922` | 2026-12-14 16:06 |
| cinematography/evals/evals.json | 24 | 1073 | `f74fa3213e1f18459f54a8d1a47534f5c7ba9d2d9a9008c8fac68c5bab254521` | 2026-12-14 16:06 |
| cinematography/references/details-law.md | 43 | 2234 | `8e9acbcfe4585c3813d2c869314eb8a03731add9f68c0bc5ce1e79db60c5980a` | 2026-12-14 16:06 |
| colour-and-grade/SKILL.md | 73 | 4661 | `c21a69e5e01425e724559b4d82f7bf2fdbf8763c88ec2bf92e5bdca75124cd74` | 2026-12-14 16:06 |
| costume-and-wardrobe/SKILL.md | 54 | 3075 | `5f678435e35152c7a6e51f2a858d6b2cbd45fc0338886eb3c8cc4d07e356a36a` | 2026-12-14 16:06 |
| creative-script/SKILL.md | 65 | 6370 | `fed19a68e3564149c1db72132e31fc6253f38fd25734f2dda7ffb5a4913e3e4b` | 2026-12-14 16:06 |
| creative-script/evals/evals.json | 25 | 1180 | `8710e52166abd5a54555e6ac3b671d3269016abff6bc56bd371cd5469dd66242` | 2026-12-14 16:06 |
| creative-script/references/ar-ai-tells.md | 63 | 3456 | `71e740d3042a3e21fa3f0346ff450ba792c6a532e37502943d7cb02ee26daa47` | 2026-12-14 16:06 |
| creative-script/references/ar-ai-tells.src.json | 35 | 757 | `5df18291d871d1ab217b03e2205a61b87ca90bf5eca11047b0d1d6d7a3ed9dce` | 2026-12-14 16:06 |
| creative-script/references/localization-parity.md | 29 | 1474 | `6632362e070325ff2b43d114af9320dad6fc4a6a0b2a2a794459c803cbc60c17` | 2026-12-14 16:06 |
| drawing-and-colour/SKILL.md | 105 | 9905 | `0f0efb67af0ecc80ddb4821df01a70a99108caac5b0fb6f5d4a912e833c7a045` | 2026-12-14 16:06 |
| edit-and-rhythm/SKILL.md | 118 | 12022 | `06d0944fe0c3a08970950846a19adfc21307e61b2139ced27181644a4c45cf0e` | 2026-12-14 16:06 |
| edit-and-rhythm/evals/evals.json | 24 | 997 | `c439076d36391ead8885a5c050159711e0b72da0ea8a13cb1ec98a3005a8098d` | 2026-12-14 16:06 |
| edit-and-rhythm/references/cut-templates.md | 38 | 2010 | `e6b3f9fa6837e6a5b92a34a582827ec1099d6428e8ca9c6c624307f6cd934daf` | 2026-12-14 16:06 |
| edit-and-rhythm/references/dead-air.md | 68 | 3664 | `b1f11e448d271853abb9ec3ce2407701c8b94d1dff19c212550cfe73f351d2b8` | 2026-12-14 16:06 |
| frame-layout/SKILL.md | 32 | 4173 | `840abc06e3834ab4d38579a3da99dd28d1037c07dea40a67f33ff6bdec72dd37` | 2026-12-14 16:06 |
| gate_rules.src.json | 521 | 23845 | `c2df05b35f9702276b97086c753b63217faaee7ab996969acf94aa45cc40b1eb` | 2026-12-14 16:06 |
| legendary-viral-shorts/EXAMPLE.md | 72 | 3935 | `d1b218aab43a16d45737d1aa84231b4c3e4388c83c22b93b5800297978c6cce7` | 2026-12-14 16:06 |
| legendary-viral-shorts/SKILL.md | 277 | 21668 | `b9b327157b3735692c368eeb6d3bbbb93712d9df1cf40d9b7a010f20c9e292e9` | 2026-12-14 16:06 |
| lighting/SKILL.md | 57 | 5334 | `ba10a717aca18079d33825b3004cf950f2f1a2bc58c0f054d664607e102e6197` | 2026-12-14 16:06 |
| marketing-and-distribution/SKILL.md | 33 | 6599 | `23cfa8c126ff4633ccd81ee10bb7746e280517f20a3df3a8f0bec32791e5ff29` | 2026-12-14 16:06 |
| movement-and-animation/SKILL.md | 146 | 14485 | `61b6df094ed0e80d04422f1ea30a99a11dfe9b145dda258bc7c96c366aafc63c` | 2026-12-14 16:06 |
| movement-and-animation/evals/evals.json | 24 | 966 | `bbe248bdbf80effeb3466024437eabcfbd2c15e4053e9cd777ea93f64b8bf3b7` | 2026-12-14 16:06 |
| movement-and-animation/references/acting.md | 63 | 5006 | `981809f6951790f2f890fbd1b4890f6a7d10f0823613dc0d230e1d4509f718f9` | 2026-12-14 16:06 |
| movement-and-animation/references/idle-and-contact.md | 33 | 1728 | `9ba08c9e9ec463561230d844475287389ddc2c69be81a46ba2b4820150834f50` | 2026-12-14 16:06 |
| movement-and-animation/references/motion-levers.md | 23 | 1417 | `584e6b07cce74c3016943beb372fb6a2c0ea2093262139b76bab5edb6c360d67` | 2026-12-14 16:06 |
| production-design/SKILL.md | 50 | 4567 | `2fc8d0d72c3f4b707c4949dc9724af789c216add06d937dfa0f046855cf21ba6` | 2026-12-14 16:06 |
| production-design/references/depth-layers.md | 45 | 2653 | `7fdc817fb883f907500613b5a916924e97f0aafed404cfd465b940b87d779c64` | 2026-12-14 16:06 |
| qa-gate/SKILL.md | 8 | 562 | `8ab5fc8dd73f76f7590628a551425ace24be8d88582702b13bb8feb8b40bb078` | 2026-12-14 16:06 |
| qa-gate/check.py | 60 | 2736 | `e8f41e27ab4670d2b9e40d6be82c252d6f38a1e432f78daef2dfe37826fd4d6b` | 2026-12-14 16:06 |
| qa-gate/evals/evals.json | 24 | 890 | `d92e38027c42b4329e77b7b2db85b956605205a233b1dee2ec0df2ac82b90145` | 2026-12-14 16:06 |
| qa-gate/references/readability-tests.md | 31 | 1934 | `6ca857506c198489474ce2c7c070f8bbb902ee2a3ba1b48952cb2253b20a338d` | 2026-12-14 16:06 |
| references/README.md | 35 | 2308 | `ba4aea1b8bb1d1476717b1aa0f0321227ae34a9238714c785bdca65d1aae0f40` | 2026-12-14 16:06 |
| render-pipeline/SKILL.md | 94 | 4229 | `da0db949324aa871fdea6f29385424b88e0c5f0574743883f71bcccb4ce3c30c` | 2026-12-14 16:06 |
| rules.json | 2451 | 109312 | `90cbe900e4d65de3c3385afb3cb5252fcf298e3e78037700b144b0de8002e9b4` | 2026-12-14 16:06 |
| scene-description/SKILL.md | 85 | 6938 | `b7df3fb36256584e4cb80b9b78aec67d0a7f6cf27c5255f9501048c0f026e190` | 2026-12-14 16:06 |
| sound-and-music/SKILL.md | 61 | 5336 | `f094580aa8ab1305808867590dcf5eccc68d0fe0185ae4ce7f0e01b9f7ffadbe` | 2026-12-14 16:06 |
| sound-and-music/evals/evals.json | 24 | 1002 | `79e1fb1def6d73fc49eeae0244414f7725265439329533146ec74287e53c866e` | 2026-12-14 16:06 |
| sound-and-music/references/audio-by-number.md | 60 | 2897 | `a45e32a1f0dd6fb30f673099a4c8c13ad1bfdb0959da2025dd49748f249b5d29` | 2026-12-14 16:06 |
| story-and-hook/SKILL.md | 174 | 27170 | `639acaf640a1c7afac420cb6e5e4bc2d5524106428acdf1dc4e1604d303f5f4a` | 2026-12-14 16:06 |
| story-and-hook/evals/evals.json | 24 | 1028 | `52d8367dca855e70a06e538936b145656ccf2b2cdcd1a0033478ec65fd9d0585` | 2026-12-14 16:06 |
| story-and-hook/references/attention-evidence.md | 36 | 3503 | `025796b48ec40c71ee19f44f5f5f59f0580aa5c2648821d6552f306387c7f949` | 2026-12-14 16:06 |
| story-and-hook/references/hooks-and-titles.md | 57 | 2852 | `c3431bedac295cc82bd857e43b76a143bbf4a1c762319f389eb3242ed2000058` | 2026-12-14 16:06 |
| story-and-hook/references/pixar-and-disney-sources.md | 72 | 4408 | `382b4c11796687332da32cb175014924a72b8101c28da2ec2ef92356d2a5d5f5` | 2026-12-14 16:06 |
| story-and-hook/references/turn-test.md | 29 | 1689 | `8fb44bc6fc08274906fc5a692cb2cbffe250277613ec64f9dbab3220fcd59aa1` | 2026-12-14 16:06 |
| studio-standard/SKILL.md | 124 | 22269 | `c808d44835e20cbd0aaba7f82f9719e3e588c20a706ba94a6b262d4af1cd1b35` | 2026-12-14 16:06 |
| studio-standard/evals/evals.json | 24 | 1151 | `34f908a0f877ecf79f3ad88111ea639bcdfffaa86c346c2e3a41e47387135785` | 2026-12-14 16:06 |
| studio-standard/references/brand-context.md | 47 | 2404 | `b010cb5d1b041b0a7ce920a915e9e509fe48a736ec158ad382fdaefaa1451140` | 2026-12-14 16:06 |
| studio-standard/references/evidence-tags.md | 54 | 3644 | `be7bb13242f0ccf40694af0b55074bd43c46c89467d9337cfb62f178f8d97a73` | 2026-12-14 16:06 |
| studio-standard/references/refusal-list.md | 25 | 1750 | `9bbca390f9523fcb1a3ccb2eb7253f647f4e993df12545219377151c8fc993ce` | 2026-12-14 16:06 |
| success-factors/SKILL.md | 162 | 11354 | `6160df84f97424ea2095837c64b9cb5a31cc151b165bb24ede0075511b2f9795` | 2026-12-14 16:06 |
| success-factors/evals/evals.json | 24 | 961 | `da1774bf55493f38c744f172e66253817daf457a9abc575e97d4a7bd9f965e6e` | 2026-12-14 16:06 |
| success-factors/references/retro-loop.md | 43 | 1881 | `dd85cd9695c25a9818167f81d8d0ae2b3c45b58ce56a9dabfc1a725d0004f97f` | 2026-12-14 16:06 |
| titan-business-growth/SKILL.md | 177 | 13733 | `689604fc43cb44c3f2639ac634b60a42457ab85eeb5b702b60d5ab9f14e7d822` | 2026-12-14 16:06 |
| titan-business-growth/briefs/shorts-studio.brief.json | 325 | 16295 | `14a4b916cede2298520c9714d424affb79093abcf5705ea051ea625f6329490b` | 2026-12-14 16:06 |
| titan-business-growth/film_handoff.py | 101 | 4616 | `b019e8a8c4ef08e4bcb143e0c9c7b6c38f2fdc5f11b099436a6df63a5781122c` | 2026-12-14 16:06 |
| titan-business-growth/generate.py | 614 | 27702 | `f22e67e9bcd049900ca470b8c5e4def4ea2ab8503c1933514d530f7fec59b91c` | 2026-12-14 16:06 |
| titan-business-growth/references/attention-and-content.md | 98 | 5946 | `7736bf96db8741ec710a06ee9fe21722d0b9c6e552b900062acb4128c51dd5d7` | 2026-12-14 16:06 |
| titan-business-growth/references/hooks-and-angles.md | 84 | 5232 | `8286608a0bc9920081d5a483cf8bf50538c0cd784b88ae00a51003f0094e8b3a` | 2026-12-14 16:06 |
| titan-business-growth/references/landing-page-copy.md | 81 | 4984 | `86c5e88c6cf2d22c72c2e71f2d0d5e895c6326f14bcfb7340dc81865ffeccc44` | 2026-12-14 16:06 |
| titan-business-growth/references/market-and-competitor-audit.md | 123 | 6167 | `9b0d45be6854914c95249f6c24e0250b0af4457d21eaff7a7822dc6d5f353611` | 2026-12-14 16:06 |
| titan-business-growth/references/objection-handling.md | 71 | 4942 | `c45aafd7ac415e53fedbe61dbbd9bf2a1dfb8a3db9ff6d933beb628c6bf0cad7` | 2026-12-14 16:06 |
| titan-business-growth/references/offer-construction.md | 112 | 6725 | `a0489f257b48d9dc138d960b5f6da365db469a4adf1052927252263bb3ca5ee0` | 2026-12-14 16:06 |
| titan-business-growth/references/output-format.md | 127 | 6303 | `ee6889d50b9c4ddcbde174514d46768d7a7adf3ea9086260dcf179f1ea254cb6` | 2026-12-14 16:06 |
| titan-business-growth/references/pricing-and-guarantees.md | 94 | 6315 | `4fa525b88a78c07040130728fb94574b47b37f24903ba682f5b74d275c85729c` | 2026-12-14 16:06 |
| virality-and-algorithm/SKILL.md | 34 | 4352 | `000e0b9d0eaad6bcaf6c4a264b9d9820f9a0934679d257b453997142b9edb734` | 2026-12-14 16:06 |
| virality-and-algorithm/evals/evals.json | 24 | 962 | `539be666c9e41384a3561f810d9affe0df396263761b226d667a9618fb25a147` | 2026-12-14 16:06 |
| virality-and-algorithm/references/emotion-and-sharing.md | 31 | 2903 | `437d7b1c1616c1ad5b2d0886de79db32f10e39c6d4c462628fdcda66516e20dd` | 2026-12-14 16:06 |
| virality-and-algorithm/references/shorts-algorithm-2026-12.md | 53 | 3311 | `d437ae19bf9487b36b391e48ca037383b745a6030456fdd0400aa542b46adccc` | 2026-12-14 16:06 |
| virality-and-algorithm/references/shorts-metrics.md | 35 | 1736 | `c75ee63b5dcdfd379701fd4c06f81c4d96594333d1946ce8074a9c390c96231f` | 2026-12-14 16:06 |
| virtue-staging/SKILL.md | 86 | 5662 | `77b596370dcdb10bf85de0c127bf14174ed3b00b08df00c99300b44c757ce2fa` | 2026-12-14 16:06 |

## Verify

```
cd skills && python3 build_manifest.py --check
```

`--check` recomputes every hash and the digest, and exits non-zero if any file on disk differs from this manifest.
