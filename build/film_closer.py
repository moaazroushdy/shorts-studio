"""film_closer.py - You're Closer Than You Think, unseen-work vignette.

Source structure: rSerD33eDTQ "You're Closer Than You Think" (Simply
Animated, 10,940,328 views verified 2026-12-14, source 0:49). What
people see (stage success / applause) vs the unseen work behind it
(roots / dark training); the consistent unseen worker wins. Source
motion was not locally measured (no profile).

HOOK (hook-taxonomy-mandatory, declared before script): split-contrast
+ anticipation. Frame 0: right stage applause under spotlights vs left
dark unseen grind, SEEN / UNSEEN labels and UNSEEN DAYS + APPLAUSE
counters live frame 1, first line "THEY CLAPPED FOR HIM.", question:
will the work nobody sees ever arrive? Stakes: years invisible vs one
moment of applause. First payoff 4.0 s (lights off, crowd gone, he
keeps working), roots reveal beat drop 9.6 s, big payoff 22.2-24.4 s
(same stage, new light, louder applause), verdict YOU ARE CLOSER.

Original animation + 100% original synthesized audio. ENGLISH ONLY.
32.0 s story + 2.0 s end sequence = 34.0 s. Identity
#0B0B10 / white / #FF3B30 / #FFAA3C. Skills: studio,
legendary-viral-shorts, viral-video-system Stage 0/1/2/3 +
keyword-outlier-recommendations, hook-taxonomy-mandatory,
captions-artistry, viral-thumbnails, shorts-playbook.
"""
import math
import os
import random
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from PIL import Image, ImageDraw
import studio as S
from studio import lerp, clamp, seg, ease_io, ease_out, F_LAT, W, H
F_EN = F_LAT
import audio as A
from synth_audio import synth_groove_bed, synth_foley_pack
import layout_log
from motion_qa import make_motion_strip
import film_trust as F  # shared joints/bubble/background/render helpers

DUR = 32.0
END_DUR = 2.0
TOTAL = DUR + END_DUR
FPS = 30
TAG = "film_closer"
FLOOR = 1640.0
STAGE_Y = 1500.0

WISDOM_A = "Unseen called itself"
WISDOM_B = "worthless."
SLOGAN_LINES = ("THE SMART WAY IS", "THE EASY WAY.")
CTA_LABELS = ("SUBSCRIBE", "LIKE", "REMEMBER")
RED = (255, 59, 48)
ORANGE = (255, 170, 60)
WHITE = (245, 243, 238)
STONE_L = (66, 62, 78)
H_RIG = 360.0

# hero: unseen grind left, walks to stage 20-24.4s, stands in light
HERO_X = [(0.0, 265.0), (19.8, 265.0), (22.2, 560.0), (24.4, 770.0),
          (32.0, 770.0)]
HERO_Y = [(0.0, FLOOR), (22.2, FLOOR), (24.4, STAGE_Y), (32.0, STAGE_Y)]
# star: on stage, exits right when lights die, never returns
STAR_X = [(0.0, 800.0), (4.0, 800.0), (6.4, 1180.0), (32.0, 1180.0)]

# (t0, t1, speaker, text, red_word) - every caption <=6 words, one red word
CAPTIONS = [
    (0.2, 2.2, "hero", "THEY CLAPPED FOR HIM.", "CLAPPED"),
    (2.4, 3.9, "hero", "NOBODY SAW THE WORK.", "WORK."),
    (4.0, 5.6, "hero", "LIGHTS OFF. CROWD GONE.", "GONE."),
    (5.8, 7.4, "hero", "HE KEPT WORKING ALONE.", "ALONE."),
    (7.6, 9.4, "hero", "DAY AFTER UNSEEN DAY.", "UNSEEN"),
    (9.6, 11.4, "hero", "ROOTS GREW IN DARKNESS.", "ROOTS"),
    (11.6, 13.4, "hero", "NO APPLAUSE. JUST PROGRESS.", "PROGRESS."),
    (13.6, 15.4, "hero", "THE SPROUT BROKE THROUGH.", "SPROUT"),
    (15.6, 17.6, "hero", "CLOSER THAN HE THOUGHT.", "CLOSER"),
    (17.8, 19.8, "hero", "THE TREE KEPT RISING.", "RISING."),
    (20.0, 22.0, "hero", "HIS TURN CAME QUIETLY.", "TURN"),
    (22.2, 24.2, "hero", "SAME STAGE. NEW LIGHT.", "LIGHT."),
    (24.4, 26.4, "hero", "NOW THEY CLAPPED LOUDER.", "LOUDER."),
    (26.6, 28.6, "hero", "UNSEEN WORK BECAME VISIBLE.", "VISIBLE."),
    (30.6, 31.9, "hero", "WHO IS WORKING UNSEEN?", "UNSEEN?"),
]

