"""film_achieve.py - Planner vs Procrastinator, the LATER wall.

Source structure: Pn-oMm4Eit0 "Trust that you can achieve it"
(Simply Animated, 10,970,708 views verified 2026-12-14, source
0:31). ONLY the Planner vs Procrastinator "LATER" boxes vignette
is built (bar and roots vignettes skipped by parent order): a
procrastinator says later until LATER boxes tower and lean over
him, while a planner quietly checks one small box at a time;
opening one box reveals one step, he takes it today, and later
loses its power. Source motion was not locally measured (no
profile).

Original animation + 100% original synthesized audio. ENGLISH ONLY.
32.0 s story + 2.0 s user-ordered end sequence (wisdom / slogan /
CTA) = 34.0 s. LATER vs DONE counters and PLANNER /
PROCRASTINATOR labels live frame 1, first payoff (one more box
falls) at 4.0 s, beat drops at 4.0 / 9.6 / 15.6 / 22.2 s, verdict
LATER IS NOT REST. Identity #0B0B10 / white / #FF3B30 / #FFAA3C.
Skills: studio, legendary-viral-shorts, viral-video-system
PIPELINE Stage 0/1/2/3 + keyword-outlier-recommendations,
hook-taxonomy-mandatory, captions-artistry, viral-thumbnails,
shorts-playbook.
"""
import math
import os
import random
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from PIL import Image, ImageDraw
import studio as S
from studio import lerp, clamp, seg, ease_io, ease_out, ease_in, F_LAT, W, H
F_EN = F_LAT
import audio as A
from synth_audio import synth_groove_bed, synth_foley_pack
import layout_log
from motion_qa import make_motion_strip

DUR = 32.0
END_DUR = 2.0
TOTAL = DUR + END_DUR
FPS = 30
TAG = "film_achieve"
FLOOR = 1640.0

WISDOM_A = "Later called itself"
WISDOM_B = "rest."
SLOGAN_LINES = ("THE SMART WAY IS", "THE EASY WAY.")
CTA_LABELS = ("SUBSCRIBE", "LIKE", "REMEMBER")
RED = (255, 59, 48)
ORANGE = (255, 170, 60)
VOID = (11, 11, 16)
WHITE = (245, 243, 238)
STONE_L = (66, 62, 78)
H_RIG = 360.0

# (t0, t1, speaker, text, red_word) - every caption <=6 words, one red word
CAPTIONS = [
    (0.2, 2.2, "proc", "HE SAID LATER AGAIN.", "LATER"),
    (2.4, 3.9, "proc", "THE BOXES KEPT GROWING.", "GROWING."),
    (4.0, 5.6, "proc", "ONE MORE FELL TODAY.", "FELL"),
    (5.8, 7.4, "proc", "REST FELT LIKE SAFETY.", "SAFETY."),
    (7.6, 9.4, "planner", "THE PLANNER STARTED SMALL.", "SMALL."),
    (9.6, 11.4, "planner", "ONE BOX. ONE CHECK.", "CHECK."),
    (11.6, 13.4, "planner", "HE DID NOT WAIT.", "NOT"),
    (13.6, 15.4, "planner", "DONE BEAT PERFECT PLANS.", "DONE"),
    (15.6, 17.6, "proc", "THE WALL STARTED LEANING.", "LEANING."),
    (17.8, 19.8, "proc", "THEN HE OPENED ONE.", "ONE."),
    (20.0, 22.0, "proc", "INSIDE WAS ONE STEP.", "STEP."),
    (22.2, 24.2, "proc", "HE TOOK IT TODAY.", "TODAY."),
    (24.4, 26.4, "proc", "LATER LOST ITS POWER.", "POWER."),
    (26.6, 28.6, "proc", "YOU CAN ACHIEVE IT.", "ACHIEVE"),
    (30.6, 31.9, "proc", "WHAT ARE YOU DELAYING?", "DELAYING?"),
]

def _keys(keys, t):
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            return lerp(v0, v1, ease_io(seg(t, t0, t1)))
    return keys[-1][1]


_BASE = None


def _background(t):
    global _BASE
    if _BASE is None:
        arr = np.zeros((H, W, 3), dtype=np.float32)
        yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
        xx = np.linspace(0, 1, W, dtype=np.float32)[None, :]
        glow = np.exp(-(((xx - 0.78) ** 2) / 0.10 + ((yy - 0.60) ** 2) / 0.08))
        arr[..., 0] = 11 + 36 * glow + 5 * yy
        arr[..., 1] = 11 + 15 * glow + 4 * yy
        arr[..., 2] = 16 + 7 * glow + 7 * (1 - yy)
        _BASE = np.clip(arr, 0, 255).astype(np.uint8)
    img = Image.fromarray(_BASE.copy())
    d = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(47)
    for i in range(56):  # stars / dust, always drifting (no still frame)
        bx, by = rng.uniform(0, W), rng.uniform(200, 1200)
        x = (bx + rng.uniform(5, 16) * t) % W
        y = by + 7 * math.sin(t * 0.8 + i * 1.7)
        r = rng.uniform(1.0, 2.4)
        a = int(rng.uniform(24, 64))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 220, 180, a))
    return img


