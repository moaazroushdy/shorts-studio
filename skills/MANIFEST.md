# Skills library - one library, one standard

Version: 1.1.12
Changelog: `skills/CHANGELOG.md`

Path: `skills/<name>/SKILL.md`, relative to the repository root. This is the only copy of the skills.
Every lesson inside carries its source video id and view count. A rule with no source is not a rule.

Manifest generated 2026-12-19 12:21 in the builder's local time. The digest below does not depend on it: it is sha256 over relative paths and file contents only, so the same library gives the same digest on any machine.

**Library digest: `4a29046a12aea161ddb96d0c8f0944f93ac50d6a904ce41feb944babcc575d57`**

Digest = sha256 over the sorted `<path> <sha256>` lines of the 137 files below. It changes whenever any file in the library changes. A gate verdict that cites a different digest was gated on a different library.

Every file in every skill directory is hashed, helper scripts included (`qa-gate/check.py` and anything beside it). Compiled artifacts (`__pycache__/`, `*.pyc`) are skipped.

## Skills (62)

| skill | files | lines | skill sha256 | last changed | what it covers |
| --- | --- | --- | --- | --- | --- |
| 2d-documentary | 2 | 320 | `-` | 2026-12-19 12:21 |  |
| 31-file-level-audit-upgrades | 1 | 54 | `5a820bd29775` | 2026-12-19 12:21 | Upgrades from file-level audit of 713 video-skill repos (42,038 skill/pipeline/QC files read) — texture/lighting, sound mix/master, acting, approval + |
| 3d-to-ai-pipeline | 1 | 92 | `8cb6a120cf1a` | 2026-12-19 12:21 | Lock pose, camera and light in a block-out before any image is generated, then let the generation follow it. The technique behind 3D-guided image gene |
| accessibility-provenance-incremental | 1 | 28 | `24ec5195e85c` | 2026-12-19 12:21 |  |
| agent-design | 1 | 93 | `a6812d79abee` | 2026-12-19 12:21 | Design the production crew as agents: who owns what artifact, in what order, with what input and output format, and how the work is checked between st |
| agent-storyboard-gate | 1 | 102 | `ba0b5901f827` | 2026-12-19 12:21 | Storyboard-as-contract gate before any render or Flow spend - one shot table binding VO line, visual, camera, sound, duration and acceptance state per |
| animated-story-studio | 4 | 811 | `3439caca6ada` | 2026-12-19 12:21 | "Money Degree Animated Story Studio: makes viral flat cel caricature cartoon true-story Shorts in one Claude chat with Higgsfield only (Nano Banana 3  |
| anime-dance-route | 1 | 92 | `44a8e0dde42c` | 2026-12-19 12:21 | Anime dance Shorts production route - original character sheet lock, greenscreen/transparent dance generation or code-built beat stage, beat-grid chor |
| arabic-ai-voice-pronunciation | 2 | 264 | `f82db6a7cb22` | 2026-12-19 12:21 | Make Arabic AI voice (Egyptian dialect first, MSA when chosen) pronounce correctly and naturally — selective tashkeel, dialect-as-spoken spelling, num |
| arabic-video-typography | 1 | 104 | `536ca86f8600` | 2026-12-19 12:21 | Arabic on-screen text for video done right — full-glyph fonts, RTL shaping, caption size/safe zones, disclaimer placement, glyph-box QC. Use for any A |
| art-direction | 5 | 1148 | `-` | 2026-12-19 12:21 |  |
| attention-and-curiosity | 1 | 323 | `04109d466d28` | 2026-12-19 12:21 | Why a stranger stops, stays, and finishes a stickman Short: the science of curiosity (information gap), attention mechanics, Frame 0 / first-1.5s hook |
| audience-persona-per-video | 2 | 146 | `8427edc1cff7` | 2026-12-19 12:21 | One audience persona sheet per video/ad BEFORE scripting — who exactly, generation, dialect/language that works with them, pain/desire/objections, wor |
| beat-sync-editing | 1 | 97 | `0b3537724df8` | 2026-12-19 12:21 | Beat-grid editing for Shorts, ads, lyric and dance videos - analyse beat/energy/onsets, lock cuts to onsets, place function-first SFX on the exact spo |
| bounded-hill-climbing | 1 | 281 | `8b26b6b13ae6` | 2026-12-19 12:21 | Bounded candidate tournaments and measured refinement at every meaningful stage and on the final whole artifact. Use for design, video, ads, presentat |
| camera-angles | 1 | 70 | `4cf401c2b409` | 2026-12-19 12:21 | Read the camera angle off a source film, write it into the plan as numbers, and refuse a shot whose rendered frame does not match it. Load it before a |
| character-design | 2 | 121 | `ed501a5f7a59` | 2026-12-19 12:21 | Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it befor |
| cinematography | 3 | 159 | `7b2074cea74a` | 2026-12-19 12:21 | Decide where the camera stands, what it sees and how it moves, for every shot of a 2D or code-rendered film. Load it when writing a shot list or when  |
| closa-animation-only | 1 | 54 | `504db86c5823` | 2026-12-19 12:21 |  |
| closa-layers-character-motion | 1 | 90 | `2549cd618400` | 2026-12-19 12:21 |  |
| colour-and-grade | 1 | 88 | `205ac0eee340` | 2026-12-19 12:21 | Choose the palette, assign meaning to each colour, and grade the film so it reads on a phone. Load it at the start of any film, when a frame looks mud |
| costume-and-wardrobe | 1 | 69 | `27a1221e0099` | 2026-12-19 12:21 | Decide what each character wears and what it says before they speak, for stickman, icon or drawn casts. Load it when a film has recurring characters,  |
| creative-script | 5 | 242 | `b39acec569e2` | 2026-12-19 12:21 | Idea generation and line writing. Every film starts from a named, proven video with its view count and reuses that video's idea structure - the same t |
| drawing-and-colour | 1 | 120 | `c567996dbd56` | 2026-12-19 12:21 | Draw the frame itself, before any grade: the layer stack, the single ground band, the cast's colour budget, the staging sizes that survive a muted pho |
| dub-localize-en-ar | 1 | 90 | `3aaade6731d4` | 2026-12-19 12:21 | EN to AR and AR to EN dubbing/localisation stage for owned films, ads and explainers - transcribe, translate for meaning and emotion not word order, s |
| edit-and-rhythm | 4 | 263 | `330f6ae37e70` | 2026-12-19 12:21 | Assemble the cut: where cuts land, how long shots hold, what transitions mean, and how the film breathes. Load it when joining shots, when a film feel |
| egyptian-golden-announcer-voice | 1 | 167 | `2b4c41e5466d` | 2026-12-19 12:21 | Egyptian TV/ad golden announcer voice for ads, promos, explainers and brand films — deep resonant male authority without shouting, Cairo dialect as sp |
| emotional-voice-storytelling | 2 | 344 | `6732f034d0d5` | 2026-12-19 12:21 | Emotional voice storytelling (user order 2026-12-14): the voice reacts with feeling while telling the story — tips from the best 20 storytellers and b |
| film-style-library-99 | 2 | 193 | `57ac06aa75fb` | 2026-12-19 12:21 | Pick one of 99 code-made film styles (15 categories, indexed from Lemo-Opuscar) at film-plan / ad-directing stage, then direct it with our hook, finge |
| fine-arts-character-drawing | 1 | 676 | `2a55efea28ad` | 2026-12-19 12:21 | رسم شخصيات بمستوى فنون جميلة — Fine Arts Character Drawing. Construction/anatomy, appeal, light/color, character sheets, AI-art production route, beau |
| flow-automation-guardrails | 1 | 115 | `fdd4ec4e788b` | 2026-12-19 12:21 | Guardrails for automating Google Flow (Veo/Omni/Nano Banana) generation from an agent - ToS and credit audit before any automation, account/credit led |
| frame-layout | 1 | 47 | `1ffcd8da0b76` | 2026-12-19 12:21 | Place everything that is not the scene - counters, labels, verdict, call to action - on measured rules instead of on whoever draws it. Load it when a  |
| keyword-trends | 6 | 734 | `fc75ee995f49` | 2026-12-19 12:21 |  |
| legendary-viral-shorts | 2 | 431 | `656097e8a20e` | 2026-12-19 12:21 | The ads-legendary merger (user order 2026-12-14): all 20 legendary advertising sub-skills distilled into the stickman Shorts pipeline so every film is |
| lighting | 1 | 72 | `0d948f2fb39c` | 2026-12-19 12:21 | Decide what is lit, from where, and how much, in every shot of a code-rendered or drawn film. Load it when a frame looks flat, muddy, or when the subj |
| marketing-and-distribution | 1 | 48 | `b20f724eaf42` | 2026-12-19 12:21 | Title, thumbnail frame, description, hashtags, channel handle and posting packaging for a short. Load it after the film is cut and before anything is  |
| movement-and-animation | 5 | 304 | `df89d8c94719` | 2026-12-19 12:21 | Make motion believable and correct: pose to pose, contacts, weight, easing, anticipation, follow-through, and how a body moves when it is tired, heavy |
| narration-measured-cuts | 1 | 97 | `1d74c8b44760` | 2026-12-19 12:21 | Narration discipline for documentary, recap, explainer and story Shorts - watch timestamped frame contact-sheets before writing, narration never repea |
| own-asset-clipper | 1 | 92 | `ca6bfec65e13` | 2026-12-19 12:21 | Clip Moaaz's OWN long assets (Rih film, documentaries, explainers, long ads, podcasts he owns) into standalone Shorts - local transcription with word  |
| pairwise-qa-gate | 1 | 92 | `b4c390452dbf` | 2026-12-19 12:21 | Calibrated pairwise QA for films, thumbnails, hooks and ad variants - absolute scores are unreliable, so candidates win only by beating the incumbent  |
| platform-text-safe-zones | 6 | 126 | `ab4d6218d1c6` | 2026-12-19 12:21 | Where on-screen text, captions, hooks, disclaimers, logos and CTAs may sit on 9:16 video per platform (TikTok, YouTube Shorts, Facebook/Instagram Reel |
| presentation-opening-video | 1 | 53 | `b1366aede827` | 2026-12-19 12:21 |  |
| production-design | 2 | 110 | `8483985bb543` | 2026-12-19 12:21 | Build the world of the film: the set, the props, the scale, the layout and where the eye lands. Load it after the script and before the shot list, and |
| qa-gate | 4 | 138 | `2e5d89c9cbda` | 2026-12-19 12:21 | The last gate before a film goes to the client. Load it before every delivery and after any change to a film. It runs the measured checks on the encod |
| references | 1 | 35 | `-` | 2026-12-19 12:21 |  |
| render-pipeline | 1 | 109 | `1bb79c1c6434` | 2026-12-19 12:21 | Build the film file: deterministic frames from a single timeline, Arabic-correct captions, audio mux, encode and delivery specs. Load it when writing  |
| retention-by-action | 1 | 93 | `23eb92a60132` | 2026-12-19 12:21 | Retention-by-action viral system studied from Loa Vert @artgrowthclub (2026-12-16): an unresolved visible task carries attention while the idea is del |
| roblox-story-system | 1 | 100 | `d7493a0b62ce` | 2026-12-19 12:21 | Premium faceless Roblox-style 3D animated story Shorts channel + video system (user-supplied 2026-12-17). Channel branding steps (name/handle/descript |
| scene-description | 1 | 100 | `5d55a18f9af4` | 2026-12-19 12:21 | The shot spec. Write every shot so a renderer or another person can build it without guessing: what is on screen, where every figure and prop is, the  |
| shared-video-craft | 1 | 48 | `b7f00f36522b` | 2026-12-19 12:21 |  |
| shorts-stuck-diagnosis | 1 | 148 | `88facb17b2e6` | 2026-12-19 12:21 | Diagnose YouTube Shorts stuck at ~1K / low views by metrics, not superstition. Seed-audience waves, VVSA (viewed vs swiped away / stayed to watch), re |
| sound-and-music | 3 | 170 | `821bd4fad5d3` | 2026-12-19 12:21 | Design the sound of a film: the bed, the foley on every visible action, the silences, and the mix levels. Load it for every film with sound, and when  |
| story-and-hook | 6 | 407 | `9d24abbc0f01` | 2026-12-19 12:21 | Write the idea, the hook, the beat sheet and the caption script for a short film, and rewrite a film that a viewer did not understand. Load it before  |
| studio-standard | 5 | 289 | `0d0b2fecd143` | 2026-12-19 12:21 | The house bar for every video this studio makes, for any topic, length or channel. Load it first, before any other studio skill. It holds the clarity  |
| success-factors | 3 | 247 | `8d7f226add96` | 2026-12-19 12:21 | The hundred factors that make short videos succeed, each written as a rule with the check that proves it. Load it when planning a film and again befor |
| symptom-cause-fix-diagnostics | 1 | 257 | `cd29cc38f161` | 2026-12-19 12:21 | Symptom-to-cause-to-fix diagnostics for every video, developed 2026-12-16 from the user's "Idiot proof content strategy" board. Mandatory before publi |
| titan-business-growth | 12 | 2022 | `a772507500dc` | 2026-12-19 12:21 | Turn a business brief into a marketing plan and the film plan that goes with it. Runs five phases in order - market and business model, offer architec |
| trend-idea-mining | 1 | 89 | `f4b2945b1805` | 2026-12-19 12:21 |  |
| viral-probability-gate | 2 | 525 | `c9afe53347ae` | 2026-12-19 12:21 | Pre-publish viral probability gate with precise timing/camera/edit measurement. Scores every Short/ad BEFORE upload (hook, VVSA proxy, retention desig |
| viral-stickman-shorts | 1 | 481 | `15cac6cf29ad` | 2026-12-19 12:21 | Money Degree Viral Stickman Shorts. A content machine for viral "why/how" stickman Shorts (hand-drawn cartoon characters in a bright 3D video-game wor |
| virality-and-algorithm | 5 | 195 | `08d91671d11a` | 2026-12-19 12:21 | The critic role. Reads a finished film against measured patterns from videos above 13M views and can fail a film that the technical gate and the grade |
| virtue-staging | 1 | 101 | `fd04e686c277` | 2026-12-19 12:21 | Stage a value as a contest between two poles a viewer can count, instead of a slogan. The golden mean with its sources, the test that tells a stageabl |

## Library-level files

| file | lines | sha256 | last changed |
| --- | --- | --- | --- |
| CHANGELOG.md | 504 | `7a94bcad2bec40669cebfd4e0055f7c2942a1000424f68d1da7046f55930ad9f` | 2026-12-19 12:21 |
| build_rules.py | 158 | `ccdd941113c4a9963241ea607a621a4c9679511297579067f558ed6cc3ced37a` | 2026-12-19 12:21 |
| build_manifest.py | 158 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-19 12:21 |
| gate_rules.src.json | 604 | `113fe94524a578ca1005eb0295a6cd5d2c5ef1b548a8b9bd5ff910e5d9d81691` | 2026-12-19 12:21 |
| rules.json | 3302 | `4da3ab7b649ea05bdd2fd70caa0839dbaf3d847bca0534736edd818daff0abd8` | 2026-12-19 12:21 |

## Every file, with its hash

| file | lines | bytes | sha256 | last changed |
| --- | --- | --- | --- | --- |
| 2d-documentary/references/retention-by-action.md | 78 | 4197 | `19a61399a86c95ae0b87b08a62cd472a44e8b95433f21c03841ccec8bc9d126b` | 2026-12-19 12:21 |
| 2d-documentary/references/symptom-cause-fix-diagnostics.md | 242 | 11481 | `dd01960302b96121b7fbab8d114e69d98861b5d95055e84c7deb23e7d803b945` | 2026-12-19 12:21 |
| 31-file-level-audit-upgrades/SKILL.md | 54 | 5635 | `5a820bd297759ba534a1cd63f5d65ca1a674e71e44a787481b746e6762bef756` | 2026-12-19 12:21 |
| 3d-to-ai-pipeline/SKILL.md | 92 | 8444 | `8cb6a120cf1aade9d1f119e2a66f816bdfb6a3312b3cd07357d007e569fcba6d` | 2026-12-19 12:21 |
| CHANGELOG.md | 504 | 45105 | `7a94bcad2bec40669cebfd4e0055f7c2942a1000424f68d1da7046f55930ad9f` | 2026-12-19 12:21 |
| accessibility-provenance-incremental/SKILL.md | 28 | 3019 | `24ec5195e85c5b133e3cc73c061c0129fa64730fa5d348509b56bdab2a9bf3bf` | 2026-12-19 12:21 |
| agent-design/SKILL.md | 93 | 6334 | `a6812d79abee9d4a4213d4dd97ac6b3553b81ac03b032272a651f03ad75700fa` | 2026-12-19 12:21 |
| agent-storyboard-gate/SKILL.md | 102 | 6860 | `ba0b5901f8279f5fc3ef3b951f5d018150f8f2af2ff704b32f4792c3da7bb09e` | 2026-12-19 12:21 |
| animated-story-studio/SKILL.md | 811 | 67884 | `3439caca6ada1d97f358c689ed9d939d116553840540a07901962d6375645020` | 2026-12-19 12:21 |
| animated-story-studio/style_refs/style_ref_1.jpg | - | 344693 | `81c15517d4d6ea130b727154196562bbbf887eeab38c794810f6d0900ffecddb` | 2026-12-19 12:21 |
| animated-story-studio/style_refs/style_ref_2.jpg | - | 393172 | `ad68b27cb0dc61548358e4e93b097deb76b5087bbc8939b1bf28a52fd78c4990` | 2026-12-19 12:21 |
| animated-story-studio/style_refs/style_ref_3.jpg | - | 544913 | `7f718fc3b05a0cd5c6f3713fb74df9bd2c27c02e6deda3ebf653b02baececdb3` | 2026-12-19 12:21 |
| anime-dance-route/SKILL.md | 92 | 6105 | `44a8e0dde42c3729afd2472b723f1afdcc6c7633ea48cb13173c709bf3a1fb18` | 2026-12-19 12:21 |
| arabic-ai-voice-pronunciation/EXAMPLES.md | 23 | 2204 | `af708df2d9ac959acfea40a6851b6b77d2e4fc7dddaff913a0661c52cdee43b0` | 2026-12-19 12:21 |
| arabic-ai-voice-pronunciation/SKILL.md | 241 | 16152 | `f82db6a7cb22745bba68bd63b60fe1b714b056a7435ad394023da1aacbd08dce` | 2026-12-19 12:21 |
| arabic-video-typography/SKILL.md | 104 | 8025 | `536ca86f8600f727e21505d6dad9e9da5ba913522291e047c8a7925c72fbfea5` | 2026-12-19 12:21 |
| art-direction/GAP-STUDY.md | 104 | 6332 | `8dff709da0f097e81a8e51d9b7872f481c2abb726de37c38eb4c7a22ac2060b2` | 2026-12-19 12:21 |
| art-direction/references/proportions.ar.md | 104 | 7387 | `2ec86c2ce03200547b80e6670bdc77903c971a758e2f66431e34da6f148e54fa` | 2026-12-19 12:21 |
| art-direction/references/proportions.json | 590 | 14365 | `cdcf31be6db96d19c9476154175e004d04583d81a22f7db58f88367fedee810d` | 2026-12-19 12:21 |
| art-direction/references/proportions.md | 298 | 18460 | `d7e82929a138cfe6689868d1d24a14a072e3f9a5511125363b8c9c3b667d5b00` | 2026-12-19 12:21 |
| art-direction/references/proportions.svg | 52 | 6437 | `109acc66b022ae6ef9913f40d0f329081a3913fb6528d27be92ebf748d8a0f54` | 2026-12-19 12:21 |
| attention-and-curiosity/SKILL.md | 323 | 28861 | `04109d466d28bc484be91e0254ed1b5aa29bc10fcca1cd7e37018fac0fa3520c` | 2026-12-19 12:21 |
| audience-persona-per-video/SKILL.md | 107 | 8308 | `8427edc1cff76249be184cb4aa6a758c7b1a54588e8958895b3b58804e604190` | 2026-12-19 12:21 |
| audience-persona-per-video/templates/persona-sheet.md | 39 | 1306 | `49364f98ea4d4b8a04c6fda75c53f3f47622f1983993b662d3c208d0b058cb77` | 2026-12-19 12:21 |
| beat-sync-editing/SKILL.md | 97 | 6373 | `0b3537724df8764d0a1bd78cb008b7b368bd401a839e2ecdb830441bd531fedb` | 2026-12-19 12:21 |
| bounded-hill-climbing/SKILL.md | 281 | 14784 | `8b26b6b13ae65b55636018721834e66f7aa2d25b256073ee0e6a1bbaa6d6bbb4` | 2026-12-19 12:21 |
| build_manifest.py | 158 | 6650 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-19 12:21 |
| build_rules.py | 158 | 6995 | `ccdd941113c4a9963241ea607a621a4c9679511297579067f558ed6cc3ced37a` | 2026-12-19 12:21 |
| camera-angles/SKILL.md | 70 | 8349 | `4cf401c2b409ef5a7a12dd48a6e43f196a737f236455207d9b52c12a45b3c2e0` | 2026-12-19 12:21 |
| character-design/SKILL.md | 67 | 7214 | `ed501a5f7a59254dfb6b48476c5abf4a961b36ea93a9ec4bc314d1b085cfbc69` | 2026-12-19 12:21 |
| character-design/references/trait-readability.md | 54 | 3321 | `0970575542f3344c04353cd4a309e07977ec7fcbbe1f7a3920e088edb4f11967` | 2026-12-19 12:21 |
| cinematography/SKILL.md | 92 | 10245 | `7b2074cea74ab9dedf2680dac569abed56edb9faa882f179b18f8017e2dfbcc0` | 2026-12-19 12:21 |
| cinematography/evals/evals.json | 24 | 1073 | `f74fa3213e1f18459f54a8d1a47534f5c7ba9d2d9a9008c8fac68c5bab254521` | 2026-12-19 12:21 |
| cinematography/references/details-law.md | 43 | 2234 | `8e9acbcfe4585c3813d2c869314eb8a03731add9f68c0bc5ce1e79db60c5980a` | 2026-12-19 12:21 |
| closa-animation-only/SKILL.md | 54 | 4243 | `504db86c58235d18115bdf1da3e7d47dd1f27f0ee91b267a8fb0d15e59e69242` | 2026-12-19 12:21 |
| closa-layers-character-motion/SKILL.md | 90 | 6695 | `2549cd618400f6bf108f7d30fd88e29b874fd6809b30bde41cac8584353200c5` | 2026-12-19 12:21 |
| colour-and-grade/SKILL.md | 88 | 6955 | `205ac0eee340cb154ccb98d2e8154a121e8f1dffec23ce6c9f99e6e14a2d190e` | 2026-12-19 12:21 |
| costume-and-wardrobe/SKILL.md | 69 | 5372 | `27a1221e0099e6846a531c47f0c3566d89244b4e3a083adbdacb27be4431eaba` | 2026-12-19 12:21 |
| creative-script/SKILL.md | 90 | 9253 | `b39acec569e2d68dea9dd4214d8929ded06e613e448087c50394bfcab5328b4b` | 2026-12-19 12:21 |
| creative-script/evals/evals.json | 25 | 1180 | `8710e52166abd5a54555e6ac3b671d3269016abff6bc56bd371cd5469dd66242` | 2026-12-19 12:21 |
| creative-script/references/ar-ai-tells.md | 63 | 3456 | `71e740d3042a3e21fa3f0346ff450ba792c6a532e37502943d7cb02ee26daa47` | 2026-12-19 12:21 |
| creative-script/references/ar-ai-tells.src.json | 35 | 757 | `5df18291d871d1ab217b03e2205a61b87ca90bf5eca11047b0d1d6d7a3ed9dce` | 2026-12-19 12:21 |
| creative-script/references/localization-parity.md | 29 | 1474 | `6632362e070325ff2b43d114af9320dad6fc4a6a0b2a2a794459c803cbc60c17` | 2026-12-19 12:21 |
| drawing-and-colour/SKILL.md | 120 | 12201 | `c567996dbd5620999e8b819c7851dd986c803e21567a2305628608c53d22c3fa` | 2026-12-19 12:21 |
| dub-localize-en-ar/SKILL.md | 90 | 5986 | `3aaade6731d477a85ecd10b00b9b1a6ad2c6f8df51fe96b18f1cebf5b37d0e82` | 2026-12-19 12:21 |
| edit-and-rhythm/SKILL.md | 133 | 14279 | `330f6ae37e7003f70bef04ddb4b23c23de71469fdf6b573900adb66307cdbe54` | 2026-12-19 12:21 |
| edit-and-rhythm/evals/evals.json | 24 | 997 | `c439076d36391ead8885a5c050159711e0b72da0ea8a13cb1ec98a3005a8098d` | 2026-12-19 12:21 |
| edit-and-rhythm/references/cut-templates.md | 38 | 2010 | `e6b3f9fa6837e6a5b92a34a582827ec1099d6428e8ca9c6c624307f6cd934daf` | 2026-12-19 12:21 |
| edit-and-rhythm/references/dead-air.md | 68 | 3664 | `b1f11e448d271853abb9ec3ce2407701c8b94d1dff19c212550cfe73f351d2b8` | 2026-12-19 12:21 |
| egyptian-golden-announcer-voice/SKILL.md | 167 | 10837 | `2b4c41e5466d18927ced58b104fb7487c584610f45929dddcfe3541fb716b911` | 2026-12-19 12:21 |
| emotional-voice-storytelling/EXAMPLE.md | 19 | 2044 | `947cb7202764df2ac9aafca274a0814feb74e0086114c1b486db0517c896b088` | 2026-12-19 12:21 |
| emotional-voice-storytelling/SKILL.md | 325 | 28711 | `6732f034d0d5dbc7a6d1c91d8cb630b1926b16d34cf0e8e21f3be2d57be05b17` | 2026-12-19 12:21 |
| film-style-library-99/CATALOG.md | 149 | 6192 | `1cd384ffaef4c27d771f35ed38e3dd0ba634c1222d772adcc435cca14b543950` | 2026-12-19 12:21 |
| film-style-library-99/SKILL.md | 44 | 6185 | `57ac06aa75fb70840393ebbe6574e96572a249fa3ca84105c620d9d82043b9f7` | 2026-12-19 12:21 |
| fine-arts-character-drawing/SKILL.md | 676 | 42992 | `2a55efea28ad0c0d92b12df9d5972f4eaa275afaf3ae4dfa7709367e5799d643` | 2026-12-19 12:21 |
| flow-automation-guardrails/SKILL.md | 115 | 7827 | `fdd4ec4e788bc83571244531aee494ccf928bad738627fd1e5bea5335468d8fc` | 2026-12-19 12:21 |
| frame-layout/SKILL.md | 47 | 6467 | `1ffcd8da0b768e0cdc3ba0b723f8ab844703928f934702215db239ab6a3bf177` | 2026-12-19 12:21 |
| gate_rules.src.json | 604 | 28947 | `113fe94524a578ca1005eb0295a6cd5d2c5ef1b548a8b9bd5ff910e5d9d81691` | 2026-12-19 12:21 |
| keyword-trends/SKILL.md | 137 | 13778 | `fc75ee995f4949eb394ee6544a62269dd76cdf27d826dfd478c578350c515294` | 2026-12-19 12:21 |
| keyword-trends/check_title.py | 182 | 7551 | `0835c44b57138149f38803d3d11468f456ff42191db6e4003accdec758708135` | 2026-12-19 12:21 |
| keyword-trends/niche.example.json | 5 | 631 | `4e5b2879fe87884961b815feb39beb9c5560b3a06af424acadd2089878d64cd3` | 2026-12-19 12:21 |
| keyword-trends/pull.py | 366 | 18781 | `9d261a6f73163c97408fa81fe20442c74c2b429f780fbaf183e92d480609a8b6` | 2026-12-19 12:21 |
| keyword-trends/seeds.example.json | 5 | 463 | `16396b52e89ce1548fbc849b422f0b539183e038fd5b9758c261d38fa6dbf3e8` | 2026-12-19 12:21 |
| keyword-trends/supplement-2026-12-16.json | 39 | 3488 | `69ffafacd41b2cd6e7a75448798e90377bf28de137260bf94f6339dcfc68fed8` | 2026-12-19 12:21 |
| legendary-viral-shorts/EXAMPLE.md | 72 | 3935 | `d1b218aab43a16d45737d1aa84231b4c3e4388c83c22b93b5800297978c6cce7` | 2026-12-19 12:21 |
| legendary-viral-shorts/SKILL.md | 359 | 28813 | `656097e8a20e87d0764b030afe22db89eeac6b1c6dd99069ffd06dedcbca966b` | 2026-12-19 12:21 |
| lighting/SKILL.md | 72 | 7621 | `0d948f2fb39cf56ac805d073b9acf7104d84c87c0c0abe04609630ab0d0f7306` | 2026-12-19 12:21 |
| marketing-and-distribution/SKILL.md | 48 | 8881 | `b20f724eaf42228092585561148180ed2719ec6b4bb0dff1656b00c545d2bdf6` | 2026-12-19 12:21 |
| movement-and-animation/SKILL.md | 161 | 16785 | `df89d8c94719b29762904a90f1689176fe53c491d3972966028c3f8982b2b800` | 2026-12-19 12:21 |
| movement-and-animation/evals/evals.json | 24 | 966 | `bbe248bdbf80effeb3466024437eabcfbd2c15e4053e9cd777ea93f64b8bf3b7` | 2026-12-19 12:21 |
| movement-and-animation/references/acting.md | 63 | 5006 | `981809f6951790f2f890fbd1b4890f6a7d10f0823613dc0d230e1d4509f718f9` | 2026-12-19 12:21 |
| movement-and-animation/references/idle-and-contact.md | 33 | 1728 | `9ba08c9e9ec463561230d844475287389ddc2c69be81a46ba2b4820150834f50` | 2026-12-19 12:21 |
| movement-and-animation/references/motion-levers.md | 23 | 1417 | `584e6b07cce74c3016943beb372fb6a2c0ea2093262139b76bab5edb6c360d67` | 2026-12-19 12:21 |
| narration-measured-cuts/SKILL.md | 97 | 6391 | `1d74c8b44760dccf798e9f29645b3f16b1a1e923813c085ba57dd5a704af9f3f` | 2026-12-19 12:21 |
| own-asset-clipper/SKILL.md | 92 | 6245 | `ca6bfec65e13e1e9771a2938e33282bda46f82ee1b69c86d074fa4bc418026ba` | 2026-12-19 12:21 |
| pairwise-qa-gate/SKILL.md | 92 | 6121 | `b4c390452dbf96810527f30aac716d1094a94d689f6a051e21ea0677afa52871` | 2026-12-19 12:21 |
| platform-text-safe-zones/SKILL.md | 96 | 7733 | `ab4d6218d1c6d19597764fbc10afd324d6b0aaa5f5feeda80e01566c6601975f` | 2026-12-19 12:21 |
| platform-text-safe-zones/qc_safe_zones.py | 26 | 1311 | `4c1ca8ce1a3efbe8fe792c184aa329112d2cf31b8f37cb9808f3ff97c9dd8d65` | 2026-12-19 12:21 |
| platform-text-safe-zones/templates/safe-zone-master-1080x1920.svg | 1 | 798 | `0be36c41edc7137629814d4223e6263b0c09f63e6c6be52a5983971121497a31` | 2026-12-19 12:21 |
| platform-text-safe-zones/templates/safe-zone-meta-1080x1920.svg | 1 | 793 | `7290d99f3a33896237171129b521802a06a15a04bd512afc3b97cfbecdea4d86` | 2026-12-19 12:21 |
| platform-text-safe-zones/templates/safe-zone-tiktok-1080x1920.svg | 1 | 799 | `93aa4eb5a16891d6c4b73204335ceb6c2fa38f32f5b4eda64c848c9ead92183b` | 2026-12-19 12:21 |
| platform-text-safe-zones/templates/safe-zone-youtube-1080x1920.svg | 1 | 724 | `110216f77db735a194a3ead0b4851c86eec334f164bbf53da1ff8697492afff5` | 2026-12-19 12:21 |
| presentation-opening-video/SKILL.md | 53 | 5286 | `b1366aede827dc5d96c993f25c9bad6b38215a0839d57fd363b8deec2bcda740` | 2026-12-19 12:21 |
| production-design/SKILL.md | 65 | 6867 | `8483985bb543ed79c1dbc040c97b549261598da9e31fafe2638df13957fb05c8` | 2026-12-19 12:21 |
| production-design/references/depth-layers.md | 45 | 2653 | `7fdc817fb883f907500613b5a916924e97f0aafed404cfd465b940b87d779c64` | 2026-12-19 12:21 |
| qa-gate/SKILL.md | 23 | 2826 | `2e5d89c9cbda23405390f5ab699187c1bb0fce46dc561b7004f7b4175d99357f` | 2026-12-19 12:21 |
| qa-gate/check.py | 60 | 2736 | `e8f41e27ab4670d2b9e40d6be82c252d6f38a1e432f78daef2dfe37826fd4d6b` | 2026-12-19 12:21 |
| qa-gate/evals/evals.json | 24 | 890 | `d92e38027c42b4329e77b7b2db85b956605205a233b1dee2ec0df2ac82b90145` | 2026-12-19 12:21 |
| qa-gate/references/readability-tests.md | 31 | 1934 | `6ca857506c198489474ce2c7c070f8bbb902ee2a3ba1b48952cb2253b20a338d` | 2026-12-19 12:21 |
| references/README.md | 35 | 2308 | `ba4aea1b8bb1d1476717b1aa0f0321227ae34a9238714c785bdca65d1aae0f40` | 2026-12-19 12:21 |
| render-pipeline/SKILL.md | 109 | 6501 | `1bb79c1c64341e7af29f0282b039d0162464457b331629acb9372952fd8e5ae7` | 2026-12-19 12:21 |
| retention-by-action/SKILL.md | 93 | 6432 | `23eb92a6013267032bc50cd1a551639f41bf62b7f54cb950a8fa9cd8ab29296c` | 2026-12-19 12:21 |
| roblox-story-system/SKILL.md | 100 | 14441 | `d7493a0b62ce9e85161eb162e010135a30df9f99e26bdc1d0ca1366de596a2d3` | 2026-12-19 12:21 |
| rules.json | 3302 | 144479 | `4da3ab7b649ea05bdd2fd70caa0839dbaf3d847bca0534736edd818daff0abd8` | 2026-12-19 12:21 |
| scene-description/SKILL.md | 100 | 9213 | `5d55a18f9af41d8901152f558abbaec03a8143a955e1a99d1b0031fb725c0973` | 2026-12-19 12:21 |
| shared-video-craft/SKILL.md | 48 | 5072 | `b7f00f36522b979c88debb8815e5e8e4379145a65fc38e27cc57850241642354` | 2026-12-19 12:21 |
| shorts-stuck-diagnosis/SKILL.md | 148 | 10504 | `88facb17b2e6f793fab43d9a819d1f2ee1cf72674a00c6cd00527ab0bc5bc125` | 2026-12-19 12:21 |
| sound-and-music/SKILL.md | 86 | 8220 | `821bd4fad5d3e9ba3bd7b52928c7d3e11bc8fa9fcc96355b4322f14459735788` | 2026-12-19 12:21 |
| sound-and-music/evals/evals.json | 24 | 1002 | `79e1fb1def6d73fc49eeae0244414f7725265439329533146ec74287e53c866e` | 2026-12-19 12:21 |
| sound-and-music/references/audio-by-number.md | 60 | 2897 | `a45e32a1f0dd6fb30f673099a4c8c13ad1bfdb0959da2025dd49748f249b5d29` | 2026-12-19 12:21 |
| story-and-hook/SKILL.md | 189 | 29401 | `9d24abbc0f01278b996670e4fea5e0b70a44e6063f25a841cd331a27f814e1d6` | 2026-12-19 12:21 |
| story-and-hook/evals/evals.json | 24 | 1028 | `52d8367dca855e70a06e538936b145656ccf2b2cdcd1a0033478ec65fd9d0585` | 2026-12-19 12:21 |
| story-and-hook/references/attention-evidence.md | 36 | 3503 | `025796b48ec40c71ee19f44f5f5f59f0580aa5c2648821d6552f306387c7f949` | 2026-12-19 12:21 |
| story-and-hook/references/hooks-and-titles.md | 57 | 2852 | `c3431bedac295cc82bd857e43b76a143bbf4a1c762319f389eb3242ed2000058` | 2026-12-19 12:21 |
| story-and-hook/references/pixar-and-disney-sources.md | 72 | 4408 | `382b4c11796687332da32cb175014924a72b8101c28da2ec2ef92356d2a5d5f5` | 2026-12-19 12:21 |
| story-and-hook/references/turn-test.md | 29 | 1689 | `8fb44bc6fc08274906fc5a692cb2cbffe250277613ec64f9dbab3220fcd59aa1` | 2026-12-19 12:21 |
| studio-standard/SKILL.md | 139 | 24541 | `0d0b2fecd14389bf9a0b249735befc347bbff6de92f64415db90f231de2db889` | 2026-12-19 12:21 |
| studio-standard/evals/evals.json | 24 | 1151 | `34f908a0f877ecf79f3ad88111ea639bcdfffaa86c346c2e3a41e47387135785` | 2026-12-19 12:21 |
| studio-standard/references/brand-context.md | 47 | 2404 | `b010cb5d1b041b0a7ce920a915e9e509fe48a736ec158ad382fdaefaa1451140` | 2026-12-19 12:21 |
| studio-standard/references/evidence-tags.md | 54 | 3644 | `be7bb13242f0ccf40694af0b55074bd43c46c89467d9337cfb62f178f8d97a73` | 2026-12-19 12:21 |
| studio-standard/references/refusal-list.md | 25 | 1750 | `9bbca390f9523fcb1a3ccb2eb7253f647f4e993df12545219377151c8fc993ce` | 2026-12-19 12:21 |
| success-factors/SKILL.md | 180 | 14069 | `8d7f226add96aa06269de824587f3f51e6623a241607ba6074af592a9b96ed85` | 2026-12-19 12:21 |
| success-factors/evals/evals.json | 24 | 961 | `da1774bf55493f38c744f172e66253817daf457a9abc575e97d4a7bd9f965e6e` | 2026-12-19 12:21 |
| success-factors/references/retro-loop.md | 43 | 1881 | `dd85cd9695c25a9818167f81d8d0ae2b3c45b58ce56a9dabfc1a725d0004f97f` | 2026-12-19 12:21 |
| symptom-cause-fix-diagnostics/SKILL.md | 257 | 13749 | `cd29cc38f161b54f29682c85b5183a12e9e4d63147d919bc1afce25d5596fe79` | 2026-12-19 12:21 |
| titan-business-growth/SKILL.md | 192 | 16010 | `a772507500dce4ec7741808f7c780ffcc5b26c489c99f8e25648efdf8d2ead71` | 2026-12-19 12:21 |
| titan-business-growth/briefs/shorts-studio.brief.json | 325 | 16295 | `14a4b916cede2298520c9714d424affb79093abcf5705ea051ea625f6329490b` | 2026-12-19 12:21 |
| titan-business-growth/film_handoff.py | 101 | 4616 | `b019e8a8c4ef08e4bcb143e0c9c7b6c38f2fdc5f11b099436a6df63a5781122c` | 2026-12-19 12:21 |
| titan-business-growth/generate.py | 614 | 27702 | `f22e67e9bcd049900ca470b8c5e4def4ea2ab8503c1933514d530f7fec59b91c` | 2026-12-19 12:21 |
| titan-business-growth/references/attention-and-content.md | 98 | 5946 | `7736bf96db8741ec710a06ee9fe21722d0b9c6e552b900062acb4128c51dd5d7` | 2026-12-19 12:21 |
| titan-business-growth/references/hooks-and-angles.md | 84 | 5232 | `8286608a0bc9920081d5a483cf8bf50538c0cd784b88ae00a51003f0094e8b3a` | 2026-12-19 12:21 |
| titan-business-growth/references/landing-page-copy.md | 81 | 4984 | `86c5e88c6cf2d22c72c2e71f2d0d5e895c6326f14bcfb7340dc81865ffeccc44` | 2026-12-19 12:21 |
| titan-business-growth/references/market-and-competitor-audit.md | 123 | 6167 | `9b0d45be6854914c95249f6c24e0250b0af4457d21eaff7a7822dc6d5f353611` | 2026-12-19 12:21 |
| titan-business-growth/references/objection-handling.md | 71 | 4942 | `c45aafd7ac415e53fedbe61dbbd9bf2a1dfb8a3db9ff6d933beb628c6bf0cad7` | 2026-12-19 12:21 |
| titan-business-growth/references/offer-construction.md | 112 | 6725 | `a0489f257b48d9dc138d960b5f6da365db469a4adf1052927252263bb3ca5ee0` | 2026-12-19 12:21 |
| titan-business-growth/references/output-format.md | 127 | 6303 | `ee6889d50b9c4ddcbde174514d46768d7a7adf3ea9086260dcf179f1ea254cb6` | 2026-12-19 12:21 |
| titan-business-growth/references/pricing-and-guarantees.md | 94 | 6315 | `4fa525b88a78c07040130728fb94574b47b37f24903ba682f5b74d275c85729c` | 2026-12-19 12:21 |
| trend-idea-mining/SKILL.md | 89 | 8178 | `f4b2945b1805b781f75e27d8ebe7d5379172173fea40bfd993a0562a4df0668f` | 2026-12-19 12:21 |
| viral-probability-gate/SKILL.md | 411 | 29491 | `c9afe53347ae9eea263a9e65d747c60b99c54f6cbdf8064c05e9031110979efd` | 2026-12-19 12:21 |
| viral-probability-gate/scripts/measure_video.py | 114 | 6003 | `2bc75b391c6bc52f35817c6521afe906f4fc68464de6ad5aca5e6262b4f86bc1` | 2026-12-19 12:21 |
| viral-stickman-shorts/SKILL.md | 481 | 47678 | `15cac6cf29ad46b7bcbf9aafdd32438233ad987b42faa5a5d5f43e28b13fcfb2` | 2026-12-19 12:21 |
| virality-and-algorithm/SKILL.md | 52 | 7049 | `08d91671d11ab4e05fac2b8738e75222f0fa6e161010ab09113a48dddfffc06d` | 2026-12-19 12:21 |
| virality-and-algorithm/evals/evals.json | 24 | 962 | `539be666c9e41384a3561f810d9affe0df396263761b226d667a9618fb25a147` | 2026-12-19 12:21 |
| virality-and-algorithm/references/emotion-and-sharing.md | 31 | 2903 | `437d7b1c1616c1ad5b2d0886de79db32f10e39c6d4c462628fdcda66516e20dd` | 2026-12-19 12:21 |
| virality-and-algorithm/references/shorts-algorithm-2026-12.md | 53 | 3311 | `d437ae19bf9487b36b391e48ca037383b745a6030456fdd0400aa542b46adccc` | 2026-12-19 12:21 |
| virality-and-algorithm/references/shorts-metrics.md | 35 | 1736 | `c75ee63b5dcdfd379701fd4c06f81c4d96594333d1946ce8074a9c390c96231f` | 2026-12-19 12:21 |
| virtue-staging/SKILL.md | 101 | 7932 | `fd04e686c277fe8d901439933f190b65fc6a4a4efa6e9bec72c2cd1224211de2` | 2026-12-19 12:21 |

## Verify

```
cd skills && python3 build_manifest.py --check
```

`--check` recomputes every hash and the digest, and exits non-zero if any file on disk differs from this manifest.
