"""film10 - MOTIVATION / DISCIPLINE / OBSESSION (50.0 s, one alley stage, 0 cuts, no voice).

Built to the shape of MBghiGJ6Gso (50 s, 33,032,053 views read off the page 2026-12-11):
one locked-off stage, three figures hanging from one bar, one counter each, dry then rain
then snow, and the turn at 86% of the runtime.

What is ours: our alley, our three temperaments, our weather schedule, our counters.
The source supplies the three-counter comparison shape only.

Frame 0 is already active: three bodies on the bar, three counters climbing, dust in the lamp
light, the bar already dipping under them. Sound design only, no narrator.
"""
import argparse
import math
import os
import re
import subprocess
import sys

import studio as S
import audio as A
import motion_qa
import cmplib as C
from studio import W, H, lerp, seg, ease_io, ease_out, clamp, smooth

DUR = 50.0
FPS = 30
GROUND = 1330
BAR_Y = 660
PAYOFF_T = 43.0          # 86.0% of the runtime
COUNTER_END = 43.0       # the counters reach their last state at the payoff, then hold
QUIT_T = 8.0             # the one who quits at 8
RAIN_T = 24.0
SNOW_T = 35.0
ARM_T = 39.0             # the third loses an arm and keeps going

WHITE = (251, 249, 246)
PALE = (229, 225, 217)
AMBER = C.AMBER
RED = C.RED

MUSIC = "audio/music/bgm-getting-it-done.mp3"
SND = dict(
    step_a="audio/kenney-impact/footstep_concrete_000.ogg",
    step_b="audio/kenney-impact/footstep_concrete_002.ogg",
    click="audio/kenney-interface/click_001.ogg",
    soft="audio/kenney-impact/impactSoft_medium_000.ogg",
    hit="audio/kenney-impact/impactWood_heavy_000.ogg",
    ok="audio/kenney-interface/confirmation_002.ogg",
)

BASE = C.stage(
    panels=[dict(y0=0, y1=H, ground_y=GROUND, edge=(122, 96, 62), edge2=(58, 46, 30))],
    sky=((9, 9, 13), (36, 31, 34)),
    floor=((46, 41, 38), (17, 15, 15)),
    haze=(GROUND - 300, GROUND + 30, (140, 108, 64), 46),
    lamps=[
        dict(x=140, y=330, ground_y=GROUND, spread=300, pool_rx=280, pool_ry=46, strength=0.66,
             colour=(206, 158, 96)),
        dict(x=940, y=330, ground_y=GROUND, spread=300, pool_rx=280, pool_ry=46, strength=0.66,
             colour=(206, 158, 96)),
    ],
)