def _joints(x, y, t, lean=0.0, head_dy=0.0, handF=None, handB=None,
            walk=0.0, bob=0.0, phase=0.0, facing=1, crouch=0.0):
    hip = (x, y - 148 - bob + crouch)
    shoulder = (hip[0] + lean * facing, hip[1] - 132 + crouch * 0.5)
    head = (shoulder[0] + lean * 0.4 * facing, shoulder[1] - 56 + head_dy)
    if walk > 0.02:
        ph = t * 7.0 + phase
        footF = (x + facing * 40 * math.sin(ph) * walk,
                 y - max(0.0, math.cos(ph)) * 36 * walk)
        footB = (x - facing * 40 * math.sin(ph) * walk,
                 y + 14 - max(0.0, -math.cos(ph)) * 36 * walk)
        handF = handF or (shoulder[0] + facing * 42 * math.sin(ph + math.pi),
                          shoulder[1] + 110)
        handB = handB or (shoulder[0] - facing * 42 * math.sin(ph + math.pi),
                          shoulder[1] + 110)
    else:
        footF, footB = (x + facing * 40, y), (x - facing * 38, y + 14)
    sway = math.sin(t * 2.2 + phase) * 6
    handF = handF or (shoulder[0] + facing * (34 + sway), shoulder[1] + 112)
    handB = handB or (shoulder[0] - facing * (30 + sway), shoulder[1] + 112)
    return dict(x=x, y=y, hip=hip, shoulder=shoulder, head=head,
                footF=footF, footB=footB, handF=handF, handB=handB)


# --- scene: planner vs procrastinator ---------------------------------------
def _counts(t):
    later = 5
    if t >= 4.0:
        later = 6
    if t >= 7.6:
        later = 7
    if t >= 17.8:
        later = 6
    if t >= 22.2:
        later = 5
    if t >= 24.4:
        later = 4
    done = 1
    if t >= 9.6:
        done = 2
    if t >= 11.6:
        done = 3
    if t >= 13.6:
        done = 4
    if t >= 15.6:
        done = 5
    if t >= 22.2:
        done = 6
    return later, done


PLANNER_X = [(0.0, 335.0), (7.6, 335.0), (9.6, 305.0), (11.6, 345.0),
             (13.6, 305.0), (15.6, 335.0), (22.2, 330.0), (26.6, 325.0),
             (32.0, 325.0)]
PROC_X = [(0.0, 565.0), (15.6, 565.0), (17.8, 580.0), (20.0, 595.0),
          (22.2, 625.0), (24.4, 645.0), (32.0, 645.0)]


def _planner_joints(t):
    x = _keys(PLANNER_X, t)
    walk = 0.55 if 7.6 <= t < 15.6 else 0.16
    bob = abs(math.sin(t * 7.0)) * 7 * walk
    j = _joints(x, FLOOR, t, lean=6.0, head_dy=-2.0, walk=walk, bob=bob,
                facing=1, phase=0.7)
    sh = j["shoulder"]
    if t < 7.6:  # holds clipboard, watching the wall grow
        j["handF"] = (sh[0] + 86, sh[1] + 66)
        j["handB"] = (sh[0] + 52, sh[1] + 104)
    elif t < 15.6:  # checks one small box at a time
        tick = math.sin(t * 6.0) * 14
        j["handF"] = (sh[0] - 96, sh[1] + 30 + tick)
        j["handB"] = (sh[0] + 58, sh[1] + 96)
    elif t < 22.2:  # points at the opened box: one step
        j["handF"] = (sh[0] + 122, sh[1] - 18)
        j["handB"] = (sh[0] - 44, sh[1] + 104)
    else:  # arms open: you can achieve it
        w = math.sin(t * 3.0) * 8
        j["handF"] = (sh[0] + 104, sh[1] - 52 + w)
        j["handB"] = (sh[0] - 104, sh[1] - 52 - w)
    return j


