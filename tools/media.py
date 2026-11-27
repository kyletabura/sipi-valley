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

# desktop hero: three of their photos side by side, cropped, never enlarged
panels = [("viewpoint", .72), ("upside-down", .5), ("path", .55)]  # (picture, horizontal focus)
hero = Image.new("RGB", (1928, 1080), (6, 24, 18))
for i, (name, fx) in enumerate(panels):
    im = Image.open(os.path.join(OUT, name + ".webp"))
    x = round((im.width - 640) * fx)
    hero.paste(im.crop((x, 0, x + 640, 1080)), (i * 644, 0))
save(hero, "hero")

video = glob.glob(os.path.join(SRC, "video*.mp4"))[0]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-c:v", "libx264", "-crf", "26", "-preset", "slow",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart",
                os.path.join(VID, "flag-abseil.mp4")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", video, "-frames:v", "1",
                os.path.join(OUT, "flag-abseil.webp")], check=True)
