"""v7 post: EXR -> OIDN denoise -> grade -> premise caption -> MP4 with sfx8.wav (no zooms, no hooks)"""
import os, glob, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dn
HERE = os.path.dirname(os.path.abspath(__file__))
OUTW, OUTH = 720, 1280; TOTAL = 1176
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
for f in ("/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf",):
    if os.path.exists(f): FONT = f
for d in ("png9", "post9"): os.makedirs(HERE + "/" + d, exist_ok=True)
os.environ.setdefault("TONE", "aces"); os.environ.setdefault("EXPOSURE", "-0.55")
def text_center(d, lines, y0, size, fill=(255, 255, 255, 255), stroke=6, gap=1.18):
    f = ImageFont.truetype(FONT, size)
    for i, t in enumerate(lines):
        w = d.textlength(t, font=f); d.text(((OUTW - w) / 2, y0 + i * size * gap), t, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
CAP = Image.new("RGBA", (OUTW, OUTH), (0, 0, 0, 0)); text_center(ImageDraw.Draw(CAP), ("When you buy the", "LAST ice cream..."), 52, 54)
_y, _x = np.mgrid[0:OUTH, 0:OUTW]; _r = np.sqrt(((_x - OUTW / 2) / (OUTW / 2)) ** 2 + ((_y - OUTH / 2) / (OUTH / 2)) ** 2)
VIG = Image.fromarray((np.clip(1 - 0.25 * np.clip(_r - 0.6, 0, 1) ** 1.6, 0, 1) * 255).astype(np.uint8))
def graded(f):
    png = HERE + f"/png9/s_{f:04d}.png"
    if not os.path.exists(png):
        dn.denoise(HERE + f"/exr9/s_{f:04d}.exr", HERE + f"/png9/_raw_{f}.png")
        im = Image.open(HERE + f"/png9/_raw_{f}.png").convert("RGB").resize((OUTW, OUTH), Image.LANCZOS)
        im = ImageEnhance.Color(im).enhance(1.15).filter(ImageFilter.UnsharpMask(radius=1.2, percent=50, threshold=2))
        im = Image.composite(im, Image.new("RGB", im.size, (0, 0, 0)), VIG); im.save(png); os.remove(HERE + f"/png9/_raw_{f}.png")
    return Image.open(png).convert("RGB")
def frame(o):
    out = HERE + f"/post9/o_{o:04d}.png"
    if os.path.exists(out) and os.path.getsize(out) > 1000: return
    im = graded(o).convert("RGBA"); im.alpha_composite(CAP); im.convert("RGB").save(out)
if __name__ == "__main__":
    lo = int(os.environ.get("O0", "0")); hi = int(os.environ.get("O1", str(TOTAL - 1)))
    for o in range(lo, hi + 1):
        if os.path.exists(HERE + f"/exr9/s_{o:04d}.exr"): frame(o)
    print("post frames", len(glob.glob(HERE + "/post9/*.png")))