_keys = F._keys
_background = F._background
_joints = F._joints
_bubble = F._bubble


def _hero_joints(t):
    x, y = _keys(HERO_X, t), _keys(HERO_Y, t)
    if t < 19.8:  # dark grind: lifting a stone, cycle ~1.8s
        lift = 0.5 + 0.5 * math.sin(t * 3.5)
        walk, lean, crouch = 0.0, 12.0 - 8.0 * lift, 26.0 * (1 - lift)
        j = _joints(x, y, t, lean=lean, head_dy=8 - 10 * lift, walk=walk,
                    crouch=crouch, facing=1)
        sh = j["shoulder"]
        sy = lerp(FLOOR - 70, sh[1] - 150, lift)
        j["handF"] = (x + 78, sy + 30)
        j["handB"] = (x + 30, sy + 44)
        j["stone"] = (x + 62, sy)
    elif t < 24.4:  # walks quietly to the stage
        j = _joints(x, y, t, lean=8.0, walk=0.85,
                    bob=abs(math.sin(t * 7.0)) * 8, facing=1)
        j["stone"] = None
    else:  # in the light, arms open to the applause
        j = _joints(x, y, t, lean=2.0, head_dy=-6.0, walk=0.0, facing=1)
        sh = j["shoulder"]
        w = math.sin(t * 3.2) * 10
        j["handF"] = (sh[0] + 104, sh[1] - 96 + w)
        j["handB"] = (sh[0] - 104, sh[1] - 96 - w)
        j["stone"] = None
    return j


def _star_joints(t):
    x = _keys(STAR_X, t)
    if t < 4.0:
        j = _joints(x, STAGE_Y, t, lean=2.0, head_dy=-6.0, walk=0.0,
                    facing=-1)
        sh = j["shoulder"]
        w = math.sin(t * 4.0) * 12
        j["handF"] = (sh[0] - 96, sh[1] - 120 + w)
        j["handB"] = (sh[0] + 96, sh[1] - 120 - w)
    else:
        j = _joints(x, STAGE_Y, t, lean=10.0, head_dy=14.0, walk=0.9,
                    bob=abs(math.sin(t * 7.0)) * 8, facing=1)
    return j


def _applause_on(t):
    return t < 4.0 or t >= 24.4


