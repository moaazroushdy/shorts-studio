# الفهرس

خريطة الريبو. سطر واحد لكل مهارة ووركفلو وسكربت ومستند: بيعمل إيه، محتاج إيه، بيطلع إيه، إمتى تستخدمه وإمتى لأ، وهل هو إلزامي ولا اختياري.

الملف ده متولّد من [`INDEX.json`](INDEX.json) بـ`python3 docs/build_index.py`. متعدّلهوش بإيدك: عدّل الـJSON وشغّل السكربت. النسخة الإنجليزية: [`INDEX.md`](INDEX.md). وللموديل: [`AGENTS.md`](AGENTS.md).

**إلزامي** يعني فيلم بيتخطاه بيترفض أو مش فيلم استوديو. **اختياري** يعني حمّله لما الشغل يحتاجه. ولو اتنين بيتقاطعوا، الخريطة بتقول مين بيكسب.

## أقصر طريق

```
python3 studio doctor                     # الماكينة دي تقدر ترندر وتفحص؟
python3 studio demo                       # يرندر الفيلم المرفق ويحكم عليه
```

وبعدها لفيلمك: `build/deconstruct.py` ← `build/plan.py` ← المواصفة ← `build/spec_check.py` ← `build/<film>.py` ← `build/motion_qa.py` ← `gate.py` ← `build/score.py`. كل خطوة بأمرها فى المرحلتين ٤ و٦ تحت.

## المراحل

| المرحلة | عدد المداخل |
| --- | --- |
| ابدأ من هنا | 8 |
| ١. الفكرة والنص | 11 |
| ٢. الشكل | 10 |
| ٣. الحركة | 2 |
| ٤. البناء | 17 |
| ٥. المونتاج والصوت | 3 |
| ٦. الحكم | 15 |
| ٧. بعد الفيلم | 5 |
| الطاقم والخط | 44 |
| السجلات والمكتبة | 63 |

## ابدأ من هنا

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`AGENTS.md`](AGENTS.md) | مدخل مكتوب للموديل: الترتيب، الافتراضات الإلزامية، مين بيملك كل مرحلة، الأوامر، واللى أى تعديل ممنوع يكسره. |  | لما موديل يفتح الريبو | **إلزامي** |
| [`AGENT_PLAYBOOK.md`](AGENT_PLAYBOOK.md) | ذاكرة هندسية دائمة: قانون القياس أولًا، السبع مراحل، وقواعد منع الفشل، والفحص الذاتى قبل وبعد الرندر. |  | قبل بناء أو تدقيق أى فيلم | **إلزامي** |
| [`INDEX.json`](INDEX.json) | الفهرس المقروء للآلة: مدخل لكل مهارة ووركفلو وسكربت ومستند. ملفى INDEX بيتولّدوا منه. |  | لما موديل يقرأ الريبو | **إلزامي** |
| [`INDEX.md / INDEX.ar.md`](INDEX.md) | الخريطة دي: كل مهارة ووركفلو وسكربت ومستند، سطر لكل واحد، مرتبة بترتيب الشغل، ومين بيكسب لما اتنين يتقاطعوا. |  | لما تكون جديد أو بتدور على الملف المسؤول عن حاجة | **إلزامي** |
| [`LICENCES.md`](LICENCES.md) | إيه المرخّص وإيه لأ: الأوديو CC0، الخطوط SIL وBitstream، ومفيش ترخيص كود لسه. |  | قبل أى إعادة توزيع | اختياري |
| [`README.md`](README.md) | الباب الرئيسي: الاستوديو بيعمل إيه، الأمرين، الأرقام المنشورة، الفحوصات، واللى مش بيعمله. |  | أول حاجة يقرأها الإنسان | **إلزامي** |
| [`skills/bounded-hill-climbing/SKILL.md`](skills/bounded-hill-climbing/SKILL.md) | بوابة الفيرال الأولى وبطولات مرشحين محدودة الميزانية في كل مرحلة وعلى الفيلم كله في الآخر. | المشاهد الأول ودليل الطلب ووعد واحد ومرشحات التغليف والهوك → ملف V0 موقع وقرار وledger وحكم على الفيلم كله | قبل السكربت والرندر وفي كل مرحلة مهمة. **مش** لـ: للوب طويل أو وعد بفيرال مضمون | **إلزامي** |
| [`skills/studio-standard/references/evidence-tags.md`](skills/studio-standard/references/evidence-tags.md) | التلات علامات اللى كل قاعدة بتشيلها: مصدر، ممارسة، فرضية، وتكلفة كل واحدة، وإن الفرضية ما بتبقاش رقم بوابة. |  | وقت كتابة أو مراجعة أى قاعدة أو رقم | **إلزامي** |

