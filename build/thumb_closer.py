"""thumb_closer.py - code-drawn cover for film_closer.

Hook: STILL UNSEEN?! (2 tokens, zero duplication with the publish
title "They Saw The Applause, Not The Work."). 1080x1920,
sticker-lift type, one red accent word. Base scene is the film's own
split frame (t=1.2s, hud off: unseen stone-lifting vs stage applause).
NOTE: standing rule is glossy 3D-kid thumbnails; this code-drawn cover
is the declared fallback until a 3D-kid version is generated from the
reference image.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import film_closer as F
import studio as S

OUT = Path(S.resolve_out("out/thumbs/closer_v1.png"))


def _font(px):
    return ImageFont.truetype(F.F_EN, px)


def main():
    img = F.draw(1.2, hud=False).convert("RGB")
    arr = np.asarray(img).astype(np.float32)
    yy = np.linspace(0, 1, 760, dtype=np.float32)[:, None, None]
    arr[:760] *= (0.18 + 0.82 * yy ** 1.6)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    lines = [("STILL", F.RED), ("UNSEEN?!", (245, 243, 238))]
    y = 190
    for text, col in lines:
        size = 230
        while size > 60 and d.textlength(text, font=_font(size)) > 800:
            size -= 6
        f = _font(size)
        x = 438 - d.textlength(text, font=f) / 2
        for dx, dy in [(10, 10), (-6, 0), (6, 0), (0, -6), (0, 6),
                       (-6, -6), (6, 6), (-6, 6), (6, -6)]:
            d.text((x + dx, y + dy), text, font=f, fill=(8, 8, 10))
        d.text((x, y), text, font=f, fill=col)
        y += int(size * 1.04)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT)
    small = img.resize((168, 299))
    tiny = img.resize((120, 213))
    gray = small.convert("L").convert("RGB")
    strip = Image.new("RGB", (168 + 120 + 168 + 24, 299), (24, 24, 28))
    strip.paste(small, (0, 0))
    strip.paste(tiny, (176, 0))
    strip.paste(gray, (304, 0))
    strip.save(OUT.parent / "closer_v1_audit.jpg", quality=92)
    print(f"thumbnail {OUT} {img.size}")
    print(f"audit {OUT.parent / 'closer_v1_audit.jpg'}")


if __name__ == "__main__":
    main()
