"""film_brick.py - Brick by brick: consistency vs intensity.

Source structure: 5RgOjkGGWVU "Brick by brick" (Simply Animated,
10,942,212 views verified 2026-12-14, source 0:32). Small repeated
bricks accumulate toward a castle; steady consistency wins vs
intensity dumping/collapsing. People-pleaser/boundary beat skipped
(overlaps queued film). Source motion not locally measured (no profile).

Original animation + 100% original synthesized audio. ENGLISH ONLY.
32.0 s story + 2.0 s user-ordered end sequence (wisdom / slogan /
CTA) = 34.0 s. BRICKS 1 vs 100 counter and STEADY/INTENSE labels
live frame 1, first payoff (dumped pile collapses) at 4.0 s, beat
drops at 15.6 s / 22.2 s, verdict SMALL STEPS BUILD CASTLES.
Identity #0B0B10 / white / #FF3B30 / #FFAA3C.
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
TAG = "film_brick"
FLOOR = 1640.0

WISDOM_A = "Small called itself"
WISDOM_B = "useless."
SLOGAN_LINES = ("THE SMART WAY IS", "THE EASY WAY.")
CTA_LABELS = ("SUBSCRIBE", "LIKE", "REMEMBER")
RED = (255, 59, 48)
ORANGE = (255, 170, 60)
VOID = (11, 11, 16)
WHITE = (245, 243, 238)
STONE_L = (66, 62, 78)
H_RIG = 360.0

CAPTIONS = [
    (0.2, 2.2, "hero", "ONE BRICK A DAY.", "ONE"),
    (2.4, 3.9, "hero", "HE DUMPED A HUNDRED.", "HUNDRED."),
    (4.0, 5.6, "hero", "HIS PILE COLLAPSED.", "COLLAPSED."),
    (5.8, 7.4, "hero", "SMALL LOOKED USELESS.", "USELESS."),
    (7.6, 9.4, "hero", "HE PLACED ONE MORE.", "ONE"),
    (9.6, 11.4, "hero", "DAY 30. A WALL.", "WALL."),
    (11.6, 13.4, "hero", "INTENSITY QUIT AGAIN.", "QUIT"),
    (13.6, 15.4, "hero", "ONE BRICK. EVERY DAY.", "EVERY"),
    (15.6, 17.6, "hero", "DAY 100. A TOWER.", "TOWER."),
    (17.8, 19.8, "hero", "RAIN TESTED BOTH.", "RAIN"),
    (20.0, 22.0, "hero", "THE TOWER STOOD.", "STOOD."),
    (22.2, 24.2, "hero", "DAY 365. A CASTLE.", "CASTLE."),
    (24.4, 26.4, "hero", "NOT FAST. JUST STEADY.", "STEADY."),
    (26.6, 28.6, "hero", "BRICK BY BRICK WINS.", "WINS."),
    (30.6, 31.9, "hero", "WHAT IS YOUR ONE BRICK?", "ONE"),
]

BRICK_KEYS = [(0.0, 1), (7.6, 2), (9.6, 30), (13.6, 60), (15.6, 100),
              (20.0, 180), (22.2, 365), (32.0, 365)]
ROW_KEYS = [(0.0, 0.15), (7.4, 0.15), (9.6, 3.0), (13.6, 5.0),
            (15.6, 9.0), (20.0, 10.0), (22.2, 12.0), (32.0, 12.0)]
HERO_X = [(0.0, 205.0), (9.6, 205.0), (15.6, 190.0), (22.2, 175.0),
          (26.6, 330.0), (32.0, 330.0)]
FOE_X = [(0.0, 665.0), (11.6, 665.0), (13.6, 1140.0), (24.4, 1140.0),
         (26.4, 945.0), (32.0, 945.0)]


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



def _hero_joints(t):
    x = _keys(HERO_X, t)
    if t < 9.6:
        walk, lean, head_dy, crouch = 0.0, 14.0, 10.0, 52.0
    elif t < 22.2:
        walk, lean, head_dy, crouch = 0.0, 8.0, 2.0, 14.0
    elif t < 26.6:
        walk, lean, head_dy, crouch = 0.15, 2.0, -6.0, 0.0
    else:
        walk, lean, head_dy, crouch = 0.0, 2.0, -4.0, 0.0
    j = _joints(x, FLOOR, t, lean=lean, head_dy=head_dy, walk=walk,
                facing=1, crouch=crouch)
    sh = j["shoulder"]
    if t < 22.2:  # placing a brick: front hand reaches to the structure
        reach = 0.5 + 0.5 * math.sin(t * 2.4)
        top_y = FLOOR - _keys(ROW_KEYS, t) * 42 - 26
        j["handF"] = (sh[0] + 96 + 26 * reach,
                      lerp(sh[1] + 96, max(top_y, sh[1] - 60), 0.55))
        j["handB"] = (sh[0] - 38, sh[1] + 108)
    elif t < 26.6:  # celebration arms up
        w = math.sin(t * 5.0) * 12
        j["handF"] = (sh[0] + 74, sh[1] - 120 + w)
        j["handB"] = (sh[0] - 74, sh[1] - 120 - w)
    else:  # arms open: brick by brick
        w = math.sin(t * 3.0) * 8
        j["handF"] = (sh[0] + 106, sh[1] - 50 + w)
        j["handB"] = (sh[0] - 106, sh[1] - 50 - w)
    return j, 1


def _foe_joints(t):
    x = _keys(FOE_X, t)
    if t < 2.4:      # tipping the wheelbarrow
        walk, lean, head_dy, crouch, facing = 0.0, 20.0, 6.0, 18.0, 1
    elif t < 4.0:    # proud of the pile
        walk, lean, head_dy, crouch, facing = 0.0, -4.0, -8.0, 0.0, 1
    elif t < 11.6:   # slumped by the rubble
        walk, lean, head_dy, crouch, facing = 0.0, 8.0, 26.0, 34.0, 1
    elif t < 24.4:   # quits, walks off right
        walk, lean, head_dy, crouch, facing = 0.9, 10.0, 16.0, 6.0, 1
    else:            # returns amazed at the castle
        walk, lean, head_dy, crouch, facing = 0.25, 2.0, -8.0, 0.0, -1
    bob = abs(math.sin(t * 7.0)) * 8 * walk
    if walk < 0.05:  # never a frozen actor: weight-shift sway
        x = x + 9 * math.sin(t * 2.6)
        crouch = crouch + 5 * (0.5 + 0.5 * math.sin(t * 3.4))
    j = _joints(x, FLOOR, t, lean=lean, head_dy=head_dy, walk=walk,
                bob=bob, facing=facing, crouch=crouch, phase=2.1)
    sh, hd = j["shoulder"], j["head"]
    if t < 2.4:
        j["handF"] = (sh[0] + 118, sh[1] + 66)
        j["handB"] = (sh[0] + 92, sh[1] + 104)
    elif t < 4.0:    # arms crossed proud
        j["handF"] = (sh[0] - 16, sh[1] + 58)
        j["handB"] = (sh[0] + 22, sh[1] + 84)
    elif 5.8 <= t < 11.6:  # head in hands
        j["handF"] = (hd[0] + 34, hd[1] + 16)
        j["handB"] = (hd[0] - 34, hd[1] + 16)
    elif t >= 24.4:  # hands on head, amazed
        j["handF"] = (hd[0] + 40, hd[1] - 26)
        j["handB"] = (hd[0] - 40, hd[1] - 26)
    return j, facing


def _set(c, t):
    sun = seg(t, 19.0, 26.0)
    if sun > 0:
        c.radial_halo(360, 1180 - 260 * sun, r=460, color=(255, 170, 60),
                      core_r=52, core_color=(255, 236, 200),
                      intensity=0.34 * sun, y_min=300, y_max=FLOOR)
        c.circle(150, 620 - 90 * sun, 52, fill=(255, 214, 140),
                 outline=ORANGE, width=4)
    else:
        c.circle(150, 560, 54, fill=(232, 230, 214), outline=None, width=1)
        c.circle(178, 543, 46, fill=(16, 15, 24), outline=None, width=1)
    # distant hills, two planes
    c.poly([(0, FLOOR), (0, 1330), (300, 1210), (620, 1340), (900, 1230),
            (W, 1350), (W, FLOOR)], fill=(24, 23, 38))
    c.poly([(0, FLOOR), (0, 1460), (380, 1380), (760, 1470), (W, 1400),
            (W, FLOOR)], fill=(30, 29, 44))
    # ground + centre split line
    c.poly([(0, FLOOR), (W, FLOOR), (W, H), (0, H)], fill=(34, 32, 44))
    c.line([(0, FLOOR), (W, FLOOR)], w=7, color=STONE_L, jitter=0)
    for i in range(9):
        y0 = 1180 + i * 52
        c.line([(540, y0), (540, y0 + 30)], w=6, color=(90, 86, 104),
               jitter=0)
    for i in range(10):
        gx = 40 + i * 104 + 10 * math.sin(t * 1.8 + i)
        c.line([(gx, FLOOR), (gx - 10, FLOOR - 32)], w=5,
               color=(70, 140, 90), jitter=0)
        c.line([(gx + 12, FLOOR), (gx + 22, FLOOR - 26)], w=5,
               color=(70, 140, 90), jitter=0)
    if t >= 23.0:
        for i in range(4):
            bx = 240 + i * 130 + 24 * math.sin(t * 0.7 + i * 2.0)
            by = 520 + i * 40 + 14 * math.sin(t * 1.3 + i)
            flap = math.sin(t * 6.0 + i * 1.7) * 12
            c.line([(bx - 30, by + flap), (bx, by), (bx + 30, by + flap)],
                   w=6, color=WHITE, jitter=0)


BRICK_COLS = [(196, 96, 52), (178, 82, 46), (210, 110, 60), (164, 74, 42)]


def _brick(c, x, y, w=62, h=30, col=None, glow=False):
    col = col or BRICK_COLS[0]
    if glow:
        c.radial_halo(x + w / 2, y + h / 2, r=120, color=(255, 170, 60),
                      core_r=8, core_color=(255, 236, 200), intensity=0.4,
                      y_min=y - 140, y_max=y + 160)
    c.rect(x, y, w, h, fill=col, outline=(92, 44, 26), width=3, r=5,
           jitter=0)
    c.line([(x + 8, y + h / 2), (x + w - 8, y + h / 2)], w=3,
           color=(232, 150, 100), jitter=0)


def _structure(c, t):
    rows = _keys(ROW_KEYS, t)
    cx = 375.0
    castle = ease_out(seg(t, 22.2, 23.6))
    width = lerp(250.0, 190.0, seg(t, 9.6, 15.6)) + 150 * castle
    bh = 42.0
    rng = random.Random(7)
    full = int(rows)
    for r in range(full):
        y = FLOOR - (r + 1) * bh
        n = max(2, int(width // 66))
        off = (r % 2) * 33
        for i in range(n):
            x = cx - width / 2 + i * 66 + off - 16
            if x + 62 > cx + width / 2 + 20:
                continue
            _brick(c, x, y + 2, 62, 38, BRICK_COLS[(r + i) % 4])
    if rows - full > 0.05 and full >= 1:  # top row rising
        y = FLOOR - (full + 1) * bh + (1 - (rows - full)) * bh
        _brick(c, cx - 31, y + 2, 62, 38, BRICK_COLS[full % 4], glow=True)
    if rows < 1:  # the one tiny brick, glowing
        _brick(c, cx - 31, FLOOR - 32, 62, 30, (232, 130, 66), glow=True)
    top_y = FLOOR - rows * bh
    if castle > 0:
        for tx in (cx - width / 2 - 6, cx + width / 2 - 74):
            th = 150 * castle
            c.rect(tx, top_y - th + 60, 80, th + rows * bh - 60,
                   fill=(150, 76, 46), outline=(92, 44, 26), width=4, r=8,
                   jitter=0)
            for k in range(3):
                c.rect(tx + 4 + k * 27, top_y - th + 34, 20, 30,
                       fill=(178, 92, 54), outline=(92, 44, 26), width=3,
                       r=4, jitter=0)
            # flag
            fx, fy = tx + 40, top_y - th + 34
            c.line([(fx, fy), (fx, fy - 74)], w=6, color=WHITE, jitter=0)
            wave = 10 * math.sin(t * 6.0 + tx)
            c.poly([(fx, fy - 74), (fx + 62, fy - 58 + wave),
                    (fx, fy - 40)], fill=RED)
        for k in range(5):  # battlements on the keep
            c.rect(cx - width / 2 + 14 + k * (width - 48) / 4, top_y - 30,
                   34, 32, fill=(178, 92, 54), outline=(92, 44, 26),
                   width=3, r=4, jitter=0)
        # glowing gate + windows
        c.rect(cx - 42, FLOOR - 150, 84, 150, fill=(255, 214, 140),
               outline=ORANGE, width=5, r=36, jitter=0)
        for wx, wy in ((cx - 110, FLOOR - 300), (cx + 84, FLOOR - 300),
                       (cx - 13, FLOOR - 380)):
            c.rect(wx, wy, 26, 40, fill=(255, 226, 170), outline=ORANGE,
                   width=3, r=10, jitter=0)
        for k in range(8):  # sparkles
            a = k / 8 * 2 * math.pi + t * 1.7
            c.circle(cx + math.cos(a) * 230, top_y - 60 + math.sin(a) * 110,
                     6, fill=ORANGE, outline=None, width=1)


def _pile(c, t):
    cx = 885.0
    if t < 4.0:
        hgt = lerp(60.0, 330.0, ease_out(seg(t, 0.0, 2.6)))
        wid = lerp(150.0, 250.0, ease_out(seg(t, 0.0, 2.6)))
    else:  # collapse at 4.0, rain melts it further
        u = ease_out(seg(t, 4.0, 5.0))
        hgt = lerp(330.0, 92.0, u)
        wid = lerp(250.0, 320.0, u)
        melt = seg(t, 17.8, 20.0)
        hgt *= (1 - 0.45 * melt)
    rng = random.Random(31)
    for i in range(46):
        fx = rng.uniform(-0.5, 0.5)
        fy = rng.random() ** 1.6
        x = cx + fx * wid * (1 - 0.55 * fy) - 31
        y = FLOOR - 30 - fy * hgt
        _brick(c, x, y, 62, 30, (120, 108, 104) if i % 3 else (150, 96, 66))
    if 4.0 <= t < 6.2:  # collapse dust
        for i in range(7):
            u = seg(t, 4.0, 6.2)
            dx = (i - 3) * 58 * u
            c.circle(cx + dx, FLOOR - 60 - 90 * math.sin(u * math.pi) - i * 8,
                     22 + 40 * u, fill=(130, 124, 120), outline=None,
                     width=1)


def _barrow(c, t):
    if t >= 13.6:
        return
    x, y = 800.0, FLOOR - 96
    tip = ease_io(seg(t, 0.4, 2.4)) * (1 - seg(t, 4.0, 5.2))
    lift = tip * 56
    c.poly([(x - 110, y - 84 - lift), (x + 120, y - 84),
            (x + 84, y), (x - 70, y - lift * 0.4)],
           fill=(52, 96, 70), outline=(30, 58, 42), width=5)
    if t < 2.4:  # bricks pouring out
        for i in range(6):
            u = ((t * 1.4) + i / 6.0) % 1.0
            bx = x + 110 + 60 * u
            by = y - 70 + 190 * u * u
            _brick(c, bx, by, 52, 26, BRICK_COLS[i % 4])
    c.circle(x + 66, FLOOR - 40, 40, fill=(16, 16, 20),
             outline=(120, 120, 130), width=6)
    c.circle(x + 66, FLOOR - 40, 14, fill=(150, 152, 158), outline=None,
             width=1)
    c.line([(x - 70, y - lift * 0.4), (x - 148, y + 26 - lift)], w=9,
           color=STONE_L, jitter=0)
    c.line([(x - 40, y), (x - 52, FLOOR)], w=9, color=STONE_L, jitter=0)


def _rain(c, t):
    if not (17.8 <= t < 20.4):
        return
    rng = random.Random(99)
    fade = seg(t, 17.8, 18.4) * (1 - seg(t, 19.8, 20.4))
    for i in range(90):
        bx = rng.uniform(0, W)
        speed = rng.uniform(900, 1300)
        by = (rng.uniform(0, H) + speed * (t - 17.8)) % 1500 + 240
        c.line([(bx, by), (bx - 16, by + 52)], w=4,
               color=(150, 190, 230), jitter=0)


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



def draw(t, hud=True):
    c = S.Canvas(S.Cam(), paper=False)
    c.img = _background(t)
    c.d = ImageDraw.Draw(c.img)
    layout_log.CURRENT["c"] = c

    j, facing = _hero_joints(t)
    fj, ffacing = _foe_joints(t)
    _set(c, t)
    _structure(c, t)
    _pile(c, t)
    _barrow(c, t)

    for jj, fc, accent, aid in ((fj, ffacing, RED, "foe"),
                                (j, facing, ORANGE, "hero")):
        if jj["x"] > 1120:
            continue
        c.shadow_oval(jj["x"], jj["y"] + 6, 140, 12, alpha=130)
        c.character_25d(jj["hip"], jj["shoulder"], jj["head"], jj["footF"],
                        jj["footB"], jj["handF"], jj["handB"], h=H_RIG,
                        facing=fc, facing_mode="side", ground_y=jj["y"],
                        body_col=WHITE, accent_col=accent,
                        rim_col=(255, 220, 160), actor_id=aid,
                        mode="stand", style="stick_outlined")
        c.circle(jj["head"][0] + 20 * fc, jj["head"][1] - 4, 7,
                 fill=(18, 18, 22), outline=None, width=1)
    # glowing brick in hero hand while placing
    if t < 22.2:
        hx, hy = j["handF"]
        _brick(c, hx - 26, hy - 14, 52, 26, (232, 130, 66), glow=True)
    if 4.0 <= t < 5.8:  # alarm pop over the collapse
        pop = 1.0 + 0.16 * math.sin(t * 10.0)
        c.text(885, 1120, "!", size=int(84 * pop), color=RED, anchor="mm",
               font=F_EN)
    _rain(c, t)

    if hud:
        for t0, t1, who, text, red in CAPTIONS:
            if t0 <= t < t1:
                _bubble(c, 450, j["head"][1] - 330, text, red)
    if hud:
        c.text(270, 300, "STEADY", size=42, color=ORANGE, anchor="mm",
               font=F_EN)
        foe_lab = "QUIT" if 11.6 <= t < 24.4 else "INTENSE"
        c.text(810, 300, foe_lab, size=42, color=RED, anchor="mm",
               font=F_EN)
    if hud:
        n = int(round(_keys(BRICK_KEYS, t)))
        if t < 4.0:
            head, sub, sub_col = f"BRICKS {n} vs 100", "ONE A DAY vs ALL AT ONCE", RED
        elif t < 15.6:
            head, sub, sub_col = f"BRICKS {n}", "ONE A DAY. EVERY DAY.", ORANGE
        elif t < 22.2:
            head, sub, sub_col = f"BRICKS {n}", "STILL STANDING", ORANGE
        else:
            head, sub, sub_col = "BRICKS 365", "A CASTLE, SLOWLY", ORANGE
        c.text(500, 104, head, size=54, color=WHITE, anchor="mm",
               font=F_EN, maxw=820)
        frac = clamp(n / 365.0, 0.02, 1.0)
        c.rect(300, 146, 400, 14, fill=(52, 50, 62), outline=None,
               width=1, r=7, jitter=0)
        c.rect(300, 146, 400 * frac, 14,
               fill=RED if t < 4.0 else ORANGE, outline=None, width=1,
               r=3, jitter=0)
        c.text(500, 202, sub, size=36, color=sub_col, anchor="mm",
               font=F_EN, maxw=760)
    if t >= 29.6:
        full = "SMALL STEPS BUILD CASTLES."
        n = int(seg(t, 29.6, 30.9) * len(full) + 0.999)
        c.text(500, 438, full[:max(1, n)], size=54, color=WHITE,
               anchor="mm", font=F_EN, maxw=900)
    return c.img


# --- standard end sequence (template: film_revenge draw_end) ------------------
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




def _cues(foley):
    return [
        {"f": foley["step"], "t": 0.2, "g": 0.6},
        {"f": foley["ding"], "t": 2.4, "g": 0.6},
        {"f": foley["thud"], "t": 4.0, "g": 1.0},
        {"f": foley["step"], "t": 5.8, "g": 0.5},
        {"f": foley["ding"], "t": 7.6, "g": 0.7},
        {"f": foley["ding"], "t": 9.6, "g": 0.8},
        {"f": foley["step"], "t": 11.6, "g": 0.55},
        {"f": foley["ding"], "t": 13.6, "g": 0.65},
        {"f": foley["ok"], "t": 15.6, "g": 0.95},
        {"f": foley["step"], "t": 17.8, "g": 0.6},
        {"f": foley["ok"], "t": 20.0, "g": 0.85},
        {"f": foley["ok"], "t": 22.2, "g": 1.0},
        {"f": foley["ding"], "t": 24.4, "g": 0.65},
        {"f": foley["ding"], "t": 26.6, "g": 0.7},
        {"f": foley["ding"], "t": DUR + 0.15, "g": 0.7},
        {"f": foley["ok"], "t": DUR + 0.95, "g": 0.85},
        {"f": foley["thud"], "t": DUR + 1.18, "g": 0.55},
    ]


def _write_listen(mp4_path):
    rows = [
        ("0:00", "Synth pulse bed; STEADY/INTENSE labels and BRICKS 1 vs 100 counter live, brick tap."),
        ("0:04", "Beat drop + thud: HIS PILE COLLAPSED. first payoff."),
        ("0:09", "Ding: DAY 30. A WALL."),
        ("0:15", "Bed ducks then chime drop: DAY 100. A TOWER."),
        ("0:17", "Rain foley layer: RAIN TESTED BOTH."),
        ("0:22", "Chime drop: DAY 365. A CASTLE."),
        ("0:32", "Bed dips; ding as wisdom pops: Small called itself useless."),
        ("0:33", "Chime: THE SMART WAY IS THE EASY WAY.; thud under CTA."),
    ]
    lines = ["# LISTEN — film_brick", "", "| Time | What was heard |",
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
                (4.05, 1.2), (15.45, 0.95), (15.55, 0.30), (15.65, 1.2),
                (22.05, 1.0), (22.25, 1.2), (29.6, 1.0),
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
