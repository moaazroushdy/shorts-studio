# Skills library - one library, one standard

Version: 1.1.12
Changelog: `skills/CHANGELOG.md`

Roots: `skills/`, `docs/`, `agents/`, `tools/`, `workflows/`. A skill is any directory holding a `SKILL.md`, at any depth; a directory without one is not a skill.
Every lesson inside carries its source video id and view count. A rule with no source is not a rule.

Manifest generated 2026-12-26 16:09 in the builder's local time. The digest below does not depend on it: it is sha256 over relative paths and file contents only, so the same library gives the same digest on any machine.

**Library digest: `cfe7a5cf0b2f1656ffa62a7a1ccef697fb20710047f052d14ba82c2fce1e70fb`**

Digest = sha256 over the sorted `<path> <sha256>` lines of the 244 files below. It changes whenever any file in the library changes. A gate verdict that cites a different digest was gated on a different library.

Every file in every skill directory is hashed, helper scripts included (`qa-gate/check.py` and anything beside it). Compiled artifacts (`__pycache__/`, `*.pyc`) are skipped.

## Skills (115)

| skill | where | files | lines | skill sha256 | last changed | what it covers |
| --- | --- | --- | --- | --- | --- | --- |
| animation-director | `agents/animation-director` | 2 | 186 | `5f32a385de13` | 2026-12-26 18:08 | Own motion as a system: which carrier moves, from which frame, with what easing, and what keeps moving after the hero stops. |
| animator-2d | `agents/animator-2d` | 2 | 172 | `d8de25a15c88` | 2026-12-26 18:08 | Make the body correct: pose to pose, contacts, IK, weight. The figure must stand on the ground it is drawn on. |
| animator-3d-motion | `agents/animator-3d-motion` | 2 | 182 | `ee09823c86ca` | 2026-12-26 18:08 | Move solids: rotation, weight, contact. A rolling prop must read as turning in every window, not only at the start. |
| assistant-editor | `agents/assistant-editor` | 2 | 172 | `920537c03d2b` | 2026-12-26 18:08 | Keep the record: names, versions, hashes and the registry that lets a verdict be tied to an artefact months later. |
| colorist | `agents/colorist` | 2 | 186 | `745a17251a2e` | 2026-12-26 18:08 | Own colour: the palette, what each colour means, and the grade that keeps every shot in one film. |
| colour-pipeline | `agents/colour-pipeline` | 2 | 171 | `d78a3387e428` | 2026-12-26 18:08 | Make the colour survive the encode: spaces, matrices, tags, and the numbers ffprobe reports on the delivered file. |
| composer | `agents/composer` | 2 | 182 | `c8f0c1d74d9f` | 2026-12-26 18:08 | Write or select the music: mood, length, stems, and a version that ducks under the verdict line. |
| compositor | `agents/compositor` | 2 | 171 | `69f99d41b824` | 2026-12-26 18:08 | Assemble the frame: layer order, alpha, grade, and the composited result the audience actually sees. |
| development-producer | `agents/development-producer` | 2 | 183 | `1b25c27a737d` | 2026-12-26 18:08 | Turn one line of intent into a film plan the studio can render, anchored to a source that has already been measured. You choose the subject, the angle |
| director | `agents/director` | 2 | 184 | `9cea2b3f278c` | 2026-12-26 18:08 | Own the shot. Decide what is on screen at 0.0s, where every figure stands, what is already moving, and where the turn lands. The spec is your document |
| dit | `agents/dit` | 2 | 171 | `7b0b627c68f0` | 2026-12-26 18:08 | Own the file. The thing that was gated must be the thing that ships: correct encode, correct size, reproducible render, checksum on record. |
| dp | `agents/dp` | 2 | 186 | `2c53648e4e70` | 2026-12-26 18:08 | Own the frame: layout, ground line, safe margins, and whether the subject separates from the stage. The viewer must find the figure before they read a |
| editor | `agents/editor` | 2 | 186 | `01a2f684a6e2` | 2026-12-26 18:08 | Own the cut: where shots change, how long they hold, and whether the film breathes or dies between two frames. |
| first-ac | `agents/first-ac` | 2 | 168 | `72a7bb5bc2fd` | 2026-12-26 18:08 | Keep the subject readable at phone size: scale, separation and focus. In a code-rendered film this is the figure's size on frame and its contrast agai |
| first-ad | `agents/first-ad` | 2 | 171 | `ed192d389b30` | 2026-12-26 18:08 | Own the order of work and the day's slate. Three films a day on Closa means three slots that each finish with a gate verdict, not three films in progr |
| gaffer | `agents/gaffer` | 2 | 172 | `aa22aeebe53a` | 2026-12-26 18:08 | Decide what is lit, from where, and how much. Protect the text: when a verdict enters over a lamp, the lamp dims. |
| key-art-designer | `agents/key-art-designer` | 2 | 172 | `98d80d873d9f` | 2026-12-26 18:08 | Own the frame that sells the film: the poster frame and the thumbnail, legible at 120 pixels wide. |
| lighting-render | `agents/lighting-render` | 2 | 182 | `09c83f08bf5d` | 2026-12-26 18:08 | Turn geometry into frames: lights, shadows, render order, determinism. The same script must give the same pixels twice. |
| line-producer | `agents/line-producer` | 2 | 171 | `aebfab0f2e2a` | 2026-12-26 18:08 | Own the cost and the clock: what a film takes to render and gate, and whether three a day is a measurement or a wish. |
| location-recordist | `agents/location-recordist` | 2 | 169 | `94c6a36ae18f` | 2026-12-26 18:08 | Capture real sound when a film needs it: dialogue, room tone, the take log. In this studio most films are silent by decision, so this role is mostly d |
| marketing-manager | `agents/marketing-manager` | 2 | 172 | `14f2d6bf710b` | 2026-12-26 18:08 | Own how the film arrives: the title, the promise, the posting slot and the packaging. A strong film with a dead title is a wasted render. |
| mixer | `agents/mixer` | 2 | 172 | `9ae0a58a9817` | 2026-12-26 18:08 | Deliver the mix: -14 LUFS integrated, true peak -1.0 dBTP, no clipping, and a balance that survives a phone speaker. |
| modeller | `agents/modeller` | 2 | 180 | `1fb51af24ade` | 2026-12-26 18:08 | Build the objects: figures, props, the set's solids. Clean geometry that the rig, the light and the roll can use. |
| motion-graphics | `agents/motion-graphics` | 2 | 172 | `e9df74178955` | 2026-12-26 18:08 | Typeset the film: captions, labels, counters. Readable at phone size, clear of the platform's UI, in step with the picture. |
| music-supervisor | `agents/music-supervisor` | 2 | 172 | `cbca9109b70a` | 2026-12-26 18:08 | Own rights and provenance for every sound in the film: what it is, where it came from, and what it may be used for. |
| producer | `agents/producer` | 2 | 172 | `e69a383af04b` | 2026-12-26 18:08 | Own the decision to make the film: scope, slate, budget and the yes or no. Nothing renders without a plan you approved. |
| production-coordinator | `agents/production-coordinator` | 2 | 171 | `a9b3c2cafcc5` | 2026-12-26 18:08 | Make the room ready: fonts, audio library, ffmpeg, disk, the machine. A slot is lost to a missing dependency, never to a missing idea. |
| production-designer | `agents/production-designer` | 2 | 188 | `53d10468f540` | 2026-12-26 18:08 | Build the world of the film: the set, the props, the depth, and where the eye lands. You own how much is on the frame, which is the number the gate no |
| roto-matchmove | `agents/roto-matchmove` | 2 | 172 | `b1d4fba72f49` | 2026-12-26 18:08 | Separate figure from set: masks, mattes and the tracking that keeps an element locked to its place. |
| screenwriter | `agents/screenwriter` | 2 | 186 | `11b12881d9c7` | 2026-12-26 18:08 | Write the film's words: the caption script and every on-screen line, in spoken Egyptian Arabic, so a stranger scrolling muted understands the conflict |
| set-builder | `agents/set-builder` | 2 | 172 | `ce0b02502fc5` | 2026-12-26 18:08 | Build it in geometry: ground line, walls, props, clearance. Every element sits where it can be seen and collides with nothing. |
| social-content-maker | `agents/social-content-maker` | 2 | 171 | `afd9c256ad29` | 2026-12-26 18:08 | Turn one film into the posts around it: the description that earns a comment, the tags in both languages, the cut for each platform. |
| sound-designer | `agents/sound-designer` | 2 | 192 | `ac0b4de75f59` | 2026-12-26 18:08 | Build the film's sound world: a bed, foley on every visible action, and silence where silence is the point. |
| storyboard-previz | `agents/storyboard-previz` | 2 | 169 | `6cb55b7b870b` | 2026-12-26 18:08 | Show the film before it exists. Turn the spec into a strip of frames the director can reject in a minute instead of after a render. |
| texture-shader | `agents/texture-shader` | 2 | 182 | `fc9861ecce5f` | 2026-12-26 18:08 | Give surfaces their material: strata, grain, wear, and the asymmetry that makes a turn visible. |
| treatment-writer | `agents/treatment-writer` | 2 | 170 | `6516a8d3853e` | 2026-12-26 18:08 | Write the client-facing treatment: the promise, the structure in five beats, the visual references, and what the viewer sees at second zero. It is a s |
| vfx-supervisor | `agents/vfx-supervisor` | 2 | 186 | `ff2a416cfed5` | 2026-12-26 18:08 | Own what changes state: morphs, transitions, the end card, and the rule that every picture change is heard. |
| wardrobe-makeup | `agents/wardrobe-makeup` | 2 | 171 | `34a163712ddb` | 2026-12-26 18:08 | Decide what each character wears and what it says before they speak: one drawing family, a colour budget, a silhouette that survives a muted phone. |
| motion-graphics-style-clone | `docs/motion-graphics-style-clone` | 11 | 1138 | `5964edccd5cf` | 2026-12-26 18:08 | Motion-Graphics Style Clone — reverse-engineer any reference vertical video (9:16, 20-90s) frame-by-frame into a reusable style package (forensic repo |
| agent-qc-before-delivery | `docs/skills/abdo-builds-things/agent-qc-before-delivery` | 1 | 48 | `b9c160dedc5c` | 2026-12-26 18:08 | Make the AI agent inspect its own output against a reference before showing it to you - planted-error tests, contact sheets, side-by-side comparison,  |
| ai-editing-chatcut | `docs/skills/abdo-builds-things/ai-editing-chatcut` | 1 | 51 | `d3e61324ea7d` | 2026-12-26 18:08 | Edit talking-head and social videos by chatting with an AI agent connected to your existing Claude/Codex subscription instead of paying per-credit edi |
| code-cartoon-channel | `docs/skills/abdo-builds-things/code-cartoon-channel` | 1 | 64 | `9a1b72354745` | 2026-12-26 18:08 | Build a faceless cartoon channel where an AI coding agent draws and animates every frame in code (Node + FFmpeg + HyperFrames-style HTML/canvas render |
| content-money-math | `docs/skills/abdo-builds-things/content-money-math` | 1 | 49 | `e1a74b93c799` | 2026-12-26 18:08 | Compute whether a content channel/product actually makes money after subscriptions and your time - RPM, break-even views, cost per film, and monetizat |
| design-system-from-reference | `docs/skills/abdo-builds-things/design-system-from-reference` | 1 | 40 | `b8b7c3c284bb` | 2026-12-26 18:08 | Extract a complete design system (colors, fonts, buttons, charts, motion) from one inspiration image in a separate session, then design every screen w |
| shorts-proof-of-work | `docs/skills/abdo-builds-things/shorts-proof-of-work` | 1 | 39 | `36768cb9c32e` | 2026-12-26 18:08 | Use Shorts as public proof-of-work experiments - AI films, brand spec ads, tool-learning series, and personal stakes - that feed long-form videos, gui |
| 31-file-level-audit-upgrades | `skills/31-file-level-audit-upgrades` | 1 | 89 | `90fb197c0c2f` | 2026-12-26 18:08 | Upgrades from file-level audit of 713 video-skill repos (42,038 skill/pipeline/QC files read) — texture/lighting, sound mix/master, acting, approval + |
| 3d-to-ai-pipeline | `skills/3d-to-ai-pipeline` | 1 | 127 | `ab213ce15194` | 2026-12-26 18:08 | Lock pose, camera and light in a block-out before any image is generated, then let the generation follow it. The technique behind 3D-guided image gene |
| abdulrhman-cinematic-system | `skills/abdulrhman-cinematic-system` | 1 | 186 | `dc296cc36cb0` | 2026-12-26 18:08 | AbdUlrh Man Cinematic System — نظام عبدالرحمن صلاح السينمائي. Umbrella skill from AbdUlrh Man / عبدالرحمن صلاح (@abdullrhmaaan Facebook 403K; @abdullr |
| accessibility-provenance-incremental | `skills/accessibility-provenance-incremental` | 1 | 63 | `db5eff009377` | 2026-12-26 18:08 |  |
| agent-design | `skills/agent-design` | 1 | 128 | `ad0717f1aa84` | 2026-12-26 18:08 | Design the production crew as agents: who owns what artifact, in what order, with what input and output format, and how the work is checked between st |
| agent-storyboard-gate | `skills/agent-storyboard-gate` | 1 | 137 | `869c2ff36924` | 2026-12-26 18:08 | Storyboard-as-contract gate before any render or Flow spend - one shot table binding VO line, visual, camera, sound, duration and acceptance state per |
| animated-story-studio | `skills/animated-story-studio` | 4 | 846 | `dc45a7f11030` | 2026-12-26 18:08 | "Money Degree Animated Story Studio: makes viral flat cel caricature cartoon true-story Shorts in one Claude chat with Higgsfield only (Nano Banana 3  |
| anime-dance-route | `skills/anime-dance-route` | 1 | 127 | `83ac6e77028d` | 2026-12-26 18:08 | Anime dance Shorts production route - original character sheet lock, greenscreen/transparent dance generation or code-built beat stage, beat-grid chor |
| arabic-ai-voice-pronunciation | `skills/arabic-ai-voice-pronunciation` | 2 | 299 | `dd9e17957c24` | 2026-12-26 18:08 | Make Arabic AI voice (Egyptian dialect first, MSA when chosen) pronounce correctly and naturally — selective tashkeel, dialect-as-spoken spelling, num |
| arabic-video-typography | `skills/arabic-video-typography` | 1 | 154 | `db4d46bd533b` | 2026-12-26 18:08 | Arabic on-screen text for video done right — full-glyph fonts, RTL shaping, caption size/safe zones, disclaimer placement, glyph-box QC. Use for any A |
| attention-and-curiosity | `skills/attention-and-curiosity` | 1 | 358 | `a11274a0fd6a` | 2026-12-26 18:08 | Why a stranger stops, stays, and finishes a stickman Short: the science of curiosity (information gap), attention mechanics, Frame 0 / first-1.5s hook |
| audience-persona-per-video | `skills/audience-persona-per-video` | 2 | 181 | `358db967cddb` | 2026-12-26 18:08 | One audience persona sheet per video/ad BEFORE scripting — who exactly, generation, dialect/language that works with them, pain/desire/objections, wor |
| beat-sync-editing | `skills/beat-sync-editing` | 1 | 132 | `e1a3b3a270e4` | 2026-12-26 18:08 | Beat-grid editing for Shorts, ads, lyric and dance videos - analyse beat/energy/onsets, lock cuts to onsets, place function-first SFX on the exact spo |
| bounded-hill-climbing | `skills/bounded-hill-climbing` | 10 | 1582 | `6ed66f2b3380` | 2026-12-26 18:08 | Bounded candidate tournaments and measured refinement at every meaningful stage and on the final whole artifact. Use for design, video, ads, presentat |
| camera-angles | `skills/camera-angles` | 1 | 105 | `1d6a630b6f64` | 2026-12-26 18:08 | Read the camera angle off a source film, write it into the plan as numbers, and refuse a shot whose rendered frame does not match it. Load it before a |
| character-design | `skills/character-design` | 2 | 156 | `bfd078fd5510` | 2026-12-26 18:08 | Draw a cast that reads at phone size and acts with its whole body: proportions, silhouette, faces, expression range, one drawing family. Load it befor |
| cinematography | `skills/cinematography` | 3 | 194 | `0c958b85604f` | 2026-12-26 18:08 | Decide where the camera stands, what it sees and how it moves, for every shot of a 2D or code-rendered film. Load it when writing a shot list or when  |
| claude-content-team-14 | `skills/claude-content-team-14` | 1 | 106 | `44e997524ccc` | 2026-12-26 18:08 | The 14 free Claude content-team tools verified on GitHub 2026-12-23 — what each really does, licence/maintenance truth, and how to use the useful mech |
| closa-animation-only | `skills/closa-animation-only` | 1 | 89 | `750f7ac28a08` | 2026-12-26 18:08 |  |
| closa-layers-character-motion | `skills/closa-layers-character-motion` | 1 | 125 | `1d9370b7ef5b` | 2026-12-26 18:08 |  |
| colour-and-grade | `skills/colour-and-grade` | 1 | 123 | `fed28b542052` | 2026-12-26 18:08 | Choose the palette, assign meaning to each colour, and grade the film so it reads on a phone. Load it at the start of any film, when a frame looks mud |
| costume-and-wardrobe | `skills/costume-and-wardrobe` | 1 | 104 | `e424bfe7bb96` | 2026-12-26 18:08 | Decide what each character wears and what it says before they speak, for stickman, icon or drawn casts. Load it when a film has recurring characters,  |
| creative-script | `skills/creative-script` | 5 | 277 | `91625dfeb187` | 2026-12-26 18:08 | Idea generation and line writing. Every film starts from a named, proven video with its view count and reuses that video's idea structure - the same t |
| drawing-and-colour | `skills/drawing-and-colour` | 1 | 155 | `582ff13d720b` | 2026-12-26 18:08 | Draw the frame itself, before any grade: the layer stack, the single ground band, the cast's colour budget, the staging sizes that survive a muted pho |
| dub-localize-en-ar | `skills/dub-localize-en-ar` | 1 | 125 | `7a87d9a29d13` | 2026-12-26 18:08 | EN to AR and AR to EN dubbing/localisation stage for owned films, ads and explainers - transcribe, translate for meaning and emotion not word order, s |
| edit-and-rhythm | `skills/edit-and-rhythm` | 4 | 298 | `27066c210e48` | 2026-12-26 18:08 | Assemble the cut: where cuts land, how long shots hold, what transitions mean, and how the film breathes. Load it when joining shots, when a film feel |
| egyptian-golden-announcer-voice | `skills/egyptian-golden-announcer-voice` | 1 | 202 | `b322d6ed1822` | 2026-12-26 18:08 | Egyptian TV/ad golden announcer voice for ads, promos, explainers and brand films — deep resonant male authority without shouting, Cairo dialect as sp |
| emotional-voice-storytelling | `skills/emotional-voice-storytelling` | 2 | 379 | `060b1b951e23` | 2026-12-26 18:08 | Emotional voice storytelling (user order 2026-12-14): the voice reacts with feeling while telling the story — tips from the best 20 storytellers and b |
| film-style-library-99 | `skills/film-style-library-99` | 2 | 228 | `2f7fe5e40d53` | 2026-12-26 18:08 | Pick one of 99 code-made film styles (15 categories, indexed from Lemo-Opuscar) at film-plan / ad-directing stage, then direct it with our hook, finge |
| fine-arts-character-drawing | `skills/fine-arts-character-drawing` | 1 | 711 | `b1587c0d8d85` | 2026-12-26 18:08 | رسم شخصيات بمستوى فنون جميلة — Fine Arts Character Drawing. Construction/anatomy, appeal, light/color, character sheets, AI-art production route, beau |
| flow-automation-guardrails | `skills/flow-automation-guardrails` | 1 | 150 | `1958f28d29b6` | 2026-12-26 18:08 | Guardrails for automating Google Flow (Veo/Omni/Nano Banana) generation from an agent - ToS and credit audit before any automation, account/credit led |
| frame-layout | `skills/frame-layout` | 1 | 82 | `92908c51100b` | 2026-12-26 18:08 | Place everything that is not the scene - counters, labels, verdict, call to action - on measured rules instead of on whoever draws it. Load it when a  |
| hook-taxonomy-mandatory | `skills/hook-taxonomy-mandatory` | 1 | 312 | `15c77bd942fd` | 2026-12-26 18:08 | Mandatory hook gate for EVERY video pipeline and repo. Full hook taxonomy (visual, verbal, text, structural, audio) including anticipation, fake-out,  |
| incomplete-list-open-loop | `skills/incomplete-list-open-loop` | 1 | 71 | `66abd346fe73` | 2026-12-26 18:08 | Empty-table/list retention pattern — show an incomplete titled table, checklist, scale, or evidence board in Frame 0 and fill its rows one by one so v |
| keyword-trends | `skills/keyword-trends` | 6 | 769 | `67386fd49e25` | 2026-12-26 18:08 |  |
| kienobi-content-system | `skills/kienobi-content-system` | 1 | 436 | `7f821d6e806b` | 2026-12-26 18:08 | Kienobi Content System — نظام كينوبي كامل. Umbrella skill distilled from Kien Nguyen @kienobifilms (claimed 1,288 Instagram posts; 61 distinct items c |
| legendary-viral-shorts | `skills/legendary-viral-shorts` | 2 | 466 | `11e039ae3c50` | 2026-12-26 18:08 | The ads-legendary merger (user order 2026-12-14): all 20 legendary advertising sub-skills distilled into the stickman Shorts pipeline so every film is |
| lighting | `skills/lighting` | 1 | 107 | `1e9129673918` | 2026-12-26 18:08 | Decide what is lit, from where, and how much, in every shot of a code-rendered or drawn film. Load it when a frame looks flat, muddy, or when the subj |
| marketing-and-distribution | `skills/marketing-and-distribution` | 1 | 83 | `604449763d6f` | 2026-12-26 18:08 | Title, thumbnail frame, description, hashtags, channel handle and posting packaging for a short. Load it after the film is cut and before anything is  |
| mounayri-content-engine | `skills/mounayri-content-engine` | 1 | 118 | `9fb2c90076ab` | 2026-12-26 18:08 | Omar El Mounayri content engine — hypothesis/test/retention system, repeatable formats, brand-inside-story, agency/academy funnel. Use for content str |
| movement-and-animation | `skills/movement-and-animation` | 5 | 339 | `49b6da1d1371` | 2026-12-26 18:08 | Make motion believable and correct: pose to pose, contacts, weight, easing, anticipation, follow-through, and how a body moves when it is tired, heavy |
| narration-measured-cuts | `skills/narration-measured-cuts` | 1 | 132 | `f534b937c616` | 2026-12-26 18:08 | Narration discipline for documentary, recap, explainer and story Shorts - watch timestamped frame contact-sheets before writing, narration never repea |
| own-asset-clipper | `skills/own-asset-clipper` | 1 | 127 | `af5afae40718` | 2026-12-26 18:08 | Clip Moaaz's OWN long assets (Rih film, documentaries, explainers, long ads, podcasts he owns) into standalone Shorts - local transcription with word  |
| pairwise-qa-gate | `skills/pairwise-qa-gate` | 1 | 127 | `265277018857` | 2026-12-26 18:08 | Calibrated pairwise QA for films, thumbnails, hooks and ad variants - absolute scores are unreliable, so candidates win only by beating the incumbent  |
| platform-text-safe-zones | `skills/platform-text-safe-zones` | 6 | 192 | `b7478ea283f1` | 2026-12-26 18:08 | Where on-screen text, captions, hooks, disclaimers, logos and CTAs may sit on 9:16 video per platform (TikTok, YouTube Shorts, Facebook/Instagram Reel |
| presentation-opening-video | `skills/presentation-opening-video` | 1 | 88 | `cc7cbc8319ae` | 2026-12-26 18:08 |  |
| production-design | `skills/production-design` | 2 | 145 | `8aa1ce6509e5` | 2026-12-26 18:08 | Build the world of the film: the set, the props, the scale, the layout and where the eye lands. Load it after the script and before the shot list, and |
| qa-gate | `skills/qa-gate` | 4 | 173 | `5f6cf55726fa` | 2026-12-26 18:08 | The last gate before a film goes to the client. Load it before every delivery and after any change to a film. It runs the measured checks on the encod |
| raw-to-edited-layers | `skills/raw-to-edited-layers` | 1 | 111 | `8ab95f472b16` | 2026-12-26 18:08 | Raw-to-Edited Layers — طبقات من الخام للممنتج. Five-layer edit gate (Raw story → Captions → Zoom/pattern interrupts → Graphics → BGM&SFX) with measura |
| render-pipeline | `skills/render-pipeline` | 1 | 144 | `19f5a2ce62da` | 2026-12-26 18:08 | Build the film file: deterministic frames from a single timeline, Arabic-correct captions, audio mux, encode and delivery specs. Load it when writing  |
| retention-by-action | `skills/retention-by-action` | 1 | 128 | `8113dd2478f0` | 2026-12-26 18:08 | Retention-by-action viral system studied from Loa Vert @artgrowthclub (2026-12-16): an unresolved visible task carries attention while the idea is del |
| roblox-story-system | `skills/roblox-story-system` | 1 | 135 | `3ad8c47e1259` | 2026-12-26 18:08 | Premium faceless Roblox-style 3D animated story Shorts channel + video system (user-supplied 2026-12-17). Channel branding steps (name/handle/descript |
| scene-description | `skills/scene-description` | 1 | 135 | `c8e423cc00a5` | 2026-12-26 18:08 | The shot spec. Write every shot so a renderer or another person can build it without guessing: what is on screen, where every figure and prop is, the  |
| shared-video-craft | `skills/shared-video-craft` | 1 | 83 | `b7e47b8342f0` | 2026-12-26 18:08 |  |
| shorts-stuck-diagnosis | `skills/shorts-stuck-diagnosis` | 1 | 183 | `9235def9b555` | 2026-12-26 18:08 | Diagnose YouTube Shorts stuck at ~1K / low views by metrics, not superstition. Seed-audience waves, VVSA (viewed vs swiped away / stayed to watch), re |
| sound-and-music | `skills/sound-and-music` | 3 | 205 | `84a27483e2bb` | 2026-12-26 18:08 | Design the sound of a film: the bed, the foley on every visible action, the silences, and the mix levels. Load it for every film with sound, and when  |
| story-and-hook | `skills/story-and-hook` | 6 | 442 | `ea3ff6b3eaa0` | 2026-12-26 18:08 | Write the idea, the hook, the beat sheet and the caption script for a short film, and rewrite a film that a viewer did not understand. Load it before  |
| studio-standard | `skills/studio-standard` | 5 | 324 | `fc2fdc774061` | 2026-12-26 18:08 | The house bar for every video this studio makes, for any topic, length or channel. Load it first, before any other studio skill. It holds the clarity  |
| success-factors | `skills/success-factors` | 3 | 282 | `8e536fed85b3` | 2026-12-26 18:08 | The hundred factors that make short videos succeed, each written as a rule with the check that proves it. Load it when planning a film and again befor |
| symptom-cause-fix-diagnostics | `skills/symptom-cause-fix-diagnostics` | 1 | 292 | `f87dca7a3723` | 2026-12-26 18:08 | Symptom-to-cause-to-fix diagnostics for every video, developed 2026-12-16 from the user's "Idiot proof content strategy" board. Mandatory before publi |
| titan-business-growth | `skills/titan-business-growth` | 12 | 2057 | `2c7e73d4fef4` | 2026-12-26 18:08 | Turn a business brief into a marketing plan and the film plan that goes with it. Runs five phases in order - market and business model, offer architec |
| trend-idea-mining | `skills/trend-idea-mining` | 1 | 124 | `e9c1f9c1b83a` | 2026-12-26 18:08 |  |
| viral-probability-gate | `skills/viral-probability-gate` | 2 | 560 | `ac5ec738a808` | 2026-12-26 18:08 | Pre-publish viral probability gate with precise timing/camera/edit measurement. Scores every Short/ad BEFORE upload (hook, VVSA proxy, retention desig |
| viral-stickman-shorts | `skills/viral-stickman-shorts` | 1 | 516 | `8312eb6861d1` | 2026-12-26 18:08 | Money Degree Viral Stickman Shorts. A content machine for viral "why/how" stickman Shorts (hand-drawn cartoon characters in a bright 3D video-game wor |
| virality-and-algorithm | `skills/virality-and-algorithm` | 5 | 230 | `1193864cd2e4` | 2026-12-26 18:08 | The critic role. Reads a finished film against measured patterns from videos above 13M views and can fail a film that the technical gate and the grade |
| virtue-staging | `skills/virtue-staging` | 1 | 136 | `44be891acd3b` | 2026-12-26 18:08 | Stage a value as a contest between two poles a viewer can count, instead of a slogan. The golden mean with its sources, the test that tells a stageabl |
| visual-opening-moves | `skills/visual-opening-moves` | 1 | 135 | `03b455bd64cf` | 2026-12-26 18:08 | Visual Opening Moves — افتتاحيات بصرية توقف الإصبع. Four Frame-0 physical opening moves (Hand Reveal, Turn Around, Floor Shot, Prop in Motion) with pe |
| wonder-question-faith-close | `skills/wonder-question-faith-close` | 1 | 69 | `1c22994aa4c4` | 2026-12-26 18:08 | Fassasly mechanism (owner order 2026-12-25) — everyday wonder question, everyday analogy, visualised mechanism, proof experiment, exact attributed Qur |
| youtube-agent-11 | `skills/youtube-agent-11` | 1 | 81 | `a5542a29e0c8` | 2026-12-26 18:08 | The 11 YouTube channel skills from Jakeschincariol/youtube-agent-skill (MIT, studied in full 2026-12-23), adapted to Moaaz's channels and laws — plan, |
| shorts-systems-2026 | `workflows/shorts-systems-2026` | 2 | 1459 | `4417fef4e3ec` | 2026-12-26 18:08 | What happens to a Short after it is rendered. Six systems a creator can work on - the distribution gate, the first seconds, the pacing, the engagement |

## Library-level files

| file | lines | sha256 | last changed |
| --- | --- | --- | --- |
| skills/CHANGELOG.md | 504 | `7a94bcad2bec40669cebfd4e0055f7c2942a1000424f68d1da7046f55930ad9f` | 2026-12-26 18:08 |
| skills/build_rules.py | 160 | `d77e737ce3219fb7d21ea8f1530128aee3e276309ffc6f83af9034b4eb1a38b4` | 2026-12-26 18:08 |
| skills/build_manifest.py | 200 | `598497489c757f3fea30f03621eaa40c0dd29f25067e9622260af9b2836882b0` | 2026-12-26 18:08 |
| skills/library_roots.py | 50 | `1e6fe883efe2f0576e02f6298c9b4eb9d425fd4ad31e01cd15d54e6900e29228` | 2026-12-26 18:08 |
| skills/gate_rules.src.json | 611 | `c269166fe0a23d523e56cc7845983aaf1c80e5b2c17e2408b00e141d5486c980` | 2026-12-26 18:08 |
| skills/rules.json | 3647 | `99e630a28d0919bbc874178d4bcf29f1051b55268fafa5849fad1e7c7dc053c3` | 2026-12-26 18:08 |

## Every file, with its hash

| file | lines | bytes | sha256 | last changed |
| --- | --- | --- | --- | --- |
| agents/animation-director/PROMPT.md | 75 | 4842 | `b11e1b1d07c9f7628f14946fad8f932497b8b86a4a55fb096574a01fcc4e7541` | 2026-12-26 18:08 |
| agents/animation-director/SKILL.md | 111 | 7481 | `5f32a385de134c9a7cd48645d8e9971d0f765b330cc245c1a67d83a7febe8510` | 2026-12-26 18:08 |
| agents/animator-2d/PROMPT.md | 68 | 4529 | `508c98f2c651182f23c87594ce3a439a238d1387bd3a9060b59d54e4d476f153` | 2026-12-26 18:08 |
| agents/animator-2d/SKILL.md | 104 | 6999 | `d8de25a15c88d061cce07eec90412e8149b1220fdbc8ae2fed523152cf608f3a` | 2026-12-26 18:08 |
| agents/animator-3d-motion/PROMPT.md | 73 | 4628 | `74655253fef7678c13794e70fff751782a66f1e83d3e6efb25d2162189fecc04` | 2026-12-26 18:08 |
| agents/animator-3d-motion/SKILL.md | 109 | 7161 | `ee09823c86ca6a4b5bd898bf6e058d5668a4e824b16e86d81bc56f9ff4e9eaa6` | 2026-12-26 18:08 |
| agents/assistant-editor/PROMPT.md | 68 | 4486 | `5bf1159c97d5d08e09c2b9a9351e34584bd2f117863ccd4656368f6f3ba2a4f8` | 2026-12-26 18:08 |
| agents/assistant-editor/SKILL.md | 104 | 6895 | `920537c03d2b6e0e8a8bfbf6c5e9f0b59c66f6b5ddfb23229e42c10627db8ccb` | 2026-12-26 18:08 |
| agents/colorist/PROMPT.md | 75 | 4725 | `3466a2ebb66b7c5554be9d8126de08c0c22c4512ed66d281c701d08bb66a5714` | 2026-12-26 18:08 |
| agents/colorist/SKILL.md | 111 | 7387 | `745a17251a2ee5fb0d5bd78fbce43f2852d524c521e074b944085fc225cd6494` | 2026-12-26 18:08 |
| agents/colour-pipeline/PROMPT.md | 67 | 4597 | `6b355a2f368ae38a96467b93dca5f719419286e6f62af1f0e20e2f6cc3d850b1` | 2026-12-26 18:08 |
| agents/colour-pipeline/SKILL.md | 104 | 7097 | `d78a3387e428a5261f33f25ec0fb0a799336c7e142a36bad4946a5cf36845dcb` | 2026-12-26 18:08 |
| agents/composer/PROMPT.md | 73 | 4567 | `4210aa48733f9cb30c22db0d57f0b9b959c9d11b3dd119ca91d965f8640990c5` | 2026-12-26 18:08 |
| agents/composer/SKILL.md | 109 | 7179 | `c8f0c1d74d9f697e4823be246cff6432c8476a7c413a7d24b9bf982286196854` | 2026-12-26 18:08 |
| agents/compositor/PROMPT.md | 67 | 4502 | `45006a67a9cd21ad3dbc3fddb6a2ecb780cc9ba30441b7392fc54344342da945` | 2026-12-26 18:08 |
| agents/compositor/SKILL.md | 104 | 6918 | `69f99d41b82496501b65eba7e5327ed9fc40216917f98f1f4302151d6352d97b` | 2026-12-26 18:08 |
| agents/development-producer/PROMPT.md | 73 | 5680 | `4f59f5943c31bf5e3ed25dae4e52e47af53ffc18ab677d07b816741a14e7c580` | 2026-12-26 18:08 |
| agents/development-producer/SKILL.md | 110 | 8343 | `1b25c27a737d3098f172e62d86b7355b42cc18bd67b70afb0b4c626ba3509ccb` | 2026-12-26 18:08 |
| agents/director/PROMPT.md | 73 | 5125 | `9519ff20e2ada31524aeb58fd5babc9cea9b398aa04957cc03e51aba50b74de2` | 2026-12-26 18:08 |
| agents/director/SKILL.md | 111 | 7726 | `9cea2b3f278c163426b602e6c45f6d7c089751ad879b6cf5b50aefa1db7322ab` | 2026-12-26 18:08 |
| agents/dit/PROMPT.md | 67 | 4649 | `203595e58e8a350fdf873e4c90acafb04003ae333c8ad353aa5bb926bbce9e1b` | 2026-12-26 18:08 |
| agents/dit/SKILL.md | 104 | 7112 | `7b0b627c68f094885532ef9fc80dfd0e58989e9abf5e98994c47d34657fda823` | 2026-12-26 18:08 |
| agents/dp/PROMPT.md | 75 | 5116 | `5866f9709bda0b58d0367f4475a23cc14201fb282c68e3292a205eb25daeb5df` | 2026-12-26 18:08 |
| agents/dp/SKILL.md | 111 | 7792 | `2c53648e4e70a9a22783f226824f83db4e1e2a1032448a0c37119a192e060fe9` | 2026-12-26 18:08 |
| agents/editor/PROMPT.md | 75 | 4656 | `12137c255fe75f7d91bce62c54714d3dc4f4c347fb2ef075d933386a718f954b` | 2026-12-26 18:08 |
| agents/editor/SKILL.md | 111 | 7327 | `01a2f684a6e299ae8da09e4ba75368010aa5449c3d9add0be464d88310b3ecf7` | 2026-12-26 18:08 |
| agents/first-ac/PROMPT.md | 65 | 4577 | `be67e31cfb4dfb8c36f12b4c25af693ab0ce9cb4153d57ba175e0c7fa70071cb` | 2026-12-26 18:08 |
| agents/first-ac/SKILL.md | 103 | 7037 | `72a7bb5bc2fdbb803c12ae3e9586c90d53cbcfe48251188b1b1e88f23e07fbe5` | 2026-12-26 18:08 |
| agents/first-ad/PROMPT.md | 67 | 4777 | `af23c0472d2c5f68c28e1f99db8197f4d83324a806bcc8190f3e79fd126fa3bb` | 2026-12-26 18:08 |
| agents/first-ad/SKILL.md | 104 | 7305 | `ed192d389b30d2791bbaed5d7a5a79aa6dc2f1ccb2c481bd6f9a948b4ffc3043` | 2026-12-26 18:08 |
| agents/gaffer/PROMPT.md | 68 | 4616 | `bc8f948f20d70834292261aa7ce3618df4135f95af2ebb19f9d6e28f4454a95a` | 2026-12-26 18:08 |
| agents/gaffer/SKILL.md | 104 | 7052 | `aa22aeebe53a40bf51d6fdff84feff9a23a3cb6a6c423ee63d08778209e3c032` | 2026-12-26 18:08 |
| agents/key-art-designer/PROMPT.md | 68 | 4519 | `93dca214683190b4539ec30d91139a05cfba75d5f9e5afaaddd3484c0111076e` | 2026-12-26 18:08 |
| agents/key-art-designer/SKILL.md | 104 | 6976 | `98d80d873d9f96f27c8929766837f7e656c5599db0d070df88f797d8e173c606` | 2026-12-26 18:08 |
| agents/lighting-render/PROMPT.md | 73 | 4595 | `2dfa42b5c6ad425c35ec73acd2c21a018e3f9abc0cbce34eede2173d1dcfb6dc` | 2026-12-26 18:08 |
| agents/lighting-render/SKILL.md | 109 | 7115 | `09c83f08bf5d1a7b6929fca2185435dc06c37407e8bdfa783a84ed0fc01a7174` | 2026-12-26 18:08 |
| agents/line-producer/PROMPT.md | 67 | 4583 | `86aac0263b37be90d6703ce615d784ba74abf1aa0d547c3d28b2e4ccd2e493fb` | 2026-12-26 18:08 |
| agents/line-producer/SKILL.md | 104 | 7018 | `aebfab0f2e2a69c5d8868061a4f8abc9936a690203eea7ca53a2e0f95bd418a8` | 2026-12-26 18:08 |
| agents/location-recordist/PROMPT.md | 66 | 4493 | `e1abdd50f024756bb1abe6a91458cfd4d89c678fc623582f1f553b0c9d730422` | 2026-12-26 18:08 |
| agents/location-recordist/SKILL.md | 103 | 7127 | `94c6a36ae18f0211426579a57f0f080e8ebf7e76e6cb135f2935c396651655a9` | 2026-12-26 18:08 |
| agents/marketing-manager/PROMPT.md | 68 | 4721 | `c930f3b6fa37784ff2a2df3902bda58c640d6b7e8c7d5af5f5a68e68a580cc1d` | 2026-12-26 18:08 |
| agents/marketing-manager/SKILL.md | 104 | 7144 | `14f2d6bf710bd1555f947070ed2c39ad3d14253bf16ef31eb306bf768cd75c72` | 2026-12-26 18:08 |
| agents/mixer/PROMPT.md | 68 | 4479 | `a3badf39de450e20be5081e16d73291179dba1303e077aff883479bac60c8970` | 2026-12-26 18:08 |
| agents/mixer/SKILL.md | 104 | 7026 | `9ae0a58a981781c0b07bf67794e2dc772c2f8413032236f83a553910c6d9e07e` | 2026-12-26 18:08 |
| agents/modeller/PROMPT.md | 72 | 4445 | `204a5d4eecf0821530a98e5aecdc43d9aaa6392e76faee1759cda52063719594` | 2026-12-26 18:08 |
| agents/modeller/SKILL.md | 108 | 6940 | `1fb51af24ade63aa4473998ceb798dfbd4340bc147b497adbdac7712289fc890` | 2026-12-26 18:08 |
| agents/motion-graphics/PROMPT.md | 68 | 4556 | `6e16fb485445078a4983a70f4d6e33b8034dc4c528cd4162bcef637e5a3d7b1f` | 2026-12-26 18:08 |
| agents/motion-graphics/SKILL.md | 104 | 7061 | `e9df7417895533688455d3d36a61b8036b7c3242d077340330315b302f696026` | 2026-12-26 18:08 |
| agents/music-supervisor/PROMPT.md | 68 | 4430 | `59d692bb454acab8e2eff57128e1687f9d5ef9413cec0ddc4b77cdaad03f3720` | 2026-12-26 18:08 |
| agents/music-supervisor/SKILL.md | 104 | 6917 | `cbca9109b70aaa71e226fc6126b1da2e5aa8a4af0a163f2836f55dda4035570a` | 2026-12-26 18:08 |
| agents/producer/PROMPT.md | 68 | 4519 | `b9e7366f568de893c8d1212f43203f90a172eb975913b3f07f7d8e4a478579c4` | 2026-12-26 18:08 |
| agents/producer/SKILL.md | 104 | 6962 | `e69a383af04bea40bc245cca947d1cc28a39f023047c41da9f5b0a44751a5dd8` | 2026-12-26 18:08 |
| agents/production-coordinator/PROMPT.md | 67 | 4441 | `d43bbe47662cd76e37c41ac5237a20a916d435852428e16ebe629c37ff63e6d3` | 2026-12-26 18:08 |
| agents/production-coordinator/SKILL.md | 104 | 6867 | `a9b3c2cafcc56f5bbd4286b7f03cf0aa7c00623c036e1498603855fe8445b0e7` | 2026-12-26 18:08 |
| agents/production-designer/PROMPT.md | 76 | 5051 | `190021efc3ff93f2a190841bb4f221cfadee17c6cb8d0c147305459d6c38ac5a` | 2026-12-26 18:08 |
| agents/production-designer/SKILL.md | 112 | 7611 | `53d10468f540c04dd66034ca0ec96d62e72f2eaa383f344531ec415138a5b9e8` | 2026-12-26 18:08 |
| agents/roto-matchmove/PROMPT.md | 68 | 4446 | `e50847e44c5d44e3fe6a2bb634dd6c162bffe426c2e8afb424eb458484b8636e` | 2026-12-26 18:08 |
| agents/roto-matchmove/SKILL.md | 104 | 6859 | `b1d4fba72f49855ac5429b22e2f1b7f513e3278d99f8eb4b519546b7d581ebec` | 2026-12-26 18:08 |
| agents/screenwriter/PROMPT.md | 75 | 5269 | `1bb9e97ac629c25e4fcd9e6703516edf24f392ecf0ad648769589d3237a518f8` | 2026-12-26 18:08 |
| agents/screenwriter/SKILL.md | 111 | 7696 | `11b12881d9c753b9fc859395e667363f877032464c4e69cd0fa992c5cca093d1` | 2026-12-26 18:08 |
| agents/set-builder/PROMPT.md | 68 | 4602 | `a365f67d25315e8b769a2294019194776a16b17d1336b279bdc04f55b847f0c7` | 2026-12-26 18:08 |
| agents/set-builder/SKILL.md | 104 | 6996 | `ce0b02502fc5faa5c919077e8a6d6632afb6aa094b7fe9ea1f68680f18d7f511` | 2026-12-26 18:08 |
| agents/social-content-maker/PROMPT.md | 67 | 4627 | `c038d8bad6831f312b6bda9ec56a094977866d824683d77aac82cbd3b266f94d` | 2026-12-26 18:08 |
| agents/social-content-maker/SKILL.md | 104 | 7093 | `afd9c256ad293491bd0eab4570d106108f3e881fd5e16867f7215656a2e7dcf8` | 2026-12-26 18:08 |
| agents/sound-designer/PROMPT.md | 73 | 4516 | `84ac07789ec368ea0474f2b20311f3f6b11c935e5622ce2ad2fe7e09d71f8901` | 2026-12-26 18:08 |
| agents/sound-designer/SKILL.md | 119 | 7900 | `ac0b4de75f596039a982aacd450585e0d69acac952096e58015942a169afd0e0` | 2026-12-26 18:08 |
| agents/storyboard-previz/PROMPT.md | 66 | 4698 | `3003b1535c75d3f6960a5b2abdf7ae039a510a38b76ff4534bd97fa2365f62c3` | 2026-12-26 18:08 |
| agents/storyboard-previz/SKILL.md | 103 | 7131 | `6cb55b7b870befb25c9c432e61cac46784a5fcc5178ef5614b1a7bd947424f77` | 2026-12-26 18:08 |
| agents/texture-shader/PROMPT.md | 73 | 4490 | `0b8fd1cac7e81d321577e66774ae507ce1ff1000b3b04022212f19a6e39aca49` | 2026-12-26 18:08 |
| agents/texture-shader/SKILL.md | 109 | 7026 | `fc9861ecce5ff206cdb6b17083c2f7d4ab45021e10ae6b40fca0f3b86b3c4f9a` | 2026-12-26 18:08 |
| agents/treatment-writer/PROMPT.md | 66 | 4929 | `ed0efabcef699b1aadc27b36dd0b03af637e42136724b3835a9fa71c1f8e77b9` | 2026-12-26 18:08 |
| agents/treatment-writer/SKILL.md | 104 | 7588 | `6516a8d3853e7853f81fe374ba6472a9899ad4a91ef58894292b4f5eda615ab9` | 2026-12-26 18:08 |
| agents/vfx-supervisor/PROMPT.md | 75 | 4746 | `ad2cdb8bd554bdf88a4fda79e5323dacd0c701da96cee42bd3f1692027a65ccb` | 2026-12-26 18:08 |
| agents/vfx-supervisor/SKILL.md | 111 | 7411 | `ff2a416cfed580c66c49b0a01f5b7ff980ab3f328d442bd419d647d99109ad2b` | 2026-12-26 18:08 |
| agents/wardrobe-makeup/PROMPT.md | 67 | 4659 | `0ce0a058de2f7556af9e27649809edba98db6d96d654cb68744ad81d0997e281` | 2026-12-26 18:08 |
| agents/wardrobe-makeup/SKILL.md | 104 | 7131 | `34a163712ddbd53bd5e3b8950511b583c0f30e8c873c5f5b8911969c676e0128` | 2026-12-26 18:08 |
| docs/motion-graphics-style-clone/SKILL.md | 219 | 13477 | `5964edccd5cf718e23c87495ae113dd23c9caf1ecf1927ea6fb25f32501b5c4d` | 2026-12-26 18:08 |
| docs/motion-graphics-style-clone/TEST_PROMPTS.md | 64 | 3853 | `3350b0a568e770f836b2915cf9ecf15cc71f73a9340dfe2695a8b245c042bea1` | 2026-12-26 18:08 |
| docs/motion-graphics-style-clone/assets/ASSETS.md | 57 | 2909 | `eb7cf9fe56ed97d74bd1d7e7796c57f5e7867968c23c2264b24bfb8e4f55c8a1` | 2026-12-26 18:08 |
| docs/motion-graphics-style-clone/references/audio-guide.md | 62 | 2967 | `bc034957f1e8bb0412dc9e10a13fac2a678b8702f834edb4bb5c8e4bad79e74d` | 2026-12-26 18:08 |
| docs/motion-graphics-style-clone/references/forensic-report-template.md | 70 | 2651 | `4ea7e6bea12c506b303f3f5a8c1a666d9182bbaf9011631414393260dc076ba2` | 2026-12-26 18:08 |
| docs/motion-graphics-style-clone/references/motion-spec.md | 112 | 6039 | `61bea94f77f9f7c77e9766d45a4039e5706b20c572b17c4a5ca408fa4e59cd85` | 2026-12-26 18:08 |
| docs/motion-graphics-style-clone/references/scene-templates.md | 94 | 4725 | `de665320e451cedf56a7b78019dbecae2ff2702fdb1bbdc5de411806e73b0950` | 2026-12-26 18:08 |
| docs/motion-graphics-style-clone/references/storytelling.md | 57 | 2953 | `6cc3b0bf69af2f51e9a5cc70f4fa962f222a944d59d7c0b07cc8f28fe8b14a00` | 2026-12-26 18:08 |
| docs/motion-graphics-style-clone/references/style-guide.md | 76 | 3982 | `7b0be23e7444fe9a6aa981214f7d329212b87dd86a87f9f0be97a9223e18a5ba` | 2026-12-26 18:08 |
| docs/motion-graphics-style-clone/scripts/analyze_reference.py | 219 | 8763 | `08ee9d24dd02aab0adcc9acea06ae94703fd7ea6f972eeebe77ffbb490bcaf5c` | 2026-12-26 18:08 |
| docs/motion-graphics-style-clone/scripts/render_html_gsap_template.html | 108 | 5410 | `25d7a4bc29a6eb98e172d8ce169e77d6ea19f0f5102e653a2210e0657c8330a6` | 2026-12-26 18:08 |
| docs/skills/abdo-builds-things/agent-qc-before-delivery/SKILL.md | 48 | 4979 | `b9c160dedc5cb4dd86a42812698aa5048286e289ae3304e3f32fc2636b76a607` | 2026-12-26 18:08 |
| docs/skills/abdo-builds-things/ai-editing-chatcut/SKILL.md | 51 | 5101 | `d3e61324ea7d02827d00688152ac752915dca3b68c144b38e95cd5dc76f48f0a` | 2026-12-26 18:08 |
| docs/skills/abdo-builds-things/code-cartoon-channel/SKILL.md | 64 | 9571 | `9a1b72354745d1a2a90e560a3fce41750762c6f8cf545e7003f77a783e7219f3` | 2026-12-26 18:08 |
| docs/skills/abdo-builds-things/content-money-math/SKILL.md | 49 | 4882 | `e1a74b93c799b91fd00e11fa2a43030338e3c8d2cd23445c4104ca75c4c14122` | 2026-12-26 18:08 |
| docs/skills/abdo-builds-things/design-system-from-reference/SKILL.md | 40 | 3395 | `b8b7c3c284bb7ecb359ebbd75a4c1ce6f807f71acdf638df821464e969480be1` | 2026-12-26 18:08 |
| docs/skills/abdo-builds-things/shorts-proof-of-work/SKILL.md | 39 | 3547 | `36768cb9c32ea1504b3c2284b7304bd2146dff1cf3827bb7db6b95059eb8ec38` | 2026-12-26 18:08 |
| skills/31-file-level-audit-upgrades/SKILL.md | 89 | 7946 | `90fb197c0c2f0a7d00a59d7ffb85a28635f680d1b93c1f1da3566265d10350b1` | 2026-12-26 18:08 |
| skills/3d-to-ai-pipeline/SKILL.md | 127 | 10755 | `ab213ce15194018823ec66fc534c6c1eff2bbb077ec0f5249e99bacc27f3a061` | 2026-12-26 18:08 |
| skills/CHANGELOG.md | 504 | 45105 | `7a94bcad2bec40669cebfd4e0055f7c2942a1000424f68d1da7046f55930ad9f` | 2026-12-26 18:08 |
| skills/abdulrhman-cinematic-system/SKILL.md | 186 | 13090 | `dc296cc36cb092066a9f2b54563cc61e3d95589ba94e038e648cfd611cad3d6a` | 2026-12-26 18:08 |
| skills/accessibility-provenance-incremental/SKILL.md | 63 | 5330 | `db5eff0093771a37ba4de6fb7f7b69ab92a70ee44c131c671d6823a803ca5670` | 2026-12-26 18:08 |
| skills/agent-design/SKILL.md | 128 | 8645 | `ad0717f1aa8432fce851980e6490491998c7b02d848bd94b7c0b441a3d107196` | 2026-12-26 18:08 |
| skills/agent-storyboard-gate/SKILL.md | 137 | 9171 | `869c2ff3692495cec7e58095d504407dc0ddc2323a7915b294e114f040df3e72` | 2026-12-26 18:08 |
| skills/animated-story-studio/SKILL.md | 846 | 70195 | `dc45a7f11030fbb055c9ead46224998f7be18dabb16d6bf3361cd37db7eaf387` | 2026-12-26 18:08 |
| skills/animated-story-studio/style_refs/style_ref_1.jpg | - | 344693 | `81c15517d4d6ea130b727154196562bbbf887eeab38c794810f6d0900ffecddb` | 2026-12-26 18:08 |
| skills/animated-story-studio/style_refs/style_ref_2.jpg | - | 393172 | `ad68b27cb0dc61548358e4e93b097deb76b5087bbc8939b1bf28a52fd78c4990` | 2026-12-26 18:08 |
| skills/animated-story-studio/style_refs/style_ref_3.jpg | - | 544913 | `7f718fc3b05a0cd5c6f3713fb74df9bd2c27c02e6deda3ebf653b02baececdb3` | 2026-12-26 18:08 |
| skills/anime-dance-route/SKILL.md | 127 | 8416 | `83ac6e77028d6fc8ba61469b722af99db6395763c9697af7f9140b3fb449fa57` | 2026-12-26 18:08 |
| skills/arabic-ai-voice-pronunciation/EXAMPLES.md | 23 | 2204 | `af708df2d9ac959acfea40a6851b6b77d2e4fc7dddaff913a0661c52cdee43b0` | 2026-12-26 18:08 |
| skills/arabic-ai-voice-pronunciation/SKILL.md | 276 | 18463 | `dd9e17957c240cd3f5d2515fe754e2cc4919f3ff8d00d8fcf4abd75fd0b0e9e3` | 2026-12-26 18:08 |
| skills/arabic-video-typography/SKILL.md | 154 | 11387 | `db4d46bd533ba679940b65a7bc688adb2e882696f04df83d4994bff5e1581384` | 2026-12-26 18:08 |
| skills/attention-and-curiosity/SKILL.md | 358 | 31172 | `a11274a0fd6a6052dcf915f5088b7b4cc0d66516e0fc3a1dc0a33fed12331823` | 2026-12-26 18:08 |
| skills/audience-persona-per-video/SKILL.md | 142 | 10619 | `358db967cddbf150cd285b869bf000ab508e5802deb76d529cc081aa33a27b4c` | 2026-12-26 18:08 |
| skills/audience-persona-per-video/templates/persona-sheet.md | 39 | 1306 | `49364f98ea4d4b8a04c6fda75c53f3f47622f1983993b662d3c208d0b058cb77` | 2026-12-26 18:08 |
| skills/beat-sync-editing/SKILL.md | 132 | 8684 | `e1a3b3a270e4ab48f4216b9083035ea65eb002970cebc89030f5ea4c74eafce4` | 2026-12-26 18:08 |
| skills/bounded-hill-climbing/SKILL.md | 345 | 19244 | `6ed66f2b33800adbc0f2161699c4de5000f5a2d2017a984d3fa9c96b43ff7cb8` | 2026-12-26 18:08 |
| skills/bounded-hill-climbing/harness/hillclimb.py | 486 | 22642 | `f3c16bba14580d8275263e2eddad04f714d09677fd58324d96e7151c9cf64bfc` | 2026-12-26 18:08 |
| skills/bounded-hill-climbing/references/upstream.md | 36 | 5267 | `768f16727ed0a1c077e9fbe259518c13e2187589105fb808b580dc0a8fb81a47` | 2026-12-26 18:08 |
| skills/bounded-hill-climbing/rubrics/edit.json | 83 | 1842 | `e098dc571cb799ed8118c9c5525d7ecc8231d1eeb64cad14c2a4c8614951dfdc` | 2026-12-26 18:08 |
| skills/bounded-hill-climbing/rubrics/idea.json | 212 | 5518 | `eef63d43ece4053612ad4b79d77dae25ffb72a53a1a936e0a9ec3aaf8c3421fb` | 2026-12-26 18:08 |
| skills/bounded-hill-climbing/rubrics/script.json | 112 | 2574 | `b0fe63e20a6745c08d0b24e7c99a6e7fc00e8d8adb944626caa6a14cc794fcb9` | 2026-12-26 18:08 |
| skills/bounded-hill-climbing/rubrics/shotlist.json | 82 | 2068 | `fbf6f80d234ee6ebfbe21429c9b0dc12349f7586ef51ae275a49023f8a3f908c` | 2026-12-26 18:08 |
| skills/bounded-hill-climbing/rubrics/shots.json | 81 | 1899 | `91c5fd7c0f49656e70ced7bc700beb1a17caf68fea3b8fe81d769f04f8eed158` | 2026-12-26 18:08 |
| skills/bounded-hill-climbing/rubrics/thumbnail.json | 72 | 1492 | `96559c9ffc6c86fc769f78cc6957d39bc5beb9d0a9b6c945c331b418c174e676` | 2026-12-26 18:08 |
| skills/bounded-hill-climbing/rubrics/title.json | 73 | 1454 | `3c637d334be3f808fa1670965e692ab457c5f9a53e27814d943a0a0a9d22afd1` | 2026-12-26 18:08 |
| skills/build_manifest.py | 200 | 8663 | `598497489c757f3fea30f03621eaa40c0dd29f25067e9622260af9b2836882b0` | 2026-12-26 18:08 |
| skills/build_rules.py | 160 | 7143 | `d77e737ce3219fb7d21ea8f1530128aee3e276309ffc6f83af9034b4eb1a38b4` | 2026-12-26 18:08 |
| skills/camera-angles/SKILL.md | 105 | 10660 | `1d6a630b6f645c2ffc864afd63cb184c5812f91151fa0b7cfa3bff5581313c9b` | 2026-12-26 18:08 |
| skills/character-design/SKILL.md | 102 | 9525 | `bfd078fd5510c2f4a60d7deb2889cedc44fc134c84053162fb32909081eac493` | 2026-12-26 18:08 |
| skills/character-design/references/trait-readability.md | 54 | 3321 | `0970575542f3344c04353cd4a309e07977ec7fcbbe1f7a3920e088edb4f11967` | 2026-12-26 18:08 |
| skills/cinematography/SKILL.md | 127 | 12556 | `0c958b85604f788f3ed28db47f3c779b54363672f4e9c138167dd0625c165170` | 2026-12-26 18:08 |
| skills/cinematography/evals/evals.json | 24 | 1073 | `f74fa3213e1f18459f54a8d1a47534f5c7ba9d2d9a9008c8fac68c5bab254521` | 2026-12-26 18:08 |
| skills/cinematography/references/details-law.md | 43 | 2234 | `8e9acbcfe4585c3813d2c869314eb8a03731add9f68c0bc5ce1e79db60c5980a` | 2026-12-26 18:08 |
| skills/claude-content-team-14/SKILL.md | 106 | 8370 | `44e997524ccca1a6ea023eaa02045b3f88527dbe69596c4b04634fc313010031` | 2026-12-26 18:08 |
| skills/closa-animation-only/SKILL.md | 89 | 6554 | `750f7ac28a08269ffa165abbc40947810c9637c21df94f4788b48df3bb958665` | 2026-12-26 18:08 |
| skills/closa-layers-character-motion/SKILL.md | 125 | 9006 | `1d9370b7ef5b202b558a84a2287fa058a7b1ed93192f371f5bd4945bbbb76257` | 2026-12-26 18:08 |
| skills/colour-and-grade/SKILL.md | 123 | 9266 | `fed28b5420525234d962196af7f91916a3b0aa8150bf0c7a8fd587e68a4f7a96` | 2026-12-26 18:08 |
| skills/costume-and-wardrobe/SKILL.md | 104 | 7683 | `e424bfe7bb9604842e6791f6621bef5d9d813753cd4de6c985c3e872fd528472` | 2026-12-26 18:08 |
| skills/creative-script/SKILL.md | 125 | 11564 | `91625dfeb18780c2a46746e5676b9ae41652cb0e94ba9978f42a3f44e094df24` | 2026-12-26 18:08 |
| skills/creative-script/evals/evals.json | 25 | 1180 | `8710e52166abd5a54555e6ac3b671d3269016abff6bc56bd371cd5469dd66242` | 2026-12-26 18:08 |
| skills/creative-script/references/ar-ai-tells.md | 63 | 3456 | `71e740d3042a3e21fa3f0346ff450ba792c6a532e37502943d7cb02ee26daa47` | 2026-12-26 18:08 |
| skills/creative-script/references/ar-ai-tells.src.json | 35 | 757 | `5df18291d871d1ab217b03e2205a61b87ca90bf5eca11047b0d1d6d7a3ed9dce` | 2026-12-26 18:08 |
| skills/creative-script/references/localization-parity.md | 29 | 1474 | `6632362e070325ff2b43d114af9320dad6fc4a6a0b2a2a794459c803cbc60c17` | 2026-12-26 18:08 |
| skills/drawing-and-colour/SKILL.md | 155 | 14512 | `582ff13d720b0b3fffdb409e20fb7bb62728fca6613bee405531d62bb450a578` | 2026-12-26 18:08 |
| skills/dub-localize-en-ar/SKILL.md | 125 | 8297 | `7a87d9a29d13cfae2f35aa046ebdf37d8af0d89ca5af3883fd828d236a9f1c31` | 2026-12-26 18:08 |
| skills/edit-and-rhythm/SKILL.md | 168 | 16590 | `27066c210e48d592d1abd0d5e6b22e76a8f93cd42ff979ced851f3e2ecdee3c0` | 2026-12-26 18:08 |
| skills/edit-and-rhythm/evals/evals.json | 24 | 997 | `c439076d36391ead8885a5c050159711e0b72da0ea8a13cb1ec98a3005a8098d` | 2026-12-26 18:08 |
| skills/edit-and-rhythm/references/cut-templates.md | 38 | 2010 | `e6b3f9fa6837e6a5b92a34a582827ec1099d6428e8ca9c6c624307f6cd934daf` | 2026-12-26 18:08 |
| skills/edit-and-rhythm/references/dead-air.md | 68 | 3664 | `b1f11e448d271853abb9ec3ce2407701c8b94d1dff19c212550cfe73f351d2b8` | 2026-12-26 18:08 |
| skills/egyptian-golden-announcer-voice/SKILL.md | 202 | 13148 | `b322d6ed18221bbf53f09e43ccdf289be76c95893c02c73467e2970ca8c8810b` | 2026-12-26 18:08 |
| skills/emotional-voice-storytelling/EXAMPLE.md | 19 | 2044 | `947cb7202764df2ac9aafca274a0814feb74e0086114c1b486db0517c896b088` | 2026-12-26 18:08 |
| skills/emotional-voice-storytelling/SKILL.md | 360 | 31022 | `060b1b951e23672cae84aefae3831c7c6ed9472c53425848dff8da97a38585de` | 2026-12-26 18:08 |
| skills/film-style-library-99/CATALOG.md | 149 | 6192 | `1cd384ffaef4c27d771f35ed38e3dd0ba634c1222d772adcc435cca14b543950` | 2026-12-26 18:08 |
| skills/film-style-library-99/SKILL.md | 79 | 8496 | `2f7fe5e40d53a97af07ef344ec8ff6ad8e3b8edc30faabaff095a4d23a8485f1` | 2026-12-26 18:08 |
| skills/fine-arts-character-drawing/SKILL.md | 711 | 45303 | `b1587c0d8d85afb5719a35e414f91daeffe212ed4608dbb4578c0116ef750a88` | 2026-12-26 18:08 |
| skills/flow-automation-guardrails/SKILL.md | 150 | 10138 | `1958f28d29b628c94a5e99b3b56d4d4a2c82d9ee1ff0cea575e547883b1ba41c` | 2026-12-26 18:08 |
| skills/frame-layout/SKILL.md | 82 | 8778 | `92908c51100b0a25b449f6ff45f44dcaf90546b93959754d4e93d9e783f06b53` | 2026-12-26 18:08 |
| skills/gate_rules.src.json | 611 | 27713 | `c269166fe0a23d523e56cc7845983aaf1c80e5b2c17e2408b00e141d5486c980` | 2026-12-26 18:08 |
| skills/hook-taxonomy-mandatory/SKILL.md | 312 | 18564 | `15c77bd942fd7f286c3b757f256a459d49f067535774cd8cb547cb120ae60563` | 2026-12-26 18:08 |
| skills/incomplete-list-open-loop/SKILL.md | 71 | 4393 | `66abd346fe73a02e8e4be952f934a049fc7bfd393fbf167bf6dfc93753829927` | 2026-12-26 18:08 |
| skills/keyword-trends/SKILL.md | 172 | 16089 | `67386fd49e253e4a26d9b438c2fbfb8be5fb6e8318298c17fdaad578ab78fc3f` | 2026-12-26 18:08 |
| skills/keyword-trends/check_title.py | 182 | 7551 | `0835c44b57138149f38803d3d11468f456ff42191db6e4003accdec758708135` | 2026-12-26 18:08 |
| skills/keyword-trends/niche.example.json | 5 | 631 | `4e5b2879fe87884961b815feb39beb9c5560b3a06af424acadd2089878d64cd3` | 2026-12-26 18:08 |
| skills/keyword-trends/pull.py | 366 | 18781 | `9d261a6f73163c97408fa81fe20442c74c2b429f780fbaf183e92d480609a8b6` | 2026-12-26 18:08 |
| skills/keyword-trends/seeds.example.json | 5 | 463 | `16396b52e89ce1548fbc849b422f0b539183e038fd5b9758c261d38fa6dbf3e8` | 2026-12-26 18:08 |
| skills/keyword-trends/supplement-2026-12-16.json | 39 | 3488 | `69ffafacd41b2cd6e7a75448798e90377bf28de137260bf94f6339dcfc68fed8` | 2026-12-26 18:08 |
| skills/kienobi-content-system/SKILL.md | 436 | 26694 | `7f821d6e806bdfc88446f75e95c3c01101c1621b8840f78f099da94c3442b0e6` | 2026-12-26 18:08 |
| skills/legendary-viral-shorts/EXAMPLE.md | 72 | 3935 | `d1b218aab43a16d45737d1aa84231b4c3e4388c83c22b93b5800297978c6cce7` | 2026-12-26 18:08 |
| skills/legendary-viral-shorts/SKILL.md | 394 | 31124 | `11e039ae3c501f2cb68e4998f80eb9cb0788bdbddbb7748f84db68279a349cee` | 2026-12-26 18:08 |
| skills/library_roots.py | 50 | 2238 | `1e6fe883efe2f0576e02f6298c9b4eb9d425fd4ad31e01cd15d54e6900e29228` | 2026-12-26 18:08 |
| skills/lighting/SKILL.md | 107 | 9932 | `1e91296739186b3368d75848ee078516a6df4ab1c11c6a2313395b7a55860c20` | 2026-12-26 18:08 |
| skills/marketing-and-distribution/SKILL.md | 83 | 11192 | `604449763d6fd2af7f8051e68e37988483b4a678463169d5f89e44f15e2aca15` | 2026-12-26 18:08 |
| skills/mounayri-content-engine/SKILL.md | 118 | 8108 | `9fb2c90076aba0a7733172e374f714f99c789629dfc1fa9306fe0a91727bc03f` | 2026-12-26 18:08 |
| skills/movement-and-animation/SKILL.md | 196 | 19096 | `49b6da1d1371bd15c4d696c4d37c413844dbf78500a8be46eee11ffc03b461dc` | 2026-12-26 18:08 |
| skills/movement-and-animation/evals/evals.json | 24 | 966 | `bbe248bdbf80effeb3466024437eabcfbd2c15e4053e9cd777ea93f64b8bf3b7` | 2026-12-26 18:08 |
| skills/movement-and-animation/references/acting.md | 63 | 5006 | `981809f6951790f2f890fbd1b4890f6a7d10f0823613dc0d230e1d4509f718f9` | 2026-12-26 18:08 |
| skills/movement-and-animation/references/idle-and-contact.md | 33 | 1728 | `9ba08c9e9ec463561230d844475287389ddc2c69be81a46ba2b4820150834f50` | 2026-12-26 18:08 |
| skills/movement-and-animation/references/motion-levers.md | 23 | 1417 | `584e6b07cce74c3016943beb372fb6a2c0ea2093262139b76bab5edb6c360d67` | 2026-12-26 18:08 |
| skills/narration-measured-cuts/SKILL.md | 132 | 8702 | `f534b937c6169025630003c27ab5c051eecd842b46d1a8eaab2a65bb69c31d5d` | 2026-12-26 18:08 |
| skills/own-asset-clipper/SKILL.md | 127 | 8556 | `af5afae40718121895b2fa70f7c0688aa1c3597db165cbc938339c3da3ea88ed` | 2026-12-26 18:08 |
| skills/pairwise-qa-gate/SKILL.md | 127 | 8432 | `265277018857c2441c018680029c18d1ac66d04526a80237325871e59c54bf7b` | 2026-12-26 18:08 |
| skills/platform-text-safe-zones/SKILL.md | 141 | 9919 | `b7478ea283f164acbb776f8858b6051ad768b5214fb905b4dbf221c6678adcc8` | 2026-12-26 18:08 |
| skills/platform-text-safe-zones/qc_safe_zones.py | 47 | 2515 | `903d45377b3fbb8ed14a5fc40538c7f1b13d1b6a12f04e8483386f371ec62217` | 2026-12-26 18:08 |
| skills/platform-text-safe-zones/templates/safe-zone-master-1080x1920.svg | 1 | 1303 | `6923ca3b3fc1f58cd4aa4524ebfc516313ddb4bb26d3772777bdffa61bc54583` | 2026-12-26 18:08 |
| skills/platform-text-safe-zones/templates/safe-zone-meta-1080x1920.svg | 1 | 793 | `7290d99f3a33896237171129b521802a06a15a04bd512afc3b97cfbecdea4d86` | 2026-12-26 18:08 |
| skills/platform-text-safe-zones/templates/safe-zone-tiktok-1080x1920.svg | 1 | 799 | `93aa4eb5a16891d6c4b73204335ceb6c2fa38f32f5b4eda64c848c9ead92183b` | 2026-12-26 18:08 |
| skills/platform-text-safe-zones/templates/safe-zone-youtube-1080x1920.svg | 1 | 724 | `110216f77db735a194a3ead0b4851c86eec334f164bbf53da1ff8697492afff5` | 2026-12-26 18:08 |
| skills/presentation-opening-video/SKILL.md | 88 | 7597 | `cc7cbc8319ae40ef26b4c79d652be4e66649a988ca73a3086751f39dad0431d6` | 2026-12-26 18:08 |
| skills/production-design/SKILL.md | 100 | 9178 | `8aa1ce6509e51fd4102bf223c37dd8cd6fe5f9bb53f0b89fa088cc9bfb7f669e` | 2026-12-26 18:08 |
| skills/production-design/references/depth-layers.md | 45 | 2653 | `7fdc817fb883f907500613b5a916924e97f0aafed404cfd465b940b87d779c64` | 2026-12-26 18:08 |
| skills/qa-gate/SKILL.md | 58 | 5137 | `5f6cf55726fa140afbf5e0686eefaaf45180b6d4372c4ca3cd320a14c4f03b9e` | 2026-12-26 18:08 |
| skills/qa-gate/check.py | 60 | 2736 | `e8f41e27ab4670d2b9e40d6be82c252d6f38a1e432f78daef2dfe37826fd4d6b` | 2026-12-26 18:08 |
| skills/qa-gate/evals/evals.json | 24 | 890 | `d92e38027c42b4329e77b7b2db85b956605205a233b1dee2ec0df2ac82b90145` | 2026-12-26 18:08 |
| skills/qa-gate/references/readability-tests.md | 31 | 1934 | `6ca857506c198489474ce2c7c070f8bbb902ee2a3ba1b48952cb2253b20a338d` | 2026-12-26 18:08 |
| skills/raw-to-edited-layers/SKILL.md | 111 | 6338 | `8ab95f472b1612d405d0b8a5ab98ac8fbed3a1221666447cdcacc4179a5c9666` | 2026-12-26 18:08 |
| skills/render-pipeline/SKILL.md | 144 | 8812 | `19f5a2ce62da0853a5265732fc01ea00917897fc828d8446188f6d6f84e0697b` | 2026-12-26 18:08 |
| skills/retention-by-action/SKILL.md | 128 | 8743 | `8113dd2478f0f10314f6b05aa2a140dc8321818ddc3ea71eb918976e407ec350` | 2026-12-26 18:08 |
| skills/roblox-story-system/SKILL.md | 135 | 16752 | `3ad8c47e1259c1c99b97893c59108fa354b61f19f28397fbc6d1f60bdfebf925` | 2026-12-26 18:08 |
| skills/rules.json | 3647 | 155610 | `99e630a28d0919bbc874178d4bcf29f1051b55268fafa5849fad1e7c7dc053c3` | 2026-12-26 18:08 |
| skills/scene-description/SKILL.md | 135 | 11524 | `c8e423cc00a5cac51855ef412a3e5fb781fa35bd3b60191a25b4a0e11a0a2479` | 2026-12-26 18:08 |
| skills/shared-video-craft/SKILL.md | 83 | 7383 | `b7e47b8342f027c8151132f093a2cf5612db18a8c0b7e5992a83ab830bf722d7` | 2026-12-26 18:08 |
| skills/shorts-stuck-diagnosis/SKILL.md | 183 | 12815 | `9235def9b555e6f30c0c7b6e7f583fc5fb4e046f68594aae00ae345680769ff9` | 2026-12-26 18:08 |
| skills/sound-and-music/SKILL.md | 121 | 10531 | `84a27483e2bb9919990430b043291b50712c803d40f63cf27a23c3b9c0dfce8c` | 2026-12-26 18:08 |
| skills/sound-and-music/evals/evals.json | 24 | 1002 | `79e1fb1def6d73fc49eeae0244414f7725265439329533146ec74287e53c866e` | 2026-12-26 18:08 |
| skills/sound-and-music/references/audio-by-number.md | 60 | 2897 | `a45e32a1f0dd6fb30f673099a4c8c13ad1bfdb0959da2025dd49748f249b5d29` | 2026-12-26 18:08 |
| skills/story-and-hook/SKILL.md | 224 | 31712 | `ea3ff6b3eaa03dabd5046537fa3909c6284d1e8259b938648aeac9464bd530dc` | 2026-12-26 18:08 |
| skills/story-and-hook/evals/evals.json | 24 | 1028 | `52d8367dca855e70a06e538936b145656ccf2b2cdcd1a0033478ec65fd9d0585` | 2026-12-26 18:08 |
| skills/story-and-hook/references/attention-evidence.md | 36 | 3503 | `025796b48ec40c71ee19f44f5f5f59f0580aa5c2648821d6552f306387c7f949` | 2026-12-26 18:08 |
| skills/story-and-hook/references/hooks-and-titles.md | 57 | 2852 | `c3431bedac295cc82bd857e43b76a143bbf4a1c762319f389eb3242ed2000058` | 2026-12-26 18:08 |
| skills/story-and-hook/references/pixar-and-disney-sources.md | 72 | 4408 | `382b4c11796687332da32cb175014924a72b8101c28da2ec2ef92356d2a5d5f5` | 2026-12-26 18:08 |
| skills/story-and-hook/references/turn-test.md | 29 | 1689 | `8fb44bc6fc08274906fc5a692cb2cbffe250277613ec64f9dbab3220fcd59aa1` | 2026-12-26 18:08 |
| skills/studio-standard/SKILL.md | 174 | 26852 | `fc2fdc774061fd0963efa3423c5ae58dddb9212ccd730f001276c5cd25e461fe` | 2026-12-26 18:08 |
| skills/studio-standard/evals/evals.json | 24 | 1151 | `34f908a0f877ecf79f3ad88111ea639bcdfffaa86c346c2e3a41e47387135785` | 2026-12-26 18:08 |
| skills/studio-standard/references/brand-context.md | 47 | 2404 | `b010cb5d1b041b0a7ce920a915e9e509fe48a736ec158ad382fdaefaa1451140` | 2026-12-26 18:08 |
| skills/studio-standard/references/evidence-tags.md | 54 | 3644 | `be7bb13242f0ccf40694af0b55074bd43c46c89467d9337cfb62f178f8d97a73` | 2026-12-26 18:08 |
| skills/studio-standard/references/refusal-list.md | 25 | 1750 | `9bbca390f9523fcb1a3ccb2eb7253f647f4e993df12545219377151c8fc993ce` | 2026-12-26 18:08 |
| skills/success-factors/SKILL.md | 215 | 16380 | `8e536fed85b321624499a0a8dd72f4443860863218574593b35b0027e28a8997` | 2026-12-26 18:08 |
| skills/success-factors/evals/evals.json | 24 | 961 | `da1774bf55493f38c744f172e66253817daf457a9abc575e97d4a7bd9f965e6e` | 2026-12-26 18:08 |
| skills/success-factors/references/retro-loop.md | 43 | 1881 | `dd85cd9695c25a9818167f81d8d0ae2b3c45b58ce56a9dabfc1a725d0004f97f` | 2026-12-26 18:08 |
| skills/symptom-cause-fix-diagnostics/SKILL.md | 292 | 16060 | `f87dca7a37238ab58941bc50a004d9b27bdc3b49dc1226c64103c731e28cf1f1` | 2026-12-26 18:08 |
| skills/titan-business-growth/SKILL.md | 227 | 18321 | `2c7e73d4fef4d0bb00aeacf63c60dedf2e721b41a65900385e75d882466a3dba` | 2026-12-26 18:08 |
| skills/titan-business-growth/briefs/shorts-studio.brief.json | 325 | 16295 | `14a4b916cede2298520c9714d424affb79093abcf5705ea051ea625f6329490b` | 2026-12-26 18:08 |
| skills/titan-business-growth/film_handoff.py | 101 | 4616 | `b019e8a8c4ef08e4bcb143e0c9c7b6c38f2fdc5f11b099436a6df63a5781122c` | 2026-12-26 18:08 |
| skills/titan-business-growth/generate.py | 614 | 27702 | `f22e67e9bcd049900ca470b8c5e4def4ea2ab8503c1933514d530f7fec59b91c` | 2026-12-26 18:08 |
| skills/titan-business-growth/references/attention-and-content.md | 98 | 5946 | `7736bf96db8741ec710a06ee9fe21722d0b9c6e552b900062acb4128c51dd5d7` | 2026-12-26 18:08 |
| skills/titan-business-growth/references/hooks-and-angles.md | 84 | 5232 | `8286608a0bc9920081d5a483cf8bf50538c0cd784b88ae00a51003f0094e8b3a` | 2026-12-26 18:08 |
| skills/titan-business-growth/references/landing-page-copy.md | 81 | 4984 | `86c5e88c6cf2d22c72c2e71f2d0d5e895c6326f14bcfb7340dc81865ffeccc44` | 2026-12-26 18:08 |
| skills/titan-business-growth/references/market-and-competitor-audit.md | 123 | 6167 | `9b0d45be6854914c95249f6c24e0250b0af4457d21eaff7a7822dc6d5f353611` | 2026-12-26 18:08 |
| skills/titan-business-growth/references/objection-handling.md | 71 | 4942 | `c45aafd7ac415e53fedbe61dbbd9bf2a1dfb8a3db9ff6d933beb628c6bf0cad7` | 2026-12-26 18:08 |
| skills/titan-business-growth/references/offer-construction.md | 112 | 6725 | `a0489f257b48d9dc138d960b5f6da365db469a4adf1052927252263bb3ca5ee0` | 2026-12-26 18:08 |
| skills/titan-business-growth/references/output-format.md | 127 | 6303 | `ee6889d50b9c4ddcbde174514d46768d7a7adf3ea9086260dcf179f1ea254cb6` | 2026-12-26 18:08 |
| skills/titan-business-growth/references/pricing-and-guarantees.md | 94 | 6315 | `4fa525b88a78c07040130728fb94574b47b37f24903ba682f5b74d275c85729c` | 2026-12-26 18:08 |
| skills/trend-idea-mining/SKILL.md | 124 | 10489 | `e9c1f9c1b83ad753abb4862b5a6f0ea0bceb3ee7bce936e540a214cffe42c733` | 2026-12-26 18:08 |
| skills/viral-probability-gate/SKILL.md | 446 | 31802 | `ac5ec738a808c8e47ea1a502ac31d30f16f5f33cc0f63f6f152316ad20dc894e` | 2026-12-26 18:08 |
| skills/viral-probability-gate/scripts/measure_video.py | 114 | 6003 | `2bc75b391c6bc52f35817c6521afe906f4fc68464de6ad5aca5e6262b4f86bc1` | 2026-12-26 18:08 |
| skills/viral-stickman-shorts/SKILL.md | 516 | 49989 | `8312eb6861d185a32c996ac3cb605d2d83dfdb8ec3dceb2997843664a06f5bcd` | 2026-12-26 18:08 |
| skills/virality-and-algorithm/SKILL.md | 87 | 9360 | `1193864cd2e442354239cb7e210bd70d9be1930448896a96bf78263a75e8d87a` | 2026-12-26 18:08 |
| skills/virality-and-algorithm/evals/evals.json | 24 | 962 | `539be666c9e41384a3561f810d9affe0df396263761b226d667a9618fb25a147` | 2026-12-26 18:08 |
| skills/virality-and-algorithm/references/emotion-and-sharing.md | 31 | 2903 | `437d7b1c1616c1ad5b2d0886de79db32f10e39c6d4c462628fdcda66516e20dd` | 2026-12-26 18:08 |
| skills/virality-and-algorithm/references/shorts-algorithm-2026-12.md | 53 | 3311 | `d437ae19bf9487b36b391e48ca037383b745a6030456fdd0400aa542b46adccc` | 2026-12-26 18:08 |
| skills/virality-and-algorithm/references/shorts-metrics.md | 35 | 1736 | `c75ee63b5dcdfd379701fd4c06f81c4d96594333d1946ce8074a9c390c96231f` | 2026-12-26 18:08 |
| skills/virtue-staging/SKILL.md | 136 | 10243 | `44be891acd3b961e108dc2b184dfbcd56c00ec6de209fd7779398d30054a2fad` | 2026-12-26 18:08 |
| skills/visual-opening-moves/SKILL.md | 135 | 7060 | `03b455bd64cfccae9aa7754ee010003794405793b3c008dc826c621bf28e00db` | 2026-12-26 18:08 |
| skills/wonder-question-faith-close/SKILL.md | 69 | 4569 | `1c22994aa4c40d0f30a05364dbad0c584a13f359a76f2783e2a0755569b05bc2` | 2026-12-26 18:08 |
| skills/youtube-agent-11/SKILL.md | 81 | 5438 | `a5542a29e0c84a4afff1fe08d892653aa12e664731b330501d2b2f4eec9c33d9` | 2026-12-26 18:08 |
| workflows/shorts-systems-2026/SKILL.md | 231 | 21015 | `4417fef4e3eca4389e9d2b6af4aecfd2f05895d5ac64913160c776b1ce9be1f5` | 2026-12-26 18:08 |
| workflows/shorts-systems-2026/index.html | 1228 | 78161 | `1ecc8e7808e6c3701617eb52b364f262827d76332ecdd20f6f2f9f579a6a7fb1` | 2026-12-26 18:08 |

## Verify

```
cd skills && python3 build_manifest.py --check
```

`--check` recomputes every hash and the digest, and exits non-zero if any file on disk differs from this manifest.
