"""Dress the main character (B_* and F_* images) in a country costume, no new generations needed.

    .venv/bin/python .claude/skills/tongue-twister-shorts/scripts/dress.py france videos/NNN-language/work/custom

Reads characters/costumes/<country>/sheet.png (transparent or plain background: seated outfit,
standing outfit, hat, left to right) and characters/costumes/<country>/place.json (where each piece
goes, boxes in pixels of the character images). Writes the 10 dressed images; build_song.py picks up
custom/ by itself. The outfit goes over the body; whatever characters/config.json "keep" lists
(head, microphone, arms, hands...) stays on top. Optional config "clear": pixels of the old clothes
inside the keep shapes that should disappear (e.g. a white coat), see references/costumes.md.
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
LIB = os.path.join(ROOT, "characters")
if len(sys.argv) != 3:
    sys.exit(__doc__)
country, out = sys.argv[1], sys.argv[2]
cdir = f"{LIB}/costumes/{country}"
for need in (f"{cdir}/sheet.png", f"{cdir}/place.json", f"{LIB}/config.json"):
    if not os.path.exists(need):
        sys.exit(f"missing {os.path.relpath(need, ROOT)} (see references/costumes.md)")
CFG = json.load(open(f"{LIB}/config.json"))
if not all(g in CFG.get("keep", {}) for g in "BF"):
    sys.exit('characters/config.json needs "keep" shapes for B and F (see references/costumes.md)')

sheet = Image.open(f"{cdir}/sheet.png").convert("RGBA")
a = np.array(sheet)
if a[..., 3].min() == 255:                     # no transparency: treat the corner colour as background
    bg = a[0, 0, :3].astype(int)
    a[..., 3] = np.where(np.abs(a[..., :3].astype(int) - bg).sum(2) > 60, 255, 0)
# the generator adds a soft glow around the items: keep only the solid shapes, soft 1 px edge
a[..., 3] = np.clip((a[..., 3].astype(int) - 170) * 4, 0, 255)
lab, n = ndimage.label(a[..., 3] > 0)
if n < 3:
    sys.exit("the costume sheet needs three separate pieces: seated outfit, standing outfit, hat")
big = sorted(sorted(range(1, n + 1), key=lambda i: -(lab == i).sum())[:3],
             key=lambda i: np.nonzero(lab == i)[1].min())
items = []
for i in big:
    p = a.copy(); p[..., 3][lab != i] = 0
    im = Image.fromarray(p); items.append(im.crop(im.getbbox()))
seated, standing, hat = items

boxes = json.load(open(f"{cdir}/place.json"))     # (left, top, right, bottom)
PLACE = {g: {"robe": (robe, boxes[g]["robe"]), "hat": boxes[g].get("hat")}
         for g, robe in (("B", seated), ("F", standing))}


def keep_mask(g, size):
    """Pixels of the original that stay in front of the outfit, from config "keep" shapes:
    {"ellipse": [x0,y0,x1,y1]}, {"box": [x0,y0,x1,y1], "r": 30}, {"line": [[x,y],...], "w": 12}."""
    S = 4
    m = Image.new("L", (size[0] * S, size[1] * S), 0); d = ImageDraw.Draw(m)
    def ell(x0, y0, x1, y1): d.ellipse((x0 * S, y0 * S, x1 * S, y1 * S), fill=255)
    for sh in CFG["keep"][g]:
        if "ellipse" in sh:
            ell(*sh["ellipse"])
        elif "box" in sh:
            x0, y0, x1, y1 = sh["box"]
            d.rounded_rectangle((x0 * S, y0 * S, x1 * S, y1 * S), sh.get("r", 0) * S, fill=255)
        elif "line" in sh:
            w = sh.get("w", 12)
            d.line([(x * S, y * S) for x, y in sh["line"]], fill=255, width=w * S, joint="curve")
            for x, y in sh["line"]:
                ell(x - w / 2, y - w / 2, x + w / 2, y + w / 2)
    return m.resize(size, Image.LANCZOS)


def paste(base, item, box):
    im = item.resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS)
    layer = Image.new("RGBA", base.size); layer.paste(im, box[:2])
    return Image.alpha_composite(base.convert("RGBA"), layer).convert("RGB")


os.makedirs(out, exist_ok=True)
for g, shapes in (("B", "closed half wide o blink"), ("F", "closed half wide o drum")):
    keep = None
    for s in shapes.split():
        src = Image.open(f"{LIB}/{g}_{s}.png").convert("RGB")
        if keep is None:
            keep = keep_mask(g, src.size)
        item, box = PLACE[g]["robe"]
        front = np.array(keep)
        clear = CFG.get("clear", {}).get(g)       # old clothes inside the keep shapes go too
        if clear:
            rgb = np.asarray(src).astype(int)
            old = np.ones(rgb.shape[:2], bool)
            for c, lo in enumerate(clear.get("min", [0, 0, 0])):
                old &= rgb[..., c] >= lo
            for c, hi in enumerate(clear.get("max", [255, 255, 255])):
                old &= rgb[..., c] <= hi
            old[:clear.get("below_y", 0)] = False   # ...but never above this line (face, teeth)
            front[old] = 0
        im = Image.composite(src, paste(src, item, box), Image.fromarray(front))
        if PLACE[g]["hat"]:
            im = paste(im, hat, PLACE[g]["hat"])
        im.save(f"{out}/{g}_{s}.png")
print("dressed 10 images ->", os.path.relpath(out))