## ١. الفكرة والنص

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/creative-script/SKILL.md`](skills/creative-script/SKILL.md) | منين جت الفكرة وإزاى تتقال: قانون المصدر (فيديو مسمى ومقاس، مفيش فكرة مخترعة) والسطر بالمصرى. |  | فيلم جديد ولسه مفيش فكرة | اختياري |
| [`skills/creative-script/references/ar-ai-tells.md`](skills/creative-script/references/ar-ai-tells.md) | بلاك ليست علامات الذكاء الاصطناعى فى المصرى، ملك creative-script، والنسخة اللى البوابة بتقراها جوه نفس المجلد. |  | كل كابشن وعنوان وسطر على الشاشة | **إلزامي** |
| [`skills/keyword-trends/SKILL.md`](skills/keyword-trends/SKILL.md) | إيه اللي الناس بتكتبه فعلاً النهاردة على يوتيوب، من أربع مصادر مجانية، كل واحد مكتوب بيقيس إيه ومش بيقيس إيه: أوتوكومبليت جوجل، وترندز على خاصية YouTube Search، وقوائم الترند اليومية، وResearch في ستوديو. هو اللي يختار الموضوع وإملاء العنوان والهوك، وبيفصل سؤال الموضوع عن سؤال العنوان بدل ما يخلطهم في ترتيب واحد، وبيفحص العنوان المقترح على الملف. وأي مصدر مش مقروء بيتكتب not_measured بدل ما يتقدّر. |  | المرحلة 1b، بعد قياس الفيلم المرجعي وقبل كتابة الخطة؛ وبعدها وقت تحديد العنوان | **إلزامي** |
| [`skills/keyword-trends/check_title.py`](skills/keyword-trends/check_title.py) | فحص العنوان: بياخد أول كلمات العنوان المقترح ويتأكد إنها موجودة في ملف الطلب بتاريخه، وإنها جوّه النيش، ومكتوبة بالإملاء اللي الملف قاسه. لو PASS بيطبع الكلمة وترتيبها وسبب الترتيب ووقت القراءة عشان الـbrief يستشهد بنفس السطر. |  | وقت تحديد العنوان، وقبل ما يتكتب سكريبت على عبارة محدش قاسها | **إلزامي** |
| [`skills/scene-description/SKILL.md`](skills/scene-description/SKILL.md) | مواصفة اللقطة: JSON لكل لقطة بأرقام بالإطارات وإحداثيات، بتتكتب قبل كود البناء. |  | بعد الخطة وقبل الرندر | **إلزامي** |
| [`skills/story-and-hook/SKILL.md`](skills/story-and-hook/SKILL.md) | الكاتب والمخرج الأول: الفكرة فى سطر، الخطّاف فى أول ثانية، البيت شيت، وقواعد الكابشن. |  | قبل أى أصل | **إلزامي** |
| [`skills/story-and-hook/references/attention-evidence.md`](skills/story-and-hook/references/attention-evidence.md) | الدراسات اللى ورا قواعد الخطّاف، كل واحدة بعلامتها، ومنها إن مفيش دليل على ميزة ذاكرة للحلقة المفتوحة. |  | وقت الاقتباس برقم عن الانتباه | اختياري |
| [`skills/story-and-hook/references/pixar-and-disney-sources.md`](skills/story-and-hook/references/pixar-and-disney-sources.md) | طريقة الاستوديوهات الكبيرة بمصادرها، ونقط كواتس اللى المسار ده بيستخدمها، وإن الـ٢٢ قاعدة مش قواعد بيكسار الرسمية. |  | لما الفيلم يبان غلط فى البنية | اختياري |
| [`skills/studio-standard/SKILL.md`](skills/studio-standard/SKILL.md) | سقف البيت: الوضوح بكلامه، الخمس معايير C1-C5، العشر قواعد غير القابلة للتفاوض، وجدول الطاقم. وعلامات المصدر/الممارسة/الفرضية. |  | أول حاجة قبل أى مهارة تانية | **إلزامي** |
| [`skills/studio-standard/references/brand-context.md`](skills/studio-standard/references/brand-context.md) | البريف الدائم، ملك studio-standard: المسارين، سقفه بكلامه، اللى بيحتفظ بيه واللى عمره ما بياخده، والصوت. |  | قبل أى سطر أو أى فريم | **إلزامي** |
| [`skills/virtue-staging/SKILL.md`](skills/virtue-staging/SKILL.md) | عرض القيمة كمنافسة بين سلوكين معدودين مش كشعار، بمصادره، والاختبار اللى بيفرّق بين قيمة قابلة للتمثيل وبوستر. |  | فكرة الفيلم قيمة مش حدث | اختياري |

## ٢. الشكل

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`build/frame_layout.py`](build/frame_layout.py) | حلّال التوزيع: أعمدة أو صفوف، ومقاسات تتظبط على العمود، وقياس التلخبط. |  | أى فيلم فيه كلام على الشاشة | **إلزامي** |
| [`skills/camera-angles/SKILL.md`](skills/camera-angles/SKILL.md) | اقرا زاوية الكاميرا من المصدر، اكتبها فى الخطة كأرقام، وارفض أى لقطة مش مطابقة. |  | قبل تخطيط اللقطة، أو لما الشكل يبقى غلط وهو أصله كاميرا | **إلزامي** |
| [`skills/character-design/SKILL.md`](skills/character-design/SKILL.md) | الطاقم: عيلة رسم واحدة، نسب تبان على الموبايل، سيلويت ووش وتعبيرات. |  | قبل تحريك أى شخصية | **إلزامي** |
| [`skills/cinematography/SKILL.md`](skills/cinematography/SKILL.md) | الكاميرا فين: ست طبقات لكل لقطة، الحجم، الزاوية، العدسة، حركة واحدة مقفولة، والثبات فى الآخر. |  | وقت كتابة اللقطات | **إلزامي** |
| [`skills/colour-and-grade/SKILL.md`](skills/colour-and-grade/SKILL.md) | خمس ألوان كأدوار، قاعدة الأكسنت، تباين النص، وتدريج لكل فصل. |  | أول الفيلم أو الفريم طينى | اختياري |
| [`skills/costume-and-wardrobe/SKILL.md`](skills/costume-and-wardrobe/SKILL.md) | مين الشخص فى لمحة: فرق سيلويت واحد لكل شخصية، علامات الدور، واستمرارية اللبس. |  | فيلم فيه شخصيات متكررة | اختياري |
| [`skills/drawing-and-colour/SKILL.md`](skills/drawing-and-colour/SKILL.md) | الفريم المرسوم: طبقات الخلفية، شريط الأرض، ميزانية ألوان الطاقم، والأحجام اللى بتتشاف على موبايل مكتوم. |  | وقت رسم أو تجهيز لقطة | **إلزامي** |
| [`skills/frame-layout/SKILL.md`](skills/frame-layout/SKILL.md) | حط العدادات والعناوين والحكم والنداء على قواعد مقاسة: نطاقات، مسافات، ومقاس يتظبط على العمود. |  | لما الخط يبقى صغير أو حاجتين يتلخبطوا | **إلزامي** |
| [`skills/lighting/SKILL.md`](skills/lighting/SKILL.md) | مفتاح واحد لكل مشهد مكتوب: الاتجاه، الارتفاع، النعومة، واللى يفضل غامق. |  | فريم فلات أو الشخصية مش منفصلة عن الخلفية | اختياري |
| [`skills/production-design/SKILL.md`](skills/production-design/SKILL.md) | العالم: الديكور كحجة للميكانيزم، استعارة واحدة، حقيقة البروب، والمقاس، وترتيب العين. |  | بعد النص وقبل لستة اللقطات | **إلزامي** |

## ٣. الحركة

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/movement-and-animation/SKILL.md`](skills/movement-and-animation/SKILL.md) | حركة جسم يقدر يعملها: من وضع لوضع، تلامس، وزن، تباطؤ، واستباق. |  | أى حاجة بتتحرك | **إلزامي** |
| [`skills/movement-and-animation/references/acting.md`](skills/movement-and-animation/references/acting.md) | طبقة التمثيل لشخصية من غير وش: الجسم بعدين العين بعدين البوق، وخط الحركة هو الأداء كله، والثبات، وإيه اللى ما ينفعش نطلبه من استيك مان. |  | لقطة بتتحرك صح بس حاسّة فاضية | اختياري |