def _proc_joints(t):
    x = _keys(PROC_X, t)
    if t < 15.6:
        walk, lean, head_dy, crouch = 0.10, 8.0, 26.0, 40.0
    elif t < 17.8:  # pushing back against the leaning wall
        walk, lean, head_dy, crouch = 0.12, 14.0, 6.0, 22.0
    elif t < 20.0:  # kneeling to open one box
        walk, lean, head_dy, crouch = 0.10, 12.0, 14.0, 34.0
    elif t < 24.4:  # takes the step
        walk, lean, head_dy, crouch = 0.72, 9.0, 0.0, 0.0
    else:
        walk, lean, head_dy, crouch = 0.14, 3.0, -5.0, 0.0
    bob = abs(math.sin(t * 7.0 + 1.3)) * 7 * walk
    j = _joints(x, FLOOR, t, lean=lean, head_dy=head_dy, walk=walk,
                bob=bob, facing=1, crouch=crouch, phase=1.3)
    sh, hd = j["shoulder"], j["head"]
    if t < 5.8:  # hands on knees under the wall
        j["handF"] = (sh[0] + 74, sh[1] + 150)
        j["handB"] = (sh[0] - 60, sh[1] + 150)
    elif t < 7.6:  # head in hands: rest that is not rest
        j["handF"] = (hd[0] + 34, hd[1] + 16)
        j["handB"] = (hd[0] - 34, hd[1] + 16)
    elif t < 15.6:  # hugs knees, watching the planner
        j["handF"] = (sh[0] + 66, sh[1] + 138)
        j["handB"] = (sh[0] - 70, sh[1] + 128)
    elif t < 17.8:  # both hands push the wall
        shake = math.sin(t * 9.0) * 5
        j["handF"] = (sh[0] + 138, sh[1] - 66 + shake)
        j["handB"] = (sh[0] + 126, sh[1] + 6 - shake)
    elif t < 22.2:  # opens the box, lifts the step out
        j["handF"] = (sh[0] + 118, sh[1] + 96)
        j["handB"] = (sh[0] + 84, sh[1] + 128)
    elif t < 26.6:  # holds the DONE box up
        j["handF"] = (sh[0] + 96, sh[1] - 40)
        j["handB"] = (sh[0] + 56, sh[1] + 36)
    else:  # arms open, standing tall
        w = math.sin(t * 3.2) * 8
        j["handF"] = (sh[0] + 104, sh[1] - 58 + w)
        j["handB"] = (sh[0] - 104, sh[1] - 58 - w)
    return j


def _set(c, t):
    moon_a = 1.0 - seg(t, 20.0, 24.0)
    if moon_a > 0.02:
        c.circle(150, 560, 54, fill=(232, 230, 214), outline=None, width=1)
        c.circle(178, 543, 46, fill=(16, 15, 24), outline=None, width=1)
    sun = seg(t, 22.0, 28.0)
    if sun > 0:
        c.radial_halo(500, 920 - 180 * sun, r=430, color=(255, 170, 60),
                      core_r=48, core_color=(255, 236, 200),
                      intensity=0.34 * sun, y_min=240, y_max=1450)
        c.circle(500, 920 - 180 * sun, 54, fill=(255, 214, 140),
                 outline=ORANGE, width=4)
    rng = random.Random(29)
    for layer, col in enumerate(((22, 21, 34), (28, 27, 42))):
        x = -20 + layer * 60
        while x < W:
            bw = rng.uniform(110, 190)
            bh = rng.uniform(300, 600) - layer * 90
            c.rect(x, FLOOR - bh, bw, bh, fill=col, outline=None,
                   width=1, jitter=0)
            for wy in range(int(FLOOR - bh + 40), int(FLOOR - 50), 64):
                for wx in range(int(x + 22), int(x + bw - 26), 46):
                    if rng.random() < 0.40:
                        tw = 0.65 + 0.35 * math.sin(t * 2.0 + wx * 0.05 + wy)
                        c.rect(wx, wy, 18, 24,
                               fill=(int(255 * tw), int(196 * tw),
                                     int(110 * tw)),
                               outline=None, width=1, jitter=0)
            x += bw + rng.uniform(14, 44)
    # street lamp centre-back, warm pool between the two men
    c.line([(505, FLOOR), (505, 980)], w=10, color=STONE_L, jitter=0)
    c.line([(505, 980), (575, 980)], w=10, color=STONE_L, jitter=0)
    c.radial_halo(585, 992, r=200, color=(255, 170, 60), core_r=16,
                  core_color=(255, 240, 210), intensity=0.26,
                  y_min=760, y_max=FLOOR)
    c.circle(585, 992, 17, fill=(255, 230, 180), outline=ORANGE, width=3)
    c.poly([(0, FLOOR), (W, FLOOR), (W, H), (0, H)], fill=(34, 32, 44))
    c.line([(0, FLOOR), (W, FLOOR)], w=7, color=STONE_L, jitter=0)
    for i in range(10):
        gx = 40 + i * 104 + 10 * math.sin(t * 1.8 + i)
        c.line([(gx, FLOOR), (gx - 10, FLOOR - 32)], w=5,
               color=(70, 140, 90), jitter=0)
        c.line([(gx + 12, FLOOR), (gx + 22, FLOOR - 26)], w=5,
               color=(70, 140, 90), jitter=0)
    if t >= 24.0:
        for i in range(4):
            bx = 260 + i * 120 + 24 * math.sin(t * 0.7 + i * 2.0)
            by = 540 + i * 42 + 14 * math.sin(t * 1.3 + i)
            flap = math.sin(t * 6.0 + i * 1.7) * 12
            c.line([(bx - 30, by + flap), (bx, by), (bx + 30, by + flap)],
                   w=6, color=WHITE, jitter=0)


