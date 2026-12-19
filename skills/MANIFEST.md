# Skills library - one library, one standard

Version: 1.1.12
Changelog: `skills/CHANGELOG.md`

Path: `skills/<name>/SKILL.md`, relative to the repository root. This is the only copy of the skills.
Every lesson inside carries its source video id and view count. A rule with no source is not a rule.

Manifest generated 2026-12-19 15:32 in the builder's local time. The digest below does not depend on it: it is sha256 over relative paths and file contents only, so the same library gives the same digest on any machine.

**Library digest: `4080a4096e3485b623317d71cea62e39f35340b67a5d99115b4f4176d1ce6837`**

Digest = sha256 over the sorted `<path> <sha256>` lines of the 138 files below. It changes whenever any file in the library changes. A gate verdict that cites a different digest was gated on a different library.

Every file in every skill directory is hashed, helper scripts included (`qa-gate/check.py` and anything beside it). Compiled artifacts (`__pycache__/`, `*.pyc`) are skipped.

## Skills (63)

| skill | files | lines | skill sha256 | last changed | what it covers |
| --- | --- | --- | --- | --- | --- |
| 2d-documentary | 2 | 320 | `-` | 2026-12-19 15:32 |  |
| 31-file-level-audit-upgrades | 1 | 69 | `80fc305ffb49` | 2026-12-19 15:32 | Upgrades from file-level audit of 713 video-skill repos (42,038 skill/pipeline/QC files read) — texture/lighting, sound mix/master, acting, approval + |
| 3d-to-ai-pipeline | 1 | 107 | `db6f345b49b9` | 2026-12-19 15:32 | Lock pose, camera and light in a block-out before any image is generated, then let the generation follow it. The technique behind 3D-guided image gene |
| accessibility-provenance-incremental | 1 | 43 | `9f237f14344e` | 2026-12-19 15:32 |  |
| agent-design | 1 | 108 | `5af6f8602e57` | 2026-12-19 15:32 | Design the production crew as agents: who owns what artifact, in what order, with what input and output format, and how the work is checked between st |
| agent-storyboard-gate | 1 | 117 | `0a67ff0bfe30` | 2026-12-19 15:32 | Storyboard-as-contract gate before any render or Flow spend - one shot table binding VO line, visual, camera, sound, duration and acceptance state per |
| animated-story-studio | 4 | 826 | `215c5679d810` | 2026-12-19 15:32 | "Money Degree Animated Story Studio: makes viral flat cel caricature cartoon true-story Shorts in one Claude chat with Higgsfield only (Nano Banana 3  |
| anime-dance-route | 1 | 107 | `2a714dd4572d` | 2026-12-19 15:32 | Anime dance Shorts production route - original character sheet lock, greenscreen/transparent dance generation or code-built beat stage, beat-grid chor |
| arabic-ai-voice-pronunciation | 2 | 279 | `529672616aed` | 2026-12-19 15:32 | Make Arabic AI voice (Egyptian dialect first, MSA when chosen) pronounce correctly and naturally — selective tashkeel, dialect-as-spoken spelling, num |
| arabic-video-typography | 1 | 119 | `a25114b58e2c` | 2026-12-19 15:32 | Arabic on-screen text for video done right — full-glyph fonts, RTL shaping, caption size/safe zones, disclaimer placement, glyph-box QC. Use for any A |
| art-direction | 5 | 1148 | `-` | 2026-12-19 15:32 |  |
| attention-and-curiosity | 1 | 338 | `1baaa41644f5` | 2026-12-19 15:32 | Why a stranger stops, stays, and finishes a stickman Short: the science of curiosity (information gap), attention mechanics, Frame 0 / first-1.5s hook |
| audience-persona-per-video | 2 | 161 | `ca7f17be9819` | 2026-12-19 15:32 | One audience persona sheet per video/ad BEFORE scripting — who exactly, generation, dialect/language that works with them, pain/desire/objections, wor |
| beat-sync-editing | 1 | 112 | `0cbe59e89b2d` | 2026-12-19 15:32 | Beat-grid editing for Shorts, ads, lyric and dance videos - analyse beat/energy/onsets, lock cuts to onsets, place function-first SFX on the exact spo |
| bounded-hill-climbing | 1 | 295 | `1120171b0d1d` | 2026-12-19 15:32 | Bounded candidate tournaments and measured refinement at every meaningful stage and on the final whole artifact. Use for design, video, ads, presentat |
| camera-angles | 1 | 85 | `d9f6a0b92734` | 2026-12-19 15:32 | Read the camera angle off a source film, write it into the plan as numbers, and refuse a shot whose rendered frame does not match it. Load it before a |
| character-design | 2 | 136 | `99a17ff25428` | 2026-12-19 15:32 | Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it befor |
| cinematography | 3 | 174 | `d715c876565c` | 2026-12-19 15:32 | Decide where the camera stands, what it sees and how it moves, for every shot of a 2D or code-rendered film. Load it when writing a shot list or when  |
| closa-animation-only | 1 | 69 | `7e4508d51cba` | 2026-12-19 15:32 |  |
| closa-layers-character-motion | 1 | 105 | `3abb85d8f92f` | 2026-12-19 15:32 |  |
| colour-and-grade | 1 | 103 | `a71cb24b4170` | 2026-12-19 15:32 | Choose the palette, assign meaning to each colour, and grade the film so it reads on a phone. Load it at the start of any film, when a frame looks mud |
| costume-and-wardrobe | 1 | 84 | `5b5355465d5e` | 2026-12-19 15:32 | Decide what each character wears and what it says before they speak, for stickman, icon or drawn casts. Load it when a film has recurring characters,  |
| creative-script | 5 | 257 | `a6eba239fe68` | 2026-12-19 15:32 | Idea generation and line writing. Every film starts from a named, proven video with its view count and reuses that video's idea structure - the same t |
| drawing-and-colour | 1 | 135 | `35d5782b4f4a` | 2026-12-19 15:32 | Draw the frame itself, before any grade: the layer stack, the single ground band, the cast's colour budget, the staging sizes that survive a muted pho |
| dub-localize-en-ar | 1 | 105 | `d07f55eaa81c` | 2026-12-19 15:32 | EN to AR and AR to EN dubbing/localisation stage for owned films, ads and explainers - transcribe, translate for meaning and emotion not word order, s |
| edit-and-rhythm | 4 | 278 | `a462fa660111` | 2026-12-19 15:32 | Assemble the cut: where cuts land, how long shots hold, what transitions mean, and how the film breathes. Load it when joining shots, when a film feel |
| egyptian-golden-announcer-voice | 1 | 182 | `d4285da5dabd` | 2026-12-19 15:32 | Egyptian TV/ad golden announcer voice for ads, promos, explainers and brand films — deep resonant male authority without shouting, Cairo dialect as sp |
| emotional-voice-storytelling | 2 | 359 | `694d72c587a0` | 2026-12-19 15:32 | Emotional voice storytelling (user order 2026-12-14): the voice reacts with feeling while telling the story — tips from the best 20 storytellers and b |
| film-style-library-99 | 2 | 208 | `07986666fc8d` | 2026-12-19 15:32 | Pick one of 99 code-made film styles (15 categories, indexed from Lemo-Opuscar) at film-plan / ad-directing stage, then direct it with our hook, finge |
| fine-arts-character-drawing | 1 | 691 | `8b3119f26a47` | 2026-12-19 15:32 | رسم شخصيات بمستوى فنون جميلة — Fine Arts Character Drawing. Construction/anatomy, appeal, light/color, character sheets, AI-art production route, beau |
| flow-automation-guardrails | 1 | 130 | `3140e819f596` | 2026-12-19 15:32 | Guardrails for automating Google Flow (Veo/Omni/Nano Banana) generation from an agent - ToS and credit audit before any automation, account/credit led |
| frame-layout | 1 | 62 | `d08dfa0537fe` | 2026-12-19 15:32 | Place everything that is not the scene - counters, labels, verdict, call to action - on measured rules instead of on whoever draws it. Load it when a  |
| incomplete-list-open-loop | 1 | 51 | `559c02ed8822` | 2026-12-19 15:32 | Empty-table/list retention pattern — show an incomplete titled table, checklist, scale, or evidence board in Frame 0 and fill its rows one by one so v |
| keyword-trends | 6 | 749 | `59fd4b64630a` | 2026-12-19 15:32 |  |
| legendary-viral-shorts | 2 | 446 | `c48f6fc722bb` | 2026-12-19 15:32 | The ads-legendary merger (user order 2026-12-14): all 20 legendary advertising sub-skills distilled into the stickman Shorts pipeline so every film is |
| lighting | 1 | 87 | `95a68e5fd85f` | 2026-12-19 15:32 | Decide what is lit, from where, and how much, in every shot of a code-rendered or drawn film. Load it when a frame looks flat, muddy, or when the subj |
| marketing-and-distribution | 1 | 63 | `7b9e2338b9cc` | 2026-12-19 15:32 | Title, thumbnail frame, description, hashtags, channel handle and posting packaging for a short. Load it after the film is cut and before anything is  |
| movement-and-animation | 5 | 319 | `78178572e693` | 2026-12-19 15:32 | Make motion believable and correct: pose to pose, contacts, weight, easing, anticipation, follow-through, and how a body moves when it is tired, heavy |
| narration-measured-cuts | 1 | 112 | `e3aa63535b06` | 2026-12-19 15:32 | Narration discipline for documentary, recap, explainer and story Shorts - watch timestamped frame contact-sheets before writing, narration never repea |
| own-asset-clipper | 1 | 107 | `6a47a2b4877f` | 2026-12-19 15:32 | Clip Moaaz's OWN long assets (Rih film, documentaries, explainers, long ads, podcasts he owns) into standalone Shorts - local transcription with word  |
| pairwise-qa-gate | 1 | 107 | `9c400882e10f` | 2026-12-19 15:32 | Calibrated pairwise QA for films, thumbnails, hooks and ad variants - absolute scores are unreliable, so candidates win only by beating the incumbent  |
| platform-text-safe-zones | 6 | 141 | `7a865aa05f95` | 2026-12-19 15:32 | Where on-screen text, captions, hooks, disclaimers, logos and CTAs may sit on 9:16 video per platform (TikTok, YouTube Shorts, Facebook/Instagram Reel |
| presentation-opening-video | 1 | 68 | `5397f59b1dc5` | 2026-12-19 15:32 |  |
| production-design | 2 | 125 | `90f0a9bb9c8c` | 2026-12-19 15:32 | Build the world of the film: the set, the props, the scale, the layout and where the eye lands. Load it after the script and before the shot list, and |
| qa-gate | 4 | 153 | `c30d04d03928` | 2026-12-19 15:32 | The last gate before a film goes to the client. Load it before every delivery and after any change to a film. It runs the measured checks on the encod |
| references | 1 | 50 | `-` | 2026-12-19 15:32 |  |
| render-pipeline | 1 | 124 | `88ddd54efe05` | 2026-12-19 15:32 | Build the film file: deterministic frames from a single timeline, Arabic-correct captions, audio mux, encode and delivery specs. Load it when writing  |
| retention-by-action | 1 | 108 | `33d04925f88c` | 2026-12-19 15:32 | Retention-by-action viral system studied from Loa Vert @artgrowthclub (2026-12-16): an unresolved visible task carries attention while the idea is del |
| roblox-story-system | 1 | 115 | `4a081921b476` | 2026-12-19 15:32 | Premium faceless Roblox-style 3D animated story Shorts channel + video system (user-supplied 2026-12-17). Channel branding steps (name/handle/descript |
| scene-description | 1 | 115 | `da9d142ec268` | 2026-12-19 15:32 | The shot spec. Write every shot so a renderer or another person can build it without guessing: what is on screen, where every figure and prop is, the  |
| shared-video-craft | 1 | 63 | `a44c35117589` | 2026-12-19 15:32 |  |
| shorts-stuck-diagnosis | 1 | 163 | `90dec33b5b4b` | 2026-12-19 15:32 | Diagnose YouTube Shorts stuck at ~1K / low views by metrics, not superstition. Seed-audience waves, VVSA (viewed vs swiped away / stayed to watch), re |
| sound-and-music | 3 | 185 | `356fb7f7484e` | 2026-12-19 15:32 | Design the sound of a film: the bed, the foley on every visible action, the silences, and the mix levels. Load it for every film with sound, and when  |
| story-and-hook | 6 | 422 | `3311c717b668` | 2026-12-19 15:32 | Write the idea, the hook, the beat sheet and the caption script for a short film, and rewrite a film that a viewer did not understand. Load it before  |
| studio-standard | 5 | 304 | `24f4b5e85517` | 2026-12-19 15:32 | The house bar for every video this studio makes, for any topic, length or channel. Load it first, before any other studio skill. It holds the clarity  |
| success-factors | 3 | 262 | `c3fe7bca6b62` | 2026-12-19 15:32 | The hundred factors that make short videos succeed, each written as a rule with the check that proves it. Load it when planning a film and again befor |
| symptom-cause-fix-diagnostics | 1 | 272 | `b76096470fd6` | 2026-12-19 15:32 | Symptom-to-cause-to-fix diagnostics for every video, developed 2026-12-16 from the user's "Idiot proof content strategy" board. Mandatory before publi |
| titan-business-growth | 12 | 2037 | `2ffb53b5d1ca` | 2026-12-19 15:32 | Turn a business brief into a marketing plan and the film plan that goes with it. Runs five phases in order - market and business model, offer architec |
| trend-idea-mining | 1 | 104 | `c096ba4dfb7f` | 2026-12-19 15:32 |  |
| viral-probability-gate | 2 | 540 | `45cd661834b4` | 2026-12-19 15:32 | Pre-publish viral probability gate with precise timing/camera/edit measurement. Scores every Short/ad BEFORE upload (hook, VVSA proxy, retention desig |
| viral-stickman-shorts | 1 | 496 | `3a4fb620e484` | 2026-12-19 15:32 | Money Degree Viral Stickman Shorts. A content machine for viral "why/how" stickman Shorts (hand-drawn cartoon characters in a bright 3D video-game wor |
| virality-and-algorithm | 5 | 210 | `5f1490e12a34` | 2026-12-19 15:32 | The critic role. Reads a finished film against measured patterns from videos above 13M views and can fail a film that the technical gate and the grade |
| virtue-staging | 1 | 116 | `f6abaf31b6ff` | 2026-12-19 15:32 | Stage a value as a contest between two poles a viewer can count, instead of a slogan. The golden mean with its sources, the test that tells a stageabl |

## Library-level files

| file | lines | sha256 | last changed |
| --- | --- | --- | --- |
| CHANGELOG.md | 504 | `7a94bcad2bec40669cebfd4e0055f7c2942a1000424f68d1da7046f55930ad9f` | 2026-12-19 15:32 |
| build_rules.py | 158 | `ccdd941113c4a9963241ea607a621a4c9679511297579067f558ed6cc3ced37a` | 2026-12-19 15:32 |
| build_manifest.py | 158 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-19 15:32 |
| gate_rules.src.json | 604 | `113fe94524a578ca1005eb0295a6cd5d2c5ef1b548a8b9bd5ff910e5d9d81691` | 2026-12-19 15:32 |
| rules.json | 3308 | `06425a158bbbe146953065cc077c358c8266b9f339d4727841f5227d0018e7ff` | 2026-12-19 15:32 |

## Every file, with its hash

| file | lines | bytes | sha256 | last changed |
| --- | --- | --- | --- | --- |
| 2d-documentary/references/retention-by-action.md | 78 | 4197 | `19a61399a86c95ae0b87b08a62cd472a44e8b95433f21c03841ccec8bc9d126b` | 2026-12-19 15:32 |
| 2d-documentary/references/symptom-cause-fix-diagnostics.md | 242 | 11481 | `dd01960302b96121b7fbab8d114e69d98861b5d95055e84c7deb23e7d803b945` | 2026-12-19 15:32 |
| 31-file-level-audit-upgrades/SKILL.md | 69 | 6654 | `80fc305ffb4929099fc2d6369f3392a0e24fe7452a50578363039650f5efc6be` | 2026-12-19 15:32 |
| 3d-to-ai-pipeline/SKILL.md | 107 | 9463 | `db6f345b49b972eb6d083b1870ae0f8274c066bef6bd2ea164c63eac2ba31ff8` | 2026-12-19 15:32 |
| CHANGELOG.md | 504 | 45105 | `7a94bcad2bec40669cebfd4e0055f7c2942a1000424f68d1da7046f55930ad9f` | 2026-12-19 15:32 |
| accessibility-provenance-incremental/SKILL.md | 43 | 4038 | `9f237f14344e75b7507a8f14cc644db65e6aa4d63322c47d4c32fcc90b02f9aa` | 2026-12-19 15:32 |
| agent-design/SKILL.md | 108 | 7353 | `5af6f8602e57f90fbf46a0231536c959bfc75cbf5a51a4adf552738b212d79f0` | 2026-12-19 15:32 |
| agent-storyboard-gate/SKILL.md | 117 | 7879 | `0a67ff0bfe30c1340fa5387b29e427b1d11d77a1a9c1af2be481b9480467e0cd` | 2026-12-19 15:32 |
| animated-story-studio/SKILL.md | 826 | 68903 | `215c5679d81030022a5640b114e5df73938df1987151d902b822e036fb135eca` | 2026-12-19 15:32 |
| animated-story-studio/style_refs/style_ref_1.jpg | - | 344693 | `81c15517d4d6ea130b727154196562bbbf887eeab38c794810f6d0900ffecddb` | 2026-12-19 15:32 |
| animated-story-studio/style_refs/style_ref_2.jpg | - | 393172 | `ad68b27cb0dc61548358e4e93b097deb76b5087bbc8939b1bf28a52fd78c4990` | 2026-12-19 15:32 |
| animated-story-studio/style_refs/style_ref_3.jpg | - | 544913 | `7f718fc3b05a0cd5c6f3713fb74df9bd2c27c02e6deda3ebf653b02baececdb3` | 2026-12-19 15:32 |
| anime-dance-route/SKILL.md | 107 | 7124 | `2a714dd4572d29496f7d419164c711a9e799b6dcfd1312192585fb83117e6f89` | 2026-12-19 15:32 |
| arabic-ai-voice-pronunciation/EXAMPLES.md | 23 | 2204 | `af708df2d9ac959acfea40a6851b6b77d2e4fc7dddaff913a0661c52cdee43b0` | 2026-12-19 15:32 |
| arabic-ai-voice-pronunciation/SKILL.md | 256 | 17171 | `529672616aed4d6bc3ab6788d4f3c7ab051c77e371e8e3c18820e2d0cce594ba` | 2026-12-19 15:32 |
| arabic-video-typography/SKILL.md | 119 | 9044 | `a25114b58e2cf0c6903cd11400d82159f76263740f9b73f495d7f86645c81b86` | 2026-12-19 15:32 |
| art-direction/GAP-STUDY.md | 104 | 6332 | `8dff709da0f097e81a8e51d9b7872f481c2abb726de37c38eb4c7a22ac2060b2` | 2026-12-19 15:32 |
| art-direction/references/proportions.ar.md | 104 | 7387 | `2ec86c2ce03200547b80e6670bdc77903c971a758e2f66431e34da6f148e54fa` | 2026-12-19 15:32 |
| art-direction/references/proportions.json | 590 | 14365 | `cdcf31be6db96d19c9476154175e004d04583d81a22f7db58f88367fedee810d` | 2026-12-19 15:32 |
| art-direction/references/proportions.md | 298 | 18460 | `d7e82929a138cfe6689868d1d24a14a072e3f9a5511125363b8c9c3b667d5b00` | 2026-12-19 15:32 |
| art-direction/references/proportions.svg | 52 | 6437 | `109acc66b022ae6ef9913f40d0f329081a3913fb6528d27be92ebf748d8a0f54` | 2026-12-19 15:32 |
| attention-and-curiosity/SKILL.md | 338 | 29880 | `1baaa41644f5e63182c77a4589afdc09ae0290c2d3e58601021f27e81a97871c` | 2026-12-19 15:32 |
| audience-persona-per-video/SKILL.md | 122 | 9327 | `ca7f17be981962cd9259f23ea522f231f67104f4a9023da8a9d2df7008d601f2` | 2026-12-19 15:32 |
| audience-persona-per-video/templates/persona-sheet.md | 39 | 1306 | `49364f98ea4d4b8a04c6fda75c53f3f47622f1983993b662d3c208d0b058cb77` | 2026-12-19 15:32 |
| beat-sync-editing/SKILL.md | 112 | 7392 | `0cbe59e89b2d192bb218a0e508e7340af484267284324ea4915192cfe11cc409` | 2026-12-19 15:32 |
| bounded-hill-climbing/SKILL.md | 295 | 15802 | `1120171b0d1d7140225d05fd2a2c932a563ea454515f69f6aa35913a0c4f299f` | 2026-12-19 15:32 |
| build_manifest.py | 158 | 6650 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-19 15:32 |
| build_rules.py | 158 | 6995 | `ccdd941113c4a9963241ea607a621a4c9679511297579067f558ed6cc3ced37a` | 2026-12-19 15:32 |
| camera-angles/SKILL.md | 85 | 9368 | `d9f6a0b927344259a00b0c83162c77cc2c6cb158252b2ce73d7888132bad7e59` | 2026-12-19 15:32 |
| character-design/SKILL.md | 82 | 8233 | `99a17ff2542833baafe34d2823b499aad3b71116df0616c1ae1b85323d106bce` | 2026-12-19 15:32 |
| character-design/references/trait-readability.md | 54 | 3321 | `0970575542f3344c04353cd4a309e07977ec7fcbbe1f7a3920e088edb4f11967` | 2026-12-19 15:32 |
| cinematography/SKILL.md | 107 | 11264 | `d715c876565cd2f39658cc0d2bdacbdf322d4c10cc5b30c5e415c38c9adab6fa` | 2026-12-19 15:32 |
| cinematography/evals/evals.json | 24 | 1073 | `f74fa3213e1f18459f54a8d1a47534f5c7ba9d2d9a9008c8fac68c5bab254521` | 2026-12-19 15:32 |
| cinematography/references/details-law.md | 43 | 2234 | `8e9acbcfe4585c3813d2c869314eb8a03731add9f68c0bc5ce1e79db60c5980a` | 2026-12-19 15:32 |
| closa-animation-only/SKILL.md | 69 | 5262 | `7e4508d51cba5414aa3eaa3864ce62656304bac8741747602aa36eac5dc394ac` | 2026-12-19 15:32 |
| closa-layers-character-motion/SKILL.md | 105 | 7714 | `3abb85d8f92f3b1f709c16f2be57e831351dfc3d437ca485e4550652c7f639df` | 2026-12-19 15:32 |
| colour-and-grade/SKILL.md | 103 | 7974 | `a71cb24b41707adf6b31fcb482e7a4ba396f7269a6f366a7297dacdab8296331` | 2026-12-19 15:32 |
| costume-and-wardrobe/SKILL.md | 84 | 6391 | `5b5355465d5e4ae37877c434bf71644dc68689e23d228bfadb1b4edd66f8f325` | 2026-12-19 15:32 |
| creative-script/SKILL.md | 105 | 10272 | `a6eba239fe680b4369cbc4cd565cab38ca08feaabbf77e48fc2974062ffa998f` | 2026-12-19 15:32 |
| creative-script/evals/evals.json | 25 | 1180 | `8710e52166abd5a54555e6ac3b671d3269016abff6bc56bd371cd5469dd66242` | 2026-12-19 15:32 |
| creative-script/references/ar-ai-tells.md | 63 | 3456 | `71e740d3042a3e21fa3f0346ff450ba792c6a532e37502943d7cb02ee26daa47` | 2026-12-19 15:32 |
| creative-script/references/ar-ai-tells.src.json | 35 | 757 | `5df18291d871d1ab217b03e2205a61b87ca90bf5eca11047b0d1d6d7a3ed9dce` | 2026-12-19 15:32 |
| creative-script/references/localization-parity.md | 29 | 1474 | `6632362e070325ff2b43d114af9320dad6fc4a6a0b2a2a794459c803cbc60c17` | 2026-12-19 15:32 |
| drawing-and-colour/SKILL.md | 135 | 13220 | `35d5782b4f4abf2faa5579be453c5dae2de54ac4de681efc2d858217118ecb9b` | 2026-12-19 15:32 |
| dub-localize-en-ar/SKILL.md | 105 | 7005 | `d07f55eaa81c8730de8583b9cfd4aceeed2f09db2fa091c18adc9d22f9a1192d` | 2026-12-19 15:32 |
| edit-and-rhythm/SKILL.md | 148 | 15298 | `a462fa66011131947406ce9c1ae51e5d36f6b642ecbd92928310f6255684aaab` | 2026-12-19 15:32 |
| edit-and-rhythm/evals/evals.json | 24 | 997 | `c439076d36391ead8885a5c050159711e0b72da0ea8a13cb1ec98a3005a8098d` | 2026-12-19 15:32 |
| edit-and-rhythm/references/cut-templates.md | 38 | 2010 | `e6b3f9fa6837e6a5b92a34a582827ec1099d6428e8ca9c6c624307f6cd934daf` | 2026-12-19 15:32 |
| edit-and-rhythm/references/dead-air.md | 68 | 3664 | `b1f11e448d271853abb9ec3ce2407701c8b94d1dff19c212550cfe73f351d2b8` | 2026-12-19 15:32 |
| egyptian-golden-announcer-voice/SKILL.md | 182 | 11856 | `d4285da5dabd2c37abf695fe4ef6ccbd5a5436724a939af688678bf7f62fec84` | 2026-12-19 15:32 |
| emotional-voice-storytelling/EXAMPLE.md | 19 | 2044 | `947cb7202764df2ac9aafca274a0814feb74e0086114c1b486db0517c896b088` | 2026-12-19 15:32 |
| emotional-voice-storytelling/SKILL.md | 340 | 29730 | `694d72c587a00a61d068878abb9e7020485c7749d2553a6bd7fe79057b31922c` | 2026-12-19 15:32 |
| film-style-library-99/CATALOG.md | 149 | 6192 | `1cd384ffaef4c27d771f35ed38e3dd0ba634c1222d772adcc435cca14b543950` | 2026-12-19 15:32 |
| film-style-library-99/SKILL.md | 59 | 7204 | `07986666fc8d137adbeb3c23b97fd7f12674b3f6983c90448ceae2a1ce11a2e2` | 2026-12-19 15:32 |
| fine-arts-character-drawing/SKILL.md | 691 | 44011 | `8b3119f26a4772422fb491c1268ac16cc5045df2dab7cc475dd3c7a2180f424a` | 2026-12-19 15:32 |
| flow-automation-guardrails/SKILL.md | 130 | 8846 | `3140e819f59689a0827a31d4c7c33fdc0bbdc28325ddf86dde41fbf82fe6603d` | 2026-12-19 15:32 |
| frame-layout/SKILL.md | 62 | 7486 | `d08dfa0537feea60fca853eca8793dc78f5eefad38139eb8ab22a4620fc84aa4` | 2026-12-19 15:32 |
| gate_rules.src.json | 604 | 28947 | `113fe94524a578ca1005eb0295a6cd5d2c5ef1b548a8b9bd5ff910e5d9d81691` | 2026-12-19 15:32 |
| incomplete-list-open-loop/SKILL.md | 51 | 3101 | `559c02ed88225af45c5680b48e2bd94d8148d9dd52687a3c4069f601ac130385` | 2026-12-19 15:32 |
| keyword-trends/SKILL.md | 152 | 14797 | `59fd4b64630a64ee0ffb0e43b0253930fec9df6e644370b38320093ea1c9b5b1` | 2026-12-19 15:32 |
| keyword-trends/check_title.py | 182 | 7551 | `0835c44b57138149f38803d3d11468f456ff42191db6e4003accdec758708135` | 2026-12-19 15:32 |
| keyword-trends/niche.example.json | 5 | 631 | `4e5b2879fe87884961b815feb39beb9c5560b3a06af424acadd2089878d64cd3` | 2026-12-19 15:32 |
| keyword-trends/pull.py | 366 | 18781 | `9d261a6f73163c97408fa81fe20442c74c2b429f780fbaf183e92d480609a8b6` | 2026-12-19 15:32 |
| keyword-trends/seeds.example.json | 5 | 463 | `16396b52e89ce1548fbc849b422f0b539183e038fd5b9758c261d38fa6dbf3e8` | 2026-12-19 15:32 |
| keyword-trends/supplement-2026-12-16.json | 39 | 3488 | `69ffafacd41b2cd6e7a75448798e90377bf28de137260bf94f6339dcfc68fed8` | 2026-12-19 15:32 |
| legendary-viral-shorts/EXAMPLE.md | 72 | 3935 | `d1b218aab43a16d45737d1aa84231b4c3e4388c83c22b93b5800297978c6cce7` | 2026-12-19 15:32 |
| legendary-viral-shorts/SKILL.md | 374 | 29832 | `c48f6fc722bbb08d5e3fe318a06172336b044dfa0852d91d69892401ec1281a5` | 2026-12-19 15:32 |
| lighting/SKILL.md | 87 | 8640 | `95a68e5fd85f5462248392bd8e47f21db6f1b4cb17b9f786ca77e72bacf5dfab` | 2026-12-19 15:32 |
| marketing-and-distribution/SKILL.md | 63 | 9900 | `7b9e2338b9cc48e76af9858696231a81f2a14a30a6d8d19af8c13090f7951e7c` | 2026-12-19 15:32 |
| movement-and-animation/SKILL.md | 176 | 17804 | `78178572e69328e2ef8886558378382acd05d4f49457374b95713543a08fd603` | 2026-12-19 15:32 |
| movement-and-animation/evals/evals.json | 24 | 966 | `bbe248bdbf80effeb3466024437eabcfbd2c15e4053e9cd777ea93f64b8bf3b7` | 2026-12-19 15:32 |
| movement-and-animation/references/acting.md | 63 | 5006 | `981809f6951790f2f890fbd1b4890f6a7d10f0823613dc0d230e1d4509f718f9` | 2026-12-19 15:32 |
| movement-and-animation/references/idle-and-contact.md | 33 | 1728 | `9ba08c9e9ec463561230d844475287389ddc2c69be81a46ba2b4820150834f50` | 2026-12-19 15:32 |
| movement-and-animation/references/motion-levers.md | 23 | 1417 | `584e6b07cce74c3016943beb372fb6a2c0ea2093262139b76bab5edb6c360d67` | 2026-12-19 15:32 |
| narration-measured-cuts/SKILL.md | 112 | 7410 | `e3aa63535b06ae467744f0c7302b1e4e588309359350b906c95421ccdaf24837` | 2026-12-19 15:32 |
| own-asset-clipper/SKILL.md | 107 | 7264 | `6a47a2b4877fa8c29aa4cc8e8a587665d37514fd8d91498e17195cd4524d2de9` | 2026-12-19 15:32 |
| pairwise-qa-gate/SKILL.md | 107 | 7140 | `9c400882e10fa26396e79ef31a5bea6bcb8a100c6b53b251d73a287b2072c376` | 2026-12-19 15:32 |
| platform-text-safe-zones/SKILL.md | 111 | 8752 | `7a865aa05f955c88b9c2f395c5d06413ac7398341c58ed919a08adbe0b881377` | 2026-12-19 15:32 |
| platform-text-safe-zones/qc_safe_zones.py | 26 | 1311 | `4c1ca8ce1a3efbe8fe792c184aa329112d2cf31b8f37cb9808f3ff97c9dd8d65` | 2026-12-19 15:32 |
| platform-text-safe-zones/templates/safe-zone-master-1080x1920.svg | 1 | 798 | `0be36c41edc7137629814d4223e6263b0c09f63e6c6be52a5983971121497a31` | 2026-12-19 15:32 |
| platform-text-safe-zones/templates/safe-zone-meta-1080x1920.svg | 1 | 793 | `7290d99f3a33896237171129b521802a06a15a04bd512afc3b97cfbecdea4d86` | 2026-12-19 15:32 |
| platform-text-safe-zones/templates/safe-zone-tiktok-1080x1920.svg | 1 | 799 | `93aa4eb5a16891d6c4b73204335ceb6c2fa38f32f5b4eda64c848c9ead92183b` | 2026-12-19 15:32 |
| platform-text-safe-zones/templates/safe-zone-youtube-1080x1920.svg | 1 | 724 | `110216f77db735a194a3ead0b4851c86eec334f164bbf53da1ff8697492afff5` | 2026-12-19 15:32 |
| presentation-opening-video/SKILL.md | 68 | 6305 | `5397f59b1dc55cf5a439b9fc0df80c6591549a60c97b2b72daa4a7f7bfc02652` | 2026-12-19 15:32 |
| production-design/SKILL.md | 80 | 7886 | `90f0a9bb9c8cce109ab3586994903568df8ff2d6337af8b1d1c4567d71d3830e` | 2026-12-19 15:32 |
| production-design/references/depth-layers.md | 45 | 2653 | `7fdc817fb883f907500613b5a916924e97f0aafed404cfd465b940b87d779c64` | 2026-12-19 15:32 |
| qa-gate/SKILL.md | 38 | 3845 | `c30d04d03928e55abd928c321ef49131a9bc615e259a268051bb646fa358ade4` | 2026-12-19 15:32 |
| qa-gate/check.py | 60 | 2736 | `e8f41e27ab4670d2b9e40d6be82c252d6f38a1e432f78daef2dfe37826fd4d6b` | 2026-12-19 15:32 |
| qa-gate/evals/evals.json | 24 | 890 | `d92e38027c42b4329e77b7b2db85b956605205a233b1dee2ec0df2ac82b90145` | 2026-12-19 15:32 |
| qa-gate/references/readability-tests.md | 31 | 1934 | `6ca857506c198489474ce2c7c070f8bbb902ee2a3ba1b48952cb2253b20a338d` | 2026-12-19 15:32 |
| references/README.md | 50 | 3327 | `137c6ea3e62db61dd2756b917d3d6337e2f6f4691f97afb9442f0b564fe7aabb` | 2026-12-19 15:32 |
| render-pipeline/SKILL.md | 124 | 7520 | `88ddd54efe05f7c8989ca5be0686e9eead5dece670d1a98d0d776dd81e1e7964` | 2026-12-19 15:32 |
| retention-by-action/SKILL.md | 108 | 7451 | `33d04925f88caf95729d15a88ca001a0525d7901b780dd4fe0434ce93671334f` | 2026-12-19 15:32 |
| roblox-story-system/SKILL.md | 115 | 15460 | `4a081921b476319514ae7f386392c9b51806ede694f8251ddf2e768ee45fa6cf` | 2026-12-19 15:32 |
| rules.json | 3308 | 144697 | `06425a158bbbe146953065cc077c358c8266b9f339d4727841f5227d0018e7ff` | 2026-12-19 15:32 |
| scene-description/SKILL.md | 115 | 10232 | `da9d142ec268aca5ab2370076c76c3a0895ce164494117ebcb782a1a22051f28` | 2026-12-19 15:32 |
| shared-video-craft/SKILL.md | 63 | 6091 | `a44c35117589d8da9b49acfbafa501f2e3c120b4ff8cf2c05c7db04ec4709cde` | 2026-12-19 15:32 |
| shorts-stuck-diagnosis/SKILL.md | 163 | 11523 | `90dec33b5b4bf3d1a2946482260d8238d3602183f04c8b85b6e13944a3553ebd` | 2026-12-19 15:32 |
| sound-and-music/SKILL.md | 101 | 9239 | `356fb7f7484e137479cd827a517e00154ac8c5a05c54d789fd6c5830f65c9b27` | 2026-12-19 15:32 |
| sound-and-music/evals/evals.json | 24 | 1002 | `79e1fb1def6d73fc49eeae0244414f7725265439329533146ec74287e53c866e` | 2026-12-19 15:32 |
| sound-and-music/references/audio-by-number.md | 60 | 2897 | `a45e32a1f0dd6fb30f673099a4c8c13ad1bfdb0959da2025dd49748f249b5d29` | 2026-12-19 15:32 |
| story-and-hook/SKILL.md | 204 | 30420 | `3311c717b66847776cf69091a266c4d3871eeb428cd4f0f761667ae93faa0fc1` | 2026-12-19 15:32 |
| story-and-hook/evals/evals.json | 24 | 1028 | `52d8367dca855e70a06e538936b145656ccf2b2cdcd1a0033478ec65fd9d0585` | 2026-12-19 15:32 |
| story-and-hook/references/attention-evidence.md | 36 | 3503 | `025796b48ec40c71ee19f44f5f5f59f0580aa5c2648821d6552f306387c7f949` | 2026-12-19 15:32 |
| story-and-hook/references/hooks-and-titles.md | 57 | 2852 | `c3431bedac295cc82bd857e43b76a143bbf4a1c762319f389eb3242ed2000058` | 2026-12-19 15:32 |
| story-and-hook/references/pixar-and-disney-sources.md | 72 | 4408 | `382b4c11796687332da32cb175014924a72b8101c28da2ec2ef92356d2a5d5f5` | 2026-12-19 15:32 |
| story-and-hook/references/turn-test.md | 29 | 1689 | `8fb44bc6fc08274906fc5a692cb2cbffe250277613ec64f9dbab3220fcd59aa1` | 2026-12-19 15:32 |
| studio-standard/SKILL.md | 154 | 25560 | `24f4b5e855172aaec1c0fb1a8f5e379e73e8b365bf5dabff2ed4713dcc2733e3` | 2026-12-19 15:32 |
| studio-standard/evals/evals.json | 24 | 1151 | `34f908a0f877ecf79f3ad88111ea639bcdfffaa86c346c2e3a41e47387135785` | 2026-12-19 15:32 |
| studio-standard/references/brand-context.md | 47 | 2404 | `b010cb5d1b041b0a7ce920a915e9e509fe48a736ec158ad382fdaefaa1451140` | 2026-12-19 15:32 |
| studio-standard/references/evidence-tags.md | 54 | 3644 | `be7bb13242f0ccf40694af0b55074bd43c46c89467d9337cfb62f178f8d97a73` | 2026-12-19 15:32 |
| studio-standard/references/refusal-list.md | 25 | 1750 | `9bbca390f9523fcb1a3ccb2eb7253f647f4e993df12545219377151c8fc993ce` | 2026-12-19 15:32 |
| success-factors/SKILL.md | 195 | 15088 | `c3fe7bca6b622d7ef1626f2b4a502fb537969feeb691390499063fd0b3d1ad53` | 2026-12-19 15:32 |
| success-factors/evals/evals.json | 24 | 961 | `da1774bf55493f38c744f172e66253817daf457a9abc575e97d4a7bd9f965e6e` | 2026-12-19 15:32 |
| success-factors/references/retro-loop.md | 43 | 1881 | `dd85cd9695c25a9818167f81d8d0ae2b3c45b58ce56a9dabfc1a725d0004f97f` | 2026-12-19 15:32 |
| symptom-cause-fix-diagnostics/SKILL.md | 272 | 14768 | `b76096470fd674bc44f5f05fb0f0013f76d8d0b2f09d074715e30429e799f5b4` | 2026-12-19 15:32 |
| titan-business-growth/SKILL.md | 207 | 17029 | `2ffb53b5d1ca83ff8ee0816662ba73ced2c8e7a751842394d8d8abb5bd7b169a` | 2026-12-19 15:32 |
| titan-business-growth/briefs/shorts-studio.brief.json | 325 | 16295 | `14a4b916cede2298520c9714d424affb79093abcf5705ea051ea625f6329490b` | 2026-12-19 15:32 |
| titan-business-growth/film_handoff.py | 101 | 4616 | `b019e8a8c4ef08e4bcb143e0c9c7b6c38f2fdc5f11b099436a6df63a5781122c` | 2026-12-19 15:32 |
| titan-business-growth/generate.py | 614 | 27702 | `f22e67e9bcd049900ca470b8c5e4def4ea2ab8503c1933514d530f7fec59b91c` | 2026-12-19 15:32 |
| titan-business-growth/references/attention-and-content.md | 98 | 5946 | `7736bf96db8741ec710a06ee9fe21722d0b9c6e552b900062acb4128c51dd5d7` | 2026-12-19 15:32 |
| titan-business-growth/references/hooks-and-angles.md | 84 | 5232 | `8286608a0bc9920081d5a483cf8bf50538c0cd784b88ae00a51003f0094e8b3a` | 2026-12-19 15:32 |
| titan-business-growth/references/landing-page-copy.md | 81 | 4984 | `86c5e88c6cf2d22c72c2e71f2d0d5e895c6326f14bcfb7340dc81865ffeccc44` | 2026-12-19 15:32 |
| titan-business-growth/references/market-and-competitor-audit.md | 123 | 6167 | `9b0d45be6854914c95249f6c24e0250b0af4457d21eaff7a7822dc6d5f353611` | 2026-12-19 15:32 |
| titan-business-growth/references/objection-handling.md | 71 | 4942 | `c45aafd7ac415e53fedbe61dbbd9bf2a1dfb8a3db9ff6d933beb628c6bf0cad7` | 2026-12-19 15:32 |
| titan-business-growth/references/offer-construction.md | 112 | 6725 | `a0489f257b48d9dc138d960b5f6da365db469a4adf1052927252263bb3ca5ee0` | 2026-12-19 15:32 |
| titan-business-growth/references/output-format.md | 127 | 6303 | `ee6889d50b9c4ddcbde174514d46768d7a7adf3ea9086260dcf179f1ea254cb6` | 2026-12-19 15:32 |
| titan-business-growth/references/pricing-and-guarantees.md | 94 | 6315 | `4fa525b88a78c07040130728fb94574b47b37f24903ba682f5b74d275c85729c` | 2026-12-19 15:32 |
| trend-idea-mining/SKILL.md | 104 | 9197 | `c096ba4dfb7f8742c43a3cf92a29deebd94a0956be33322067b99b7ab355987c` | 2026-12-19 15:32 |
| viral-probability-gate/SKILL.md | 426 | 30510 | `45cd661834b4242f167e550c5dea3da3a024ce4bbd80ad68ecc78e6aed28099b` | 2026-12-19 15:32 |
| viral-probability-gate/scripts/measure_video.py | 114 | 6003 | `2bc75b391c6bc52f35817c6521afe906f4fc68464de6ad5aca5e6262b4f86bc1` | 2026-12-19 15:32 |
| viral-stickman-shorts/SKILL.md | 496 | 48697 | `3a4fb620e48459aa512139c0eca373a84a6613160f9671c1af1386d6e7823555` | 2026-12-19 15:32 |
| virality-and-algorithm/SKILL.md | 67 | 8068 | `5f1490e12a34c698b129ca5dbb808088cb067eccfe49a6d532d4e05b9a4cbc94` | 2026-12-19 15:32 |
| virality-and-algorithm/evals/evals.json | 24 | 962 | `539be666c9e41384a3561f810d9affe0df396263761b226d667a9618fb25a147` | 2026-12-19 15:32 |
| virality-and-algorithm/references/emotion-and-sharing.md | 31 | 2903 | `437d7b1c1616c1ad5b2d0886de79db32f10e39c6d4c462628fdcda66516e20dd` | 2026-12-19 15:32 |
| virality-and-algorithm/references/shorts-algorithm-2026-12.md | 53 | 3311 | `d437ae19bf9487b36b391e48ca037383b745a6030456fdd0400aa542b46adccc` | 2026-12-19 15:32 |
| virality-and-algorithm/references/shorts-metrics.md | 35 | 1736 | `c75ee63b5dcdfd379701fd4c06f81c4d96594333d1946ce8074a9c390c96231f` | 2026-12-19 15:32 |
| virtue-staging/SKILL.md | 116 | 8951 | `f6abaf31b6ff938588bd922f121f3d3b3a5abb36b8729b8eda2739ffbf5e5f51` | 2026-12-19 15:32 |

## Verify

```
cd skills && python3 build_manifest.py --check
```

`--check` recomputes every hash and the digest, and exits non-zero if any file on disk differs from this manifest.