def _set(c, t):
    # moon over the dark side; sunrise halo grows with the tree
    c.circle(150, 560, 50, fill=(232, 230, 214), outline=None, width=1)
    c.circle(176, 544, 43, fill=(16, 15, 24), outline=None, width=1)
    sun = seg(t, 15.6, 24.4)
    if sun > 0:
        c.radial_halo(770, 980 - 140 * sun, r=420, color=(255, 170, 60),
                      core_r=40, core_color=(255, 236, 200),
                      intensity=0.34 * sun, y_min=300, y_max=FLOOR)
    # split backdrop: dark grind wall left, stage curtains right
    c.rect(0, 760, 540, FLOOR - 760, fill=(20, 19, 30), outline=None,
           width=1, jitter=0)
    for i in range(5):  # brick courses on the dark wall
        yy = 900 + i * 150
        c.line([(0, yy), (540, yy)], w=4, color=(34, 32, 46), jitter=0)
    curtain = (92, 22, 34) if _applause_on(t) else (44, 18, 28)
    c.rect(600, 700, 480, STAGE_Y - 700, fill=curtain, outline=None,
           width=1, jitter=0)
    for i in range(6):  # curtain folds, swaying
        fx = 640 + i * 78 + 6 * math.sin(t * 1.6 + i)
        c.line([(fx, 700), (fx, STAGE_Y)], w=10,
               color=(64, 16, 26) if _applause_on(t) else (32, 14, 22),
               jitter=0)
    c.rect(600, 700, 480, 46, fill=(120, 30, 44) if _applause_on(t)
           else (52, 22, 34), outline=None, width=1, jitter=0)
    # spotlights while applause lives
    if _applause_on(t):
        cx = 800.0 if t < 4.0 else 770.0
        sway = 26 * math.sin(t * 1.4)
        for sx in (640, 1040):
            c.poly([(sx, 700), (cx + sway - 150, STAGE_Y),
                    (cx + sway + 150, STAGE_Y)],
                   fill=(255, 226, 170))
        c.radial_halo(cx, STAGE_Y - 220, r=330, color=(255, 200, 110),
                      core_r=30, core_color=(255, 240, 210),
                      intensity=0.30, y_min=700, y_max=STAGE_Y)
        c.circle(640, 712, 20, fill=(255, 230, 180), outline=ORANGE, width=3)
        c.circle(1040, 712, 20, fill=(255, 230, 180), outline=ORANGE, width=3)
    # stage platform + steps
    c.rect(580, STAGE_Y, 500, FLOOR - STAGE_Y, fill=(52, 40, 34),
           outline=(96, 74, 54), width=5, jitter=0)
    for i in range(3):
        c.rect(500 + i * 28, STAGE_Y + 46 + i * 32, 84, 30,
               fill=(62, 48, 40), outline=(96, 74, 54), width=3, jitter=0)
    # ground + underground soil band (roots live here)
    c.poly([(0, FLOOR), (W, FLOOR), (W, H), (0, H)], fill=(30, 26, 36))
    c.line([(0, FLOOR), (W, FLOOR)], w=7, color=STONE_L, jitter=0)
    rng = random.Random(29)
    for i in range(26):  # soil pebbles, twinkling faintly
        px, py = rng.uniform(20, W - 20), rng.uniform(FLOOR + 40, H - 60)
        tw = 0.6 + 0.4 * math.sin(t * 2.0 + i * 1.3)
        c.circle(px, py, rng.uniform(3, 7),
                 fill=(int(70 * tw), int(62 * tw), int(80 * tw)),
                 outline=None, width=1)
    # small lamp over the unseen grind (his only light)
    c.line([(96, FLOOR), (96, 1080)], w=9, color=STONE_L, jitter=0)
    c.line([(96, 1080), (168, 1080)], w=9, color=STONE_L, jitter=0)
    c.radial_halo(176, 1092, r=200, color=(255, 170, 60), core_r=14,
                  core_color=(255, 240, 210), intensity=0.26,
                  y_min=860, y_max=FLOOR)
    c.circle(176, 1092, 15, fill=(255, 230, 180), outline=ORANGE, width=3)