# the alley itself: brick courses with real tonal variation, soil pipes, a doorway with light
# spill, a fire escape, a hanging bulb, a drain, puddles and props that sit still. The source's
# stage is dense; a flat black wall behind the figures was the first thing the comparison showed.
_bd = S.ImageDraw.Draw(BASE)
for _y in range(40, GROUND, 76):
    _bd.line([(0, _y), (W, _y)], fill=(30, 26, 27), width=3)
    _off = 38 if (_y // 76) % 2 else 0
    for _x in range(_off, W, 76):
        _bd.line([(_x, _y), (_x, _y + 76)], fill=(28, 24, 25), width=3)
        _t = S.h01("brick", _x, _y)
        if _t > 0.62:
            _bd.rectangle([_x + 4, _y + 4, _x + 68, _y + 68],
                          fill=(38 + int(10 * _t), 32 + int(8 * _t), 30 + int(6 * _t)))

# two soil pipes running the full height, with collars
for _px, _w in ((96.0, 26), (1004.0, 22)):
    _bd.rectangle([_px - _w // 2, 60, _px + _w // 2, GROUND], fill=(58, 54, 50))
    _bd.rectangle([_px - _w // 2, 60, _px + _w // 2, GROUND], outline=(24, 22, 22), width=3)
    for _cy in range(140, GROUND - 40, 210):
        _bd.rectangle([_px - _w // 2 - 6, _cy, _px + _w // 2 + 6, _cy + 20], fill=(72, 68, 62),
                      outline=(26, 24, 24), width=2)

# a doorway on the left with light spilling out of it
_bd.rectangle([150, 700, 350, GROUND - 6], fill=(46, 36, 26), outline=(20, 18, 18), width=6)
_bd.rectangle([166, 716, 334, GROUND - 12], fill=(58, 45, 32))
_bd.rectangle([166, 716, 334, GROUND - 12], outline=(30, 24, 20), width=4)
_bd.rectangle([166, 716, 334, 760], fill=(96, 70, 44))
for _k in range(6):
    _bd.line([(166, 760 + _k * 96), (334, 760 + _k * 96)], fill=(44, 34, 24), width=3)

# a fire escape on the right: two platforms and a ladder
for _py in (470, 900):
    _bd.rectangle([820, _py, 1060, _py + 16], fill=(86, 80, 72), outline=(24, 22, 22), width=3)
    for _bx in range(830, 1056, 34):
        _bd.line([(_bx, _py + 16), (_bx, _py + 84)], fill=(76, 70, 64), width=3)
    _bd.line([(820, _py + 84), (1060, _py + 84)], fill=(76, 70, 64), width=3)
for _k in range(14):
    _bd.line([(1006, 486 + _k * 30), (1046, 486 + _k * 30)], fill=(70, 66, 60), width=4)

# the floor: kerb, drain, puddles, loose stones
_bd.rectangle([0, GROUND + 6, W, H], fill=(26, 24, 23))
for _k in range(-40, W + 40, 38):
    _bd.line([(_k, GROUND + 16), (_k + 120, H)], fill=(58, 58, 62), width=2)
    _bd.line([(_k, H), (_k + 120, GROUND + 16)], fill=(58, 58, 62), width=2)
_bd.line([(0, GROUND + 6), (W, GROUND + 6)], fill=(108, 96, 76), width=5)
_bd.line([(150, 60), (150, 560)], fill=(40, 38, 34), width=3)
_bd.ellipse([128, 556, 172, 600], fill=(250, 226, 160), outline=(28, 26, 24), width=3)
_bd.ellipse([132, 560, 168, 592], fill=(255, 244, 208))
_bd.rectangle([430, GROUND + 22, 640, GROUND + 62], fill=(40, 40, 42), outline=(84, 80, 72), width=3)
for _k in range(6):
    _bd.line([(444 + _k * 32, GROUND + 26), (444 + _k * 32, GROUND + 58)], fill=(78, 76, 70), width=4)
for _cx, _cy, _rx in ((250, GROUND + 120, 150), (700, GROUND + 250, 200), (960, GROUND + 400, 130)):
    _bd.ellipse([_cx - _rx, _cy - _rx * 0.26, _cx + _rx, _cy + _rx * 0.26], fill=(30, 32, 35))
    _bd.ellipse([_cx - _rx * 0.6, _cy - _rx * 0.12, _cx + _rx * 0.2, _cy + _rx * 0.04], fill=(38, 42, 46))
for _k in range(70):
    _sx = S.h01("st", _k) * W
    _sy = GROUND + 24 + S.h01("sy", _k) * (H - GROUND - 60)
    _sr = 3 + 5 * S.h01("sr", _k)
    _bd.ellipse([_sx - _sr, _sy - _sr * 0.6, _sx + _sr, _sy + _sr * 0.6],
                fill=(44, 42, 40) if _k % 3 else (34, 33, 32))

# props that sit still: two crates and a barrel against the fence
_bd.rectangle([60, GROUND - 96, 190, GROUND - 4], fill=(96, 70, 44), outline=(26, 22, 20), width=5)
_bd.line([(60, GROUND - 60), (190, GROUND - 60)], fill=(64, 46, 28), width=4)
_bd.rectangle([196, GROUND - 66, 290, GROUND - 4], fill=(84, 62, 40), outline=(26, 22, 20), width=4)
_bd.ellipse([700, GROUND - 132, 800, GROUND - 4], fill=(62, 64, 68), outline=(24, 24, 26), width=5)
_bd.ellipse([706, GROUND - 128, 794, GROUND - 96], fill=(78, 80, 84))
# ---------------------------------------------------------------- choreography
def bar_dy(t):
    """The bar is loaded: it dips and shivers under the three bodies."""
    return 2.6 * math.sin(2.0 * math.pi * t / 2.4) + 1.3 * math.sin(2.0 * math.pi * t / 0.9)


def pull_u(t, phase, rate=2.4):
    """One pull cycle: the body rises as the arms fold, then hangs again."""
    return 0.5 - 0.5 * math.cos(2.0 * math.pi * (t / rate) + phase)


def days_mot(t):
    """The one who quits at 8: his counter stops dead at 8."""
    u = clamp(t / QUIT_T)
    return int(round(1 + 7 * (0.5 * u + 0.5 * smooth(u))))


def days_dis(t):
    """The steady one: one day at a time, and the count is still going at the payoff."""
    u = clamp(t / COUNTER_END)
    return int(round(1 + 364 * u))


def reps_obs(t):
    """The one who will not stop: reps, not days, and a bigger number than the other two."""
    u = clamp(t / COUNTER_END)
    return int(round(1 + 999 * (0.35 * u + 0.65 * u * u)))


H = 528.0


def _hang(t, i):
    """Joints for a body hanging from the bar: hands on the bar, feet clear of the floor."""
    x = (232.0, 520.0, 806.0)[i]
    rate = (2.4, 2.4, 1.9)[i]
    phase = (1.571, 3.671, 4.971)[i]
    up = pull_u(t, phase, rate)
    by = BAR_Y + bar_dy(t)
    hip_y = by + 308.0 - 28.0 * up + 2.4 * math.sin(t * 2.6 + i * 1.4)
    sway = 5.2 * math.sin(t * 1.6 + i * 2.0) + 1.8 * math.sin(t * 2.9 + i)
    hip = (x + sway, hip_y)
    hand_y = by + 5.0
    handF = (x + 70.0, hand_y)
    handB = (x - 70.0, hand_y)
    swing = 9.0 * math.sin(t * 2.3 + i * 1.7)
    footF = (x + 7.0 + swing * 0.3, hip_y + 252.0 - 8.0 * up)
    footB = (x - 7.0 + swing * 0.2, hip_y + 256.0 - 6.0 * up)
    if i == 2 and t >= ARM_T:
        handB = (x - 4.0, hip_y - 0.30 * H + 14.0)
    return dict(x=x, hip=hip, handF=handF, handB=handB, footF=footF, footB=footB, mode="react")


def quitter(t):
    """The one who quits at 8: he lets go, lands, walks away and sits down."""
    if t < QUIT_T:
        return _hang(t, 0)
    if t < 9.0:
        u = clamp((t - QUIT_T) / 1.0)
        e = u * u
        hip_y = lerp(BAR_Y + bar_dy(t) + 308.0 - 28.0 * pull_u(t, 1.571), GROUND - 0.455 * H, e)
        hip = (232.0 + 4.0 * u, hip_y)
        return dict(x=232.0, hip=hip, handF=(hip[0] + 46.0, hip_y - 40.0 + 48.0 * u),
                    handB=(hip[0] - 46.0, hip_y - 40.0 + 48.0 * u),
                    footF=(hip[0] + 16.0, hip_y + 250.0), footB=(hip[0] - 16.0, hip_y + 254.0),
                    mode="react")
    if t < 14.6:
        u = ease_io(seg(t, 9.0, 14.6))
        x = lerp(232.0, 952.0, u)
        travel = x - 232.0
        fF, fB = C.gait(travel / 150.0, stride=142.0, lift=30.0)
        bob = -7.0 * abs(math.sin(math.pi * travel / 150.0))
        hip_y = GROUND - 0.455 * H + bob
        hip = (x, hip_y)
        return dict(x=x, hip=hip, handF=(x + 44.0, hip_y - 96.0 + 7.0 * math.sin(t * 3.4)),
                    handB=(x - 38.0, hip_y - 66.0 - 7.0 * math.sin(t * 3.1)),
                    footF=(x + fF[0], GROUND + fF[1]), footB=(x + fB[0], GROUND + fB[1]),
                    mode="walk")
    # sitting against the fence, head down, still breathing: he is not coming back up
    br = 4.2 * math.sin(t * 2.0) + 1.6 * math.sin(t * 3.3)
    x = 952.0 + 3.0 * math.sin(t * 1.3)
    hip = (x, GROUND - 124.0 + br * 0.4)
    return dict(x=x, hip=hip, handF=(x + 96.0, GROUND - 166.0), handB=(x + 64.0, GROUND - 154.0),
                footF=(x + 96.0, GROUND - 6.0), footB=(x + 72.0, GROUND - 4.0), mode="react")


def draw_figure(c, t, i):
    p = quitter(t) if i == 0 else _hang(t, i)
    body = (WHITE, PALE, (238, 234, 226))[i]
    lean = math.radians((1.5, -1.0, 2.5)[i] * math.sin(t * 1.4 + i))
    # secondary motion: the feet lag the hip by a sixth of a second, so a pull is a chain and not a
    # body moving as one block
    lag = 1.0 / 6.0
    q = quitter(t - lag) if i == 0 else _hang(t - lag, i)
    footF = (p["footF"][0] + 0.35 * (q["footF"][0] - p["footF"][0]),
             p["footF"][1] + 0.35 * (q["footF"][1] - p["footF"][1]))
    footB = (p["footB"][0] + 0.35 * (q["footB"][0] - p["footB"][0]),
             p["footB"][1] + 0.35 * (q["footB"][1] - p["footB"][1]))
    C.stick(c, p["hip"], footF, footB, p["handF"], p["handB"], h=H, facing=1,
            ground_y=GROUND, actor_id=("mot", "dis", "obs")[i], mode=p["mode"], lean=lean, shadow=True, solid=True, scrim=True,
            head_tilt=(-0.06, 0.04, -0.10)[i] * (1.0 + 0.4 * math.sin(t * 1.9 + i)),
            body=body, head_fill=(252, 250, 246))
    # the breath is visible: a small chest line that moves with the pull
    return p


def draw_bar(c, t):
    by = BAR_Y + bar_dy(t)
    c.rect(112.0, by - 4.0, 856.0, 18.0, fill=(126, 116, 100), outline=C.INK, width=5, r=8)
    c.rect(112.0, by + 6.0, 856.0, 5.0, fill=(72, 66, 58), outline=None, r=2)
    for px in (124.0, 956.0):
        c.rect(px - 9.0, 120.0, 18.0, by - 120.0, fill=(84, 78, 68), outline=C.INK, width=3, r=6)


def drift_sheet(c, t, speed=1400.0, n=240, col=(78, 70, 60)):
    """Dust moving across the whole frame at a constant rate: the baseline motion of the alley."""
    for k in range(n):
        y = 150.0 + S.h01("dy", k) * (GROUND - 180.0)
        sp = speed * (0.55 + 0.9 * S.h01("dv", k))
        x = ((S.h01("dx", k) * (W + 200.0) + t * sp) % (W + 220.0)) - 110.0
        ln = 30.0 + 64.0 * S.h01("dl", k)
        c.line([(x, y), (x - ln, y + 1.5)], w=2 + int(2 * S.h01("dw", k)), color=col, jitter=0)


def weather(c, t):
    """Dry, then rain, then snow. It turns on screen; nothing here is a cut."""
    drift_sheet(c, t)
    C.motes(c, t, 40, 1040, 240, GROUND - 20, n=95, seed="dust", col=(210, 182, 138),
            drift=40.0, fall=150.0)
    r = clamp(seg(t, RAIN_T, RAIN_T + 0.7))
    if r > 0.02:
        rr = r * (1.0 - clamp(seg(t, SNOW_T, SNOW_T + 1.0)))
        if rr > 0.02:
            C.rain(c, t, -40, W + 40, 160, GROUND, n=int(40 * rr), speed=820.0, slant=0.26,
                   col=(184, 202, 218), seed="rn")
        for k in range(26):
            sx = S.h01("sp", k) * W
            u = (t * 1.7 + S.h01("so", k)) % 1.0
            c.circle(sx + 18.0 * (S.h01("sx", k) - 0.5), GROUND - 4.0 - 16.0 * u,
                     2.4 * (1.0 - 0.7 * u), fill=(186, 206, 222), outline=None)
    s = clamp(seg(t, SNOW_T, SNOW_T + 0.8))
    if s > 0.02:
        C.snow(c, t, -40, W + 40, 150, GROUND, n=int(54 * s), col=(240, 244, 250), seed="sn")
        # snow settling on the ground: one continuous drift, not a row of discs
        pts = [(x, GROUND - 2.0 - s * (10.0 + 7.0 * math.sin(x * 0.017) + 4.0 * math.sin(x * 0.041)))
               for x in range(-20, W + 40, 24)]
        c.line(pts, w=10, color=(226, 232, 240), jitter=0.6, seed="drift")
        c.line([(x, y + 9.0) for x, y in pts], w=6, color=(196, 204, 214), jitter=0.6, seed="drift2")


def draw(t):
    c = S.Canvas(S.Cam(), paper=False)
    c.set_base(BASE)
    weather(c, t)
    draw_bar(c, t)
    for i in range(3):
        draw_figure(c, t, i)
    # the third one's arm is gone from 39 s: a sleeve stub where the arm was
    if t >= ARM_T:
        hx = 830.0 + 3.6 * math.sin(t * 1.6 + 4.0)
        hy = BAR_Y + bar_dy(t) + 308.0 - 28.0 * pull_u(t, 4.971, 1.9) - 0.30 * H
        c.circle(hx - 14.0, hy + 22.0, 12.0, fill=(150, 60, 52), outline=C.INK, width=3)

    def _hud(c):
        C.label(c, 250, 190, "MOTIVATION", size=40, color=RED)
        C.num(c, 250, 286, days_mot(t), size=104, color=WHITE)
        C.label(c, 250, 362, "DAYS", size=40, color=(216, 200, 176))
        C.label(c, 540, 190, "DISCIPLINE", size=40, color=AMBER)
        C.num(c, 540, 286, days_dis(t), size=104, color=WHITE)
        C.label(c, 540, 362, "DAYS", size=40, color=(216, 200, 176))
        C.label(c, 830, 190, "OBSESSION", size=40, color=(176, 214, 236))
        C.num(c, 830, 286, reps_obs(t), size=104, color=WHITE)
        C.label(c, 830, 362, "REPS", size=40, color=(216, 200, 176))
        if t >= PAYOFF_T:
            u = ease_out(seg(t, PAYOFF_T, PAYOFF_T + 0.5))
            C.label(c, 540, 1400, "TWO STILL HANGING", size=int(66 + 6 * u), color=WHITE)
            C.label(c, 540, 1486, "ONE WENT HOME AT 8", size=int(52 + 4 * u), color=RED)
        if t >= 47.2:
            u = ease_out(seg(t, 47.2, 47.8))
            C.label(c, 540, 1586, "WHICH ONE ARE YOU?", size=int(56 + 6 * u), color=AMBER)
    C.hud(c, _hud)
    return c.img


def cues():
    out = []
    # the bar creaks on every pull, three bodies out of phase
    for i, (rate, ph) in enumerate(((2.4, 0.0), (2.4, 2.1), (1.9, 3.4))):
        tt = 0.0
        while tt < DUR:
            out.append(dict(t=round(tt, 3), f=SND["soft"], g=(0.16, 0.13, 0.19)[i]))
            tt += rate
    # the walk: a foot every 0.5 s while he leaves
    k = 0
    tt = 9.1
    while tt < 14.6:
        out.append(dict(t=round(tt, 3), f=SND["step_a"] if k % 2 == 0 else SND["step_b"], g=0.16))
        tt += 0.5
        k += 1
    # rain, then snow: a fine rhythmic bed so every picture change is heard
    tt = RAIN_T
    while tt < SNOW_T:
        out.append(dict(t=round(tt, 3), f=SND["click"], g=0.09))
        tt += 0.35
    tt = SNOW_T
    while tt < DUR - 0.5:
        out.append(dict(t=round(tt, 3), f=SND["click"], g=0.06))
        tt += 0.45
    out.append(dict(t=QUIT_T, f=SND["hit"], g=0.34))        # he lets go
    out.append(dict(t=RAIN_T, f=SND["soft"], g=0.30))       # the rain turns
    out.append(dict(t=SNOW_T, f=SND["soft"], g=0.28))       # the snow turns
    out.append(dict(t=ARM_T, f=SND["hit"], g=0.40))         # the arm
    out.append(dict(t=PAYOFF_T, f=SND["hit"], g=0.42))
    out.append(dict(t=PAYOFF_T + 0.06, f=SND["ok"], g=0.24))
    out.append(dict(t=47.2, f=SND["ok"], g=0.22))
    return out


def music_points():
    return [(0.0, 0.0), (0.4, 0.15), (14.6, 0.17), (RAIN_T, 0.20), (SNOW_T, 0.15),
            (PAYOFF_T, 0.20), (DUR - 0.8, 0.13), (DUR, 0.0)]


def write_listen(wav_path, out_path):
    windows = [(0.0, 1.6, "the hook: the bar already dipping, three bodies already pulling"),
               (RAIN_T, RAIN_T + 0.7, "the rain turns on: does the room change audibly"),
               (ARM_T, ARM_T + 0.7, "the arm: the accent lands on the one-armed pull"),
               (PAYOFF_T, PAYOFF_T + 0.7, "the payoff: does the accent land under the verdict")]
    rows = []
    for t0, t1, what in windows:
        err = subprocess.run(["ffmpeg", "-v", "info", "-ss", str(t0), "-t", str(t1 - t0), "-i", wav_path,
                              "-af", "ebur128=peak=true", "-f", "null", "-"],
                             capture_output=True, text=True).stderr
        I = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
        P = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)
        rows.append(f"| {t0:.1f}-{t1:.1f} | {what} | measured {I[-1] if I else 'n/a'} LUFS, "
                    f"peak {P[-1] if P else 'n/a'} dBFS |")
    err = subprocess.run(["ffmpeg", "-v", "info", "-i", wav_path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    P = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)
    body = ["# LISTEN - film10 (MOTIVATION / DISCIPLINE / OBSESSION)", "",
            "Measured on the mix this render produced, not judged by ear. No voice: sound design only.", "",
            "| Time | What to listen for | What the mix measures |", "|---|---|---|"] + rows + ["",
            f"Whole film: {I[-1] if I else 'n/a'} LUFS integrated, peak {P[-1] if P else 'n/a'} dBFS.", ""]
    open(out_path, "w", encoding="utf-8").write("\n".join(body))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", action="store_true")
    a = ap.parse_args()
    tag = "film10"
    if a.stills:
        d = S.resolve_out(f"/downloads/studio/out/{tag}_stills/")
        os.makedirs(d, exist_ok=True)
        for t in [0.0, 1.2, 8.4, 10.0, 13.0, 18.0, 26.0, 36.0, 39.6, 43.4, 48.0, 49.9]:
            draw(t).save(os.path.join(d, f"t{t:05.2f}.png"))
        print(f"stills written to {d}")
        sys.exit(0)
    wav_out = S.resolve_out(f"/downloads/studio/out/{tag}.wav")
    mp4_out = S.resolve_out(f"/downloads/studio/out/{tag}.mp4")
    cnt_out = S.resolve_out(f"/downloads/studio/out/{tag}_contact.jpg")
    A.build(DUR, MUSIC, music_points(), cues(), out=wav_out)
    S.render(draw, DUR, mp4_out, audio=wav_out, contact=cnt_out,
             source="MBghiGJ6Gso", plan="build/plans/film10.plan.json")
    motion_qa.make_motion_strip(mp4_out)
    write_listen(wav_out, S.resolve_out(f"/downloads/studio/out/{tag}_LISTEN.md"))