BOX_COLS = [(146, 102, 62), (122, 84, 54), (160, 116, 72), (134, 92, 58)]


def _box(c, cx, cy, w, h, label, label_col, check=False):
    c.rect(cx - w / 2, cy - h / 2, w, h, fill=BOX_COLS[int(cx + cy) % 4],
           outline=(74, 50, 30), width=5, r=14, jitter=0)
    c.line([(cx - w / 2, cy - h / 2 + 26), (cx + w / 2, cy - h / 2 + 26)],
           w=5, color=(74, 50, 30), jitter=0)
    c.line([(cx, cy - h / 2), (cx, cy - h / 2 + 26)], w=8,
           color=(190, 158, 110), jitter=0)
    if check:
        c.line([(cx - w / 2 + 34, cy + 8), (cx - w / 2 + 58, cy + 32),
                (cx - w / 2 + 96, cy - 26)], w=11, color=ORANGE, jitter=0)
        c.text(cx + 44, cy + 8, label, size=42, color=label_col,
               anchor="mm", font=F_EN)
    else:
        c.text(cx, cy + 10, label, size=46, color=label_col,
               anchor="mm", font=F_EN)


def _later_wall(c, t):
    later, _ = _counts(t)
    lean = (0.55 + 0.55 * seg(t, 15.6, 17.6)
            - 0.80 * seg(t, 22.2, 26.4) + 0.045 * math.sin(t * 2.4))
    bw, bh = 320.0, 148.0
    # danger glow behind the wall while it leans hardest
    if 15.6 <= t < 22.2:
        pulse = 0.13 + 0.05 * math.sin(t * 5.0)
        c.radial_halo(830, 1050, r=360, color=(255, 59, 48), core_r=4,
                      core_color=(255, 200, 180), intensity=pulse,
                      y_min=560, y_max=FLOOR)
    for row in range(later):
        if row == 0 and 17.8 <= t < 22.2:
            continue  # bottom row is the opened box in front
        cx = 855.0 - row * 24.0 * lean + 4 * math.sin(t * 2.4 + row)
        cy = FLOOR - bh / 2 - row * (bh + 4)
        # top box drops in before the counter climbs
        drop = 0.0
        if row == later - 1 and 3.2 <= t < 4.0:
            drop = -300.0 * (1.0 - ease_in(seg(t, 3.2, 4.0)))
        if row == later - 1 and 6.8 <= t < 7.6:
            drop = -300.0 * (1.0 - ease_in(seg(t, 6.8, 7.6)))
        _box(c, cx, cy + drop, bw, bh, "LATER", RED)
    # dust puffs at the wall base, always drifting
    for i in range(4):
        u = ((t * 0.35) + i * 0.25) % 1.0
        c.circle(655 + 26 * math.sin(u * 6.0 + i), FLOOR - 12 - 44 * u,
                 7 + 11 * u, fill=(110, 106, 100), outline=None, width=1)


def _done_stack(c, t):
    _, done = _counts(t)
    rows = min(done, 5)
    bw, bh = 252.0, 116.0
    for row in range(rows):
        cx = 168.0 + 3 * math.sin(t * 1.6 + row * 1.4)
        cy = FLOOR - bh / 2 - row * (bh + 4)
        pop = 1.0
        for t0 in (9.6, 11.6, 13.6, 15.6):
            if row == rows - 1 and t0 <= t < t0 + 0.45:
                pop = lerp(0.72, 1.0, ease_out(seg(t, t0, t0 + 0.45)))
        _box(c, cx, cy, bw * pop, bh * pop, "DONE", WHITE, check=True)
    if done >= 2:  # sparkle on the newest check
        cy = FLOOR - bh / 2 - (rows - 1) * (bh + 4)
        for k in range(5):
            a = k / 5 * 2 * math.pi + t * 1.8
            c.circle(168 + math.cos(a) * 150, cy + math.sin(a) * 70, 6,
                     fill=ORANGE, outline=None, width=1)


