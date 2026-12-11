#!/usr/bin/env python3
"""measure.py - what is actually in the encoded file.

Independent measurement pass. Written from scratch for the evaluator role; it does
not import or reuse the studio agent's loop code.

Every number this prints is computed from the encoded pixels or samples. Nothing
here is an opinion, a target, or a retention estimate.

    python3 measure.py film.mp4 [film2.mp4 ...]  ->  measure.json
"""
import json
import os
import subprocess
import sys

import numpy as np

W, H = 180, 320         # decode size: the size the source is measured at too. 64x114 was
                        # averaging nine times the pixels, so an absolute grey-level threshold
                        # meant something different here than in every comparison against the source.
FPS = 30.0
BANDS = 5               # horizontal bands, top -> bottom, for locating activity


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json",
         "-show_format", "-show_streams", path],
        capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    num, den = (v.get("r_frame_rate") or "0/1").split("/")
    fps = float(num) / float(den) if float(den) else 0.0
    return {
        "duration_s": round(float(d["format"].get("duration", 0.0)), 3),
        "width": int(v.get("width") or 0),
        "height": int(v.get("height") or 0),
        "fps": round(fps, 3),
        "vcodec": v.get("codec_name"),
        "video_bitrate_kbps": round(int(v.get("bit_rate") or 0) / 1000, 1) if v.get("bit_rate") else None,
        "file_mb": round(os.path.getsize(path) / 1e6, 2),
        "audio": None if a is None else {
            "codec": a.get("codec_name"),
            "channels": a.get("channels"),
            "sample_rate": int(a.get("sample_rate") or 0),
            "bitrate_kbps": round(int(a.get("bit_rate") or 0) / 1000, 1) if a.get("bit_rate") else None,
        },
    }


def frames(path):
    """Decode to (n, H, W) float32 grey in 0..255."""
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path,
         "-vf", f"scale={W}:{H},format=gray", "-r", str(int(FPS)),
         "-f", "rawvideo", "-"],
        capture_output=True, check=True).stdout
    n = len(raw) // (W * H)
    return np.frombuffer(raw[: n * W * H], dtype=np.uint8).reshape(n, H, W).astype(np.float32)


def _clean_pass(path, w=270, h=480, fps=10.0):
    """Grain-suppressed 270x480 area+boxblur pass with per-panel & per-second motion breakdown."""
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path,
         "-vf", f"fps={int(fps)},scale={w}:{h}:flags=area,boxblur=1:1,format=gray",
         "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    n = len(raw) // (w * h)
    if n < 3:
        return {}
    fr = np.frombuffer(raw[: n * w * h], dtype=np.uint8).reshape(n, h, w).astype(np.float32)
    diff = np.abs(np.diff(fr, axis=0))
    dur = n / fps
    t = np.arange(len(diff)) / fps

    def _stats(region_diff, q_thr=0.22):
        pf = region_diff.mean(axis=(1, 2))
        quiet = pf < q_thr
        runs, start = [], None
        for i, q in enumerate(quiet):
            if q and start is None:
                start = i
            elif not q and start is not None:
                runs.append((float(t[start]), float(t[i - 1]) + 1.0 / fps))
                start = None
        if start is not None:
            runs.append((float(t[start]), float(t[-1]) + 1.0 / fps))
        longest = max(runs, key=lambda r: r[1] - r[0]) if runs else (0.0, 0.0)
        m_first3 = float(pf[t < 3.0].mean()) if (t < 3.0).any() else 0.0
        m_verd = float(pf[(t >= 0.80 * dur) & (t < 0.96 * dur)].mean()) if ((t >= 0.80 * dur) & (t < 0.96 * dur)).any() else 0.0
        return {
            "motion_energy": round(float(pf.mean()), 3),
            "longest_still_s": round(longest[1] - longest[0], 2),
            "longest_still_at_s": round(longest[0], 2),
            "first_3s_motion": round(m_first3, 3),
            "verdict_window_motion": round(m_verd, 3),
        }

    # Grain-thresholded motion: the share of the picture that actually changes by more than
    # the film's own noise floor. Mean |diff| over a grainy source is dominated by grain (the
    # source's still areas sit near 1.0 per pixel), so comparing a grain-free render to it on
    # the mean is not like for like - it flattered us at 0.77 when the true moving area is 0.30.
    sigma = float(np.median(fr.std(axis=0)))
    thr = max(3.0 * sigma, 4.0)
    def _share(region):
        r = np.abs(np.diff(region, axis=0))
        return round(float((r > thr).mean()), 4)
    def _excess(region):
        r = np.abs(np.diff(region, axis=0))
        return round(float(np.clip(r - thr, 0, None).mean()), 3)
    full = _stats(diff, q_thr=0.20)
    pf_full = diff.mean(axis=(1, 2))
    per_sec = []
    for sec in range(max(1, int(round(dur)))):
        mask = (t >= sec) & (t < sec + 1)
        per_sec.append(round(float(pf_full[mask].mean()), 3) if mask.any() else 0.0)
    full["per_sec_motion"] = per_sec
    full["panels"] = {
        "top": _stats(diff[:, : int(h * 0.45), :], q_thr=0.14),
        "seam": _stats(diff[:, int(h * 0.45): int(h * 0.54), :], q_thr=0.10),
        "bottom": _stats(diff[:, int(h * 0.54): int(h * 0.85), :], q_thr=0.14),
    }
    full["grain_sigma"] = round(sigma, 3)
    full["grain_thr"] = round(thr, 2)
    full["moving_share"] = _share(fr)
    full["excess_energy"] = _excess(fr)
    full["moving_share_panels"] = {
        "top": _share(fr[:, : int(h * 0.45), :]),
        "seam": _share(fr[:, int(h * 0.45): int(h * 0.54), :]),
        "bottom": _share(fr[:, int(h * 0.54): int(h * 0.85), :]),
    }
    # does the motion build across the film, the way the source's does (2% -> 9% in the top panel)?
    sec = max(1, int(round(dur)))
    full["moving_share_per_sec"] = [
        round(float((np.abs(np.diff(fr, axis=0))[int(s * fps):int((s + 1) * fps)] > thr).mean()), 4)
        for s in range(sec)
    ]
    return full