def _tree(c, t):
    """Roots underground from 9.6s, sprout 13.6s, tree rises to 19.8s."""
    tx = 430.0
    root_u = ease_out(seg(t, 9.6, 17.6))
    if root_u > 0:
        for k, (dx, dy) in enumerate(((-190, 150), (-110, 210), (0, 240),
                                      (120, 205), (200, 145))):
            ex, ey = tx + dx * root_u, FLOOR + dy * root_u
            mx, my = tx + dx * root_u * 0.5, FLOOR + dy * root_u * 0.55
            c.line([(tx, FLOOR + 6), (mx + 14 * math.sin(t + k), my),
                    (ex, ey)], w=9, color=(150, 104, 62), jitter=0)
            c.circle(ex, ey, 7, fill=ORANGE, outline=None, width=1)
    sprout_u = ease_out(seg(t, 13.6, 15.6))
    tree_u = ease_out(seg(t, 15.6, 20.0))
    if sprout_u > 0 and tree_u < 1.0:
        hgt = 90 * sprout_u + 330 * tree_u
        sway = 8 * math.sin(t * 1.8)
        c.line([(tx, FLOOR), (tx + sway, FLOOR - hgt)], w=13,
               color=(120, 84, 50), jitter=0)
        for sgn in (-1, 1):  # leaves
            lx = tx + sway + sgn * (44 + 60 * tree_u)
            ly = FLOOR - hgt - 26 - 30 * tree_u
            c.circle(lx, ly, 34 + 66 * tree_u, fill=(64, 160, 92),
                     outline=(40, 110, 62), width=4)
        c.circle(tx + sway, FLOOR - hgt - 70 - 60 * tree_u,
                 40 + 80 * tree_u, fill=(78, 184, 104),
                 outline=(40, 110, 62), width=4)
    elif tree_u >= 1.0:
        sway = 8 * math.sin(t * 1.8)
        c.line([(tx, FLOOR), (tx + sway, FLOOR - 420)], w=16,
               color=(120, 84, 50), jitter=0)
        for dx, dy, r in ((-104, -446, 100), (104, -446, 100), (0, -560, 120)):
            c.circle(tx + sway + dx, FLOOR + dy, r, fill=(78, 184, 104),
                     outline=(40, 110, 62), width=4)
        for k in range(6):  # fruit / sparkle in the canopy
            a = k / 6 * 2 * math.pi + t * 0.9
            c.circle(tx + sway + math.cos(a) * 110,
                     FLOOR - 500 + math.sin(a) * 80, 9,
                     fill=ORANGE, outline=None, width=1)


def _audience(c, t):
    if not _applause_on(t):
        return
    for i in range(6):
        hx = 620 + i * 82
        bob = abs(math.sin(t * 6.0 + i * 1.1)) * 14
        hy = 1628 - bob
        c.circle(hx, hy, 34, fill=(16, 15, 22), outline=(70, 66, 84), width=3)
        clap = 16 * math.sin(t * 9.0 + i * 1.7)
        c.circle(hx - 30 + clap * 0.4, hy - 58, 13, fill=WHITE,
                 outline=None, width=1)
        c.circle(hx + 30 - clap * 0.4, hy - 58, 13, fill=WHITE,
                 outline=None, width=1)


