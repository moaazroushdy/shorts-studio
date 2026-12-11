# Egyptian Arabic AI-Tell Blacklist (Scan Every Script & Title)

Reject and rewrite any line matching these synthetic LLM patterns before rendering:

1. **Contrastive crutch ("It's not X, it's Y"):**
   - Banned: `مش مجرد ... بل ...` / `الموضوع مش X، الموضوع Y` / `الفكرة مش في X لكن في Y` / `مش X، لأ ده Y` (use concrete visible action instead of symmetrical slogans).
2. **Rule-of-three padding:**
   - Banned: `بلا X، بلا Y، بلا Z` / `من غير تعب، من غير وقت، من غير مجهود` / three adjectives stacked at the end of a sentence.
3. **Stock explainer openers:**
   - Banned: `هل تساءلت يوماً` / `في عالم اليوم السريع` / `السر الذي لا يخبرك به أحد` / `دعني أخبرك` / `في هذا الفيديو سنتعلم`.
4. **Translated corporate buzzwords:**
   - Banned: `رحلة النجاح`, `تحقيق الأهداف`, `تعزيز الإنتاجية`, `الذكاء العاطفي`, `نقلة نوعية`, `بكل بساطة` (unless spoken naturally in character).
5. **Unverified fake urgency / stats:**
   - Banned: `99% من الناس لا يعرفون` without a verified teardown source. Replace with `[NEED: source]` or cut.