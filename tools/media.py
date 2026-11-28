"""Makes web pictures and video from the client's WhatsApp files in assets/src. Run: python tools/media.py"""
import glob, os, subprocess
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT, VID = (os.path.join(ROOT, "assets", d) for d in ("src", "img", "video"))
os.makedirs(OUT, exist_ok=True)
os.makedirs(VID, exist_ok=True)

def load(key):
    return ImageOps.exif_transpose(Image.open(glob.glob(os.path.join(SRC, f"image*{key}*.jpg"))[0])).convert("RGB")

def save(im, name):
    im.save(os.path.join(OUT, name + ".webp"), quality=84, method=6)
    print(name, im.size)

# name: (WhatsApp id start, share of height to keep: cuts the text burned into the bottom)
PICS = {"third-fall": ("A50D39", .80), "second-fall": ("A5737D", .80), "first-fall": ("A5847C", .83),
        "path": ("A55606", 1), "viewpoint": ("A5BF9A", 1), "group": ("A5EC99", 1),
        "ropes": ("A51E67", 1), "abseil": ("A51FCA", 1), "upside-down": ("A538EB", 1)}
for name, (key, keep) in PICS.items():
    im = load(key)
    save(im.crop((0, 0, im.width, round(im.height * keep))), name)

video = glob.glob(os.path.join(SRC, "video*.mp4"))[0]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-c:v", "libx264", "-crf", "26", "-preset", "slow",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart",
                os.path.join(VID, "flag-abseil.mp4")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", video, "-frames:v", "1",
                os.path.join(OUT, "flag-abseil.webp")], check=True)

# ---------- hero montage and wide stills: Magnific stock drone footage of Sipi Falls (assets/src/stock) ----------
STOCK = os.path.join(SRC, "stock")
CUTS = [("5916410", 1.0, .485), ("1106723", 9.0, .54), ("1101044", 3.0, .58)]  # (clip, start second, waterfall x)
LEN, FADE = 6.0, 0.8

def montage(out, vf, crf):
    args, graph = [], []
    for i, (clip, start, x) in enumerate(CUTS):
        args += ["-ss", str(start), "-t", str(LEN), "-i", os.path.join(STOCK, clip + ".mp4")]
        graph.append(f"[{i}:v]{vf(x)},fps=25,setsar=1,settb=AVTB[v{i}]")
    graph.append(f"[v0][v1]xfade=duration={FADE}:offset={LEN - FADE}[a];[a][v2]xfade=duration={FADE}:offset={2 * (LEN - FADE)},format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", ";".join(graph), "-map", "[o]", "-an",
                    "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-movflags", "+faststart", os.path.join(VID, out)], check=True)
    print(out, os.path.getsize(os.path.join(VID, out)) // 1024, "KB")

montage("hero-wide.mp4", lambda x: "scale=1600:900", 29)
montage("hero-tall.mp4", lambda x: f"crop=608:1080:{round(1920 * x - 304)}:0", 29)

def still(src, t, name, vf="null"):
    tmp = os.path.join(OUT, name + ".png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf", vf, tmp], check=True)
    save(Image.open(tmp).convert("RGB"), name)
    os.remove(tmp)

still(os.path.join(VID, "hero-wide.mp4"), 0, "hero-wide")
still(os.path.join(VID, "hero-tall.mp4"), 0, "hero-tall")
still(os.path.join(STOCK, "1106723.mp4"), 15, "air-orbit")
still(os.path.join(STOCK, "1101044.mp4"), 12, "air-cliff")
still(os.path.join(STOCK, "5916410.mp4"), 10, "air-valley")

# ---------- Magnific stock photos (Black hikers only) in assets/src/stock-photos ----------
for item, name in [("39590141", "stock-family"), ("5223506", "stock-view"), ("5223524", "stock-hiker"), ("5223520", "stock-rest")]:
    im = Image.open(os.path.join(SRC, "stock-photos", item + ".jpg")).convert("RGB")
    im.thumbnail((1920, 1920))
    save(im, name)

# ---------- client logo (round badge, sent on WhatsApp 28 Nov) ----------
from PIL import ImageChops, ImageDraw
badge = Image.open(os.path.join(SRC, "client", "logo.jpg")).convert("RGB")
ink = ImageChops.difference(badge, Image.new("RGB", badge.size, "white")).convert("L").point(lambda v: 255 if v > 40 else 0)
left, top, right, bottom = ink.getbbox()
cx, cy, r = (left + right) / 2, (top + bottom) / 2, max(right - left, bottom - top) / 2 + 6
badge = badge.crop((round(cx - r), round(cy - r), round(cx + r), round(cy + r))).convert("RGBA")
big = Image.new("L", (badge.width * 4, badge.height * 4), 0)
ImageDraw.Draw(big).ellipse((2, 2, big.width - 3, big.height - 3), fill=255)
badge.putalpha(big.resize(badge.size, Image.LANCZOS))
for name, px in [("logo-160.webp", 160), ("logo-400.webp", 400), ("favicon.png", 64), ("touch-icon.png", 180)]:
    out = badge.resize((px, px), Image.LANCZOS)
    out.save(os.path.join(ROOT, "assets", name), **({"quality": 90, "method": 6} if name.endswith("webp") else {}))
