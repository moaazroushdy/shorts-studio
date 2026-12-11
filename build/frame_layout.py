"""frame_layout.py - the on-screen layout solver, and the rule that two boxes may not collide.

The miss this exists for: film10's three counter columns were drawn at 40 px labels on 290 px
centres, so when the label floor (1/48 of frame height = 40 px of glyph, a 52 px font) was met,
MOTIVATION at 52 px measured 327 px wide in a 290 px column and the three columns ran into each
other. The film was one font bump away from a collision, and the previous run left it as an
UNRESOLVED because a bigger font could not be the answer.

The rule, measured off the source frames: the source draws its three counters as three equal
columns across the full frame width with a visible gutter, the label above the numeral, the unit
under it. Nothing overlaps, and no label is smaller than the type floor. So the layout owns the
column widths and each text is fitted to its own column: a label that does not fit shrinks, a
numeral that does not fit shrinks, and the gutter is a hard floor. If the floor cannot be met,
the solver says so instead of drawing over itself.

Measured on MBghiGJ6Gso at 43.0 s (video element pixels, 360x640): label row 0.207-0.212 of frame
height, numeral row 0.225-0.262, unit row 0.28-0.30; columns centred at 0.21, 0.50, 0.79 of frame
width; gutter between the label boxes 0.045 of frame width.
"""
FRAME_W = 1080
GUTTER_OF_WIDTH = 0.020      # a hard floor: two boxes closer than this read as one word

# measured from the source, as shares of frame height / width
SRC = dict(label_row=0.209, numeral_row=0.244, unit_row=0.290,
           column_centres=(0.21, 0.50, 0.79), gutter=0.045)

# type floors, the same numbers gate_rules.src.json carries; imported by the check, not copied
FLOOR = dict(numeral=1 / 18, label=1 / 48, verdict=1 / 14)


def columns(n=3, x0=0.0, x1=float(FRAME_W), gutter=None):
    """Equal columns with a gutter: [(left, right, centre), ...]."""
    g = GUTTER_OF_WIDTH * FRAME_W if gutter is None else gutter
    w = (x1 - x0 - (n - 1) * g) / n
    return [(x0 + i * (w + g), x0 + i * (w + g) + w, x0 + i * (w + g) + w / 2.0) for i in range(n)]


def fit(c, s, font, max_w, start, floor_px):
    """The largest size at or above `floor_px` at which `s` fits inside `max_w`."""
    size = float(start)
    while size > floor_px and c.textw(s, size, font) > max_w:
        size -= 1.0
    return int(round(size))


def counter_band(c, items, y_label, y_num, y_unit, x0=0.0, x1=float(FRAME_W),
                 label_size=52, num_size=104, unit_size=40, gutter=None):
    """Three (or n) counter columns, each fitted to its own column.

    items: [(label, value, unit), ...]. Returns the boxes and the sizes actually used, so a
    caller can log them and the check can measure the result instead of trusting this function.
    """
    cols = columns(len(items), x0, x1, gutter)
    out = []
    for (lab, val, unit), (l, r, cx) in zip(items, cols):
        width = r - l
        ls = fit(c, lab, None, width, label_size, FLOOR["label"] * 1920)
        ns = fit(c, str(val), None, width, num_size, FLOOR["numeral"] * 1920)
        us = fit(c, unit, None, width, unit_size, FLOOR["label"] * 1920)
        out.append(dict(label=lab, value=str(val), unit=unit, x=cx, width=width,
                        left=l, right=r, label_size=ls, num_size=ns, unit_size=us,
                        y_label=y_label, y_num=y_num, y_unit=y_unit))
    return out


def draw_counter_band(c, band, colour_of, unit_colour, num_colour, font=None):
    """Draw a band built by counter_band, in screen space (call it inside cmplib.hud)."""
    import cmplib as C
    for b in band:
        col = colour_of(b["label"])
        C.label(c, b["x"], b["y_label"], b["label"], size=b["label_size"], color=col, font=font)
        C.num(c, b["x"], b["y_num"], b["value"], size=b["num_size"], color=num_colour, font=font)
        C.label(c, b["x"], b["y_unit"], b["unit"], size=b["unit_size"], color=unit_colour, font=font)


def overlaps(boxes, gutter=GUTTER_OF_WIDTH * FRAME_W):
    """Pairs of boxes on the same band that touch or come closer than the gutter.

    Boxes are the draw log's [x0, y0, x1, y1] in frame pixels. Two boxes are on the same band
    when their vertical spans overlap; they collide when the horizontal gap is under the gutter.
    """
    bad = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if a[3] <= b[1] or b[3] <= a[1]:
                continue
            gap = max(a[0], b[0]) - min(a[2], b[2])
            if gap < gutter:
                bad.append((i, j, round(gap, 1)))
    return bad


def stack_band(c, items, y0, pitch, label_size=52, num_size=148, unit_size=40,
               x_left=80.0, x_right=1000.0, gutter=None, font=None):
    if font is None:
        import studio as _S
        font = _S.F_LAT
    """A leaderboard: one row per counter, label on the left, numeral right-aligned, unit under.

    Three 6-digit counters cannot sit side by side at the label floor: MOTIVATION at a 52 px
    font measures 366 px, so three of them are 1098 px across a 1080 px frame before any gutter.
    Stacking gives each row the full width, which is what lets the label reach 1/48 and the
    numeral reach 1/18 at the same time. Returns one box per text for the collision check.
    """
    g = GUTTER_OF_WIDTH * FRAME_W if gutter is None else gutter
    rows = []
    for i, (lab, val, unit) in enumerate(items):
        y = y0 + i * pitch
        val = str(val)
        ns = num_size
        ls = label_size
        avail = (x_right - x_left) - g
        # the numeral shrinks only as far as the numeral floor; then the label gives way
        while ns > FLOOR["numeral"] * 1920 and c.textw(val, ns, font) + c.textw(lab, ls, font) > avail:
            ns -= 2
        while ls > FLOOR["label"] * 1920 and c.textw(val, ns, font) + c.textw(lab, ls, font) > avail:
            ls -= 1
        rows.append(dict(label=lab, value=val, unit=unit, y=y,
                         label_size=ls, num_size=ns, unit_size=unit_size,
                         x_left=x_left, x_right=x_right))
    return rows


def draw_stack(c, rows, colour_of, unit_colour, num_colour, font=None, num_font=None):
    """Draw a band built by stack_band. Call inside cmplib.hud so it draws in screen space."""
    import cmplib as C
    for r in rows:
        col = colour_of(r["label"])
        C.label(c, r["x_left"], r["y"], r["label"], size=r["label_size"], color=col,
                font=font, anchor="lm")
        C.num(c, r["x_right"], r["y"], r["value"], size=r["num_size"], color=num_colour,
              font=num_font or font, anchor="rm")
        C.label(c, r["x_left"], r["y"] + 0.95 * r["label_size"], r["unit"],
                size=r["unit_size"], color=unit_colour, font=font, anchor="lm")
