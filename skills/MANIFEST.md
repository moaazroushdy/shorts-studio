# Skills library - one library, one standard

Version: 1.1.12
Changelog: `skills/CHANGELOG.md`

Path: `skills/<name>/SKILL.md`, relative to the repository root. This is the only copy of the skills.
Every lesson inside carries its source video id and view count. A rule with no source is not a rule.

Manifest generated 2026-12-18 19:11 in the builder's local time. The digest below does not depend on it: it is sha256 over relative paths and file contents only, so the same library gives the same digest on any machine.

**Library digest: `e82d4d1117d67933aa17a8951d8fd52b06a14f393627039a5cc51c0975cbec19`**

Digest = sha256 over the sorted `<path> <sha256>` lines of the 136 files below. It changes whenever any file in the library changes. A gate verdict that cites a different digest was gated on a different library.

Every file in every skill directory is hashed, helper scripts included (`qa-gate/check.py` and anything beside it). Compiled artifacts (`__pycache__/`, `*.pyc`) are skipped.

## Skills (61)

| skill | files | lines | skill sha256 | last changed | what it covers |
| --- | --- | --- | --- | --- | --- |
| 2d-documentary | 2 | 320 | `-` | 2026-12-18 19:10 |  |
| 31-file-level-audit-upgrades | 1 | 39 | `2cdb5f2c1510` | 2026-12-18 19:10 | Upgrades from file-level audit of 713 video-skill repos (42,038 skill/pipeline/QC files read) — texture/lighting, sound mix/master, acting, approval + |
| 3d-to-ai-pipeline | 1 | 77 | `0032307d8096` | 2026-12-18 19:10 | Lock pose, camera and light in a block-out before any image is generated, then let the generation follow it. The technique behind 3D-guided image gene |
| accessibility-provenance-incremental | 1 | 13 | `dea38cfa0dbb` | 2026-12-18 19:10 |  |
| agent-design | 1 | 78 | `f5bf1fb86dea` | 2026-12-18 19:10 | Design the production crew as agents: who owns what artifact, in what order, with what input and output format, and how the work is checked between st |
| agent-storyboard-gate | 1 | 87 | `31f5b9f56929` | 2026-12-18 19:10 | Storyboard-as-contract gate before any render or Flow spend - one shot table binding VO line, visual, camera, sound, duration and acceptance state per |
| animated-story-studio | 4 | 796 | `1d2ea08f37c6` | 2026-12-18 19:10 | "Money Degree Animated Story Studio: makes viral flat cel caricature cartoon true-story Shorts in one Claude chat with Higgsfield only (Nano Banana 3  |
| anime-dance-route | 1 | 77 | `83a4abb25562` | 2026-12-18 19:10 | Anime dance Shorts production route - original character sheet lock, greenscreen/transparent dance generation or code-built beat stage, beat-grid chor |
| arabic-ai-voice-pronunciation | 2 | 249 | `d6f740cccbbf` | 2026-12-18 19:10 | Make Arabic AI voice (Egyptian dialect first, MSA when chosen) pronounce correctly and naturally — selective tashkeel, dialect-as-spoken spelling, num |
| arabic-video-typography | 1 | 89 | `6519284fff28` | 2026-12-18 19:10 | Arabic on-screen text for video done right — full-glyph fonts, RTL shaping, caption size/safe zones, disclaimer placement, glyph-box QC. Use for any A |
| art-direction | 5 | 1148 | `-` | 2026-12-18 19:10 |  |
| attention-and-curiosity | 1 | 308 | `00d565868b97` | 2026-12-18 19:10 | Why a stranger stops, stays, and finishes a stickman Short: the science of curiosity (information gap), attention mechanics, Frame 0 / first-1.5s hook |
| audience-persona-per-video | 2 | 131 | `b62341455530` | 2026-12-18 19:10 | One audience persona sheet per video/ad BEFORE scripting — who exactly, generation, dialect/language that works with them, pain/desire/objections, wor |
| beat-sync-editing | 1 | 82 | `be6097ecbf40` | 2026-12-18 19:10 | Beat-grid editing for Shorts, ads, lyric and dance videos - analyse beat/energy/onsets, lock cuts to onsets, place function-first SFX on the exact spo |
| camera-angles | 1 | 55 | `f292d18562f9` | 2026-12-18 19:10 | Read the camera angle off a source film, write it into the plan as numbers, and refuse a shot whose rendered frame does not match it. Load it before a |
| character-design | 2 | 106 | `257419e83587` | 2026-12-18 19:10 | Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it befor |
| cinematography | 3 | 144 | `1187d33aad64` | 2026-12-18 19:10 | Decide where the camera stands, what it sees and how it moves, for every shot of a 2D or code-rendered film. Load it when writing a shot list or when  |
| closa-animation-only | 1 | 39 | `af475c73dd29` | 2026-12-18 19:10 |  |
| closa-layers-character-motion | 1 | 75 | `95409e411342` | 2026-12-18 19:10 |  |
| colour-and-grade | 1 | 73 | `c21a69e5e014` | 2026-12-18 19:10 | Choose the palette, assign meaning to each colour, and grade the film so it reads on a phone. Load it at the start of any film, when a frame looks mud |
| costume-and-wardrobe | 1 | 54 | `5f678435e351` | 2026-12-18 19:10 | Decide what each character wears and what it says before they speak, for stickman, icon or drawn casts. Load it when a film has recurring characters,  |
| creative-script | 5 | 227 | `76343e0e272f` | 2026-12-18 19:10 | Idea generation and line writing. Every film starts from a named, proven video with its view count and reuses that video's idea structure - the same t |
| drawing-and-colour | 1 | 105 | `0f0efb67af0e` | 2026-12-18 19:10 | Draw the frame itself, before any grade: the layer stack, the single ground band, the cast's colour budget, the staging sizes that survive a muted pho |
| dub-localize-en-ar | 1 | 75 | `efb87f920841` | 2026-12-18 19:10 | EN to AR and AR to EN dubbing/localisation stage for owned films, ads and explainers - transcribe, translate for meaning and emotion not word order, s |
| edit-and-rhythm | 4 | 248 | `06d0944fe0c3` | 2026-12-18 19:10 | Assemble the cut: where cuts land, how long shots hold, what transitions mean, and how the film breathes. Load it when joining shots, when a film feel |
| egyptian-golden-announcer-voice | 1 | 152 | `e33fc097f6ca` | 2026-12-18 19:10 | Egyptian TV/ad golden announcer voice for ads, promos, explainers and brand films — deep resonant male authority without shouting, Cairo dialect as sp |
| emotional-voice-storytelling | 2 | 329 | `a1d3e760cdd7` | 2026-12-18 19:10 | Emotional voice storytelling (user order 2026-12-14): the voice reacts with feeling while telling the story — tips from the best 20 storytellers and b |
| film-style-library-99 | 2 | 178 | `b15393dcbb73` | 2026-12-18 19:10 | Pick one of 99 code-made film styles (15 categories, indexed from Lemo-Opuscar) at film-plan / ad-directing stage, then direct it with our hook, finge |
| fine-arts-character-drawing | 1 | 661 | `703b7f3bf2bc` | 2026-12-18 19:10 | رسم شخصيات بمستوى فنون جميلة — Fine Arts Character Drawing. Construction/anatomy, appeal, light/color, character sheets, AI-art production route, beau |
| flow-automation-guardrails | 1 | 100 | `8bc1b184a078` | 2026-12-18 19:10 | Guardrails for automating Google Flow (Veo/Omni/Nano Banana) generation from an agent - ToS and credit audit before any automation, account/credit led |
| frame-layout | 1 | 32 | `840abc06e383` | 2026-12-18 19:10 | Place everything that is not the scene - counters, labels, verdict, call to action - on measured rules instead of on whoever draws it. Load it when a  |
| keyword-trends | 6 | 719 | `de492f73c71a` | 2026-12-18 19:10 |  |
| legendary-viral-shorts | 2 | 416 | `3ff47ba831f3` | 2026-12-18 19:10 | The ads-legendary merger (user order 2026-12-14): all 20 legendary advertising sub-skills distilled into the stickman Shorts pipeline so every film is |
| lighting | 1 | 57 | `ba10a717aca1` | 2026-12-18 19:10 | Decide what is lit, from where, and how much, in every shot of a code-rendered or drawn film. Load it when a frame looks flat, muddy, or when the subj |
| marketing-and-distribution | 1 | 33 | `23cfa8c126ff` | 2026-12-18 19:10 | Title, thumbnail frame, description, hashtags, channel handle and posting packaging for a short. Load it after the film is cut and before anything is  |
| movement-and-animation | 5 | 289 | `61b6df094ed0` | 2026-12-18 19:10 | Make motion believable and correct: pose to pose, contacts, weight, easing, anticipation, follow-through, and how a body moves when it is tired, heavy |
| narration-measured-cuts | 1 | 82 | `8a0432542f42` | 2026-12-18 19:10 | Narration discipline for documentary, recap, explainer and story Shorts - watch timestamped frame contact-sheets before writing, narration never repea |
| own-asset-clipper | 1 | 77 | `e52b7cdee8de` | 2026-12-18 19:10 | Clip Moaaz's OWN long assets (Rih film, documentaries, explainers, long ads, podcasts he owns) into standalone Shorts - local transcription with word  |
| pairwise-qa-gate | 1 | 77 | `38e3ef68108e` | 2026-12-18 19:10 | Calibrated pairwise QA for films, thumbnails, hooks and ad variants - absolute scores are unreliable, so candidates win only by beating the incumbent  |
| platform-text-safe-zones | 6 | 111 | `a3c51a3f8c98` | 2026-12-18 19:10 | Where on-screen text, captions, hooks, disclaimers, logos and CTAs may sit on 9:16 video per platform (TikTok, YouTube Shorts, Facebook/Instagram Reel |
| presentation-opening-video | 1 | 38 | `c6c81a2ae53a` | 2026-12-18 19:10 |  |
| production-design | 2 | 95 | `2fc8d0d72c3f` | 2026-12-18 19:10 | Build the world of the film: the set, the props, the scale, the layout and where the eye lands. Load it after the script and before the shot list, and |
| qa-gate | 4 | 123 | `8ab5fc8dd73f` | 2026-12-18 19:10 | The last gate before a film goes to the client. Load it before every delivery and after any change to a film. It runs the measured checks on the encod |
| references | 1 | 35 | `-` | 2026-12-18 19:10 |  |
| render-pipeline | 1 | 94 | `da0db949324a` | 2026-12-18 19:10 | Build the film file: deterministic frames from a single timeline, Arabic-correct captions, audio mux, encode and delivery specs. Load it when writing  |
| retention-by-action | 1 | 78 | `19a61399a86c` | 2026-12-18 19:10 | Retention-by-action viral system studied from Loa Vert @artgrowthclub (2026-12-16): an unresolved visible task carries attention while the idea is del |
| roblox-story-system | 1 | 85 | `c54b24bed35e` | 2026-12-18 19:10 | Premium faceless Roblox-style 3D animated story Shorts channel + video system (user-supplied 2026-12-17). Channel branding steps (name/handle/descript |
| scene-description | 1 | 85 | `b7df3fb36256` | 2026-12-18 19:10 | The shot spec. Write every shot so a renderer or another person can build it without guessing: what is on screen, where every figure and prop is, the  |
| shared-video-craft | 1 | 33 | `50ed91439db3` | 2026-12-18 19:10 |  |
| shorts-stuck-diagnosis | 1 | 133 | `d2f34530653e` | 2026-12-18 19:10 | Diagnose YouTube Shorts stuck at ~1K / low views by metrics, not superstition. Seed-audience waves, VVSA (viewed vs swiped away / stayed to watch), re |
| sound-and-music | 3 | 155 | `750c1ec4d25f` | 2026-12-18 19:10 | Design the sound of a film: the bed, the foley on every visible action, the silences, and the mix levels. Load it for every film with sound, and when  |
| story-and-hook | 6 | 392 | `639acaf640a1` | 2026-12-18 19:10 | Write the idea, the hook, the beat sheet and the caption script for a short film, and rewrite a film that a viewer did not understand. Load it before  |
| studio-standard | 5 | 274 | `c808d44835e2` | 2026-12-18 19:10 | The house bar for every video this studio makes, for any topic, length or channel. Load it first, before any other studio skill. It holds the clarity  |
| success-factors | 3 | 232 | `e456583975d9` | 2026-12-18 19:10 | The hundred factors that make short videos succeed, each written as a rule with the check that proves it. Load it when planning a film and again befor |
| symptom-cause-fix-diagnostics | 1 | 242 | `dd01960302b9` | 2026-12-18 19:10 | Symptom-to-cause-to-fix diagnostics for every video, developed 2026-12-16 from the user's "Idiot proof content strategy" board. Mandatory before publi |
| titan-business-growth | 12 | 2007 | `689604fc43cb` | 2026-12-18 19:10 | Turn a business brief into a marketing plan and the film plan that goes with it. Runs five phases in order - market and business model, offer architec |
| trend-idea-mining | 1 | 74 | `1c546e2913c0` | 2026-12-18 19:10 |  |
| viral-probability-gate | 2 | 510 | `a0125765cf76` | 2026-12-18 19:10 | Pre-publish viral probability gate with precise timing/camera/edit measurement. Scores every Short/ad BEFORE upload (hook, VVSA proxy, retention desig |
| viral-stickman-shorts | 1 | 466 | `54d01b72469d` | 2026-12-18 19:10 | Money Degree Viral Stickman Shorts. A content machine for viral "why/how" stickman Shorts (hand-drawn cartoon characters in a bright 3D video-game wor |
| virality-and-algorithm | 5 | 180 | `3f69309c015b` | 2026-12-18 19:10 | The critic role. Reads a finished film against measured patterns from videos above 13M views and can fail a film that the technical gate and the grade |
| virtue-staging | 1 | 86 | `77b596370dcd` | 2026-12-18 19:10 | Stage a value as a contest between two poles a viewer can count, instead of a slogan. The golden mean with its sources, the test that tells a stageabl |

## Library-level files

| file | lines | sha256 | last changed |
| --- | --- | --- | --- |
| CHANGELOG.md | 499 | `d99fe890ebb9ede525355b408d5eeddce0dcbab1aa8fee8bf1d2b58399328945` | 2026-12-18 19:10 |
| build_rules.py | 158 | `ccdd941113c4a9963241ea607a621a4c9679511297579067f558ed6cc3ced37a` | 2026-12-18 19:10 |
| build_manifest.py | 158 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-18 19:10 |
| gate_rules.src.json | 604 | `113fe94524a578ca1005eb0295a6cd5d2c5ef1b548a8b9bd5ff910e5d9d81691` | 2026-12-18 19:10 |
| rules.json | 3296 | `de3b117b7c9f5bbfc8e33afd76f241f1f87f8113375d56c4a57e9eba2d4bf089` | 2026-12-18 19:11 |

## Every file, with its hash

| file | lines | bytes | sha256 | last changed |
| --- | --- | --- | --- | --- |
| 2d-documentary/references/retention-by-action.md | 78 | 4197 | `19a61399a86c95ae0b87b08a62cd472a44e8b95433f21c03841ccec8bc9d126b` | 2026-12-18 19:10 |
| 2d-documentary/references/symptom-cause-fix-diagnostics.md | 242 | 11481 | `dd01960302b96121b7fbab8d114e69d98861b5d95055e84c7deb23e7d803b945` | 2026-12-18 19:10 |
| 31-file-level-audit-upgrades/SKILL.md | 39 | 3349 | `2cdb5f2c151074d86cfae970328c3cb500534df83a364ced1803a3eb2ee5844e` | 2026-12-18 19:10 |
| 3d-to-ai-pipeline/SKILL.md | 77 | 6149 | `0032307d8096f702ef6633bd953c9d769b5dfc5bc10ae103e7aa342d69c8cf29` | 2026-12-18 19:10 |
| CHANGELOG.md | 499 | 44678 | `d99fe890ebb9ede525355b408d5eeddce0dcbab1aa8fee8bf1d2b58399328945` | 2026-12-18 19:10 |
| accessibility-provenance-incremental/SKILL.md | 13 | 851 | `dea38cfa0dbb8989c344cdbccf40c8249b045c591efb9a52ffd6c418547bd03e` | 2026-12-18 19:10 |
| agent-design/SKILL.md | 78 | 4040 | `f5bf1fb86dea0b6ca8c865f8cd8e6bed1b1099d6a777cdcf4b717633dd5b5e31` | 2026-12-18 19:10 |
| agent-storyboard-gate/SKILL.md | 87 | 4561 | `31f5b9f56929728992e4b1e97735bab5adcb18f324561f26ac62f4d313b57533` | 2026-12-18 19:10 |
| animated-story-studio/SKILL.md | 796 | 65645 | `1d2ea08f37c6e90388a36ad4de4b89bd55006929d43e8651f2ac72ef2ab1a6b8` | 2026-12-18 19:10 |
| animated-story-studio/style_refs/style_ref_1.jpg | - | 344693 | `81c15517d4d6ea130b727154196562bbbf887eeab38c794810f6d0900ffecddb` | 2026-12-18 19:10 |
| animated-story-studio/style_refs/style_ref_2.jpg | - | 393172 | `ad68b27cb0dc61548358e4e93b097deb76b5087bbc8939b1bf28a52fd78c4990` | 2026-12-18 19:10 |
| animated-story-studio/style_refs/style_ref_3.jpg | - | 544913 | `7f718fc3b05a0cd5c6f3713fb74df9bd2c27c02e6deda3ebf653b02baececdb3` | 2026-12-18 19:10 |
| anime-dance-route/SKILL.md | 77 | 3810 | `83a4abb255624bb32a28c28928fb5568f3243333f11b9df3422a46887c9da764` | 2026-12-18 19:10 |
| arabic-ai-voice-pronunciation/EXAMPLES.md | 23 | 2204 | `af708df2d9ac959acfea40a6851b6b77d2e4fc7dddaff913a0661c52cdee43b0` | 2026-12-18 19:10 |
| arabic-ai-voice-pronunciation/SKILL.md | 226 | 13864 | `d6f740cccbbfd071d2f610fbc6d485f72fbce9526a5e2782be2fbcf739d760b6` | 2026-12-18 19:10 |
| arabic-video-typography/SKILL.md | 89 | 5743 | `6519284fff28720f931102f4b6c8f60b8d4057f8ec316f3abbe0f3e3f65271de` | 2026-12-18 19:10 |
| art-direction/GAP-STUDY.md | 104 | 6332 | `8dff709da0f097e81a8e51d9b7872f481c2abb726de37c38eb4c7a22ac2060b2` | 2026-12-18 19:10 |
| art-direction/references/proportions.ar.md | 104 | 7387 | `2ec86c2ce03200547b80e6670bdc77903c971a758e2f66431e34da6f148e54fa` | 2026-12-18 19:10 |
| art-direction/references/proportions.json | 590 | 14365 | `cdcf31be6db96d19c9476154175e004d04583d81a22f7db58f88367fedee810d` | 2026-12-18 19:10 |
| art-direction/references/proportions.md | 298 | 18460 | `d7e82929a138cfe6689868d1d24a14a072e3f9a5511125363b8c9c3b667d5b00` | 2026-12-18 19:10 |
| art-direction/references/proportions.svg | 52 | 6437 | `109acc66b022ae6ef9913f40d0f329081a3913fb6528d27be92ebf748d8a0f54` | 2026-12-18 19:10 |
| attention-and-curiosity/SKILL.md | 308 | 26556 | `00d565868b97f2097bb62a1ae3ac172b108e2c825bc7e1de939dd695f769ec1b` | 2026-12-18 19:10 |
| audience-persona-per-video/SKILL.md | 92 | 6040 | `b62341455530e932d1c3400309931d5fa3c2de0f33160f49e62af34493b4c5c6` | 2026-12-18 19:10 |
| audience-persona-per-video/templates/persona-sheet.md | 39 | 1306 | `49364f98ea4d4b8a04c6fda75c53f3f47622f1983993b662d3c208d0b058cb77` | 2026-12-18 19:10 |
| beat-sync-editing/SKILL.md | 82 | 4113 | `be6097ecbf40de94aef4263130e6ed617ff8f61493a7962ef1dd18952c0cc9b9` | 2026-12-18 19:10 |
| build_manifest.py | 158 | 6650 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-18 19:10 |
| build_rules.py | 158 | 6995 | `ccdd941113c4a9963241ea607a621a4c9679511297579067f558ed6cc3ced37a` | 2026-12-18 19:10 |
| camera-angles/SKILL.md | 55 | 6058 | `f292d18562f964c59cfe8aae3473ea33eec4f833099b513f81035108560c66ca` | 2026-12-18 19:10 |
| character-design/SKILL.md | 52 | 4919 | `257419e83587087e91215b2db184106f6f7ffe20d51a0e09ae218d20d28d7508` | 2026-12-18 19:10 |
| character-design/references/trait-readability.md | 54 | 3321 | `0970575542f3344c04353cd4a309e07977ec7fcbbe1f7a3920e088edb4f11967` | 2026-12-18 19:10 |
| cinematography/SKILL.md | 77 | 7953 | `1187d33aad64123098adb82586bc7aa728f1b8ca3c00780ac4858f24aaf5b922` | 2026-12-18 19:10 |
| cinematography/evals/evals.json | 24 | 1073 | `f74fa3213e1f18459f54a8d1a47534f5c7ba9d2d9a9008c8fac68c5bab254521` | 2026-12-18 19:10 |
| cinematography/references/details-law.md | 43 | 2234 | `8e9acbcfe4585c3813d2c869314eb8a03731add9f68c0bc5ce1e79db60c5980a` | 2026-12-18 19:10 |
| closa-animation-only/SKILL.md | 39 | 2037 | `af475c73dd2928445825b021adb6c0a7ce7e9c5226cb5c9c313cb266a4d05ed6` | 2026-12-18 19:10 |
| closa-layers-character-motion/SKILL.md | 75 | 4486 | `95409e411342719b7fd2f3598404ce56df5badfa2767b60a7e63ce27c0199652` | 2026-12-18 19:10 |
| colour-and-grade/SKILL.md | 73 | 4661 | `c21a69e5e01425e724559b4d82f7bf2fdbf8763c88ec2bf92e5bdca75124cd74` | 2026-12-18 19:10 |
| costume-and-wardrobe/SKILL.md | 54 | 3075 | `5f678435e35152c7a6e51f2a858d6b2cbd45fc0338886eb3c8cc4d07e356a36a` | 2026-12-18 19:10 |
| creative-script/SKILL.md | 75 | 6981 | `76343e0e272fafe31ee1c9cc0a38764c3a18d0413724239642f616be0c5405ab` | 2026-12-18 19:10 |
| creative-script/evals/evals.json | 25 | 1180 | `8710e52166abd5a54555e6ac3b671d3269016abff6bc56bd371cd5469dd66242` | 2026-12-18 19:10 |
| creative-script/references/ar-ai-tells.md | 63 | 3456 | `71e740d3042a3e21fa3f0346ff450ba792c6a532e37502943d7cb02ee26daa47` | 2026-12-18 19:10 |
| creative-script/references/ar-ai-tells.src.json | 35 | 757 | `5df18291d871d1ab217b03e2205a61b87ca90bf5eca11047b0d1d6d7a3ed9dce` | 2026-12-18 19:10 |
| creative-script/references/localization-parity.md | 29 | 1474 | `6632362e070325ff2b43d114af9320dad6fc4a6a0b2a2a794459c803cbc60c17` | 2026-12-18 19:10 |
| drawing-and-colour/SKILL.md | 105 | 9905 | `0f0efb67af0ecc80ddb4821df01a70a99108caac5b0fb6f5d4a912e833c7a045` | 2026-12-18 19:10 |
| dub-localize-en-ar/SKILL.md | 75 | 3725 | `efb87f920841de2acf12fd77764886d94e5301e4673956e40cdf204e9ab65ff0` | 2026-12-18 19:10 |
| edit-and-rhythm/SKILL.md | 118 | 12022 | `06d0944fe0c3a08970950846a19adfc21307e61b2139ced27181644a4c45cf0e` | 2026-12-18 19:10 |
| edit-and-rhythm/evals/evals.json | 24 | 997 | `c439076d36391ead8885a5c050159711e0b72da0ea8a13cb1ec98a3005a8098d` | 2026-12-18 19:10 |
| edit-and-rhythm/references/cut-templates.md | 38 | 2010 | `e6b3f9fa6837e6a5b92a34a582827ec1099d6428e8ca9c6c624307f6cd934daf` | 2026-12-18 19:10 |
| edit-and-rhythm/references/dead-air.md | 68 | 3664 | `b1f11e448d271853abb9ec3ce2407701c8b94d1dff19c212550cfe73f351d2b8` | 2026-12-18 19:10 |
| egyptian-golden-announcer-voice/SKILL.md | 152 | 8546 | `e33fc097f6ca5eae33c55966556a66c42445009a21da2a757ef670c72586900d` | 2026-12-18 19:10 |
| emotional-voice-storytelling/EXAMPLE.md | 19 | 2044 | `947cb7202764df2ac9aafca274a0814feb74e0086114c1b486db0517c896b088` | 2026-12-18 19:10 |
| emotional-voice-storytelling/SKILL.md | 310 | 26465 | `a1d3e760cdd7e3cb0a5be9e636942a6d586a6854510b0aed4f18396a00afab98` | 2026-12-18 19:10 |
| film-style-library-99/CATALOG.md | 149 | 6192 | `1cd384ffaef4c27d771f35ed38e3dd0ba634c1222d772adcc435cca14b543950` | 2026-12-18 19:10 |
| film-style-library-99/SKILL.md | 29 | 3908 | `b15393dcbb7376e7893cf29008afa8ed9e6ccfa235ba7daee907d6edaaa871f2` | 2026-12-18 19:10 |
| fine-arts-character-drawing/SKILL.md | 661 | 40661 | `703b7f3bf2bcfec16381e18e4eecae3cebe06fc1db15211c08e6b588b21c29e8` | 2026-12-18 19:10 |
| flow-automation-guardrails/SKILL.md | 100 | 5558 | `8bc1b184a078528b052d7b67324dd4b1b337cb7a138087688d2ce961802e6177` | 2026-12-18 19:10 |
| frame-layout/SKILL.md | 32 | 4173 | `840abc06e3834ab4d38579a3da99dd28d1037c07dea40a67f33ff6bdec72dd37` | 2026-12-18 19:10 |
| gate_rules.src.json | 604 | 28947 | `113fe94524a578ca1005eb0295a6cd5d2c5ef1b548a8b9bd5ff910e5d9d81691` | 2026-12-18 19:10 |
| keyword-trends/SKILL.md | 122 | 11652 | `de492f73c71ab4ff26b4f75db93be0bc254fb388b7df494f6c4031afa62a924e` | 2026-12-18 19:10 |
| keyword-trends/check_title.py | 182 | 7551 | `0835c44b57138149f38803d3d11468f456ff42191db6e4003accdec758708135` | 2026-12-18 19:10 |
| keyword-trends/niche.example.json | 5 | 631 | `4e5b2879fe87884961b815feb39beb9c5560b3a06af424acadd2089878d64cd3` | 2026-12-18 19:10 |
| keyword-trends/pull.py | 366 | 18781 | `9d261a6f73163c97408fa81fe20442c74c2b429f780fbaf183e92d480609a8b6` | 2026-12-18 19:10 |
| keyword-trends/seeds.example.json | 5 | 463 | `16396b52e89ce1548fbc849b422f0b539183e038fd5b9758c261d38fa6dbf3e8` | 2026-12-18 19:10 |
| keyword-trends/supplement-2026-12-16.json | 39 | 3488 | `69ffafacd41b2cd6e7a75448798e90377bf28de137260bf94f6339dcfc68fed8` | 2026-12-18 19:10 |
| legendary-viral-shorts/EXAMPLE.md | 72 | 3935 | `d1b218aab43a16d45737d1aa84231b4c3e4388c83c22b93b5800297978c6cce7` | 2026-12-18 19:10 |
| legendary-viral-shorts/SKILL.md | 344 | 26507 | `3ff47ba831f3d8d1c4fba68ed653ffbf5066f6b3f6899f22c0d73dfb49dbc32b` | 2026-12-18 19:10 |
| lighting/SKILL.md | 57 | 5334 | `ba10a717aca18079d33825b3004cf950f2f1a2bc58c0f054d664607e102e6197` | 2026-12-18 19:10 |
| marketing-and-distribution/SKILL.md | 33 | 6599 | `23cfa8c126ff4633ccd81ee10bb7746e280517f20a3df3a8f0bec32791e5ff29` | 2026-12-18 19:10 |
| movement-and-animation/SKILL.md | 146 | 14485 | `61b6df094ed0e80d04422f1ea30a99a11dfe9b145dda258bc7c96c366aafc63c` | 2026-12-18 19:10 |
| movement-and-animation/evals/evals.json | 24 | 966 | `bbe248bdbf80effeb3466024437eabcfbd2c15e4053e9cd777ea93f64b8bf3b7` | 2026-12-18 19:10 |
| movement-and-animation/references/acting.md | 63 | 5006 | `981809f6951790f2f890fbd1b4890f6a7d10f0823613dc0d230e1d4509f718f9` | 2026-12-18 19:10 |
| movement-and-animation/references/idle-and-contact.md | 33 | 1728 | `9ba08c9e9ec463561230d844475287389ddc2c69be81a46ba2b4820150834f50` | 2026-12-18 19:10 |
| movement-and-animation/references/motion-levers.md | 23 | 1417 | `584e6b07cce74c3016943beb372fb6a2c0ea2093262139b76bab5edb6c360d67` | 2026-12-18 19:10 |
| narration-measured-cuts/SKILL.md | 82 | 4125 | `8a0432542f4269cd5f9682a37976b846e4cb6d1197aeebf4ab7dc17b3d397892` | 2026-12-18 19:10 |
| own-asset-clipper/SKILL.md | 77 | 3971 | `e52b7cdee8dee5648980592a77d0ed12d3fdb31e71d534925d943f077a8aa872` | 2026-12-18 19:10 |
| pairwise-qa-gate/SKILL.md | 77 | 3849 | `38e3ef68108ec55ba2f3fe158685d036ec41b277050703bb932cc4faac0bed7b` | 2026-12-18 19:10 |
| platform-text-safe-zones/SKILL.md | 81 | 5452 | `a3c51a3f8c98ac9926b5302b72decaffdcb073c6fb889d8b5a9406ec07ecd13f` | 2026-12-18 19:10 |
| platform-text-safe-zones/qc_safe_zones.py | 26 | 1311 | `4c1ca8ce1a3efbe8fe792c184aa329112d2cf31b8f37cb9808f3ff97c9dd8d65` | 2026-12-18 19:10 |
| platform-text-safe-zones/templates/safe-zone-master-1080x1920.svg | 1 | 798 | `0be36c41edc7137629814d4223e6263b0c09f63e6c6be52a5983971121497a31` | 2026-12-18 19:10 |
| platform-text-safe-zones/templates/safe-zone-meta-1080x1920.svg | 1 | 793 | `7290d99f3a33896237171129b521802a06a15a04bd512afc3b97cfbecdea4d86` | 2026-12-18 19:10 |
| platform-text-safe-zones/templates/safe-zone-tiktok-1080x1920.svg | 1 | 799 | `93aa4eb5a16891d6c4b73204335ceb6c2fa38f32f5b4eda64c848c9ead92183b` | 2026-12-18 19:10 |
| platform-text-safe-zones/templates/safe-zone-youtube-1080x1920.svg | 1 | 724 | `110216f77db735a194a3ead0b4851c86eec334f164bbf53da1ff8697492afff5` | 2026-12-18 19:10 |
| presentation-opening-video/SKILL.md | 38 | 2980 | `c6c81a2ae53a78b1b09763d9c38a3364b4463429b00e601e9c39d362abd320ac` | 2026-12-18 19:10 |
| production-design/SKILL.md | 50 | 4567 | `2fc8d0d72c3f4b707c4949dc9724af789c216add06d937dfa0f046855cf21ba6` | 2026-12-18 19:10 |
| production-design/references/depth-layers.md | 45 | 2653 | `7fdc817fb883f907500613b5a916924e97f0aafed404cfd465b940b87d779c64` | 2026-12-18 19:10 |
| qa-gate/SKILL.md | 8 | 562 | `8ab5fc8dd73f76f7590628a551425ace24be8d88582702b13bb8feb8b40bb078` | 2026-12-18 19:10 |
| qa-gate/check.py | 60 | 2736 | `e8f41e27ab4670d2b9e40d6be82c252d6f38a1e432f78daef2dfe37826fd4d6b` | 2026-12-18 19:10 |
| qa-gate/evals/evals.json | 24 | 890 | `d92e38027c42b4329e77b7b2db85b956605205a233b1dee2ec0df2ac82b90145` | 2026-12-18 19:10 |
| qa-gate/references/readability-tests.md | 31 | 1934 | `6ca857506c198489474ce2c7c070f8bbb902ee2a3ba1b48952cb2253b20a338d` | 2026-12-18 19:10 |
| references/README.md | 35 | 2308 | `ba4aea1b8bb1d1476717b1aa0f0321227ae34a9238714c785bdca65d1aae0f40` | 2026-12-18 19:10 |
| render-pipeline/SKILL.md | 94 | 4229 | `da0db949324aa871fdea6f29385424b88e0c5f0574743883f71bcccb4ce3c30c` | 2026-12-18 19:10 |
| retention-by-action/SKILL.md | 78 | 4197 | `19a61399a86c95ae0b87b08a62cd472a44e8b95433f21c03841ccec8bc9d126b` | 2026-12-18 19:10 |
| roblox-story-system/SKILL.md | 85 | 12205 | `c54b24bed35ea8c6dc2df195aaedacbe5fe3af5b4d7927bbf1c9b02bb4ddfbeb` | 2026-12-18 19:10 |
| rules.json | 3296 | 144276 | `de3b117b7c9f5bbfc8e33afd76f241f1f87f8113375d56c4a57e9eba2d4bf089` | 2026-12-18 19:11 |
| scene-description/SKILL.md | 85 | 6938 | `b7df3fb36256584e4cb80b9b78aec67d0a7f6cf27c5255f9501048c0f026e190` | 2026-12-18 19:10 |
| shared-video-craft/SKILL.md | 33 | 2627 | `50ed91439db302ffa237a93edecd63dd62dc819c3f851e8a19578b272a56c915` | 2026-12-18 19:10 |
| shorts-stuck-diagnosis/SKILL.md | 133 | 8242 | `d2f34530653e8b746be718df33cee234d38726f8fbdc98829795279b39d6a506` | 2026-12-18 19:10 |
| sound-and-music/SKILL.md | 71 | 5947 | `750c1ec4d25f80b28d4116da928c1341380c1098f2925816b89d1e6aab31be26` | 2026-12-18 19:10 |
| sound-and-music/evals/evals.json | 24 | 1002 | `79e1fb1def6d73fc49eeae0244414f7725265439329533146ec74287e53c866e` | 2026-12-18 19:10 |
| sound-and-music/references/audio-by-number.md | 60 | 2897 | `a45e32a1f0dd6fb30f673099a4c8c13ad1bfdb0959da2025dd49748f249b5d29` | 2026-12-18 19:10 |
| story-and-hook/SKILL.md | 174 | 27170 | `639acaf640a1c7afac420cb6e5e4bc2d5524106428acdf1dc4e1604d303f5f4a` | 2026-12-18 19:10 |
| story-and-hook/evals/evals.json | 24 | 1028 | `52d8367dca855e70a06e538936b145656ccf2b2cdcd1a0033478ec65fd9d0585` | 2026-12-18 19:10 |
| story-and-hook/references/attention-evidence.md | 36 | 3503 | `025796b48ec40c71ee19f44f5f5f59f0580aa5c2648821d6552f306387c7f949` | 2026-12-18 19:10 |
| story-and-hook/references/hooks-and-titles.md | 57 | 2852 | `c3431bedac295cc82bd857e43b76a143bbf4a1c762319f389eb3242ed2000058` | 2026-12-18 19:10 |
| story-and-hook/references/pixar-and-disney-sources.md | 72 | 4408 | `382b4c11796687332da32cb175014924a72b8101c28da2ec2ef92356d2a5d5f5` | 2026-12-18 19:10 |
| story-and-hook/references/turn-test.md | 29 | 1689 | `8fb44bc6fc08274906fc5a692cb2cbffe250277613ec64f9dbab3220fcd59aa1` | 2026-12-18 19:10 |
| studio-standard/SKILL.md | 124 | 22269 | `c808d44835e20cbd0aaba7f82f9719e3e588c20a706ba94a6b262d4af1cd1b35` | 2026-12-18 19:10 |
| studio-standard/evals/evals.json | 24 | 1151 | `34f908a0f877ecf79f3ad88111ea639bcdfffaa86c346c2e3a41e47387135785` | 2026-12-18 19:10 |
| studio-standard/references/brand-context.md | 47 | 2404 | `b010cb5d1b041b0a7ce920a915e9e509fe48a736ec158ad382fdaefaa1451140` | 2026-12-18 19:10 |
| studio-standard/references/evidence-tags.md | 54 | 3644 | `be7bb13242f0ccf40694af0b55074bd43c46c89467d9337cfb62f178f8d97a73` | 2026-12-18 19:10 |
| studio-standard/references/refusal-list.md | 25 | 1750 | `9bbca390f9523fcb1a3ccb2eb7253f647f4e993df12545219377151c8fc993ce` | 2026-12-18 19:10 |
| success-factors/SKILL.md | 165 | 11798 | `e456583975d95f6cbea11a13339c369ad532313b0462075426fa1101fb6de817` | 2026-12-18 19:10 |
| success-factors/evals/evals.json | 24 | 961 | `da1774bf55493f38c744f172e66253817daf457a9abc575e97d4a7bd9f965e6e` | 2026-12-18 19:10 |
| success-factors/references/retro-loop.md | 43 | 1881 | `dd85cd9695c25a9818167f81d8d0ae2b3c45b58ce56a9dabfc1a725d0004f97f` | 2026-12-18 19:10 |
| symptom-cause-fix-diagnostics/SKILL.md | 242 | 11481 | `dd01960302b96121b7fbab8d114e69d98861b5d95055e84c7deb23e7d803b945` | 2026-12-18 19:10 |
| titan-business-growth/SKILL.md | 177 | 13733 | `689604fc43cb44c3f2639ac634b60a42457ab85eeb5b702b60d5ab9f14e7d822` | 2026-12-18 19:10 |
| titan-business-growth/briefs/shorts-studio.brief.json | 325 | 16295 | `14a4b916cede2298520c9714d424affb79093abcf5705ea051ea625f6329490b` | 2026-12-18 19:10 |
| titan-business-growth/film_handoff.py | 101 | 4616 | `b019e8a8c4ef08e4bcb143e0c9c7b6c38f2fdc5f11b099436a6df63a5781122c` | 2026-12-18 19:10 |
| titan-business-growth/generate.py | 614 | 27702 | `f22e67e9bcd049900ca470b8c5e4def4ea2ab8503c1933514d530f7fec59b91c` | 2026-12-18 19:10 |
| titan-business-growth/references/attention-and-content.md | 98 | 5946 | `7736bf96db8741ec710a06ee9fe21722d0b9c6e552b900062acb4128c51dd5d7` | 2026-12-18 19:10 |
| titan-business-growth/references/hooks-and-angles.md | 84 | 5232 | `8286608a0bc9920081d5a483cf8bf50538c0cd784b88ae00a51003f0094e8b3a` | 2026-12-18 19:10 |
| titan-business-growth/references/landing-page-copy.md | 81 | 4984 | `86c5e88c6cf2d22c72c2e71f2d0d5e895c6326f14bcfb7340dc81865ffeccc44` | 2026-12-18 19:10 |
| titan-business-growth/references/market-and-competitor-audit.md | 123 | 6167 | `9b0d45be6854914c95249f6c24e0250b0af4457d21eaff7a7822dc6d5f353611` | 2026-12-18 19:10 |
| titan-business-growth/references/objection-handling.md | 71 | 4942 | `c45aafd7ac415e53fedbe61dbbd9bf2a1dfb8a3db9ff6d933beb628c6bf0cad7` | 2026-12-18 19:10 |
| titan-business-growth/references/offer-construction.md | 112 | 6725 | `a0489f257b48d9dc138d960b5f6da365db469a4adf1052927252263bb3ca5ee0` | 2026-12-18 19:10 |
| titan-business-growth/references/output-format.md | 127 | 6303 | `ee6889d50b9c4ddcbde174514d46768d7a7adf3ea9086260dcf179f1ea254cb6` | 2026-12-18 19:10 |
| titan-business-growth/references/pricing-and-guarantees.md | 94 | 6315 | `4fa525b88a78c07040130728fb94574b47b37f24903ba682f5b74d275c85729c` | 2026-12-18 19:10 |
| trend-idea-mining/SKILL.md | 74 | 5993 | `1c546e2913c003d7b7d2e9be496a06e469f49d8c02fdc22aa87d88a51b12b335` | 2026-12-18 19:10 |
| viral-probability-gate/SKILL.md | 396 | 27213 | `a0125765cf768cacdb716b0ca47490574fdbff4ccb2f0331066154a6f1dfd882` | 2026-12-18 19:10 |
| viral-probability-gate/scripts/measure_video.py | 114 | 6003 | `2bc75b391c6bc52f35817c6521afe906f4fc68464de6ad5aca5e6262b4f86bc1` | 2026-12-18 19:10 |
| viral-stickman-shorts/SKILL.md | 466 | 45379 | `54d01b72469dda832fd8d742daed21ba97e4aa6a88fe8571c7ca4242cd579eb7` | 2026-12-18 19:10 |
| virality-and-algorithm/SKILL.md | 37 | 4787 | `3f69309c015b1bee320d0c46fa12a55822017b7ad3cdf168daa751631af322ed` | 2026-12-18 19:10 |
| virality-and-algorithm/evals/evals.json | 24 | 962 | `539be666c9e41384a3561f810d9affe0df396263761b226d667a9618fb25a147` | 2026-12-18 19:10 |
| virality-and-algorithm/references/emotion-and-sharing.md | 31 | 2903 | `437d7b1c1616c1ad5b2d0886de79db32f10e39c6d4c462628fdcda66516e20dd` | 2026-12-18 19:10 |
| virality-and-algorithm/references/shorts-algorithm-2026-12.md | 53 | 3311 | `d437ae19bf9487b36b391e48ca037383b745a6030456fdd0400aa542b46adccc` | 2026-12-18 19:10 |
| virality-and-algorithm/references/shorts-metrics.md | 35 | 1736 | `c75ee63b5dcdfd379701fd4c06f81c4d96594333d1946ce8074a9c390c96231f` | 2026-12-18 19:10 |
| virtue-staging/SKILL.md | 86 | 5662 | `77b596370dcdb10bf85de0c127bf14174ed3b00b08df00c99300b44c757ce2fa` | 2026-12-18 19:10 |

## Verify

```
cd skills && python3 build_manifest.py --check
```

`--check` recomputes every hash and the digest, and exits non-zero if any file on disk differs from this manifest.