def _opened_box(c, t):
    if t < 17.8:
        return
    u = ease_out(seg(t, 17.8, 19.4))
    cx, cy, bw, bh = 838.0, FLOOR - 70, 248.0, 140.0
    if t >= 22.2:  # he carries it as he steps, then holds it up
        j = _proc_joints(t)
        hx, hy = j["handF"][0] + 40, j["handF"][1] - 30
        u2 = ease_out(seg(t, 22.2, 23.2))
        cx = lerp(cx, hx, u2)
        cy = lerp(cy, hy, u2)
    if u > 0:  # warm light spilling out
        c.radial_halo(cx, cy - 40, r=300, color=(255, 170, 60), core_r=26,
                      core_color=(255, 236, 200), intensity=0.36 * u,
                      y_min=900, y_max=FLOOR)
    done = t >= 22.2
    _box(c, cx, cy, bw, bh, "DONE" if done else "LATER",
         WHITE if done else RED, check=done)
    # lid flaps swing open
    flap = 118.0 * u
    c.poly([(cx - bw / 2, cy - bh / 2), (cx, cy - bh / 2),
            (cx - bw / 2 - flap * 0.55, cy - bh / 2 - flap * 0.62)],
           fill=(170, 128, 84), outline=(74, 50, 30), width=4)
    c.poly([(cx + bw / 2, cy - bh / 2), (cx, cy - bh / 2),
            (cx + bw / 2 + flap * 0.55, cy - bh / 2 - flap * 0.62)],
           fill=(170, 128, 84), outline=(74, 50, 30), width=4)
    if 20.0 <= t < 22.2:  # one glowing step rises out of the box
        su = ease_out(seg(t, 20.0, 21.2))
        sy = cy - bh / 2 - 30 - 90 * su
        c.rect(cx - 74, sy, 148, 30, fill=(255, 214, 140),
               outline=ORANGE, width=4, r=10, jitter=0)
        c.text(cx, sy - 42, "STEP 1", size=40, color=ORANGE,
               anchor="mm", font=F_EN)


def _clipboard(c, j, t):
    if t >= 22.2 or 7.6 <= t < 15.6:
        return
    hx, hy = j["handF"][0] + 8, j["handF"][1] + 40
    c.rect(hx - 44, hy - 60, 88, 120, fill=(250, 248, 240),
           outline=(120, 116, 104), width=4, r=10, jitter=0)
    c.rect(hx - 26, hy - 84, 52, 26, fill=ORANGE, outline=None, width=1,
           r=8, jitter=0)
    _, done = _counts(t)
    for i in range(4):
        ly = hy - 38 + i * 32
        c.line([(hx - 34, ly), (hx + 34, ly)], w=5,
               color=(150, 146, 134), jitter=0)
        if i < done - 1:
            c.line([(hx - 44, ly), (hx - 36, ly + 9), (hx - 22, ly - 11)],
                   w=6, color=(220, 30, 25), jitter=0)


