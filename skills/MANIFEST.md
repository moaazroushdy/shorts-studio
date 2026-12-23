# Skills library - one library, one standard

Version: 1.1.12
Changelog: `skills/CHANGELOG.md`

Path: `skills/<name>/SKILL.md`, relative to the repository root. This is the only copy of the skills.
Every lesson inside carries its source video id and view count. A rule with no source is not a rule.

Manifest generated 2026-12-23 11:32 in the builder's local time. The digest below does not depend on it: it is sha256 over relative paths and file contents only, so the same library gives the same digest on any machine.

**Library digest: `4fccaada24d32c9f6519ba24f336e4adc6c62bc9442b2b05ed04e280ba404b9b`**

Digest = sha256 over the sorted `<path> <sha256>` lines of the 151 files below. It changes whenever any file in the library changes. A gate verdict that cites a different digest was gated on a different library.

Every file in every skill directory is hashed, helper scripts included (`qa-gate/check.py` and anything beside it). Compiled artifacts (`__pycache__/`, `*.pyc`) are skipped.

## Skills (67)

| skill | files | lines | skill sha256 | last changed | what it covers |
| --- | --- | --- | --- | --- | --- |
| 2d-documentary | 2 | 320 | `-` | 2026-12-23 11:32 |  |
| 31-file-level-audit-upgrades | 1 | 89 | `90fb197c0c2f` | 2026-12-23 11:32 | Upgrades from file-level audit of 713 video-skill repos (42,038 skill/pipeline/QC files read) — texture/lighting, sound mix/master, acting, approval + |
| 3d-to-ai-pipeline | 1 | 127 | `ab213ce15194` | 2026-12-23 11:32 | Lock pose, camera and light in a block-out before any image is generated, then let the generation follow it. The technique behind 3D-guided image gene |
| accessibility-provenance-incremental | 1 | 63 | `db5eff009377` | 2026-12-23 11:32 |  |
| agent-design | 1 | 128 | `ad0717f1aa84` | 2026-12-23 11:32 | Design the production crew as agents: who owns what artifact, in what order, with what input and output format, and how the work is checked between st |
| agent-storyboard-gate | 1 | 137 | `869c2ff36924` | 2026-12-23 11:32 | Storyboard-as-contract gate before any render or Flow spend - one shot table binding VO line, visual, camera, sound, duration and acceptance state per |
| animated-story-studio | 4 | 846 | `dc45a7f11030` | 2026-12-23 11:32 | "Money Degree Animated Story Studio: makes viral flat cel caricature cartoon true-story Shorts in one Claude chat with Higgsfield only (Nano Banana 3  |
| anime-dance-route | 1 | 127 | `83ac6e77028d` | 2026-12-23 11:32 | Anime dance Shorts production route - original character sheet lock, greenscreen/transparent dance generation or code-built beat stage, beat-grid chor |
| arabic-ai-voice-pronunciation | 2 | 299 | `dd9e17957c24` | 2026-12-23 11:32 | Make Arabic AI voice (Egyptian dialect first, MSA when chosen) pronounce correctly and naturally — selective tashkeel, dialect-as-spoken spelling, num |
| arabic-video-typography | 1 | 154 | `db4d46bd533b` | 2026-12-23 11:32 | Arabic on-screen text for video done right — full-glyph fonts, RTL shaping, caption size/safe zones, disclaimer placement, glyph-box QC. Use for any A |
| art-direction | 5 | 1148 | `-` | 2026-12-23 11:32 |  |
| attention-and-curiosity | 1 | 358 | `a11274a0fd6a` | 2026-12-23 11:32 | Why a stranger stops, stays, and finishes a stickman Short: the science of curiosity (information gap), attention mechanics, Frame 0 / first-1.5s hook |
| audience-persona-per-video | 2 | 181 | `358db967cddb` | 2026-12-23 11:32 | One audience persona sheet per video/ad BEFORE scripting — who exactly, generation, dialect/language that works with them, pain/desire/objections, wor |
| beat-sync-editing | 1 | 132 | `e1a3b3a270e4` | 2026-12-23 11:32 | Beat-grid editing for Shorts, ads, lyric and dance videos - analyse beat/energy/onsets, lock cuts to onsets, place function-first SFX on the exact spo |
| bounded-hill-climbing | 10 | 1561 | `6ed66f2b3380` | 2026-12-23 11:32 | Bounded candidate tournaments and measured refinement at every meaningful stage and on the final whole artifact. Use for design, video, ads, presentat |
| camera-angles | 1 | 105 | `1d6a630b6f64` | 2026-12-23 11:32 | Read the camera angle off a source film, write it into the plan as numbers, and refuse a shot whose rendered frame does not match it. Load it before a |
| character-design | 2 | 156 | `bfd078fd5510` | 2026-12-23 11:32 | Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it befor |
| cinematography | 3 | 194 | `0c958b85604f` | 2026-12-23 11:32 | Decide where the camera stands, what it sees and how it moves, for every shot of a 2D or code-rendered film. Load it when writing a shot list or when  |
| claude-content-team-14 | 1 | 106 | `44e997524ccc` | 2026-12-23 11:32 | The 14 free Claude content-team tools verified on GitHub 2026-12-23 — what each really does, licence/maintenance truth, and how to use the useful mech |
| closa-animation-only | 1 | 89 | `750f7ac28a08` | 2026-12-23 11:32 |  |
| closa-layers-character-motion | 1 | 125 | `1d9370b7ef5b` | 2026-12-23 11:32 |  |
| colour-and-grade | 1 | 123 | `fed28b542052` | 2026-12-23 11:32 | Choose the palette, assign meaning to each colour, and grade the film so it reads on a phone. Load it at the start of any film, when a frame looks mud |
| costume-and-wardrobe | 1 | 104 | `e424bfe7bb96` | 2026-12-23 11:32 | Decide what each character wears and what it says before they speak, for stickman, icon or drawn casts. Load it when a film has recurring characters,  |
| creative-script | 5 | 277 | `91625dfeb187` | 2026-12-23 11:32 | Idea generation and line writing. Every film starts from a named, proven video with its view count and reuses that video's idea structure - the same t |
| drawing-and-colour | 1 | 155 | `582ff13d720b` | 2026-12-23 11:32 | Draw the frame itself, before any grade: the layer stack, the single ground band, the cast's colour budget, the staging sizes that survive a muted pho |
| dub-localize-en-ar | 1 | 125 | `7a87d9a29d13` | 2026-12-23 11:32 | EN to AR and AR to EN dubbing/localisation stage for owned films, ads and explainers - transcribe, translate for meaning and emotion not word order, s |
| edit-and-rhythm | 4 | 298 | `27066c210e48` | 2026-12-23 11:32 | Assemble the cut: where cuts land, how long shots hold, what transitions mean, and how the film breathes. Load it when joining shots, when a film feel |
| egyptian-golden-announcer-voice | 1 | 202 | `b322d6ed1822` | 2026-12-23 11:32 | Egyptian TV/ad golden announcer voice for ads, promos, explainers and brand films — deep resonant male authority without shouting, Cairo dialect as sp |
| emotional-voice-storytelling | 2 | 379 | `060b1b951e23` | 2026-12-23 11:32 | Emotional voice storytelling (user order 2026-12-14): the voice reacts with feeling while telling the story — tips from the best 20 storytellers and b |
| film-style-library-99 | 2 | 228 | `2f7fe5e40d53` | 2026-12-23 11:32 | Pick one of 99 code-made film styles (15 categories, indexed from Lemo-Opuscar) at film-plan / ad-directing stage, then direct it with our hook, finge |
| fine-arts-character-drawing | 1 | 711 | `b1587c0d8d85` | 2026-12-23 11:32 | رسم شخصيات بمستوى فنون جميلة — Fine Arts Character Drawing. Construction/anatomy, appeal, light/color, character sheets, AI-art production route, beau |
| flow-automation-guardrails | 1 | 150 | `1958f28d29b6` | 2026-12-23 11:32 | Guardrails for automating Google Flow (Veo/Omni/Nano Banana) generation from an agent - ToS and credit audit before any automation, account/credit led |
| frame-layout | 1 | 82 | `92908c51100b` | 2026-12-23 11:32 | Place everything that is not the scene - counters, labels, verdict, call to action - on measured rules instead of on whoever draws it. Load it when a  |
| hook-taxonomy-mandatory | 1 | 312 | `15c77bd942fd` | 2026-12-23 11:32 | Mandatory hook gate for EVERY video pipeline and repo. Full hook taxonomy (visual, verbal, text, structural, audio) including anticipation, fake-out,  |
| incomplete-list-open-loop | 1 | 71 | `66abd346fe73` | 2026-12-23 11:32 | Empty-table/list retention pattern — show an incomplete titled table, checklist, scale, or evidence board in Frame 0 and fill its rows one by one so v |
| keyword-trends | 6 | 769 | `67386fd49e25` | 2026-12-23 11:32 |  |
| legendary-viral-shorts | 2 | 466 | `11e039ae3c50` | 2026-12-23 11:32 | The ads-legendary merger (user order 2026-12-14): all 20 legendary advertising sub-skills distilled into the stickman Shorts pipeline so every film is |
| lighting | 1 | 107 | `1e9129673918` | 2026-12-23 11:32 | Decide what is lit, from where, and how much, in every shot of a code-rendered or drawn film. Load it when a frame looks flat, muddy, or when the subj |
| marketing-and-distribution | 1 | 83 | `604449763d6f` | 2026-12-23 11:32 | Title, thumbnail frame, description, hashtags, channel handle and posting packaging for a short. Load it after the film is cut and before anything is  |
| mounayri-content-engine | 1 | 118 | `9fb2c90076ab` | 2026-12-23 11:32 | Omar El Mounayri content engine — hypothesis/test/retention system, repeatable formats, brand-inside-story, agency/academy funnel. Use for content str |
| movement-and-animation | 5 | 339 | `49b6da1d1371` | 2026-12-23 11:32 | Make motion believable and correct: pose to pose, contacts, weight, easing, anticipation, follow-through, and how a body moves when it is tired, heavy |
| narration-measured-cuts | 1 | 132 | `f534b937c616` | 2026-12-23 11:32 | Narration discipline for documentary, recap, explainer and story Shorts - watch timestamped frame contact-sheets before writing, narration never repea |
| own-asset-clipper | 1 | 127 | `af5afae40718` | 2026-12-23 11:32 | Clip Moaaz's OWN long assets (Rih film, documentaries, explainers, long ads, podcasts he owns) into standalone Shorts - local transcription with word  |
| pairwise-qa-gate | 1 | 127 | `265277018857` | 2026-12-23 11:32 | Calibrated pairwise QA for films, thumbnails, hooks and ad variants - absolute scores are unreliable, so candidates win only by beating the incumbent  |
| platform-text-safe-zones | 6 | 192 | `b7478ea283f1` | 2026-12-23 11:32 | Where on-screen text, captions, hooks, disclaimers, logos and CTAs may sit on 9:16 video per platform (TikTok, YouTube Shorts, Facebook/Instagram Reel |
| presentation-opening-video | 1 | 88 | `cc7cbc8319ae` | 2026-12-23 11:32 |  |
| production-design | 2 | 145 | `8aa1ce6509e5` | 2026-12-23 11:32 | Build the world of the film: the set, the props, the scale, the layout and where the eye lands. Load it after the script and before the shot list, and |
| qa-gate | 4 | 173 | `5f6cf55726fa` | 2026-12-23 11:32 | The last gate before a film goes to the client. Load it before every delivery and after any change to a film. It runs the measured checks on the encod |
| references | 1 | 70 | `-` | 2026-12-23 11:32 |  |
| render-pipeline | 1 | 144 | `19f5a2ce62da` | 2026-12-23 11:32 | Build the film file: deterministic frames from a single timeline, Arabic-correct captions, audio mux, encode and delivery specs. Load it when writing  |
| retention-by-action | 1 | 128 | `8113dd2478f0` | 2026-12-23 11:32 | Retention-by-action viral system studied from Loa Vert @artgrowthclub (2026-12-16): an unresolved visible task carries attention while the idea is del |
| roblox-story-system | 1 | 135 | `3ad8c47e1259` | 2026-12-23 11:32 | Premium faceless Roblox-style 3D animated story Shorts channel + video system (user-supplied 2026-12-17). Channel branding steps (name/handle/descript |
| scene-description | 1 | 135 | `c8e423cc00a5` | 2026-12-23 11:32 | The shot spec. Write every shot so a renderer or another person can build it without guessing: what is on screen, where every figure and prop is, the  |
| shared-video-craft | 1 | 83 | `b7e47b8342f0` | 2026-12-23 11:32 |  |
| shorts-stuck-diagnosis | 1 | 183 | `9235def9b555` | 2026-12-23 11:32 | Diagnose YouTube Shorts stuck at ~1K / low views by metrics, not superstition. Seed-audience waves, VVSA (viewed vs swiped away / stayed to watch), re |
| sound-and-music | 3 | 205 | `84a27483e2bb` | 2026-12-23 11:32 | Design the sound of a film: the bed, the foley on every visible action, the silences, and the mix levels. Load it for every film with sound, and when  |
| story-and-hook | 6 | 442 | `ea3ff6b3eaa0` | 2026-12-23 11:32 | Write the idea, the hook, the beat sheet and the caption script for a short film, and rewrite a film that a viewer did not understand. Load it before  |
| studio-standard | 5 | 324 | `fc2fdc774061` | 2026-12-23 11:32 | The house bar for every video this studio makes, for any topic, length or channel. Load it first, before any other studio skill. It holds the clarity  |
| success-factors | 3 | 282 | `8e536fed85b3` | 2026-12-23 11:32 | The hundred factors that make short videos succeed, each written as a rule with the check that proves it. Load it when planning a film and again befor |
| symptom-cause-fix-diagnostics | 1 | 292 | `f87dca7a3723` | 2026-12-23 11:32 | Symptom-to-cause-to-fix diagnostics for every video, developed 2026-12-16 from the user's "Idiot proof content strategy" board. Mandatory before publi |
| titan-business-growth | 12 | 2057 | `2c7e73d4fef4` | 2026-12-23 11:32 | Turn a business brief into a marketing plan and the film plan that goes with it. Runs five phases in order - market and business model, offer architec |
| trend-idea-mining | 1 | 124 | `e9c1f9c1b83a` | 2026-12-23 11:32 |  |
| viral-probability-gate | 2 | 560 | `ac5ec738a808` | 2026-12-23 11:32 | Pre-publish viral probability gate with precise timing/camera/edit measurement. Scores every Short/ad BEFORE upload (hook, VVSA proxy, retention desig |
| viral-stickman-shorts | 1 | 516 | `8312eb6861d1` | 2026-12-23 11:32 | Money Degree Viral Stickman Shorts. A content machine for viral "why/how" stickman Shorts (hand-drawn cartoon characters in a bright 3D video-game wor |
| virality-and-algorithm | 5 | 230 | `1193864cd2e4` | 2026-12-23 11:32 | The critic role. Reads a finished film against measured patterns from videos above 13M views and can fail a film that the technical gate and the grade |
| virtue-staging | 1 | 136 | `44be891acd3b` | 2026-12-23 11:32 | Stage a value as a contest between two poles a viewer can count, instead of a slogan. The golden mean with its sources, the test that tells a stageabl |
| youtube-agent-11 | 1 | 81 | `a5542a29e0c8` | 2026-12-23 11:32 | The 11 YouTube channel skills from Jakeschincariol/youtube-agent-skill (MIT, studied in full 2026-12-23), adapted to Moaaz's channels and laws — plan, |

## Library-level files

| file | lines | sha256 | last changed |
| --- | --- | --- | --- |
| CHANGELOG.md | 504 | `7a94bcad2bec40669cebfd4e0055f7c2942a1000424f68d1da7046f55930ad9f` | 2026-12-23 11:32 |
| build_rules.py | 158 | `ccdd941113c4a9963241ea607a621a4c9679511297579067f558ed6cc3ced37a` | 2026-12-23 11:32 |
| build_manifest.py | 158 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-23 11:32 |
| gate_rules.src.json | 604 | `113fe94524a578ca1005eb0295a6cd5d2c5ef1b548a8b9bd5ff910e5d9d81691` | 2026-12-23 11:32 |
| rules.json | 3332 | `4a5cd3c9dfdeb01328d99f18913e484f30c0f0397e89cfeea177ff05ee2902e9` | 2026-12-23 11:32 |

## Every file, with its hash

| file | lines | bytes | sha256 | last changed |
| --- | --- | --- | --- | --- |
| 2d-documentary/references/retention-by-action.md | 78 | 4197 | `19a61399a86c95ae0b87b08a62cd472a44e8b95433f21c03841ccec8bc9d126b` | 2026-12-23 11:32 |
| 2d-documentary/references/symptom-cause-fix-diagnostics.md | 242 | 11481 | `dd01960302b96121b7fbab8d114e69d98861b5d95055e84c7deb23e7d803b945` | 2026-12-23 11:32 |
| 31-file-level-audit-upgrades/SKILL.md | 89 | 7946 | `90fb197c0c2f0a7d00a59d7ffb85a28635f680d1b93c1f1da3566265d10350b1` | 2026-12-23 11:32 |
| 3d-to-ai-pipeline/SKILL.md | 127 | 10755 | `ab213ce15194018823ec66fc534c6c1eff2bbb077ec0f5249e99bacc27f3a061` | 2026-12-23 11:32 |
| CHANGELOG.md | 504 | 45105 | `7a94bcad2bec40669cebfd4e0055f7c2942a1000424f68d1da7046f55930ad9f` | 2026-12-23 11:32 |
| accessibility-provenance-incremental/SKILL.md | 63 | 5330 | `db5eff0093771a37ba4de6fb7f7b69ab92a70ee44c131c671d6823a803ca5670` | 2026-12-23 11:32 |
| agent-design/SKILL.md | 128 | 8645 | `ad0717f1aa8432fce851980e6490491998c7b02d848bd94b7c0b441a3d107196` | 2026-12-23 11:32 |
| agent-storyboard-gate/SKILL.md | 137 | 9171 | `869c2ff3692495cec7e58095d504407dc0ddc2323a7915b294e114f040df3e72` | 2026-12-23 11:32 |
| animated-story-studio/SKILL.md | 846 | 70195 | `dc45a7f11030fbb055c9ead46224998f7be18dabb16d6bf3361cd37db7eaf387` | 2026-12-23 11:32 |
| animated-story-studio/style_refs/style_ref_1.jpg | - | 344693 | `81c15517d4d6ea130b727154196562bbbf887eeab38c794810f6d0900ffecddb` | 2026-12-23 11:32 |
| animated-story-studio/style_refs/style_ref_2.jpg | - | 393172 | `ad68b27cb0dc61548358e4e93b097deb76b5087bbc8939b1bf28a52fd78c4990` | 2026-12-23 11:32 |
| animated-story-studio/style_refs/style_ref_3.jpg | - | 544913 | `7f718fc3b05a0cd5c6f3713fb74df9bd2c27c02e6deda3ebf653b02baececdb3` | 2026-12-23 11:32 |
| anime-dance-route/SKILL.md | 127 | 8416 | `83ac6e77028d6fc8ba61469b722af99db6395763c9697af7f9140b3fb449fa57` | 2026-12-23 11:32 |
| arabic-ai-voice-pronunciation/EXAMPLES.md | 23 | 2204 | `af708df2d9ac959acfea40a6851b6b77d2e4fc7dddaff913a0661c52cdee43b0` | 2026-12-23 11:32 |
| arabic-ai-voice-pronunciation/SKILL.md | 276 | 18463 | `dd9e17957c240cd3f5d2515fe754e2cc4919f3ff8d00d8fcf4abd75fd0b0e9e3` | 2026-12-23 11:32 |
| arabic-video-typography/SKILL.md | 154 | 11387 | `db4d46bd533ba679940b65a7bc688adb2e882696f04df83d4994bff5e1581384` | 2026-12-23 11:32 |
| art-direction/GAP-STUDY.md | 104 | 6332 | `8dff709da0f097e81a8e51d9b7872f481c2abb726de37c38eb4c7a22ac2060b2` | 2026-12-23 11:32 |
| art-direction/references/proportions.ar.md | 104 | 7387 | `2ec86c2ce03200547b80e6670bdc77903c971a758e2f66431e34da6f148e54fa` | 2026-12-23 11:32 |
| art-direction/references/proportions.json | 590 | 14365 | `cdcf31be6db96d19c9476154175e004d04583d81a22f7db58f88367fedee810d` | 2026-12-23 11:32 |
| art-direction/references/proportions.md | 298 | 18460 | `d7e82929a138cfe6689868d1d24a14a072e3f9a5511125363b8c9c3b667d5b00` | 2026-12-23 11:32 |
| art-direction/references/proportions.svg | 52 | 6437 | `109acc66b022ae6ef9913f40d0f329081a3913fb6528d27be92ebf748d8a0f54` | 2026-12-23 11:32 |
| attention-and-curiosity/SKILL.md | 358 | 31172 | `a11274a0fd6a6052dcf915f5088b7b4cc0d66516e0fc3a1dc0a33fed12331823` | 2026-12-23 11:32 |
| audience-persona-per-video/SKILL.md | 142 | 10619 | `358db967cddbf150cd285b869bf000ab508e5802deb76d529cc081aa33a27b4c` | 2026-12-23 11:32 |
| audience-persona-per-video/templates/persona-sheet.md | 39 | 1306 | `49364f98ea4d4b8a04c6fda75c53f3f47622f1983993b662d3c208d0b058cb77` | 2026-12-23 11:32 |
| beat-sync-editing/SKILL.md | 132 | 8684 | `e1a3b3a270e4ab48f4216b9083035ea65eb002970cebc89030f5ea4c74eafce4` | 2026-12-23 11:32 |
| bounded-hill-climbing/SKILL.md | 345 | 19244 | `6ed66f2b33800adbc0f2161699c4de5000f5a2d2017a984d3fa9c96b43ff7cb8` | 2026-12-23 11:32 |
| bounded-hill-climbing/harness/hillclimb.py | 465 | 21991 | `75bc5712900ecf3f991ee4d9eba6bcab518efb5ecd2597f56c948ecc550800b4` | 2026-12-23 11:32 |
| bounded-hill-climbing/references/upstream.md | 36 | 5267 | `768f16727ed0a1c077e9fbe259518c13e2187589105fb808b580dc0a8fb81a47` | 2026-12-23 11:32 |
| bounded-hill-climbing/rubrics/edit.json | 83 | 1842 | `e098dc571cb799ed8118c9c5525d7ecc8231d1eeb64cad14c2a4c8614951dfdc` | 2026-12-23 11:32 |
| bounded-hill-climbing/rubrics/idea.json | 212 | 5518 | `eef63d43ece4053612ad4b79d77dae25ffb72a53a1a936e0a9ec3aaf8c3421fb` | 2026-12-23 11:32 |
| bounded-hill-climbing/rubrics/script.json | 112 | 2574 | `b0fe63e20a6745c08d0b24e7c99a6e7fc00e8d8adb944626caa6a14cc794fcb9` | 2026-12-23 11:32 |
| bounded-hill-climbing/rubrics/shotlist.json | 82 | 2068 | `fbf6f80d234ee6ebfbe21429c9b0dc12349f7586ef51ae275a49023f8a3f908c` | 2026-12-23 11:32 |
| bounded-hill-climbing/rubrics/shots.json | 81 | 1899 | `91c5fd7c0f49656e70ced7bc700beb1a17caf68fea3b8fe81d769f04f8eed158` | 2026-12-23 11:32 |
| bounded-hill-climbing/rubrics/thumbnail.json | 72 | 1492 | `96559c9ffc6c86fc769f78cc6957d39bc5beb9d0a9b6c945c331b418c174e676` | 2026-12-23 11:32 |
| bounded-hill-climbing/rubrics/title.json | 73 | 1454 | `3c637d334be3f808fa1670965e692ab457c5f9a53e27814d943a0a0a9d22afd1` | 2026-12-23 11:32 |
| build_manifest.py | 158 | 6650 | `b44222f49adf8e2668af829246f50dbfbfd88d83e8537230c5f3935da3f007ef` | 2026-12-23 11:32 |
| build_rules.py | 158 | 6995 | `ccdd941113c4a9963241ea607a621a4c9679511297579067f558ed6cc3ced37a` | 2026-12-23 11:32 |
| camera-angles/SKILL.md | 105 | 10660 | `1d6a630b6f645c2ffc864afd63cb184c5812f91151fa0b7cfa3bff5581313c9b` | 2026-12-23 11:32 |
| character-design/SKILL.md | 102 | 9525 | `bfd078fd5510c2f4a60d7deb2889cedc44fc134c84053162fb32909081eac493` | 2026-12-23 11:32 |
| character-design/references/trait-readability.md | 54 | 3321 | `0970575542f3344c04353cd4a309e07977ec7fcbbe1f7a3920e088edb4f11967` | 2026-12-23 11:32 |
| cinematography/SKILL.md | 127 | 12556 | `0c958b85604f788f3ed28db47f3c779b54363672f4e9c138167dd0625c165170` | 2026-12-23 11:32 |
| cinematography/evals/evals.json | 24 | 1073 | `f74fa3213e1f18459f54a8d1a47534f5c7ba9d2d9a9008c8fac68c5bab254521` | 2026-12-23 11:32 |
| cinematography/references/details-law.md | 43 | 2234 | `8e9acbcfe4585c3813d2c869314eb8a03731add9f68c0bc5ce1e79db60c5980a` | 2026-12-23 11:32 |
| claude-content-team-14/SKILL.md | 106 | 8370 | `44e997524ccca1a6ea023eaa02045b3f88527dbe69596c4b04634fc313010031` | 2026-12-23 11:32 |
| closa-animation-only/SKILL.md | 89 | 6554 | `750f7ac28a08269ffa165abbc40947810c9637c21df94f4788b48df3bb958665` | 2026-12-23 11:32 |
| closa-layers-character-motion/SKILL.md | 125 | 9006 | `1d9370b7ef5b202b558a84a2287fa058a7b1ed93192f371f5bd4945bbbb76257` | 2026-12-23 11:32 |
| colour-and-grade/SKILL.md | 123 | 9266 | `fed28b5420525234d962196af7f91916a3b0aa8150bf0c7a8fd587e68a4f7a96` | 2026-12-23 11:32 |
| costume-and-wardrobe/SKILL.md | 104 | 7683 | `e424bfe7bb9604842e6791f6621bef5d9d813753cd4de6c985c3e872fd528472` | 2026-12-23 11:32 |
| creative-script/SKILL.md | 125 | 11564 | `91625dfeb18780c2a46746e5676b9ae41652cb0e94ba9978f42a3f44e094df24` | 2026-12-23 11:32 |
| creative-script/evals/evals.json | 25 | 1180 | `8710e52166abd5a54555e6ac3b671d3269016abff6bc56bd371cd5469dd66242` | 2026-12-23 11:32 |
| creative-script/references/ar-ai-tells.md | 63 | 3456 | `71e740d3042a3e21fa3f0346ff450ba792c6a532e37502943d7cb02ee26daa47` | 2026-12-23 11:32 |
| creative-script/references/ar-ai-tells.src.json | 35 | 757 | `5df18291d871d1ab217b03e2205a61b87ca90bf5eca11047b0d1d6d7a3ed9dce` | 2026-12-23 11:32 |
| creative-script/references/localization-parity.md | 29 | 1474 | `6632362e070325ff2b43d114af9320dad6fc4a6a0b2a2a794459c803cbc60c17` | 2026-12-23 11:32 |
| drawing-and-colour/SKILL.md | 155 | 14512 | `582ff13d720b0b3fffdb409e20fb7bb62728fca6613bee405531d62bb450a578` | 2026-12-23 11:32 |
| dub-localize-en-ar/SKILL.md | 125 | 8297 | `7a87d9a29d13cfae2f35aa046ebdf37d8af0d89ca5af3883fd828d236a9f1c31` | 2026-12-23 11:32 |
| edit-and-rhythm/SKILL.md | 168 | 16590 | `27066c210e48d592d1abd0d5e6b22e76a8f93cd42ff979ced851f3e2ecdee3c0` | 2026-12-23 11:32 |
| edit-and-rhythm/evals/evals.json | 24 | 997 | `c439076d36391ead8885a5c050159711e0b72da0ea8a13cb1ec98a3005a8098d` | 2026-12-23 11:32 |
| edit-and-rhythm/references/cut-templates.md | 38 | 2010 | `e6b3f9fa6837e6a5b92a34a582827ec1099d6428e8ca9c6c624307f6cd934daf` | 2026-12-23 11:32 |
| edit-and-rhythm/references/dead-air.md | 68 | 3664 | `b1f11e448d271853abb9ec3ce2407701c8b94d1dff19c212550cfe73f351d2b8` | 2026-12-23 11:32 |
| egyptian-golden-announcer-voice/SKILL.md | 202 | 13148 | `b322d6ed18221bbf53f09e43ccdf289be76c95893c02c73467e2970ca8c8810b` | 2026-12-23 11:32 |
| emotional-voice-storytelling/EXAMPLE.md | 19 | 2044 | `947cb7202764df2ac9aafca274a0814feb74e0086114c1b486db0517c896b088` | 2026-12-23 11:32 |
| emotional-voice-storytelling/SKILL.md | 360 | 31022 | `060b1b951e23672cae84aefae3831c7c6ed9472c53425848dff8da97a38585de` | 2026-12-23 11:32 |
| film-style-library-99/CATALOG.md | 149 | 6192 | `1cd384ffaef4c27d771f35ed38e3dd0ba634c1222d772adcc435cca14b543950` | 2026-12-23 11:32 |
| film-style-library-99/SKILL.md | 79 | 8496 | `2f7fe5e40d53a97af07ef344ec8ff6ad8e3b8edc30faabaff095a4d23a8485f1` | 2026-12-23 11:32 |
| fine-arts-character-drawing/SKILL.md | 711 | 45303 | `b1587c0d8d85afb5719a35e414f91daeffe212ed4608dbb4578c0116ef750a88` | 2026-12-23 11:32 |
| flow-automation-guardrails/SKILL.md | 150 | 10138 | `1958f28d29b628c94a5e99b3b56d4d4a2c82d9ee1ff0cea575e547883b1ba41c` | 2026-12-23 11:32 |
| frame-layout/SKILL.md | 82 | 8778 | `92908c51100b0a25b449f6ff45f44dcaf90546b93959754d4e93d9e783f06b53` | 2026-12-23 11:32 |
| gate_rules.src.json | 604 | 28947 | `113fe94524a578ca1005eb0295a6cd5d2c5ef1b548a8b9bd5ff910e5d9d81691` | 2026-12-23 11:32 |
| hook-taxonomy-mandatory/SKILL.md | 312 | 18564 | `15c77bd942fd7f286c3b757f256a459d49f067535774cd8cb547cb120ae60563` | 2026-12-23 11:32 |
| incomplete-list-open-loop/SKILL.md | 71 | 4393 | `66abd346fe73a02e8e4be952f934a049fc7bfd393fbf167bf6dfc93753829927` | 2026-12-23 11:32 |
| keyword-trends/SKILL.md | 172 | 16089 | `67386fd49e253e4a26d9b438c2fbfb8be5fb6e8318298c17fdaad578ab78fc3f` | 2026-12-23 11:32 |
| keyword-trends/check_title.py | 182 | 7551 | `0835c44b57138149f38803d3d11468f456ff42191db6e4003accdec758708135` | 2026-12-23 11:32 |
| keyword-trends/niche.example.json | 5 | 631 | `4e5b2879fe87884961b815feb39beb9c5560b3a06af424acadd2089878d64cd3` | 2026-12-23 11:32 |
| keyword-trends/pull.py | 366 | 18781 | `9d261a6f73163c97408fa81fe20442c74c2b429f780fbaf183e92d480609a8b6` | 2026-12-23 11:32 |
| keyword-trends/seeds.example.json | 5 | 463 | `16396b52e89ce1548fbc849b422f0b539183e038fd5b9758c261d38fa6dbf3e8` | 2026-12-23 11:32 |
| keyword-trends/supplement-2026-12-16.json | 39 | 3488 | `69ffafacd41b2cd6e7a75448798e90377bf28de137260bf94f6339dcfc68fed8` | 2026-12-23 11:32 |
| legendary-viral-shorts/EXAMPLE.md | 72 | 3935 | `d1b218aab43a16d45737d1aa84231b4c3e4388c83c22b93b5800297978c6cce7` | 2026-12-23 11:32 |
| legendary-viral-shorts/SKILL.md | 394 | 31124 | `11e039ae3c501f2cb68e4998f80eb9cb0788bdbddbb7748f84db68279a349cee` | 2026-12-23 11:32 |
| lighting/SKILL.md | 107 | 9932 | `1e91296739186b3368d75848ee078516a6df4ab1c11c6a2313395b7a55860c20` | 2026-12-23 11:32 |
| marketing-and-distribution/SKILL.md | 83 | 11192 | `604449763d6fd2af7f8051e68e37988483b4a678463169d5f89e44f15e2aca15` | 2026-12-23 11:32 |
| mounayri-content-engine/SKILL.md | 118 | 8108 | `9fb2c90076aba0a7733172e374f714f99c789629dfc1fa9306fe0a91727bc03f` | 2026-12-23 11:32 |
| movement-and-animation/SKILL.md | 196 | 19096 | `49b6da1d1371bd15c4d696c4d37c413844dbf78500a8be46eee11ffc03b461dc` | 2026-12-23 11:32 |
| movement-and-animation/evals/evals.json | 24 | 966 | `bbe248bdbf80effeb3466024437eabcfbd2c15e4053e9cd777ea93f64b8bf3b7` | 2026-12-23 11:32 |
| movement-and-animation/references/acting.md | 63 | 5006 | `981809f6951790f2f890fbd1b4890f6a7d10f0823613dc0d230e1d4509f718f9` | 2026-12-23 11:32 |
| movement-and-animation/references/idle-and-contact.md | 33 | 1728 | `9ba08c9e9ec463561230d844475287389ddc2c69be81a46ba2b4820150834f50` | 2026-12-23 11:32 |
| movement-and-animation/references/motion-levers.md | 23 | 1417 | `584e6b07cce74c3016943beb372fb6a2c0ea2093262139b76bab5edb6c360d67` | 2026-12-23 11:32 |
| narration-measured-cuts/SKILL.md | 132 | 8702 | `f534b937c6169025630003c27ab5c051eecd842b46d1a8eaab2a65bb69c31d5d` | 2026-12-23 11:32 |
| own-asset-clipper/SKILL.md | 127 | 8556 | `af5afae40718121895b2fa70f7c0688aa1c3597db165cbc938339c3da3ea88ed` | 2026-12-23 11:32 |
| pairwise-qa-gate/SKILL.md | 127 | 8432 | `265277018857c2441c018680029c18d1ac66d04526a80237325871e59c54bf7b` | 2026-12-23 11:32 |
| platform-text-safe-zones/SKILL.md | 141 | 9919 | `b7478ea283f164acbb776f8858b6051ad768b5214fb905b4dbf221c6678adcc8` | 2026-12-23 11:32 |
| platform-text-safe-zones/qc_safe_zones.py | 47 | 2515 | `903d45377b3fbb8ed14a5fc40538c7f1b13d1b6a12f04e8483386f371ec62217` | 2026-12-23 11:32 |
| platform-text-safe-zones/templates/safe-zone-master-1080x1920.svg | 1 | 1303 | `6923ca3b3fc1f58cd4aa4524ebfc516313ddb4bb26d3772777bdffa61bc54583` | 2026-12-23 11:32 |
| platform-text-safe-zones/templates/safe-zone-meta-1080x1920.svg | 1 | 793 | `7290d99f3a33896237171129b521802a06a15a04bd512afc3b97cfbecdea4d86` | 2026-12-23 11:32 |
| platform-text-safe-zones/templates/safe-zone-tiktok-1080x1920.svg | 1 | 799 | `93aa4eb5a16891d6c4b73204335ceb6c2fa38f32f5b4eda64c848c9ead92183b` | 2026-12-23 11:32 |
| platform-text-safe-zones/templates/safe-zone-youtube-1080x1920.svg | 1 | 724 | `110216f77db735a194a3ead0b4851c86eec334f164bbf53da1ff8697492afff5` | 2026-12-23 11:32 |
| presentation-opening-video/SKILL.md | 88 | 7597 | `cc7cbc8319ae40ef26b4c79d652be4e66649a988ca73a3086751f39dad0431d6` | 2026-12-23 11:32 |
| production-design/SKILL.md | 100 | 9178 | `8aa1ce6509e51fd4102bf223c37dd8cd6fe5f9bb53f0b89fa088cc9bfb7f669e` | 2026-12-23 11:32 |
| production-design/references/depth-layers.md | 45 | 2653 | `7fdc817fb883f907500613b5a916924e97f0aafed404cfd465b940b87d779c64` | 2026-12-23 11:32 |
| qa-gate/SKILL.md | 58 | 5137 | `5f6cf55726fa140afbf5e0686eefaaf45180b6d4372c4ca3cd320a14c4f03b9e` | 2026-12-23 11:32 |
| qa-gate/check.py | 60 | 2736 | `e8f41e27ab4670d2b9e40d6be82c252d6f38a1e432f78daef2dfe37826fd4d6b` | 2026-12-23 11:32 |
| qa-gate/evals/evals.json | 24 | 890 | `d92e38027c42b4329e77b7b2db85b956605205a233b1dee2ec0df2ac82b90145` | 2026-12-23 11:32 |
| qa-gate/references/readability-tests.md | 31 | 1934 | `6ca857506c198489474ce2c7c070f8bbb902ee2a3ba1b48952cb2253b20a338d` | 2026-12-23 11:32 |
| references/README.md | 70 | 4619 | `6ca4b8a9e0cf63d30c1cc2d951aa57d97f3ee6d9b542a2468d27b0ed8c3446af` | 2026-12-23 11:32 |
| render-pipeline/SKILL.md | 144 | 8812 | `19f5a2ce62da0853a5265732fc01ea00917897fc828d8446188f6d6f84e0697b` | 2026-12-23 11:32 |
| retention-by-action/SKILL.md | 128 | 8743 | `8113dd2478f0f10314f6b05aa2a140dc8321818ddc3ea71eb918976e407ec350` | 2026-12-23 11:32 |
| roblox-story-system/SKILL.md | 135 | 16752 | `3ad8c47e1259c1c99b97893c59108fa354b61f19f28397fbc6d1f60bdfebf925` | 2026-12-23 11:32 |
| rules.json | 3332 | 145481 | `4a5cd3c9dfdeb01328d99f18913e484f30c0f0397e89cfeea177ff05ee2902e9` | 2026-12-23 11:32 |
| scene-description/SKILL.md | 135 | 11524 | `c8e423cc00a5cac51855ef412a3e5fb781fa35bd3b60191a25b4a0e11a0a2479` | 2026-12-23 11:32 |
| shared-video-craft/SKILL.md | 83 | 7383 | `b7e47b8342f027c8151132f093a2cf5612db18a8c0b7e5992a83ab830bf722d7` | 2026-12-23 11:32 |
| shorts-stuck-diagnosis/SKILL.md | 183 | 12815 | `9235def9b555e6f30c0c7b6e7f583fc5fb4e046f68594aae00ae345680769ff9` | 2026-12-23 11:32 |
| sound-and-music/SKILL.md | 121 | 10531 | `84a27483e2bb9919990430b043291b50712c803d40f63cf27a23c3b9c0dfce8c` | 2026-12-23 11:32 |
| sound-and-music/evals/evals.json | 24 | 1002 | `79e1fb1def6d73fc49eeae0244414f7725265439329533146ec74287e53c866e` | 2026-12-23 11:32 |
| sound-and-music/references/audio-by-number.md | 60 | 2897 | `a45e32a1f0dd6fb30f673099a4c8c13ad1bfdb0959da2025dd49748f249b5d29` | 2026-12-23 11:32 |
| story-and-hook/SKILL.md | 224 | 31712 | `ea3ff6b3eaa03dabd5046537fa3909c6284d1e8259b938648aeac9464bd530dc` | 2026-12-23 11:32 |
| story-and-hook/evals/evals.json | 24 | 1028 | `52d8367dca855e70a06e538936b145656ccf2b2cdcd1a0033478ec65fd9d0585` | 2026-12-23 11:32 |
| story-and-hook/references/attention-evidence.md | 36 | 3503 | `025796b48ec40c71ee19f44f5f5f59f0580aa5c2648821d6552f306387c7f949` | 2026-12-23 11:32 |
| story-and-hook/references/hooks-and-titles.md | 57 | 2852 | `c3431bedac295cc82bd857e43b76a143bbf4a1c762319f389eb3242ed2000058` | 2026-12-23 11:32 |
| story-and-hook/references/pixar-and-disney-sources.md | 72 | 4408 | `382b4c11796687332da32cb175014924a72b8101c28da2ec2ef92356d2a5d5f5` | 2026-12-23 11:32 |
| story-and-hook/references/turn-test.md | 29 | 1689 | `8fb44bc6fc08274906fc5a692cb2cbffe250277613ec64f9dbab3220fcd59aa1` | 2026-12-23 11:32 |
| studio-standard/SKILL.md | 174 | 26852 | `fc2fdc774061fd0963efa3423c5ae58dddb9212ccd730f001276c5cd25e461fe` | 2026-12-23 11:32 |
| studio-standard/evals/evals.json | 24 | 1151 | `34f908a0f877ecf79f3ad88111ea639bcdfffaa86c346c2e3a41e47387135785` | 2026-12-23 11:32 |
| studio-standard/references/brand-context.md | 47 | 2404 | `b010cb5d1b041b0a7ce920a915e9e509fe48a736ec158ad382fdaefaa1451140` | 2026-12-23 11:32 |
| studio-standard/references/evidence-tags.md | 54 | 3644 | `be7bb13242f0ccf40694af0b55074bd43c46c89467d9337cfb62f178f8d97a73` | 2026-12-23 11:32 |
| studio-standard/references/refusal-list.md | 25 | 1750 | `9bbca390f9523fcb1a3ccb2eb7253f647f4e993df12545219377151c8fc993ce` | 2026-12-23 11:32 |
| success-factors/SKILL.md | 215 | 16380 | `8e536fed85b321624499a0a8dd72f4443860863218574593b35b0027e28a8997` | 2026-12-23 11:32 |
| success-factors/evals/evals.json | 24 | 961 | `da1774bf55493f38c744f172e66253817daf457a9abc575e97d4a7bd9f965e6e` | 2026-12-23 11:32 |
| success-factors/references/retro-loop.md | 43 | 1881 | `dd85cd9695c25a9818167f81d8d0ae2b3c45b58ce56a9dabfc1a725d0004f97f` | 2026-12-23 11:32 |
| symptom-cause-fix-diagnostics/SKILL.md | 292 | 16060 | `f87dca7a37238ab58941bc50a004d9b27bdc3b49dc1226c64103c731e28cf1f1` | 2026-12-23 11:32 |
| titan-business-growth/SKILL.md | 227 | 18321 | `2c7e73d4fef4d0bb00aeacf63c60dedf2e721b41a65900385e75d882466a3dba` | 2026-12-23 11:32 |
| titan-business-growth/briefs/shorts-studio.brief.json | 325 | 16295 | `14a4b916cede2298520c9714d424affb79093abcf5705ea051ea625f6329490b` | 2026-12-23 11:32 |
| titan-business-growth/film_handoff.py | 101 | 4616 | `b019e8a8c4ef08e4bcb143e0c9c7b6c38f2fdc5f11b099436a6df63a5781122c` | 2026-12-23 11:32 |
| titan-business-growth/generate.py | 614 | 27702 | `f22e67e9bcd049900ca470b8c5e4def4ea2ab8503c1933514d530f7fec59b91c` | 2026-12-23 11:32 |
| titan-business-growth/references/attention-and-content.md | 98 | 5946 | `7736bf96db8741ec710a06ee9fe21722d0b9c6e552b900062acb4128c51dd5d7` | 2026-12-23 11:32 |
| titan-business-growth/references/hooks-and-angles.md | 84 | 5232 | `8286608a0bc9920081d5a483cf8bf50538c0cd784b88ae00a51003f0094e8b3a` | 2026-12-23 11:32 |
| titan-business-growth/references/landing-page-copy.md | 81 | 4984 | `86c5e88c6cf2d22c72c2e71f2d0d5e895c6326f14bcfb7340dc81865ffeccc44` | 2026-12-23 11:32 |
| titan-business-growth/references/market-and-competitor-audit.md | 123 | 6167 | `9b0d45be6854914c95249f6c24e0250b0af4457d21eaff7a7822dc6d5f353611` | 2026-12-23 11:32 |
| titan-business-growth/references/objection-handling.md | 71 | 4942 | `c45aafd7ac415e53fedbe61dbbd9bf2a1dfb8a3db9ff6d933beb628c6bf0cad7` | 2026-12-23 11:32 |
| titan-business-growth/references/offer-construction.md | 112 | 6725 | `a0489f257b48d9dc138d960b5f6da365db469a4adf1052927252263bb3ca5ee0` | 2026-12-23 11:32 |
| titan-business-growth/references/output-format.md | 127 | 6303 | `ee6889d50b9c4ddcbde174514d46768d7a7adf3ea9086260dcf179f1ea254cb6` | 2026-12-23 11:32 |
| titan-business-growth/references/pricing-and-guarantees.md | 94 | 6315 | `4fa525b88a78c07040130728fb94574b47b37f24903ba682f5b74d275c85729c` | 2026-12-23 11:32 |
| trend-idea-mining/SKILL.md | 124 | 10489 | `e9c1f9c1b83ad753abb4862b5a6f0ea0bceb3ee7bce936e540a214cffe42c733` | 2026-12-23 11:32 |
| viral-probability-gate/SKILL.md | 446 | 31802 | `ac5ec738a808c8e47ea1a502ac31d30f16f5f33cc0f63f6f152316ad20dc894e` | 2026-12-23 11:32 |
| viral-probability-gate/scripts/measure_video.py | 114 | 6003 | `2bc75b391c6bc52f35817c6521afe906f4fc68464de6ad5aca5e6262b4f86bc1` | 2026-12-23 11:32 |
| viral-stickman-shorts/SKILL.md | 516 | 49989 | `8312eb6861d185a32c996ac3cb605d2d83dfdb8ec3dceb2997843664a06f5bcd` | 2026-12-23 11:32 |
| virality-and-algorithm/SKILL.md | 87 | 9360 | `1193864cd2e442354239cb7e210bd70d9be1930448896a96bf78263a75e8d87a` | 2026-12-23 11:32 |
| virality-and-algorithm/evals/evals.json | 24 | 962 | `539be666c9e41384a3561f810d9affe0df396263761b226d667a9618fb25a147` | 2026-12-23 11:32 |
| virality-and-algorithm/references/emotion-and-sharing.md | 31 | 2903 | `437d7b1c1616c1ad5b2d0886de79db32f10e39c6d4c462628fdcda66516e20dd` | 2026-12-23 11:32 |
| virality-and-algorithm/references/shorts-algorithm-2026-12.md | 53 | 3311 | `d437ae19bf9487b36b391e48ca037383b745a6030456fdd0400aa542b46adccc` | 2026-12-23 11:32 |
| virality-and-algorithm/references/shorts-metrics.md | 35 | 1736 | `c75ee63b5dcdfd379701fd4c06f81c4d96594333d1946ce8074a9c390c96231f` | 2026-12-23 11:32 |
| virtue-staging/SKILL.md | 136 | 10243 | `44be891acd3b961e108dc2b184dfbcd56c00ec6de209fd7779398d30054a2fad` | 2026-12-23 11:32 |
| youtube-agent-11/SKILL.md | 81 | 5438 | `a5542a29e0c84a4afff1fe08d892653aa12e664731b330501d2b2f4eec9c33d9` | 2026-12-23 11:32 |

## Verify

```
cd skills && python3 build_manifest.py --check
```

`--check` recomputes every hash and the digest, and exits non-zero if any file on disk differs from this manifest.
