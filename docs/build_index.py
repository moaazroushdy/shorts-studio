#!/usr/bin/env python3
"""build_index.py - render INDEX.md and INDEX.ar.md from INDEX.json.

    python3 docs/build_index.py            # write both files
    python3 docs/build_index.py --check    # fail if either file on disk differs

INDEX.json is the source of truth: one entry per skill, workflow, script and doc, with
what it does, its inputs, its outputs, when to use it and when not, whether it is
mandatory, the file that owns it, and who wins where two of them overlap. The two
markdown maps are generated. Editing them by hand is how a map starts lying.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "skills"))
import library_roots

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "INDEX.json")
EN = os.path.join(ROOT, "INDEX.md")
AR = os.path.join(ROOT, "INDEX.ar.md")

STATUS_EN = {"mandatory": "**mandatory**", "optional": "optional", "deprecated": "deprecated"}
STATUS_AR = {"mandatory": "**إلزامي**", "optional": "اختياري", "deprecated": "مهجور"}


def load():
    with open(SRC, encoding="utf-8") as fh:
        return json.load(fh)


ARABIC = re.compile(r"[\u0600-\u06FF]")
SPLIT = re.compile(r"\s*[,+]\s*|\s+/\s+")


def desc_of(path):
    """(english, arabic) one-liners a skill states about itself, from its own frontmatter.

    A generated row may not invent what a skill is for: it repeats the description the skill
    carries. Arabic comes from `description_ar`, else the first Arabic line in the file, else the
    English description, so the Arabic map never shows an empty cell for a skill that exists.
    """
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return "", ""
    en = ""
    m = re.search(r"^description:\s*(.+)$", text[:3000], re.M)
    if m:
        en = m.group(1).strip().strip('"').strip("'")
    ar = ""
    m = re.search(r"^description_ar:\s*(.+)$", text[:3000], re.M)
    if m:
        ar = m.group(1).strip().strip('"').strip("'")
    if not ar:
        for line in text.splitlines():
            t = line.strip()
            if not t or t.startswith(("---", "```", "|", "-", ">", "!")):
                continue
            if ARABIC.search(t):
                ar = t.lstrip("# ").strip()
                break

    def tidy(t):
        t = re.sub(r"^(description_ar|description):\s*", "", t).strip()
        if len(t) > 240:
            t = t[:240].rsplit(" ", 1)[0] + "…"
        return t

    return tidy(en), tidy(ar or en)


def with_library_skills(idx):
    """Add every skill directory the library can see to the map, so the map cannot fall behind.

    The map only knew what a person had typed into INDEX.json, which is the same assumption that
    hid 90 skills from the manifest and the gate: they were written into docs/, agents/, and into
    skills/ itself without an entry here. A skill the library hashes is a skill the map shows. A
    generated row repeats what the skill says about itself and stays thin until someone writes the
    detail into INDEX.json, where a hand-written entry wins.
    """
    known_dirs = set()
    for e in idx["entries"]:
        for part in SPLIT.split(str(e.get("file", "")).strip().strip("`")):
            p = part.strip().strip("`").rstrip("/")
            if p.endswith("/SKILL.md"):
                p = p[:-len("/SKILL.md")]
            if p:
                known_dirs.add(p)
    known_ids = {e["id"] for e in idx["entries"]}
    added = 0
    for name, rel in library_roots.skill_dirs():
        path = f"{rel}/SKILL.md"
        if rel in known_dirs or name in known_ids:
            continue
        en, ar = desc_of(os.path.join(ROOT, path))
        idx["entries"].append({
            "id": name,
            "stage": "crew" if rel.startswith("agents/") else "records",
            "kind": "skill",
            "status": "optional",
            "file": path,
            "auto": True,
            "en": {"what": en, "inputs": "", "outputs": "", "when": "", "not": ""},
            "ar": {"what": ar, "inputs": "", "outputs": "", "when": "", "not": ""},
        })
        added += 1
    if added:
        idx["entries"].sort(key=lambda e: (e["stage"], str(e["file"])))
    return idx


def cell(text):
    """One table cell: no pipes, no newlines."""
    if not text:
        return ""
    return " ".join(str(text).split()).replace("|", "/")


def in_out(e, lang):
    d = e.get(lang, {})
    i, o = cell(d.get("inputs")), cell(d.get("outputs"))
    if i and o:
        return f"{i} → {o}"
    return i or o or ""


def render_en(idx):
    L = []
    A = L.append
    A("# INDEX")
    A("")
    A("The map of this repository. One line per skill, workflow, script and doc: what it does, "
      "what it needs, what it gives you, when to use it and when not, and whether it is mandatory.")
    A("")
    A("Generated from [`INDEX.json`](INDEX.json) by `python3 docs/build_index.py`. "
      "Do not edit this file: edit the JSON and re-run. Arabic: [`INDEX.ar.md`](INDEX.ar.md). "
      "For a model, start at [`AGENTS.md`](AGENTS.md).")
    A("")
    A("**Mandatory** means a film that skips it is refused or is not a studio film. "
      "**Optional** means load it when the job calls for it. Where two entries overlap, the winner is named.")
    A("")
    A("## The shortest path")
    A("")
    A("```")
    A("python3 studio doctor                     # can this machine render and gate?")
    A("python3 studio demo                       # render the film that ships here and gate it")
    A("```")
    A("")
    A("Then, for your own film: `build/deconstruct.py` → `build/plan.py` → the spec → "
      "`build/spec_check.py` → `build/<film>.py` → `build/motion_qa.py` → `gate.py` → `build/score.py`. "
      "Each step is in stage 4 and 6 below with its command.")
    A("")
    A("## Stages")
    A("")
    A("| stage | entries |")
    A("| --- | --- |")
    for s in idx["stages"]:
        n = sum(1 for e in idx["entries"] if e["stage"] == s["id"])
        A(f"| {s['en']} | {n} |")
    A("")
    for s in idx["stages"]:
        rows = [e for e in idx["entries"] if e["stage"] == s["id"]]
        if not rows:
            continue
        A(f"## {s['en']}")
        A("")
        A("| file | what it does | inputs → outputs | when / when not | status |")
        A("| --- | --- | --- | --- | --- |")
        for e in rows:
            d = e.get("en", {})
            when = cell(d.get("when"))
            not_ = re.sub(r"^for ", "", cell(d.get("not")))
            w = when + (f". **Not** for: {not_}" if not_ else "")
            A(f"| [`{cell(e['file'])}`]({first_path(e['file'])}) | {cell(d.get('what'))} | {in_out(e,'en')} | {w} | {STATUS_EN.get(e['status'], e['status'])} |")
        A("")
    ov = [e for e in idx["entries"] if e.get("overlaps")]
    if ov:
        A("## Where two things overlap, and who wins")
        A("")
        A("| entry | also covers | winner | why |")
        A("| --- | --- | --- | --- |")
        for e in ov:
            for o in e["overlaps"]:
                A(f"| `{cell(e['file'])}` | {cell(o['with'])} | {cell(o['winner'])} | {cell(o['why'])} |")
        A("")
    if idx.get("gaps"):
        A("## Known gaps")
        A("")
        A("What the map found wrong, and what happened to it. `open` means it is still wrong in the repo.")
        A("")
        A("| # | gap | status |")
        A("| --- | --- | --- |")
        for i, g in enumerate(idx["gaps"], 1):
            A(f"| {i} | {cell(g['en'])} | {g.get('status', 'open')} |")
        A("")
    A("## How this file stays true")
    A("")
    A("`INDEX.json` is the source. `python3 docs/build_index.py` renders both maps; "
      "`--check` fails when a map on disk disagrees with the JSON. A new skill, workflow or script "
      "that is not in the JSON is invisible here, so add it in the same commit that adds it.")
    A("")
    return "\n".join(L)


def render_ar(idx):
    L = []
    A = L.append
    A("# الفهرس")
    A("")
    A("خريطة الريبو. سطر واحد لكل مهارة ووركفلو وسكربت ومستند: بيعمل إيه، محتاج إيه، بيطلع إيه، "
      "إمتى تستخدمه وإمتى لأ، وهل هو إلزامي ولا اختياري.")
    A("")
    A("الملف ده متولّد من [`INDEX.json`](INDEX.json) بـ`python3 docs/build_index.py`. "
      "متعدّلهوش بإيدك: عدّل الـJSON وشغّل السكربت. النسخة الإنجليزية: [`INDEX.md`](INDEX.md). "
      "وللموديل: [`AGENTS.md`](AGENTS.md).")
    A("")
    A("**إلزامي** يعني فيلم بيتخطاه بيترفض أو مش فيلم استوديو. **اختياري** يعني حمّله لما الشغل يحتاجه. "
      "ولو اتنين بيتقاطعوا، الخريطة بتقول مين بيكسب.")
    A("")
    A("## أقصر طريق")
    A("")
    A("```")
    A("python3 studio doctor                     # الماكينة دي تقدر ترندر وتفحص؟")
    A("python3 studio demo                       # يرندر الفيلم المرفق ويحكم عليه")
    A("```")
    A("")
    A("وبعدها لفيلمك: `build/deconstruct.py` ← `build/plan.py` ← المواصفة ← `build/spec_check.py` "
      "← `build/<film>.py` ← `build/motion_qa.py` ← `gate.py` ← `build/score.py`. "
      "كل خطوة بأمرها فى المرحلتين ٤ و٦ تحت.")
    A("")
    A("## المراحل")
    A("")
    A("| المرحلة | عدد المداخل |")
    A("| --- | --- |")
    for s in idx["stages"]:
        n = sum(1 for e in idx["entries"] if e["stage"] == s["id"])
        A(f"| {s['ar']} | {n} |")
    A("")
    for s in idx["stages"]:
        rows = [e for e in idx["entries"] if e["stage"] == s["id"]]
        if not rows:
            continue
        A(f"## {s['ar']}")
        A("")
        A("| الملف | بيعمل إيه | المدخلات ← المخرجات | إمتى وإمتى لأ | الحالة |")
        A("| --- | --- | --- | --- | --- |")
        for e in rows:
            d = e.get("ar", {})
            when = cell(d.get("when"))
            not_ = re.sub(r"^لـ ", "", cell(d.get("not")))
            w = when + (f". **مش** لـ: {not_}" if not_ else "")
            A(f"| [`{cell(e['file'])}`]({first_path(e['file'])}) | {cell(d.get('what'))} | {in_out(e,'ar')} | {w} | {STATUS_AR.get(e['status'], e['status'])} |")
        A("")
    ov = [e for e in idx["entries"] if e.get("overlaps")]
    if ov:
        A("## التقاطعات ومين بيكسب")
        A("")
        A("| المدخل | بيتقاطع مع | مين بيكسب | ليه |")
        A("| --- | --- | --- | --- |")
        for e in ov:
            for o in e["overlaps"]:
                A(f"| `{cell(e['file'])}` | {cell(o['with'])} | {cell(o.get('winner_ar', o['winner']))} | {cell(o.get('why_ar', o['why']))} |")
        A("")
    if idx.get("gaps"):
        A("## ثغرات معروفة")
        A("")
        A("اللى الخريطة لقيته غلط، واللى حصل فيه. `مفتوحة` يعنى لسه غلط فى الريبو.")
        A("")
        A("| # | الثغرة | الحالة |")
        A("| --- | --- | --- |")
        for i, g in enumerate(idx["gaps"], 1):
            A(f"| {i} | {cell(g['ar'])} | {'اتقفلت' if g.get('status')=='resolved' else 'مفتوحة'} |")
        A("")
    A("## الملف ده بيفضل صح إزاى")
    A("")
    A("المصدر هو `INDEX.json`. و`python3 docs/build_index.py` بيولّد الخريطتين، "
      "و`--check` بيفشل لو واحدة منهم على الديسك اتختلفت عن الـJSON. "
      "أى مهارة أو وركفلو أو سكربت جديد مش فى الـJSON يبقى مش موجود هنا، فضيفه فى نفس الكوميت.")
    A("")
    return "\n".join(L)


def first_path(field):
    """The first real path in a file field, for the link target."""
    for part in str(field).split(","):
        p = part.strip().split(" ")[0].strip("`")
        if p and ".." not in p:
            return p
    return "."


def main():
    idx = with_library_skills(load())
    check = "--check" in sys.argv
    out = {EN: render_en(idx), AR: render_ar(idx)}
    bad = 0
    for path, text in out.items():
        now = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if check:
            if now != text:
                print(f"DRIFT: {os.path.relpath(path, ROOT)} does not match INDEX.json plus the skill directories")
                bad += 1
        else:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            print(f"wrote {os.path.relpath(path, ROOT)}")
    # A soft link check: a file field that names one path which is not on disk.
    missing = []
    for e in idx["entries"]:
        f = str(e["file"])
        if " " in f or "," in f or ".." in f:
            continue
        if not os.path.exists(os.path.join(ROOT, f)):
            missing.append(f)
    for m in missing:
        print(f"WARN: INDEX.json names a file that does not exist: {m}")
    if check and (bad or missing):
        sys.exit(1)
    if check:
        print("INDEX.md and INDEX.ar.md match INDEX.json")


if __name__ == "__main__":
    main()