def draw(t, hud=True):
    c = S.Canvas(S.Cam(), paper=False)
    c.img = _background(t)
    c.d = ImageDraw.Draw(c.img)
    layout_log.CURRENT["c"] = c

    pj = _planner_joints(t)
    qj = _proc_joints(t)
    _set(c, t)
    _done_stack(c, t)
    _later_wall(c, t)
    _opened_box(c, t)

    for j, accent, actor in ((pj, ORANGE, "planner"),
                             (qj, RED, "procrastinator")):
        c.shadow_oval(j["x"], j["y"] + 6, 140, 12, alpha=130)
        c.character_25d(j["hip"], j["shoulder"], j["head"], j["footF"],
                        j["footB"], j["handF"], j["handB"], h=H_RIG,
                        facing=1, facing_mode="side", ground_y=j["y"],
                        body_col=WHITE, accent_col=accent,
                        rim_col=(255, 220, 160), actor_id=actor,
                        mode="stand", style="stick_outlined")
        c.circle(j["head"][0] + 20, j["head"][1] - 4, 7,
                 fill=(18, 18, 22), outline=None, width=1)
    _clipboard(c, pj, t)
    # alarm pop as each new box falls / wall leans
    if 4.0 <= t < 5.8 or 15.6 <= t < 17.6:
        pop = 1.0 + 0.16 * math.sin(t * 10.0)
        c.text(qj["head"][0] - 76, qj["head"][1] - 104, "!",
               size=int(76 * pop), color=RED, anchor="mm", font=F_EN)
    if t >= 22.2:  # relief sparkles over the opened DONE box
        for k in range(6):
            a = k / 6 * 2 * math.pi + t * 1.8
            c.circle(qj["head"][0] + 60 + math.cos(a) * 110,
                     qj["head"][1] - 70 + math.sin(a) * 64, 6,
                     fill=ORANGE, outline=None, width=1)

    if hud:
        for t0, t1, who, text, red in CAPTIONS:
            if t0 <= t < t1:
                _bubble(c, 395, 986, text, red)

    if hud:  # labels live frame 1
        c.text(330, 300, "PLANNER", size=42, color=ORANGE,
               anchor="mm", font=F_EN)
        c.text(720, 300, "PROCRASTINATOR", size=36, color=RED,
               anchor="mm", font=F_EN)

    if hud:  # LATER vs DONE counters live frame 1
        later, done = _counts(t)
        head = f"LATER {later} - DONE {done}"
        if t < 7.6:
            sub, sub_col = "EVERY DAY, ONE MORE BOX", RED
        elif t < 15.6:
            sub, sub_col = "SMALL CHECKS, EVERY DAY", ORANGE
        elif t < 17.8:
            sub, sub_col = "THE WALL IS LEANING", RED
        elif t < 22.2:
            sub, sub_col = "OPEN ONE. ONE STEP.", ORANGE
        else:
            sub, sub_col = "DONE BEATS LATER", ORANGE
        c.text(500, 104, head, size=56, color=WHITE, anchor="mm",
               font=F_EN, maxw=820)
        frac = done / float(later + done)
        c.rect(300, 146, 400, 14, fill=(52, 50, 62), outline=None,
               width=1, r=7, jitter=0)
        c.rect(300, 146, 400 * frac, 14,
               fill=RED if done < later else ORANGE, outline=None,
               width=1, r=3, jitter=0)
        c.text(500, 202, sub, size=36, color=sub_col, anchor="mm",
               font=F_EN, maxw=720)

    if t >= 29.6:  # verdict typewriter
        full = "LATER IS NOT REST."
        n = int(seg(t, 29.6, 30.9) * len(full) + 0.999)
        c.text(500, 438, full[:max(1, n)], size=58, color=WHITE,
               anchor="mm", font=F_EN, maxw=900)
    return c.img


def _bubble(c, cx, cy, text, red_word):
    size = 40
    while size > 30 and c.textw(text, size, F_EN) > 560:
        size -= 2
    tw = min(c.textw(text, size, F_EN) + 52, 640)
    cx = clamp(cx, tw / 2 + 24, W - tw / 2 - 24)
    cy = clamp(cy, 300, 1330)
    c.plate(cx - tw / 2, cy - 36, tw, 72, color=(245, 243, 238), r=22,
            alpha=245)
    c.poly([(cx - 14, cy + 34), (cx + 18, cy + 34), (cx - 2, cy + 62)],
           fill=(245, 243, 238))
    if red_word and red_word in text:
        a, b = text.split(red_word, 1)
        wa, wr, wb = (c.textw(a, size, F_EN), c.textw(red_word, size, F_EN),
                      c.textw(b, size, F_EN))
        x0 = cx - (wa + wr + wb) / 2
        if a:
            c.text(x0, cy, a, size=size, color=(18, 18, 20), anchor="lm",
                   font=F_EN)
        c.text(x0 + wa, cy, red_word, size=size, color=(220, 30, 25),
               anchor="lm", font=F_EN)
        if b:
            c.text(x0 + wa + wr, cy, b, size=size, color=(18, 18, 20),
                   anchor="lm", font=F_EN)
    else:
        c.text(cx, cy, text, size=size, color=(18, 18, 20), anchor="mm",
               font=F_EN)


# --- standard end sequence (template: film_trust draw_end) ------------------
def _pop_scale(u, t0, dur=0.30):
    x = seg(u, t0, t0 + dur)
    return lerp(0.70, 1.0, ease_out(x)) + 0.05 * math.sin(x * math.pi)


def _cta_icon(c, kind, cx, cy, s):
    if kind == 0:
        w, h = 56 * s, 42 * s
        c.rect(cx - w / 2, cy - h / 2, w, h, fill=RED, outline=None,
               width=1, r=int(12 * s), jitter=0)
        c.poly([(cx - 9 * s, cy - 12 * s), (cx - 9 * s, cy + 12 * s),
                (cx + 14 * s, cy)], fill=(255, 255, 255))
    elif kind == 1:
        pts = []
        for i in range(41):
            a = i / 40 * 2 * math.pi
            x = 16 * math.sin(a) ** 3
            y = (13 * math.cos(a) - 5 * math.cos(2 * a)
                 - 2 * math.cos(3 * a) - math.cos(4 * a))
            pts.append((cx + x * 1.55 * s, cy - y * 1.55 * s))
        c.poly(pts, fill=RED)
    else:
        r = 21 * s
        c.d.pieslice([cx - r, cy - r - 4 * s, cx + r, cy + r - 4 * s],
                     start=180, end=360, fill=ORANGE)
        c.rect(cx - r, cy - 6 * s, 2 * r, 20 * s, fill=ORANGE, outline=None,
               width=1, r=int(6 * s), jitter=0)
        c.circle(cx, cy - r - 8 * s, 5 * s, fill=ORANGE, outline=None,
                 width=1)
        c.circle(cx, cy + 20 * s, 6 * s, fill=ORANGE, outline=None, width=1)