## ٤. البناء

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`audio-library/`](audio-library/) | ٨ أصوات وبيد CC0، وaliases.json بيوصّل مسارات الإنتاج بيها عشان الكلون النضيف يرندر. |  | رندر بدون مكتبة إنتاج | اختياري |
| [`build/audio.py`](build/audio.py) | ميكسر الصوت: بيد واحد، فولى، صمت مقصود، و-١٤ LUFS. |  | فيلم فيه صوت | اختياري |
| [`build/camera.py`](build/camera.py) | موديل الكاميرا الواحد: يقرا اللقطة من الخطة ويرجّع الصفوف، ويقيس نفس الحاجات من الفريم. |  | أى فيلم له بلوك كاميرا | **إلزامي** |
| [`build/cmplib.py`](build/cmplib.py) | طاقم ومسرح مسار المقارنة: الجسم المصمت الافتراضى، والتخانة ١.٣٥، وظل التلامس، والمسرح بتلات مستويات. |  | بناء فيلم مقارنة بلوحتين | **إلزامي** |
| [`build/deconstruct.py`](build/deconstruct.py) | بيحوّل فيديو مرجعى لبروفايل مقاس: الطول، القطعات، طاقة الحركة، مكان الـpayoff، وأول فريم. |  | مصدر جديد بيدخل المكتبة | **إلزامي** |
| [`build/film1..7,10,11,12.py, build/stick1.py`](10) | ملف لكل فيلم، مكتوب على مواصفته. film7 هو المرجع لفيلم جديد. |  | بعد ما المواصفة تعدى | **إلزامي** |
| [`build/kit.py`](build/kit.py) | بروبات مشتركة للأفلام: صناديق، سير، أبواب، لمبات، عدادات. |  | فيلم محتاج جسم موجود قبل كده | اختياري |
| [`build/layout_log.py`](build/layout_log.py) | بيسجّل كل ليبل وبروب ومفصل وقت الرندر، عشان البوابة تقيس بدون OCR. |  | دايمًا مع الرندر | اختياري |
| [`build/motion.py`](build/motion.py) | الريج مبنى على قواعد الحركة: أهداف مش زوايا، أقدام مزروعة، مفتاح كل ٣ فريمات. |  | الحركة طايرة أو بتزحلق | اختياري |
| [`build/plan.py`](build/plan.py) | خطوة الخطة: بتكتب بلان الفيلم من الفكرة والخطّاف ومصدر مقاس، وبترفض مصدر المكتبة ما قاستهوش. |  | قبل المواصفة | **إلزامي** |
| [`build/spec_check.py`](build/spec_check.py) | بوابة قبل الرندر: فحص الكود والمواصفة، تزامن العداد، حدود الكابشن، والوقت الميت. |  | بعد المواصفة وقبل الرندر | **إلزامي** |
| [`build/specs/, build/plans/`](build/specs/) | مواصفة اللقطات وخطة كل فيلم، ونسخها المفحوصة اللى البوابة بتقارن بيها. |  | دايمًا قبل الرندر | **إلزامي** |
| [`build/studio.py`](build/studio.py) | محرك الفريمات: الكانفس، الألوان، الخط، IK، الأشكال، وتسجيل التليمترى. |  | كتابة فيلم أو تعديل رسم الشكل | **إلزامي** |
| [`fonts/`](fonts/) | خطوط نوتو عربى وDejaVu بتراخيصها. تشكيل العربى محتاج libraqm ومعاهم. |  | دايمًا | اختياري |
| [`skills/3d-to-ai-pipeline/SKILL.md`](skills/3d-to-ai-pipeline/SKILL.md) | تثبيت الوضعية والكاميرا والعدسة والإضاءة فى block-out قبل توليد أى كادر، وبعدها التوليد يتبع الـ block-out، وجدول صريح بإيه اللى بيشتغل على الجهاز ده. |  | لقطة بتتولّد مش بتترسم، أو الشخصية بتتغيّر بين اللقطات | اختياري |
| [`skills/render-pipeline/SKILL.md`](skills/render-pipeline/SKILL.md) | الطريق من التايم لاين للفيلم: فريمات حتمية، كابشن عربى صح، صوت، وترميز وتسليم. |  | كتابة أو إصلاح كود البناء | **إلزامي** |
| [`studio`](studio) | الأمرين اللى أى حد محتاجهم: doctor بيفحص الماكينة، demo بيرندر الفيلم المرفق ويحكم عليه. |  | أول تشغيل بعد الكلون | **إلزامي** |