def visual(path):
    f = frames(path)
    n = len(f)
    if n < 3:
        return {"frames": n}
    diff = np.abs(np.diff(f, axis=0))                     # (n-1, H, W)
    per_frame = diff.mean(axis=(1, 2))                    # mean abs diff per frame pair
    t = np.arange(len(per_frame)) / FPS                   # time of the change *into* frame i+1

    # picture-change events: big jumps, merged within 0.4s
    thr = max(3.0, float(np.percentile(per_frame, 92)))
    events = []
    for i in np.where(per_frame > thr)[0]:
        ti = float(t[i])
        if not events or ti - events[-1] > 0.4:
            events.append(ti)

    # still stretches: consecutive frames below a low noise floor
    # "Still" means nothing in the picture moved, not "the average pixel changed little".
    # On a dark frame with a small moving subject the whole-frame mean sits under 1.0 while 4.4%
    # of the picture is changing - measured on this film at 5.4-10.1 s - so the old test called a
    # working panel a still frame. Same family of error as the grain ratio: a whole-frame average
    # standing in for a question about movement. The threshold here is on moving area, 0.5%.
    _sig = float(np.median(f.std(axis=0)))
    _thr = max(3.0 * _sig, 4.0)
    _share = (diff > _thr).mean(axis=(1, 2))
    quiet = _share < 0.005
    runs, start = [], None
    for i, q in enumerate(quiet):
        if q and start is None:
            start = i
        elif not q and start is not None:
            runs.append((float(t[start]), float(t[i - 1]) + 1.0 / FPS))
            start = None
    if start is not None:
        runs.append((float(t[start]), float(t[-1]) + 1.0 / FPS))
    runs.sort(key=lambda r: r[1] - r[0], reverse=True)

    # where on the frame does movement happen? band energy share
    band_energy = diff.mean(axis=(0, 2))                  # per row
    rows = np.array_split(np.arange(H), BANDS)
    band_share = [round(float(band_energy[r].sum() / max(band_energy.sum(), 1e-6)), 3) for r in rows]

    # caption/text churn: activity concentrated in one band that changes while the rest is still
    text_band = int(np.argmax(band_share))
    band_only = [float(diff[:, r, :].mean()) for r in rows]

    lum = f.mean(axis=(1, 2))
    # the longest still run, used by the still-window report below; empty when nothing was still
    longest = max(runs, key=lambda r: r[1] - r[0]) if runs else (0.0, 0.0)
    out = {
        "frames": n,
        "duration_s": round(n / FPS, 3),
        "motion_energy": round(float(per_frame.mean()), 3),
        "motion_energy_p95": round(float(np.percentile(per_frame, 95)), 3),
        "change_events": len(events),
        "change_rate_per_s": round(len(events) / (n / FPS), 3),
        "change_times": [round(x, 2) for x in events],
        "longest_still_s": round(max((b - a) for a, b in runs), 2) if runs else 0.0,
        "still_definition": "moving area below 0.5% of the picture",
        "still_window_moving_share": round(float(_share[max(0, int(longest[0] * FPS)):max(1, int(longest[1] * FPS))].mean()), 4) if runs else 0.0,
        "longest_still_at_s": round(max(runs, key=lambda r: r[1] - r[0])[0], 2) if runs else 0.0,
        "stills_over_2s": [[round(a, 2), round(b, 2)] for a, b in runs if b - a > 2.0],
        "first_motion_s": round(float(t[np.argmax(per_frame > 1.0)]), 2) if (per_frame > 1.0).any() else None,
        "band_activity_share": band_share,
        "busiest_band": text_band,
        "band_energy": [round(x, 3) for x in band_only],
        "luma_mean": round(float(lum.mean()), 1),
        "luma_swing": round(float(lum.max() - lum.min()), 1),
        "luma_std_over_time": round(float(lum.std()), 1),
    }
    try:
        out["clean"] = _clean_pass(path)
    except Exception as e:
        out["clean_error"] = str(e)
    return out