def draw_end(u):
    if u < 0.95:
        scene = draw(min(DUR - 0.01, DUR - 0.35 + u * 0.35))
        dim = lerp(1.0, 0.30, seg(u, 0.0, 0.55))
        k = seg(u, 0.55, 0.95)
        a = np.asarray(scene).astype(np.float32) * dim
        if k > 0:
            b = np.asarray(_background(DUR + u)).astype(np.float32)
            a = a * (1 - k) + b * k
        img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    else:
        img = _background(DUR + u)
    c = S.Canvas(S.Cam(), paper=False)
    c.img = img
    c.d = ImageDraw.Draw(c.img)
    layout_log.CURRENT["c"] = c
    if u >= 0.15:
        s = _pop_scale(u, 0.15)
        c.text(480, 742, WISDOM_A, size=int(58 * s), color=WHITE,
               anchor="mm", font=F_EN, maxw=880)
        c.text(480, 842, WISDOM_B, size=int(90 * s), color=RED,
               anchor="mm", font=F_EN, maxw=820)
    rw = 420 * ease_out(seg(u, 0.45, 0.78))
    if rw > 4:
        c.line([(480 - rw / 2, 932), (480 + rw / 2, 932)], w=5,
               color=ORANGE, jitter=0)
    if u >= 0.95:
        s = _pop_scale(u, 0.95)
        c.text(480, 1006, SLOGAN_LINES[0], size=int(62 * s), color=WHITE,
               anchor="mm", font=F_EN, maxw=840)
        c.text(480, 1088, SLOGAN_LINES[1], size=int(78 * s), color=ORANGE,
               anchor="mm", font=F_EN, maxw=840)
    if u >= 1.18:
        size = 40
        while size > 26:
            widths = [c.textw(lab, size, F_EN) + 118 for lab in CTA_LABELS]
            if sum(widths) + 2 * 22 <= 800:
                break
            size -= 2
        total_w = sum(widths) + 2 * 22
        x = 480 - total_w / 2
        cy = 1196
        for i, (lab, w) in enumerate(zip(CTA_LABELS, widths)):
            t0 = 1.18 + i * 0.12
            if u < t0:
                x += w + 22
                continue
            s = _pop_scale(u, t0, 0.26)
            if i == 0 and u > 1.62:
                s *= 1.0 + 0.022 * math.sin((u - 1.62) * 11.0)
            pw, ph = w * s, 94 * s
            pcx = x + w / 2
            c.rect(pcx - pw / 2, cy - ph / 2, pw, ph, fill=(24, 24, 30),
                   outline=(96, 96, 104), width=3, r=int(42 * s), jitter=0)
            _cta_icon(c, i, pcx - pw / 2 + 52 * s, cy, s)
            c.text(pcx - pw / 2 + 92 * s, cy, lab, size=int(size * s),
                   color=WHITE, anchor="lm", font=F_EN)
            x += w + 22
    return c.img


