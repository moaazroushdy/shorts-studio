#!/usr/bin/env python3
"""check_title.py - prove a title leads with a phrase the demand file measured.

The demand file is the only evidence a title may stand on (AGENTS.md). This is
the one command that tests a title against it before the script is written:

    python3 skills/keyword-trends/check_title.py \
      --demand signals/keywords/2026-12-16.json \
      --title "اقناع العميل؟ الرد اللي بيقفل البيعة"

What it answers, in this order:
  1. Does the leading phrase of the title appear in the demand file at all?
     If not, the phrase is a guess, and it says FAIL.
  2. Does it match a keyword the file flagged as in this channel's niche?
     A high-demand term outside the niche is demand for a different channel,
     so it says FAIL unless --allow-off-niche is passed on purpose.
  3. Is it spelled the way the file measured it? Autocomplete is the only place
     that shows the spelling people type, so a normalized match with different
     spelling is a WARNING, not a pass with no note.

Exit codes: 0 PASS, 1 FAIL, 2 the check could not run (missing or unreadable
demand file, no keywords in it). A check that cannot run is not a pass.

Standard library only. Merged from skills/search-demand on 16 Dec 2026, when
that skill was folded into keyword-trends.
"""

import argparse
import json
import re
import sys
import unicodedata


def norm(text):
    """Fold a phrase to what two Arabic strings share when a person means the same thing."""
    if not text:
        return ""
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"[\u064B-\u0652\u0670\u0640]", "", text)      # harakat, tatweel
    text = re.sub(r"[أإآٱ]", "ا", text)
    text = text.replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
    text = text.translate({0x0660 + i: 0x30 + i for i in range(10)})   # Arabic-Indic digits
    text = text.translate({0x06F0 + i: 0x30 + i for i in range(10)})   # Persian digits
    text = re.sub(r"[^\w\s]", " ", text, flags=re.UNICODE)
    return " ".join(text.split()).lower()


def leading_phrase(title):
    """The words the title leads with: everything before the first separator."""
    lead = title
    for sep in ("؟", "?", "|", ":", " - ", "—", "–"):
        if sep in lead:
            lead = lead.split(sep)[0]
    return lead.strip()


def load_rows(path):
    with open(path, encoding="utf-8") as fh:
        doc = json.load(fh)
    rows = doc.get("keywords") or doc.get("rows") or []
    if not isinstance(rows, list):
        rows = []
    clean = []
    for r in rows:
        if not isinstance(r, dict):
            continue
        term = r.get("query") or r.get("term") or r.get("keyword") or ""
        if term:
            clean.append((term, r))
    return doc, clean


def main(argv=None):
    ap = argparse.ArgumentParser(description="Prove a title leads with a measured phrase.")
    ap.add_argument("--demand", required=True, help="signals/keywords/<date>.json")
    ap.add_argument("--title", required=True, help="the proposed title, whole")
    ap.add_argument("--allow-off-niche", action="store_true",
                    help="accept a keyword the file flagged as outside this channel's niche")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    try:
        doc, rows = load_rows(a.demand)
    except Exception as exc:                                   # noqa: BLE001
        print("CANNOT CHECK: %s (%s)" % (a.demand, exc))
        return 2
    if not rows:
        print("CANNOT CHECK: %s holds no keywords" % a.demand)
        return 2

    lead = leading_phrase(a.title)
    lead_n = norm(lead)
    exact = None
    partial = None
    for term, row in rows:
        tn = norm(term)
        if not tn:
            continue
        if tn == lead_n and exact is None:
            exact = (term, row)
        elif (tn in lead_n or lead_n in tn) and (partial is None or len(tn) > len(norm(partial[0]))):
            partial = (term, row)
    match = exact or partial

    result = {
        "demand": a.demand,
        "collected_at": doc.get("collected_at"),
        "title": a.title,
        "leading_phrase": lead,
        "verdict": "FAIL",
        "matched": None,
        "spelling": None,
        "notes": [],
    }

    if match is None:
        result["notes"].append("no phrase in the demand file matches the leading words of this title")
        in_niche = [t for t, r in rows if r.get("in_niche") is not False][:5]
        result["notes"].append("in-niche phrases this file did measure: " + " · ".join(in_niche))
        if a.json:
            print(json.dumps(result, ensure_ascii=False, indent=1))
        else:
            print("demand    %s (collected %s)" % (a.demand, doc.get("collected_at")))
            print("title     %s" % a.title)
            print("leading   %s" % lead)
            print()
            print("FAIL: the leading words of this title are not in the demand file.")
            print("      The phrase is a guess. Either pull with a seed in these words, or")
            print("      change the title to lead with a phrase this file measured.")
            print("      Measured and in the niche: %s" % ", ".join(in_niche))
        return 1

    term, row = match
    trends = row.get("trends") or {}
    result["matched"] = {
        "query": term,
        "rank": row.get("rank"),
        "in_niche": row.get("in_niche"),
        "rank_basis": row.get("rank_basis"),
        "trends_read_at": trends.get("read_at"),
        "trends_source_url": trends.get("source_url"),
        "niche_terms": row.get("niche_terms"),
    }
    result["spelling"] = "exact" if term.strip() == lead else "differs"
    if result["spelling"] == "differs":
        result["notes"].append(
            "spelling differs: the file measured %r, the title leads with %r. Autocomplete is the only place "
            "that shows the spelling people type; use the measured one or say why in the brief."
            % (term, lead))
    if row.get("in_niche") is False and not a.allow_off_niche:
        result["notes"].append(
            "the file flags this term as outside the niche (%s). Demand for a different channel is not demand "
            "for this one; pass --allow-off-niche only with a reason in the brief."
            % ", ".join(row.get("off_niche_terms") or []))
        result["verdict"] = "FAIL"
    else:
        result["verdict"] = "PASS"

    if a.json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
    else:
        print("demand    %s (collected %s)" % (a.demand, doc.get("collected_at")))
        print("title     %s" % a.title)
        print("leading   %s" % lead)
        print("matched   %s  (rank %s, in_niche %s)" % (term, row.get("rank"), row.get("in_niche")))
        print("basis     %s" % (row.get("rank_basis") or ""))
        if trends.get("read_at"):
            print("trends    read %s  %s" % (trends.get("read_at"), trends.get("source_url") or ""))
        print("spelling  %s" % result["spelling"])
        print()
        for note in result["notes"]:
            print("NOTE: %s" % note)
        print("%s: the title leads with a phrase this file measured." % result["verdict"]
              if result["verdict"] == "PASS" else "FAIL: see the notes above.")
        if result["verdict"] == "PASS":
            print("Still a judgement, not a check: the film has to deliver what the phrase promises.")
    return 0 if result["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