def audio(path):
    if probe(path)["audio"] is None:
        return None
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-vn",
         "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
        capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if x.size == 0:
        return None
    win = 160                                    # 20 ms
    n = x.size // win
    rms = np.sqrt((x[: n * win].reshape(n, win) ** 2).mean(axis=1) + 1e-12)
    db = 20 * np.log10(rms + 1e-12)
    t = np.arange(n) * win / 8000.0
    silent = db < -45.0
    # longest silent run
    best, start, best_at = 0.0, None, 0.0
    for i, s in enumerate(silent):
        if s and start is None:
            start = i
        elif not s and start is not None:
            if t[i] - t[start] > best:
                best, best_at = float(t[i] - t[start]), float(t[start])
            start = None
    if start is not None and t[-1] - t[start] > best:
        best, best_at = float(t[-1] - t[start]), float(t[start])
    # audible onsets after a gap
    onsets = []
    prev_silent = True
    for i, s in enumerate(silent):
        if prev_silent and not s and db[i] > -35:
            onsets.append(round(float(t[i]), 2))
        prev_silent = s
    return {
        "silence_share": round(float(silent.mean()), 3),
        "longest_silence_s": round(best, 2),
        "longest_silence_at_s": round(best_at, 2),
        "first_sound_s": onsets[0] if onsets else None,
        "onset_count": len(onsets),
        "onset_times": onsets[:40],
        "peak_dbfs": round(float(db.max()), 1),
        "mean_dbfs": round(float(db[~silent].mean()) if (~silent).any() else -99, 1),
        "dynamic_range_db": round(float(np.percentile(db, 95) - np.percentile(db, 10)), 1),
        "clipped_share": round(float((np.abs(x) > 0.999).mean()), 5),
    }


def analyse(path, ref_profile=None):
    r = {"file": os.path.basename(path), "path": path, "probe": probe(path)}
    r["visual"] = visual(path)
    r["audio"] = audio(path)
    p = r["probe"]
    r["aspect"] = round(p["width"] / p["height"], 3) if p["height"] else None
    r["vertical_9x16"] = bool(p["height"] > p["width"])
    if ref_profile:
        prof = ref_profile.get("profile", ref_profile)
        cm = prof.get("calibrated_motion") or {}
        cl = r["visual"].get("clean") or {}
        if cm.get("motion_energy") and cl.get("motion_energy") is not None:
            ref_e = float(cm["motion_energy"])
            pn = cl.get("panels") or {}
            r["calibration"] = {
                "source_id": ref_profile.get("id"),
                "overall_ratio": round(cl["motion_energy"] / max(0.01, ref_e), 2),
                "top_panel_ratio": round((pn.get("top", {}).get("motion_energy") or 0.0) / max(0.01, ref_e), 2),
                "bottom_panel_ratio": round((pn.get("bottom", {}).get("motion_energy") or 0.0) / max(0.01, ref_e), 2),
                "first_3s_ratio": round(cl["first_3s_motion"] / max(0.01, float(cm.get("first_3s_motion", ref_e))), 2),
                "verdict_window_ratio": round(cl["verdict_window_motion"] / max(0.01, float(cm.get("verdict_window_motion", ref_e))), 2),
            }
    return r


def main(argv):
    out = [analyse(p) for p in argv[1:]]
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), "measure.json")
    json.dump(out, open(dest, "w"), indent=1)
    for r in out:
        v, a = r["visual"], r["audio"] or {}
        print(f'{r["file"]}  {r["probe"]["width"]}x{r["probe"]["height"]} {r["probe"]["fps"]}fps '
              f'{r["probe"]["duration_s"]}s {r["probe"]["file_mb"]}MB  motion={v["motion_energy"]} '
              f'changes={v["change_events"]} ({v["change_rate_per_s"]}/s) still={v["longest_still_s"]}s@'
              f'{v["longest_still_at_s"]}s firstmotion={v["first_motion_s"]}s '
              f'silence={a.get("silence_share")} onsets={a.get("onset_count")}')
    print(f"\nwrote {dest}")


if __name__ == "__main__":
    main(sys.argv)
