"""EXR (noisy combined + denoising albedo/normal) -> OIDN -> tonemapped 8-bit PNG."""
import OpenEXR, numpy as np, subprocess, os, sys, tempfile
from PIL import Image
import shutil
_D = os.environ.get("OIDN_DIR")
if not _D:
    if not os.path.exists("/tmp/oidn2"): shutil.copytree("/workspace/work/oidn2", "/tmp/oidn2", symlinks=True)
    _D = "/tmp/oidn2"
OIDN = _D + "/bin/oidnDenoise"
ENV = dict(os.environ, LD_LIBRARY_PATH=_D + "/lib")
EXPOSURE = float(os.environ.get("EXPOSURE", "-0.5"))

def chans(f, layer):
    with OpenEXR.File(f, separate_channels=True) as e:
        ch = e.channels()
        names = [k for k in ch if k.startswith("ViewLayer." + layer + ".")]
        get = lambda c: ch["ViewLayer.%s.%s" % (layer, c)].pixels.astype(np.float32)
        if layer.endswith("Normal"): return np.dstack([get("X"), get("Y"), get("Z")])
        return np.dstack([get("R"), get("G"), get("B")])

def wpfm(path, a):
    h, w, _ = a.shape
    with open(path, "wb") as f:
        f.write(b"PF\n%d %d\n-1.0\n" % (w, h)); f.write(np.flipud(a).astype("<f4").tobytes())

def rpfm(path):
    with open(path, "rb") as f:
        f.readline(); w, h = map(int, f.readline().split()); f.readline()
        return np.flipud(np.frombuffer(f.read(), "<f4").reshape(h, w, 3))

def srgb(x):
    x = np.clip(x, 0, 1)
    return np.where(x <= 0.0031308, 12.92 * x, 1.055 * np.power(x, 1 / 2.4) - 0.055)

def denoise(exr, png, threads=None):
    col = chans(exr, "Combined"); alb = chans(exr, "Denoising Albedo"); nrm = chans(exr, "Denoising Normal")
    d = tempfile.mkdtemp(dir="/workspace/work/tmp")
    for n, a in (("c", col), ("a", alb), ("n", nrm)): wpfm(f"{d}/{n}.pfm", a)
    cmd = [OIDN, "--hdr", f"{d}/c.pfm", "--alb", f"{d}/a.pfm", "--nrm", f"{d}/n.pfm", "-q", "high", "-o", f"{d}/o.pfm"]
    if threads: cmd += ["--threads", str(threads)]
    subprocess.run(cmd, env=ENV, check=True, capture_output=True)
    out = rpfm(f"{d}/o.pfm") * (2 ** EXPOSURE)
    for n in "cano": os.remove(f"{d}/{n}.pfm" if n != "o" else f"{d}/o.pfm") if os.path.exists(f"{d}/{n}.pfm") else None
    os.rmdir(d)
    if os.environ.get("TONE") == "aces":
        x = out * 1.25
        out = np.clip((x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14), 0, 1)
    Image.fromarray((srgb(out) * 255 + 0.5).astype(np.uint8)).save(png)

if __name__ == "__main__":
    os.makedirs("/workspace/work/tmp", exist_ok=True)
    denoise(sys.argv[1], sys.argv[2])
