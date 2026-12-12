#!/usr/bin/env python3
"""source_baseline.py - measure a source's baseline so evaluate.py can judge a film against it.

evaluate.py refuses a film whose source has no entry in workflows/studio-pipeline/source-measures.json,
because an unmeasured axis is a miss and not a pass. Those entries were hand-written once, from three
frames captured off a live watch page, and until now there was no command that produced one - so any
film copying a source nobody had studied simply could not be evaluated.

This writes the entry from the source's own file. The definitions are the ones the file already
carries, and the range comes from three timestamps, the same way the first three were measured:

  figure_weight  longest continuous run of pixels at or above 128/255 in any single column / height
  edge_density   share of pixels whose horizontal plus vertical gradient exceeds 18/255
  palette_bins   count of occupied 4x4x4-bit colour bins

Usage:
  python3 build/source_baseline.py --source 8TRNiaYDchM --mp4 /path/to/source.mp4 --write
  python3 build/source_baseline.py --source 8TRNiaYDchM --mp4 ... --times 5,15,28.7 --json

Measured on the source's OWN frames, never on a screenshot cropped to fit a page: a vertical share
read off a cropped capture is inflated by the crop factor, and that is how a 0.42 cast block once
became 0.53 in a plan.
"""
import argparse
import json
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
import density_check as D  # noqa: E402
import evaluate as E       # noqa: E402

MEASURES = ROOT / "workflows" / "studio-pipeline" / "source-measures.json"


def _frame_png(mp4, t, out_dir):
    p = Path(out_dir) / f"t{t:07.2f}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(mp4), "-frames:v", "1",
                    "-y", str(p)], check=True)
    if not p.exists():
        raise SystemExit(f"source_baseline: no frame at {t} s in {mp4}")
    return p


def measure(mp4, times=None):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                "-of", "default=nw=1:nk=1", str(mp4)],
                               capture_output=True, text=True, check=True).stdout.strip() or 0.0)
    if not times:
        times = [round(dur * f, 2) for f in (0.15, 0.40, 0.80)]
    rows = []
    with tempfile.TemporaryDirectory() as td:
        for t in times:
            png = _frame_png(mp4, t, td)
            d = D.measure(str(png))
            grey = np.array(Image.open(png).convert("L").resize((E.RUN_W, E.RUN_H)))
            rows.append(dict(t=t, figure_weight=round(E.bright_run(grey), 4),
                             edge_density=d["edge_density"], palette_bins=d["palette_bins"]))
    def band(key):
        vals = [r[key] for r in rows]
        return [round(min(vals), 4), round(max(vals), 4)] if isinstance(vals[0], float) else [min(vals), max(vals)]
    return dict(times=times, per_frame=rows,
                figure_weight=band("figure_weight"), edge_density=band("edge_density"),
                palette_bins=band("palette_bins"), length_s=round(dur, 2))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, help="the 11-character video id")
    ap.add_argument("--mp4", required=True, help="the source's own file")
    ap.add_argument("--times", default="", help="comma-separated seconds; default 15/40/80 percent")
    ap.add_argument("--title", default="")
    ap.add_argument("--write", action="store_true", help="write the entry into source-measures.json")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    times = [float(x) for x in a.times.split(",") if x.strip()] or None
    m = measure(a.mp4, times)
    entry = {k: m[k] for k in ("figure_weight", "edge_density", "palette_bins")}
    entry["measured_on"] = f"{len(m['times'])} frames at " + ", ".join(f"{t:g}" for t in m["times"]) + " s"

    if a.write:
        data = json.loads(MEASURES.read_text(encoding="utf-8"))
        src = data.setdefault("sources", {})
        prev = src.get(a.source) or {}
        prev.update(entry)
        prev.setdefault("title", a.title or a.source)
        src[a.source] = prev
        data["measured_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
        MEASURES.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    if a.json:
        print(json.dumps(dict(source=a.source, entry=entry, per_frame=m["per_frame"],
                              length_s=m["length_s"], written=bool(a.write)), indent=1))
    else:
        print(f"{a.source}: figure_weight {entry['figure_weight']}  edge_density {entry['edge_density']}  "
              f"palette_bins {entry['palette_bins']}  (length {m['length_s']} s)")
        for r in m["per_frame"]:
            print(f"  t={r['t']:g}s  bright-run {r['figure_weight']}  edge {r['edge_density']}  "
                  f"palette {r['palette_bins']}")
        print(("written to " if a.write else "not written (pass --write): ") + str(MEASURES.relative_to(ROOT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