## ٥. المونتاج والصوت

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/edit-and-rhythm/SKILL.md`](skills/edit-and-rhythm/SKILL.md) | المونتاج: طول اللقطة، الثبات، معنى الانتقال، شبكة الإيقاع، وحجم الخط. |  | وقت ضم اللقطات | **إلزامي** |
| [`skills/emotional-voice-storytelling/SKILL.md`](skills/emotional-voice-storytelling/SKILL.md) | حكي صوتي بمشاعر (2026-12-14): أفضل 20 حكواتي و20 كتاب حكي، خريطة قوس المشاعر لكل نبضة، توصيف مشاعر الشخصية وهى بتتكلم (حالة داخلية، جسم، نفس، سرعة، حدة، حجم، وقفات، تأكيد)، ورقة توجيه صوت، وآليات اندماج الدماغ. إلزامي في السكريبت والخطة والصوت والبوابة. |  | كل فيلم، جنب creative-script وperformance-and-emotion وsound-and-music | **إلزامي** |
| [`skills/sound-and-music/SKILL.md`](skills/sound-and-music/SKILL.md) | تلات طبقات (بيد، فولى، نقطة)، خريطة الكيو من توقيتات الحركة، والصمت كأداة، و-١٤ LUFS. |  | أى فيلم فيه صوت | اختياري |

## ٦. الحكم

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`build/density_check.py`](build/density_check.py) | بوابة الكثافة: كثافة الحواف، ألوان، الخط المضيء فى الجسم، ومقاس الشخصية مقابل الأصل. |  | قبل التغليف على كل فيلم | **إلزامي** |
| [`build/fidelity.py`](build/fidelity.py) | فحصين العين بتعملهم، بالأرقام، اتضافوا بعد ما فيلم البوابة قالت عليه CLEAN واترفض. |  | بعد رفض البوابة ماشافتهوش | اختياري |
| [`build/motion_qa.py`](build/motion_qa.py) | تدقيق الحركة: خلوص الركبة، زحلقة القدم، نوافذ الدوران، تماثل ٩٠°، وسترب فريمات لازم حد يبص عليه. |  | بعد كل رندر | **إلزامي** |
| [`build/pose_audit.py`](build/pose_audit.py) | تدقيق هندسة الريج من لوج الحركيات: ركب، حوض، رجل خلفية، خطوة، دوران. |  | وضعية شكلها غلط | اختياري |
| [`build/score.py`](build/score.py) | بيقارن الفيلم ببروفايل أصله ويطبع كارت نتيجة. |  | بعد البوابة | **إلزامي** |
| [`build/silhouette.py`](build/silhouette.py) | شكل جسم الأصل كهدف: تقاطع السيلويت بينه وبين بتاعنا فى نفس اللحظة. |  | الشكل بيبان غلط وعايز تعرف قد إيه | اختياري |
| [`build/source_baseline.py`](build/source_baseline.py) | قياس خط الأساس للمصدر من ملفه وكتابته، عشان التقييم يشتغل على أى مصدر جديد. |  | قبل تقييم فيلم مصدره مش مقاس | **إلزامي** |
| [`gate.py`](gate.py) | قاضى الفيلم: ٣١ فحص مقاس على الملف المرمّز. بيطلع REFUSED وكود فشل. |  | بعد الرندر وتدقيق الحركة | **إلزامي** |
| [`measure.py`](measure.py) | قياس مستقل للملف المرمّز، مكتوب من الأول عشان مايشاركش كود البناء. |  | لما ماتثقش فى أرقام البانى | اختياري |
| [`skills/qa-gate/SKILL.md`](skills/qa-gate/SKILL.md) | آخر بوابة قبل التسليم: بتشغّل الفحوصات المقاسة على الملف المرمّز وبترفض توقّع بوابة ما اتفحصتش. |  | قبل كل تسليم وبعد أى تعديل | **إلزامي** |
| [`skills/qa-gate/check.py`](skills/qa-gate/check.py) | بوابة الإيقاع والخطّاف بالأرقام: طاقة الفريم، أول كابشن، عدد الكابشنات. |  | عايز أرقام الإيقاع بدون البوابة الكاملة | اختياري |
| [`skills/success-factors/SKILL.md`](skills/success-factors/SKILL.md) | مية عامل بينجحوا الشورت، كل واحد قاعدة وفحص، وتقييم بالمجموعات. |  | وقت التخطيط وقبل التسليم | اختياري |
| [`skills/virality-and-algorithm/SKILL.md`](skills/virality-and-algorithm/SKILL.md) | الناقد: بيقرأ الفيلم النهائى على أنماط مقاسة من فيديوهات فوق ١٣ مليون، ويقدر يرفضه. |  | بعد البوابة الفنية وقبل التغليف | اختياري |
| [`skills/virality-and-algorithm/references/emotion-and-sharing.md`](skills/virality-and-algorithm/references/emotion-and-sharing.md) | البحث فى أسباب الانتشار بعلاماته: الإثارة العاطفية أهم من الإيجابية، وSTEPPS، وMAYA، وكلام يوتيوب نفسه. |  | وقت الحكم على فكرة الفيلم | اختياري |
| [`tests/test_length_band.py`](tests/test_length_band.py) | اختبار حدود الطول لكل لين، نجاح وفشل، واتفاق spec_check مع gate. |  | بعد أى تغيير فى حدود لين | **إلزامي** |

## ٧. بعد الفيلم

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`skills/marketing-and-distribution/SKILL.md`](skills/marketing-and-distribution/SKILL.md) | التغليف: العنوان، فريم الثمبنيل، الوصف، الهاشتاج. كل قاعدة مستندة على تيرداون بالـid. |  | بعد المونتاج وقبل أى رفع | **إلزامي** |
| [`skills/titan-business-growth/SKILL.md`](skills/titan-business-growth/SKILL.md) | بريف بيزنس بيتحوّل لخطة تسويق وخطة فيلم: سوق، عرض، سعر، اعتراضات، سرد، خطّافات، صفحة هبوط. |  | بيزنس محتاج تمركز وعروض مسعّرة | اختياري |
| [`skills/titan-business-growth/film_handoff.py`](skills/titan-business-growth/film_handoff.py) | الملف الوحيد فى المهارة اللى يعرف إن فيه خط أفلام: بيحوّل الخطة لبريف فيلم. |  | خطة تسويق لازم تغذّى فيلم | اختياري |
| [`skills/titan-business-growth/generate.py`](skills/titan-business-growth/generate.py) | بيولّد خطة التسويق من البريف، والـCI بيشغّله بـ--check عشان أى انحراف يفشّل البيلد. |  | البريف اتغيّر | اختياري |
| [`workflows/shorts-systems-2026/SKILL.md`](workflows/shorts-systems-2026/SKILL.md) | اللى بيحصل للشورت بعد الرندر: ست أنظمة، كل واحدة متوسمة إما مؤكدة بمصدر أو كلام بتاعنا، وتلات موديولات مرفوضة فى الآخر. |  | وقت تخطيط التوزيع | اختياري |

## الطاقم والخط

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`agents/README.md + agents/<role>/`](agents/README.md) | الطاقم: ٣٨ دور فى ١٣ قسم، لكل دور PROMPT.md وSKILL.md وفحص. دور بلا فحص مش دور. |  | فيلم كبير يتقسم، أو عايز تعرف مين مسؤول عن إيه | **إلزامي** |
| [`agents/animation-director/SKILL.md`](agents/animation-director/SKILL.md) | Own motion as a system: which carrier moves, from which frame, with what easing, and what keeps moving after the hero stops. |  |  | اختياري |
| [`agents/animator-2d/SKILL.md`](agents/animator-2d/SKILL.md) | Make the body correct: pose to pose, contacts, IK, weight. The figure must stand on the ground it is drawn on. |  |  | اختياري |
| [`agents/animator-3d-motion/SKILL.md`](agents/animator-3d-motion/SKILL.md) | Move solids: rotation, weight, contact. A rolling prop must read as turning in every window, not only at the start. |  |  | اختياري |
| [`agents/assistant-editor/SKILL.md`](agents/assistant-editor/SKILL.md) | Keep the record: names, versions, hashes and the registry that lets a verdict be tied to an artefact months later. |  |  | اختياري |
| [`agents/colorist/SKILL.md`](agents/colorist/SKILL.md) | Own colour: the palette, what each colour means, and the grade that keeps every shot in one film. |  |  | اختياري |
| [`agents/colour-pipeline/SKILL.md`](agents/colour-pipeline/SKILL.md) | Make the colour survive the encode: spaces, matrices, tags, and the numbers ffprobe reports on the delivered file. |  |  | اختياري |
| [`agents/composer/SKILL.md`](agents/composer/SKILL.md) | Write or select the music: mood, length, stems, and a version that ducks under the verdict line. |  |  | اختياري |
| [`agents/compositor/SKILL.md`](agents/compositor/SKILL.md) | Assemble the frame: layer order, alpha, grade, and the composited result the audience actually sees. |  |  | اختياري |
| [`agents/development-producer/SKILL.md`](agents/development-producer/SKILL.md) | Turn one line of intent into a film plan the studio can render, anchored to a source that has already been measured. You choose the subject, the angle and the promise; you never write the film. |  |  | اختياري |
| [`agents/director/SKILL.md`](agents/director/SKILL.md) | Own the shot. Decide what is on screen at 0.0s, where every figure stands, what is already moving, and where the turn lands. The spec is your document. |  |  | اختياري |
| [`agents/dit/SKILL.md`](agents/dit/SKILL.md) | Own the file. The thing that was gated must be the thing that ships: correct encode, correct size, reproducible render, checksum on record. |  |  | اختياري |
| [`agents/dp/SKILL.md`](agents/dp/SKILL.md) | Own the frame: layout, ground line, safe margins, and whether the subject separates from the stage. The viewer must find the figure before they read a word. |  |  | اختياري |
| [`agents/editor/SKILL.md`](agents/editor/SKILL.md) | Own the cut: where shots change, how long they hold, and whether the film breathes or dies between two frames. |  |  | اختياري |
| [`agents/first-ac/SKILL.md`](agents/first-ac/SKILL.md) | Keep the subject readable at phone size: scale, separation and focus. In a code-rendered film this is the figure's size on frame and its contrast against the set. |  |  | اختياري |
| [`agents/first-ad/SKILL.md`](agents/first-ad/SKILL.md) | Own the order of work and the day's slate. Three films a day on Closa means three slots that each finish with a gate verdict, not three films in progress. |  |  | اختياري |
| [`agents/gaffer/SKILL.md`](agents/gaffer/SKILL.md) | Decide what is lit, from where, and how much. Protect the text: when a verdict enters over a lamp, the lamp dims. |  |  | اختياري |
| [`agents/key-art-designer/SKILL.md`](agents/key-art-designer/SKILL.md) | Own the frame that sells the film: the poster frame and the thumbnail, legible at 120 pixels wide. |  |  | اختياري |
| [`agents/lighting-render/SKILL.md`](agents/lighting-render/SKILL.md) | Turn geometry into frames: lights, shadows, render order, determinism. The same script must give the same pixels twice. |  |  | اختياري |
| [`agents/line-producer/SKILL.md`](agents/line-producer/SKILL.md) | Own the cost and the clock: what a film takes to render and gate, and whether three a day is a measurement or a wish. |  |  | اختياري |
| [`agents/location-recordist/SKILL.md`](agents/location-recordist/SKILL.md) | Capture real sound when a film needs it: dialogue, room tone, the take log. In this studio most films are silent by decision, so this role is mostly dormant - and says so instead of pretending. |  |  | اختياري |
| [`agents/marketing-manager/SKILL.md`](agents/marketing-manager/SKILL.md) | Own how the film arrives: the title, the promise, the posting slot and the packaging. A strong film with a dead title is a wasted render. |  |  | اختياري |
| [`agents/mixer/SKILL.md`](agents/mixer/SKILL.md) | Deliver the mix: -14 LUFS integrated, true peak -1.0 dBTP, no clipping, and a balance that survives a phone speaker. |  |  | اختياري |
| [`agents/modeller/SKILL.md`](agents/modeller/SKILL.md) | Build the objects: figures, props, the set's solids. Clean geometry that the rig, the light and the roll can use. |  |  | اختياري |
| [`agents/motion-graphics/SKILL.md`](agents/motion-graphics/SKILL.md) | Typeset the film: captions, labels, counters. Readable at phone size, clear of the platform's UI, in step with the picture. |  |  | اختياري |
| [`agents/music-supervisor/SKILL.md`](agents/music-supervisor/SKILL.md) | Own rights and provenance for every sound in the film: what it is, where it came from, and what it may be used for. |  |  | اختياري |
| [`agents/producer/SKILL.md`](agents/producer/SKILL.md) | Own the decision to make the film: scope, slate, budget and the yes or no. Nothing renders without a plan you approved. |  |  | اختياري |
| [`agents/production-coordinator/SKILL.md`](agents/production-coordinator/SKILL.md) | Make the room ready: fonts, audio library, ffmpeg, disk, the machine. A slot is lost to a missing dependency, never to a missing idea. |  |  | اختياري |
| [`agents/production-designer/SKILL.md`](agents/production-designer/SKILL.md) | Build the world of the film: the set, the props, the depth, and where the eye lands. You own how much is on the frame, which is the number the gate now measures. |  |  | اختياري |
| [`agents/roto-matchmove/SKILL.md`](agents/roto-matchmove/SKILL.md) | Separate figure from set: masks, mattes and the tracking that keeps an element locked to its place. |  |  | اختياري |
| [`agents/screenwriter/SKILL.md`](agents/screenwriter/SKILL.md) | Write the film's words: the caption script and every on-screen line, in spoken Egyptian Arabic, so a stranger scrolling muted understands the conflict before one second passes. |  |  | اختياري |
| [`agents/set-builder/SKILL.md`](agents/set-builder/SKILL.md) | Build it in geometry: ground line, walls, props, clearance. Every element sits where it can be seen and collides with nothing. |  |  | اختياري |
| [`agents/social-content-maker/SKILL.md`](agents/social-content-maker/SKILL.md) | Turn one film into the posts around it: the description that earns a comment, the tags in both languages, the cut for each platform. |  |  | اختياري |
| [`agents/sound-designer/SKILL.md`](agents/sound-designer/SKILL.md) | Build the film's sound world: a bed, foley on every visible action, and silence where silence is the point. |  |  | اختياري |
| [`agents/storyboard-previz/SKILL.md`](agents/storyboard-previz/SKILL.md) | Show the film before it exists. Turn the spec into a strip of frames the director can reject in a minute instead of after a render. |  |  | اختياري |
| [`agents/texture-shader/SKILL.md`](agents/texture-shader/SKILL.md) | Give surfaces their material: strata, grain, wear, and the asymmetry that makes a turn visible. |  |  | اختياري |
| [`agents/treatment-writer/SKILL.md`](agents/treatment-writer/SKILL.md) | Write the client-facing treatment: the promise, the structure in five beats, the visual references, and what the viewer sees at second zero. It is a sales document that must not sell more than the studio can deliver. |  |  | اختياري |
| [`agents/vfx-supervisor/SKILL.md`](agents/vfx-supervisor/SKILL.md) | Own what changes state: morphs, transitions, the end card, and the rule that every picture change is heard. |  |  | اختياري |
| [`agents/wardrobe-makeup/SKILL.md`](agents/wardrobe-makeup/SKILL.md) | Decide what each character wears and what it says before they speak: one drawing family, a colour budget, a silhouette that survives a muted phone. |  |  | اختياري |
| [`skills/agent-design/SKILL.md`](skills/agent-design/SKILL.md) | ترتيب الشغل وعقود التسليم: أصل واحد، مالك واحد، فورمات واحد، وفحص عند كل وصلة. |  | تجهيز خط أو سلسلة | اختياري |
| [`workflows/counter-comparison-30m/WORKFLOW.md`](workflows/counter-comparison-30m/WORKFLOW.md) | وصفة مسار واحد: تصوير بصوت، الريج، حدود الركبة بالبكسل، وشكل مقارنة العداد. |  | البناء فى مسار مقارنة العداد | اختياري |
| [`workflows/studio-pipeline/GATES.md`](workflows/studio-pipeline/GATES.md) | التسع بوابات التنفيذية G0-G8: كل واحدة بتقيس إيه، مالكها، أمرها، وشرط عدّها. |  | عايز أمر البوابة | **إلزامي** |
| [`workflows/studio-pipeline/PIPELINE.md, pipeline.json`](workflows/studio-pipeline/PIPELINE.md) | خط الإنتاج: ١٤ مرحلة، ٣ أفلام يوميًا الساعة ١٢ و٤ و٨ القاهرة، ومالك واحد لكل مرحلة. |  | تشغيل الاستوديو كاستوديو مش فيلم واحد | **إلزامي** |
| [`workflows/studio-pipeline/check_pipeline.py`](workflows/studio-pipeline/check_pipeline.py) | فحوصات الخط نفسها: الخطة، التغليف، وجدول اليوم. |  | تشغيل الخط | **إلزامي** |

## السجلات والمكتبة

| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |
| --- | --- | --- | --- | --- |
| [`PACKAGE-CONTENTS.md`](PACKAGE-CONTENTS.md) | لقطة لمحتوى الباكدج يوم ١١ ديسمبر ١٧:٠٨. محفوظة كسجل تسليم مش كوصف للريبو. |  | محتاج تعرف اللى اتشحن يومها | مهجور |
| [`UNVERIFIED.md`](UNVERIFIED.md) | سجل الادعاءات اللى الاستوديو بيقولها ومفيش مصدر بيحسمها: الادعاء، والملف اللى فيه، وإيه اللى هيحسمه. |  | قبل ما نقول أى رقم عن المشاهدين أو الاستمرار | **إلزامي** |
| [`build/make_stats.py`](build/make_stats.py) | المكان الوحيد اللى الأرقام المنشورة بتيجى منه: بيكتب stats.json وبلوك الـREADME، و--check بيفشّل الـCI عند أى انحراف. |  | أى حاجة غيّرت عدد | **إلزامي** |
| [`check_package.py`](check_package.py) | بيتأكد إن الباكدج يقدر يعيد إنتاج حكمه: كل import وكل ملف البوابة بتحمّله موجود جواه. |  | قبل شحن الريبو كباكدج | اختياري |
| [`docs/infographic.svg/.png/.gif, docs/infographic-narrow.svg, docs/infographic-labels.md`](docs/infographic.svg/.png/.gif) | صورة واحدة للسبع مراحل والحادية والعشرين مهارة، مع سجل بيسمّى الملف اللى يثبت كل نص. |  | عايز الشكل كله فى نظرة | اختياري |
| [`docs/motion-graphics-style-clone/SKILL.md`](docs/motion-graphics-style-clone/SKILL.md) | Motion-Graphics Style Clone — reverse-engineer any reference vertical video (9:16, 20-90s) frame-by-frame into a reusable style package (forensic report, HEX palette, typography, numeric motion language with easing/stagger/overshoot,… |  |  | اختياري |
| [`docs/skills/abdo-builds-things/agent-qc-before-delivery/SKILL.md`](docs/skills/abdo-builds-things/agent-qc-before-delivery/SKILL.md) | Agent QC Before Delivery — الوكيل يراجع نفسه قبل ما يعرض |  |  | اختياري |
| [`docs/skills/abdo-builds-things/ai-editing-chatcut/SKILL.md`](docs/skills/abdo-builds-things/ai-editing-chatcut/SKILL.md) | AI Editing — مونتاج بالمحادثة من غير ما تتعلم مونتاج |  |  | اختياري |
| [`docs/skills/abdo-builds-things/code-cartoon-channel/SKILL.md`](docs/skills/abdo-builds-things/code-cartoon-channel/SKILL.md) | Code Cartoon Channel — كرتون بالكود من غير رسم يدوي |  |  | اختياري |
| [`docs/skills/abdo-builds-things/content-money-math/SKILL.md`](docs/skills/abdo-builds-things/content-money-math/SKILL.md) | Content Money Math — حسبتها بعد الاشتراك ووقتك؟ |  |  | اختياري |
| [`docs/skills/abdo-builds-things/design-system-from-reference/SKILL.md`](docs/skills/abdo-builds-things/design-system-from-reference/SKILL.md) | Design System From Reference — صورة واحدة تطلع هوية كاملة |  |  | اختياري |
| [`docs/skills/abdo-builds-things/shorts-proof-of-work/SKILL.md`](docs/skills/abdo-builds-things/shorts-proof-of-work/SKILL.md) | Shorts Proof of Work — شورتس تثبت الشغل وتبيع |  |  | اختياري |
| [`index.html, site/stats.json, workflows/shorts-systems-2026/index.html, docs/architecture.gif, docs/film-preview.gif, docs/landing-page.png`](index.html) | موقع الـPages: صفحة الهبوط فى الروت، صفحة الأنظمة جانب الوركفلو، والأرقام اللى الـCI بيولّدها. |  | بتنشر الريبو مش فيلم | اختياري |
| [`profiles/`](profiles/) | بروفايل مقاس لكل مصدر: الطول، القطعات، الحركة، الـpayoff، التخطيط. |  | فيلم مبنى على المصدر ده | **إلزامي** |
| [`ref/`](ref/) | فريمات المرجع والتيرداون المكتوب، وشيتات المقارنة بين الأصل وبتاعنا. |  | عايز تشوف القياس اتصوّر على إيه | اختياري |
| [`skills/31-file-level-audit-upgrades/SKILL.md`](skills/31-file-level-audit-upgrades/SKILL.md) | Upgrades from file-level audit of 713 video-skill repos (42,038 skill/pipeline/QC files read) — texture/lighting, sound mix/master, acting, approval + cold-audience tests, publishing package, scene types, rights ledger, derivatives. QC… |  |  | اختياري |
| [`skills/CHANGELOG.md`](skills/CHANGELOG.md) | اللى اتغيّر فى المكتبة نسخة بنسخة، بالأرقام. |  | بعد أى تغيير وقبل ما تثق فى رقم | **إلزامي** |
| [`skills/MANIFEST.md + skills/build_manifest.py`](skills/MANIFEST.md) | هوية المكتبة: هاش لكل ملف وديجست واحد البوابة بتستشهد بيه. |  | بعد أى تعديل جوه skills/ | **إلزامي** |
| [`skills/MERGE-2026-12-11.md`](skills/MERGE-2026-12-11.md) | سجل دمج باك ٤٣ تخصص فى المكتبة، وليه النتيجة صفر مهارات جديدة. |  | حد اقترح استيراد باك مهارات تانى | اختياري |
| [`skills/abdulrhman-cinematic-system/SKILL.md`](skills/abdulrhman-cinematic-system/SKILL.md) | AbdUlrh Man Cinematic System — نظام عبدالرحمن صلاح السينمائي. Umbrella skill from AbdUlrh Man / عبدالرحمن صلاح (@abdullrhmaaan Facebook 403K; @abdullrh_man IG 1.21M/TikTok 1.8M/138 videos; YouTube @abdullrhmansalah-5722 ~873K — identity… |  |  | اختياري |
| [`skills/accessibility-provenance-incremental/SKILL.md`](skills/accessibility-provenance-incremental/SKILL.md) |  |  |  | اختياري |
| [`skills/agent-storyboard-gate/SKILL.md`](skills/agent-storyboard-gate/SKILL.md) | Storyboard-as-contract gate before any render or Flow spend - one shot table binding VO line, visual, camera, sound, duration and acceptance state per shot; script/preview approval, contact-sheet self-check, cover workbench,… |  |  | اختياري |
| [`skills/animated-story-studio/SKILL.md`](skills/animated-story-studio/SKILL.md) | Money Degree Animated Story Studio: makes viral flat cel caricature cartoon true-story Shorts in one Claude chat with Higgsfield only (Nano Banana 3 + HappyWan), narrator only, 4 stops from idea to finished edited Short. Any length 30-120… |  |  | اختياري |
| [`skills/anime-dance-route/SKILL.md`](skills/anime-dance-route/SKILL.md) | Anime dance Shorts production route - original character sheet lock, greenscreen/transparent dance generation or code-built beat stage, beat-grid choreography with a clean loop point, lyric/word captions in safe zones, fingerprint… |  |  | اختياري |
| [`skills/arabic-ai-voice-pronunciation/SKILL.md`](skills/arabic-ai-voice-pronunciation/SKILL.md) | Arabic AI Voice Pronunciation — النطق العربي الصح من غير تكلّف |  |  | اختياري |
| [`skills/arabic-video-typography/SKILL.md`](skills/arabic-video-typography/SKILL.md) | Arabic Video Typography — الكتابة العربية على الفيديو |  |  | اختياري |
| [`skills/art-direction/GAP-STUDY.md`](skills/art-direction/GAP-STUDY.md) | الإجابة المقاسة على سؤال ليه الأصل أحلى: ٣ توقيتات لكل فيلم، و٨ حاجات الأصل بيعملها وإحنا لأ. |  | عايز تعرف الرقم جايى منين | اختياري |
| [`skills/attention-and-curiosity/SKILL.md`](skills/attention-and-curiosity/SKILL.md) | Why a stranger stops, stays, and finishes a stickman Short: the science of curiosity (information gap), attention mechanics, Frame 0 / first-1.5s hook construction, mid-film re-hooks, open loops, pattern interrupts, payoff timing and loop… |  |  | اختياري |
| [`skills/audience-persona-per-video/SKILL.md`](skills/audience-persona-per-video/SKILL.md) | Audience Persona Per Video — برسونا لكل فيديو |  |  | اختياري |
| [`skills/beat-sync-editing/SKILL.md`](skills/beat-sync-editing/SKILL.md) | Beat-grid editing for Shorts, ads, lyric and dance videos - analyse beat/energy/onsets, lock cuts to onsets, place function-first SFX on the exact spoken word, run beat-synced lyric captions inside safe zones, match music/voice/font to… |  |  | اختياري |
| [`skills/claude-content-team-14/SKILL.md`](skills/claude-content-team-14/SKILL.md) | Claude Content Team 14 — فريق محتوى كلود، متتحقق ومدموج بأسلوب معاذ |  |  | اختياري |
| [`skills/closa-animation-only/SKILL.md`](skills/closa-animation-only/SKILL.md) | Closa Animation-Only — كل فيديوهات Closa Studio أنيميشن |  |  | اختياري |
| [`skills/closa-layers-character-motion/SKILL.md`](skills/closa-layers-character-motion/SKILL.md) | Closa Layers & Character Motion — الليرز وحركة الشخصيات ببصمة Closa |  |  | اختياري |
| [`skills/dub-localize-en-ar/SKILL.md`](skills/dub-localize-en-ar/SKILL.md) | EN to AR and AR to EN dubbing/localisation stage for owned films, ads and explainers - transcribe, translate for meaning and emotion not word order, spoken_text pronunciation layer, natural adopted voice, re-cut picture to measured dubbed… |  |  | اختياري |
| [`skills/egyptian-golden-announcer-voice/SKILL.md`](skills/egyptian-golden-announcer-voice/SKILL.md) | Egyptian Golden Announcer Voice — صوت المعلّق الذهبي المصري |  |  | اختياري |
| [`skills/film-style-library-99/SKILL.md`](skills/film-style-library-99/SKILL.md) | Pick one of 99 code-made film styles (15 categories, indexed from Lemo-Opuscar) at film-plan / ad-directing stage, then direct it with our hook, fingerprint and QC rules. Load before choosing a look for any film, Short, documentary or ad. |  |  | اختياري |
| [`skills/fine-arts-character-drawing/SKILL.md`](skills/fine-arts-character-drawing/SKILL.md) | رسم شخصيات بمستوى فنون جميلة — Fine Arts Character Drawing. Construction/anatomy, appeal, light/color, character sheets, AI-art production route, beauty rubric and QC gates for film/explainer characters. Mandatory whenever a film needs… |  |  | اختياري |
| [`skills/flow-automation-guardrails/SKILL.md`](skills/flow-automation-guardrails/SKILL.md) | Guardrails for automating Google Flow (Veo/Omni/Nano Banana) generation from an agent - ToS and credit audit before any automation, account/credit ledger, still-first and preview approval before credit spend, reference-image and… |  |  | اختياري |
| [`skills/hook-taxonomy-mandatory/SKILL.md`](skills/hook-taxonomy-mandatory/SKILL.md) | Hook Taxonomy Mandatory — الهوك إجباري في كل فيديو |  |  | اختياري |
| [`skills/incomplete-list-open-loop/SKILL.md`](skills/incomplete-list-open-loop/SKILL.md) | Incomplete-List Open Loop — الجدول الناقص |  |  | اختياري |
| [`skills/kienobi-content-system/SKILL.md`](skills/kienobi-content-system/SKILL.md) | Kienobi Content System — نظام كينوبي كامل. Umbrella skill distilled from Kien Nguyen @kienobifilms (claimed 1,288 Instagram posts; 61 distinct items catalogued/studied 2026-12-26, see study ledger): outlier research (5x rule, small… |  |  | اختياري |
| [`skills/legendary-viral-shorts/SKILL.md`](skills/legendary-viral-shorts/SKILL.md) | sub-skills into the stickman system "علشان تطلع افضل فيديوهات ممكنة |  |  | اختياري |
| [`skills/mounayri-content-engine/SKILL.md`](skills/mounayri-content-engine/SKILL.md) | Mounayri Content Engine — محرك محتوى عمر المنيري |  |  | اختياري |
| [`skills/narration-measured-cuts/SKILL.md`](skills/narration-measured-cuts/SKILL.md) | Narration discipline for documentary, recap, explainer and story Shorts - watch timestamped frame contact-sheets before writing, narration never repeats picture or dialogue, 10-25s narration blocks against 5-15s original-audio peaks,… |  |  | اختياري |
| [`skills/own-asset-clipper/SKILL.md`](skills/own-asset-clipper/SKILL.md) | Clip Moaaz's OWN long assets (Rih film, documentaries, explainers, long ads, podcasts he owns) into standalone Shorts - local transcription with word timestamps, five-dimension segment scoring, human approval table, boundary snapping to… |  |  | اختياري |
| [`skills/pairwise-qa-gate/SKILL.md`](skills/pairwise-qa-gate/SKILL.md) | Calibrated pairwise QA for films, thumbnails, hooks and ad variants - absolute scores are unreliable, so candidates win only by beating the incumbent in A/B judging with swapped positions, max three visibly-better iterations, real evidence… |  |  | اختياري |
| [`skills/platform-text-safe-zones/SKILL.md`](skills/platform-text-safe-zones/SKILL.md) | Platform Text Safe Zones — أماكن الكلام على الفيديو |  |  | اختياري |
| [`skills/presentation-opening-video/SKILL.md`](skills/presentation-opening-video/SKILL.md) | Presentation Opening for Video — الدخلة الجامدة (أول ثانيتين) |  |  | اختياري |
| [`skills/raw-to-edited-layers/SKILL.md`](skills/raw-to-edited-layers/SKILL.md) | Raw-to-Edited Layers — طبقات من الخام للممنتج. Five-layer edit gate (Raw story → Captions → Zoom/pattern interrupts → Graphics → BGM&SFX) with measurable pass/fail per layer, raw-vs-edited before/after proof strip, and one-variable 24/48h… |  |  | اختياري |
| [`skills/references/README.md`](skills/references/README.md) | إشارة مش مكتبة: جدول ببيّن كل ملف مرجعى مشترك مكانه فين دلوقتى، ومالك واحد لكل قاعدة. |  | فاكر اسم ملف مرجعى ومش فاكر مين مالكه | اختياري |
| [`skills/retention-by-action/SKILL.md`](skills/retention-by-action/SKILL.md) | Retention by Action — الاحتفاظ بالفعل |  |  | اختياري |
| [`skills/roblox-story-system/SKILL.md`](skills/roblox-story-system/SKILL.md) | Roblox Story System — قناة وقصص بلوكي ثلاثية الأبعاد |  |  | اختياري |
| [`skills/rules.json + gate_rules.src.json + build_rules.py`](skills/rules.json) | القواعد المقروءة للآلة: الحدود المكتوبة بسببها، وكل درس متحوّل من ملفات المهارات. |  | بعد إضافة حد أو درس | **إلزامي** |
| [`skills/shared-video-craft/SKILL.md`](skills/shared-video-craft/SKILL.md) | Shared Video Craft — سكيلز مشتركة لكل ريبو الفيديو |  |  | اختياري |
| [`skills/shorts-stuck-diagnosis/SKILL.md`](skills/shorts-stuck-diagnosis/SKILL.md) | Shorts Stuck Diagnosis — ليه وقف عند 1K؟ |  |  | اختياري |
| [`skills/symptom-cause-fix-diagnostics/SKILL.md`](skills/symptom-cause-fix-diagnostics/SKILL.md) | Symptom → Cause → Fix — تشخيص العرض والسبب والإصلاح |  |  | اختياري |
| [`skills/trend-idea-mining/SKILL.md`](skills/trend-idea-mining/SKILL.md) | Trend Idea Mining — تعدين أفكار الترند قبل السكربت |  |  | اختياري |
| [`skills/viral-probability-gate/SKILL.md`](skills/viral-probability-gate/SKILL.md) | Viral Probability Gate — بوابة احتمال الفيرال قبل النشر |  |  | اختياري |
| [`skills/viral-stickman-shorts/SKILL.md`](skills/viral-stickman-shorts/SKILL.md) | Money Degree Viral Stickman Shorts. A content machine for viral "why/how" stickman Shorts (hand-drawn cartoon characters in a bright 3D video-game world). It finds fresh true stories in the proven viral shape, writes the script, locks the… |  |  | اختياري |
| [`skills/visual-opening-moves/SKILL.md`](skills/visual-opening-moves/SKILL.md) | Visual Opening Moves — افتتاحيات بصرية توقف الإصبع. Four Frame-0 physical opening moves (Hand Reveal, Turn Around, Floor Shot, Prop in Motion) with per-move timing, eye-line/safe-zone specs, format adaptations (silent stickman, dialogue… |  |  | اختياري |
| [`skills/wonder-question-faith-close/SKILL.md`](skills/wonder-question-faith-close/SKILL.md) | Wonder Question → Faith Close — سؤال الدهشة والختمة الإيمانية |  |  | اختياري |
| [`skills/youtube-agent-11/SKILL.md`](skills/youtube-agent-11/SKILL.md) | YouTube Agent 11 — 11 سكيل يوتيوب، متذاكرة ومتركبة بأسلوب معاذ |  |  | اختياري |
| [`teardowns/INDEX.md, teardowns/PROCESS.md`](teardowns/INDEX.md) | كل فيديو مرجعى اتشرّح: الـid، المشاهدات وقت القراءة، الطول، والمهارات اللى اتغيرت. |  | مصدر جديد بيدخل المكتبة | **إلزامي** |

## التقاطعات ومين بيكسب

| المدخل | بيتقاطع مع | مين بيكسب | ليه |
| --- | --- | --- | --- |
| `skills/creative-script/SKILL.md` | story-and-hook | creative-script للفكرة وصياغتها، وstory-and-hook للبنية والتوقيت | الاتنين بيوصفوا الفكرة فى سطر؛ creative-script شايلة قانون المصدر اللى الخطة والبوابة بيفرضوه، وstory-and-hook شايلة الإيقاع والبيتات. |
| `skills/studio-standard/SKILL.md` | workflows/studio-pipeline/GATES.md | كل واحد بيملك ليسته: studio-standard للسقف (C1-C5)، وGATES.md لللى بيتنفّذ (G0-G8) | كانوا بيتشاركوا حروف G، والـG4 كان يعنى الحرفة فى ملف وتدقيق الحركة فى التانى. studio-standard بقى بيرقّم معاييره C1-C5 وبيقولها، فالحرف بقى معناه واحد. |
| `skills/camera-angles/SKILL.md` | skills/cinematography/SKILL.md | cinematography chooses the angle and the move; camera-angles reads the source's angle, writes it as numbers and holds the render to them | a shot can be well chosen and still be drawn from the wrong side, which is what happened to film10 for three runs |
| `skills/frame-layout/SKILL.md` | skills/drawing-and-colour/SKILL.md | drawing-and-colour owns the faces and the mass; frame-layout owns where words sit and how big they get | type scale and body weight were being traded against each other with no rule to arbitrate |

## ثغرات معروفة

اللى الخريطة لقيته غلط، واللى حصل فيه. `مفتوحة` يعنى لسه غلط فى الريبو.

| # | الثغرة | الحالة |
| --- | --- | --- |
| 1 | نظامين ترقيم للبوابات كانوا بيتشاركوا حروف G: الـG4 فى studio-standard كان الحرفة، وفى GATES.md تدقيق الحركة. اتصلحت يوم ١١ ديسمبر: studio-standard بقى بيرقّم معاييره C1-C5 وبيقول إن بوابات الخط ليستة تانية. الحرف بقى معناه واحد. | اتقفلت |
| 2 | README بيقول سبع مراحل (وقائمته المرقّمة ثمانية لأنها بتفصل كتابة المواصفة عن فحصها)، وPIPELINE.md بيقول أربعتاشر، والصورة بترسم سبع. السبع هى مراحل الرندر، والأربعتاشر بتحيطها بالطاقم والتغليف. | مفتوحة |
| 3 | ستاشر ملف مرجعى كانوا مكررين بنفس البايتات بين skills/references/ والمهارة المالكة. اتقرر يوم ١١ ديسمبر: المهارة المالكة تحتفظ بالملف، وskills/references/ بقى جدول إشارة، والملفين اللى كانوا بنفس الاسم motion-escalation.md وفيهم محتوى مختلف بقوا dead-air.md وmotion-levers.md. | اتقفلت |
| 4 | skills/ar-ai-tells.md وskills/brand-context.md كانوا نسخ أقدم وأقصر من ملفات كاملة جوه مهاراتها، وحوالى أربعين ملف بيشاوروا عليهم. بقوا إشارة للملف الأصلى مباشرة. الأربعين إشارة لسه بتمر على إشارة، وده شكلى مش وظيفى. | اتقفلت |
| 5 | تلات مهارات بيشاوروا على mindframe/SALES_LANE.md وRETRO_LOG.md. مفيش مجلد اسمه mindframe فى الريبو. الأرقام والسجل مش موجودين هنا. | مفتوحة |
| 6 | PROCESS.md والـCHANGELOG بيوصفوا أدوات التصوير جوه teardowns/. الريبو مفيهوش أى .js أو .sh هناك، فحد جديد مايقدرش ياخد كابتشر من كلون. | مفتوحة |
| 7 | أول سطر فى teardowns/INDEX.md كان بيشاور على ref/TEARDOWN.md اللى عمره ما كان موجود. السطر بقى بيسمّى اللى موجود فعلًا: وركفلو مسار المقارنة والبروفايل. | اتقفلت |
| 8 | أربع مسارات فى تلات برومبتات كانت بتحمّل skills/ar-ai-tells/SKILL.md وskills/brand-context/SKILL.md، وهما ملفات مرجعية مش مهارات. بقوا بيشاوروا على المسار الصح. | اتقفلت |
| 9 | ملفات الإنفوجرافيك بتقول إنها متولّدة من سكربت بيرسم الصورة. السكربت مش فى الريبو، فالصورة مش قابلة لإعادة التوليد من كلون. | مفتوحة |
| 10 | أفلام ١-٦ بتكتب فى /downloads/studio/out بره الريبو. film7 بيكتب جوه الريبو وهو المرجع لفيلم جديد. | مفتوحة |
| 11 | فيه خطة film9 من غير build/film9.py، ومفيش film8 خالص. خطة بلا بناء فيلم مش مكتمل. | مفتوحة |
| 12 | المكتبة ٢١ مهارة. MANIFEST بيعد ٢٢ صف لأنه بيحسب references/ صف. سجل الإنفوجرافيك بيشرح الفرق. | مفتوحة |
| 13 | مفيش ملف LICENSE فى الروت، فكل الحقوق محفوظة افتراضيًا. LICENCES.md بيقول الترخيص بيتظبط. | مفتوحة |

## الملف ده بيفضل صح إزاى

المصدر هو `INDEX.json`. و`python3 docs/build_index.py` بيولّد الخريطتين، و`--check` بيفشل لو واحدة منهم على الديسك اتختلفت عن الـJSON. أى مهارة أو وركفلو أو سكربت جديد مش فى الـJSON يبقى مش موجود هنا، فضيفه فى نفس الكوميت.