def draw(t, hud=True):
    c = S.Canvas(S.Cam(), paper=False)
    c.img = _background(t)
    c.d = ImageDraw.Draw(c.img)
    layout_log.CURRENT["c"] = c

    j = _hero_joints(t)
    _set(c, t)
    _tree(c, t)

    # star (SEEN) until he exits
    if t < 6.4:
        sj = _star_joints(t)
        c.shadow_oval(sj["x"], sj["y"] + 6, 130, 12, alpha=130)
        c.character_25d(sj["hip"], sj["shoulder"], sj["head"], sj["footF"],
                        sj["footB"], sj["handF"], sj["handB"], h=H_RIG,
                        facing=-1 if t < 4.0 else 1, facing_mode="side",
                        ground_y=sj["y"], body_col=(255, 214, 140),
                        accent_col=RED, rim_col=(255, 220, 160),
                        actor_id="star", mode="stand", style="stick_outlined")

    # hero (UNSEEN worker)
    c.shadow_oval(j["x"], j["y"] + 6, 140, 12, alpha=130)
    c.character_25d(j["hip"], j["shoulder"], j["head"], j["footF"],
                    j["footB"], j["handF"], j["handB"], h=H_RIG,
                    facing=1, facing_mode="side", ground_y=j["y"],
                    body_col=WHITE, accent_col=ORANGE,
                    rim_col=(255, 220, 160), actor_id="hero",
                    mode="stand", style="stick_outlined")
    c.circle(j["head"][0] + 20, j["head"][1] - 4, 7, fill=(18, 18, 22),
             outline=None, width=1)
    if j.get("stone"):  # the stone he lifts in the dark
        sx, sy = j["stone"]
        c.circle(sx, sy, 56, fill=(96, 94, 108), outline=(60, 58, 72),
                 width=5)
        c.circle(sx - 18, sy - 16, 16, fill=(128, 126, 140), outline=None,
                 width=1)
        if t >= 5.8:  # sweat / effort sparks while alone
            for k in range(3):
                a = t * 5.0 + k * 2.1
                c.circle(sx + math.cos(a) * 76, sy - 30 + math.sin(a) * 22,
                         5, fill=ORANGE, outline=None, width=1)
    _audience(c, t)
    # relief sparkles in the light
    if t >= 24.4:
        for k in range(6):
            a = k / 6 * 2 * math.pi + t * 1.8
            c.circle(j["head"][0] + math.cos(a) * 110,
                     j["head"][1] - 60 + math.sin(a) * 66, 6,
                     fill=ORANGE, outline=None, width=1)

    # captions (bubbles, <=6 words, one red word)
    if hud:
        for t0, t1, who, text, red in CAPTIONS:
            if t0 <= t < t1:
                _bubble(c, 450, j["head"][1] - 250, text, red)

    # labels live frame 1
    if hud:
        if t < 19.8:
            c.text(265, 300, "UNSEEN", size=42, color=ORANGE, anchor="mm",
                   font=F_EN)
            c.text(800, 300, "SEEN", size=42, color=RED, anchor="mm",
                   font=F_EN)
        else:
            c.text(430, 300, "ROOTS", size=42, color=ORANGE, anchor="mm",
                   font=F_EN)
            c.text(770, 300, "HIS TURN", size=42, color=RED, anchor="mm",
                   font=F_EN)

    # counters live frame 1: UNSEEN DAYS ticking + APPLAUSE state
    if hud:
        days = int(365 * ease_io(seg(t, 0.0, 22.2)))
        head = f"UNSEEN DAYS {days}"
        if t < 4.0:
            sub, sub_col = "APPLAUSE: LOUD", RED
        elif t < 24.4:
            sub, sub_col = "APPLAUSE: 0", RED
        else:
            sub, sub_col = "APPLAUSE: LOUDER", ORANGE
        c.text(500, 104, head, size=54, color=WHITE, anchor="mm",
               font=F_EN, maxw=820)
        c.rect(300, 146, 400, 14, fill=(52, 50, 62), outline=None,
               width=1, r=7, jitter=0)
        frac = seg(t, 0.0, 22.2)
        if frac > 0.02:
            c.rect(300, 146, max(12.0, 400 * frac), 14,
                   fill=RED if t < 24.4 else ORANGE, outline=None,
                   width=1, r=3, jitter=0)
        c.text(500, 202, sub, size=36, color=sub_col, anchor="mm",
               font=F_EN, maxw=720)

    # verdict typewriter
    if t >= 29.6:
        full = "YOU ARE CLOSER."
        n = int(seg(t, 29.6, 30.9) * len(full) + 0.999)
        c.text(500, 438, full[:max(1, n)], size=58, color=WHITE,
               anchor="mm", font=F_EN, maxw=900)
    return c.img


# --- standard end sequence (template: film_trust draw_end) ------------------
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
        s = F._pop_scale(u, 0.15)
        c.text(480, 742, WISDOM_A, size=int(58 * s), color=WHITE,
               anchor="mm", font=F_EN, maxw=880)
        c.text(480, 842, WISDOM_B, size=int(90 * s), color=RED,
               anchor="mm", font=F_EN, maxw=820)
    rw = 420 * ease_out(seg(u, 0.45, 0.78))
    if rw > 4:
        c.line([(480 - rw / 2, 932), (480 + rw / 2, 932)], w=5,
               color=ORANGE, jitter=0)
    if u >= 0.95:
        s = F._pop_scale(u, 0.95)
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
            s = F._pop_scale(u, t0, 0.26)
            if i == 0 and u > 1.62:
                s *= 1.0 + 0.022 * math.sin((u - 1.62) * 11.0)
            pw, ph = w * s, 94 * s
            pcx = x + w / 2
            c.rect(pcx - pw / 2, cy - ph / 2, pw, ph, fill=(24, 24, 30),
                   outline=(96, 96, 104), width=3, r=int(42 * s), jitter=0)
            F._cta_icon(c, i, pcx - pw / 2 + 52 * s, cy, s)
            c.text(pcx - pw / 2 + 92 * s, cy, lab, size=int(size * s),
                   color=WHITE, anchor="lm", font=F_EN)
            x += w + 22
    return c.img


