#!/usr/bin/env python3
"""textures.py OUT_DIR — fetch CC0 surface textures (ambientCG) + NASA moon (public domain) and make
grey 'detail' maps (512 px, mean ~0.5 brightness) so any colour can be multiplied on top. Credits written to OUT_DIR/CREDITS.txt."""
import io, os, sys, zipfile, urllib.request
from PIL import Image, ImageOps, ImageStat
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
AMB = {"brick": "Bricks105", "grass": "Grass004", "carpet": "Carpet016", "asphalt": "Asphalt031", "woodfloor": "WoodFloor043", "planks": "Planks037A", "concrete": "Concrete049"}
def get(url): return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "roblexx-studio"}), timeout=120).read()
cred = ["CC0 textures from ambientCG.com:"]
for name, aid in AMB.items():
    p = os.path.join(out, name + ".jpg")
    if os.path.exists(p): continue
    z = zipfile.ZipFile(io.BytesIO(get(f"https://ambientcg.com/get?file={aid}_1K-JPG.zip")))
    col = [n for n in z.namelist() if n.endswith("_Color.jpg")][0]
    im = Image.open(io.BytesIO(z.read(col))).convert("L").resize((512, 512), Image.LANCZOS)
    m = ImageStat.Stat(im).mean[0]; im = im.point(lambda v: max(0, min(255, int(128 + (v - m) * 0.9))))  # centre on mid grey, keep detail
    im.save(p, quality=88); cred.append(f"  {name}: {aid}")
mp = os.path.join(out, "moon.jpg")
if not os.path.exists(mp):
    Image.open(io.BytesIO(get("https://svs.gsfc.nasa.gov/vis/a000000/a004700/a004720/lroc_color_2k.jpg"))).convert("L").convert("RGB").resize((1024, 512), Image.LANCZOS).save(mp, quality=90)
    cred.append("Moon: NASA Scientific Visualization Studio, CGI Moon Kit (public domain)")
for name, ph in [("day", "kloofendal_48d_partly_cloudy_puresky"), ("sunset", "venice_sunset"), ("night", "dikhololo_night")]:
    hp = os.path.join(out, name + ".hdr")
    if not os.path.exists(hp): open(hp, "wb").write(get(f"https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/1k/{ph}_1k.hdr"))
    cred.append(f"{name}.hdr: Poly Haven '{ph}' (CC0) https://polyhaven.com/a/{ph}")
open(os.path.join(out, "CREDITS.txt"), "a").write("\n".join(cred) + "\n"); print(sorted(os.listdir(out)))