def _render_lowmem(draw_fn, out_path, wav_path, dur):
    out_path = S.resolve_out(out_path)
    frames_dir = Path(out_path).parent / (Path(out_path).stem + "_frames")
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True, exist_ok=True)
    n = int(round(dur * FPS))
    lframes, kframes = [], []
    layout_log.CURRENT["c"] = None
    for i in range(n):
        t = i / FPS
        img = draw_fn(t)
        img.save(frames_dir / f"f_{i:04d}.png")
        if i % layout_log.SAMPLE_EVERY == 0 and \
                layout_log.CURRENT.get("c") is not None:
            cur = layout_log.CURRENT["c"]
            lframes.append(dict(t=round(t, 2), items=list(cur.log)))
            if cur.kin_actors or cur.kin_props:
                kframes.append(dict(t=round(t, 2),
                                    ground_scroll_x=round(
                                        cur.ground_scroll_x, 2),
                                    actors=list(cur.kin_actors),
                                    props=list(cur.kin_props)))
        if i % 90 == 0:
            print(f"  frame {i}/{n} t={t:.1f}s", flush=True)
    layout_log.dump(lframes, os.path.splitext(out_path)[0] + ".labels.json")
    if kframes:
        layout_log.dump(kframes,
                        os.path.splitext(out_path)[0] + ".kinematics.json")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
           "-i", str(frames_dir / "f_%04d.png")]
    if wav_path:
        cmd += ["-i", wav_path]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-threads", "1",
            "-x264-params", "mbtree=0", "-crf", "20", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart"]
    if wav_path:
        cmd += ["-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += [out_path]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"ffmpeg encode failed: {res.stderr[-2000:]}")
    print(f"{out_path}: {n} frames, {os.path.getsize(out_path) / 1e6:.1f} MB")
    return out_path

# --- audio (100% original synth) ----------------------------------------------
def _cues(foley):
    return [
        {"f": foley["step"], "t": 0.2, "g": 0.6},
        {"f": foley["ding"], "t": 2.4, "g": 0.6},
        {"f": foley["thud"], "t": 4.0, "g": 1.0},
        {"f": foley["step"], "t": 5.8, "g": 0.5},
        {"f": foley["ding"], "t": 7.6, "g": 0.7},
        {"f": foley["ok"], "t": 9.6, "g": 0.95},
        {"f": foley["ding"], "t": 11.6, "g": 0.65},
        {"f": foley["ok"], "t": 13.6, "g": 0.85},
        {"f": foley["thud"], "t": 15.6, "g": 1.0},
        {"f": foley["ok"], "t": 17.8, "g": 0.9},
        {"f": foley["ding"], "t": 20.0, "g": 0.7},
        {"f": foley["ok"], "t": 22.2, "g": 0.95},
        {"f": foley["ding"], "t": 24.4, "g": 0.65},
        {"f": foley["ding"], "t": 26.6, "g": 0.65},
        {"f": foley["ding"], "t": DUR + 0.15, "g": 0.7},
        {"f": foley["ok"], "t": DUR + 0.95, "g": 0.85},
        {"f": foley["thud"], "t": DUR + 1.18, "g": 0.55},
    ]


def _write_listen(mp4_path):
    rows = [
        ("0:00", "Synth pulse bed; PLANNER/PROCRASTINATOR labels and LATER 5 - DONE 1 counters live, box creaks."),
        ("0:04", "Beat drop + thud: ONE MORE FELL TODAY. first payoff."),
        ("0:07", "Ding: THE PLANNER STARTED SMALL."),
        ("0:09", "Bed ducks then chime drop: ONE BOX. ONE CHECK."),
        ("0:15", "Thud: THE WALL STARTED LEANING."),
        ("0:17", "Chime: THEN HE OPENED ONE. light spills out."),
        ("0:22", "Chime drop: HE TOOK IT TODAY. box flips to DONE."),
        ("0:32", "Bed dips; ding as wisdom pops: Later called itself rest."),
        ("0:33", "Chime: THE SMART WAY IS THE EASY WAY.; thud under CTA."),
    ]
    lines = ["# LISTEN - film_achieve", "", "| Time | What was heard |",
             "|------|---------------|"]
    lines += [f"| {t} | {d} |" for t, d in rows]
    Path(os.path.splitext(mp4_path)[0] + "_LISTEN.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")


def main():
    out_dir = Path(S.resolve_out(f"out/{TAG}.mp4")).parent.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    bed = str(out_dir / f"{TAG}_bed.wav")
    print("synth bed ...", flush=True)
    synth_groove_bed(bed, duration=TOTAL + 0.5, bpm=124.0, style="tense")
    print("foley pack ...", flush=True)
    foley = synth_foley_pack(str(out_dir / f"{TAG}_foley"))
    wav_out = str(out_dir / f"{TAG}_mix.wav")
    print("mix ...", flush=True)
    envelope = [(0, 0.0), (0.25, 0.85), (3.85, 0.85), (3.95, 0.25),
                (4.05, 1.2), (9.45, 0.95), (9.55, 0.30), (9.65, 1.2),
                (15.45, 1.05), (15.65, 1.2), (22.05, 1.0), (22.25, 1.18),
                (29.6, 1.0),
                (DUR, 0.5), (DUR + 0.9, 0.72), (TOTAL - 0.35, 0.45),
                (TOTAL, 0.0)]
    A.build(TOTAL, bed, envelope, _cues(foley), out=wav_out)
    lim = str(out_dir / f"{TAG}_mix_lim.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav_out,
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,"
                           "alimiter=limit=0.84:level=false", lim], check=True)
    print("render (low-memory two-phase) ...", flush=True)
    mp4 = _render_lowmem(
        lambda t: draw(t) if t < DUR else draw_end(t - DUR),
        f"out/{TAG}.mp4", lim, TOTAL)
    print("motion strip ...", flush=True)
    make_motion_strip(mp4)
    _write_listen(mp4)
    print(f"DONE {mp4}")


if __name__ == "__main__":
    main()