# --- audio (100% original synth) ----------------------------------------------
def _cues(foley):
    return [
        {"f": foley["step"], "t": 0.2, "g": 0.6},
        {"f": foley["ding"], "t": 2.4, "g": 0.6},
        {"f": foley["thud"], "t": 4.0, "g": 1.0},    # lights off drop
        {"f": foley["step"], "t": 5.8, "g": 0.5},
        {"f": foley["ding"], "t": 7.6, "g": 0.6},
        {"f": foley["thud"], "t": 9.6, "g": 1.0},    # roots reveal drop
        {"f": foley["ding"], "t": 11.6, "g": 0.65},
        {"f": foley["ok"], "t": 13.6, "g": 0.85},    # sprout
        {"f": foley["ok"], "t": 15.6, "g": 0.9},     # closer
        {"f": foley["ding"], "t": 17.8, "g": 0.65},
        {"f": foley["step"], "t": 20.0, "g": 0.55},
        {"f": foley["ok"], "t": 22.2, "g": 0.95},    # same stage new light
        {"f": foley["ok"], "t": 24.4, "g": 1.0},     # louder applause
        {"f": foley["ding"], "t": 26.6, "g": 0.65},
        {"f": foley["ding"], "t": DUR + 0.15, "g": 0.7},
        {"f": foley["ok"], "t": DUR + 0.95, "g": 0.85},
        {"f": foley["thud"], "t": DUR + 1.18, "g": 0.55},
    ]


def _write_listen(mp4_path):
    rows = [
        ("0:00", "Synth pulse bed; UNSEEN/SEEN labels, UNSEEN DAYS + APPLAUSE counters live, clapping."),
        ("0:04", "Beat drop + thud: LIGHTS OFF. CROWD GONE. first payoff."),
        ("0:09", "Bed ducks then bass drop: ROOTS GREW IN DARKNESS. reveal."),
        ("0:13", "Chime: THE SPROUT BROKE THROUGH."),
        ("0:22", "Chime: SAME STAGE. NEW LIGHT."),
        ("0:24", "Chime drop: NOW THEY CLAPPED LOUDER."),
        ("0:32", "Bed dips; ding as wisdom pops: Unseen called itself worthless."),
        ("0:33", "Chime: THE SMART WAY IS THE EASY WAY.; thud under CTA."),
    ]
    lines = ["# LISTEN — film_closer", "", "| Time | What was heard |",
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
                (24.25, 1.05), (24.45, 1.2), (29.6, 1.0),
                (DUR, 0.5), (DUR + 0.9, 0.72), (TOTAL - 0.35, 0.45),
                (TOTAL, 0.0)]
    A.build(TOTAL, bed, envelope, _cues(foley), out=wav_out)
    lim = str(out_dir / f"{TAG}_mix_lim.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav_out,
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,"
                           "alimiter=limit=0.84:level=false", lim], check=True)
    print("render (low-memory two-phase) ...", flush=True)
    mp4 = F._render_lowmem(
        lambda t: draw(t) if t < DUR else draw_end(t - DUR),
        f"out/{TAG}.mp4", lim, TOTAL)
    print("motion strip ...", flush=True)
    make_motion_strip(mp4)
    _write_listen(mp4)
    print(f"DONE {mp4}")


if __name__ == "__main__":
    main()
