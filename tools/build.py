"""Writes the six pages. Edit text here, then run: python tools/build.py  (style.css and main.js are hand-written)."""
import hashlib, json, os
from urllib.parse import quote
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "Sipi Valley Adventures"
NUM, CALL, WA = "0775 715 352", "tel:+256775715352", "https://wa.me/256775715352"

ALT = {
    "first-fall": "The first Sipi waterfall dropping into mist under a deep blue sky",
    "second-fall": "The second Sipi waterfall, twin streams with a rainbow across the spray",
    "third-fall": "The third Sipi waterfall falling past an orange rock cliff into green pools",
    "path": "Walkers with sticks on a red earth path leading towards a waterfall",
    "viewpoint": "A visitor looking up at a twin waterfall from a green viewpoint",
    "group": "A group of hikers standing near a thundering waterfall",
    "ropes": "Three people in yellow helmets on ropes above rocks beside a waterfall",
    "abseil": "A person stretched out on a rope in front of a wall of falling water",
    "upside-down": "Two abseilers hanging upside down on one rope in front of a waterfall",
    "air-orbit": "Aerial view of a tall Sipi waterfall pouring past an orange cliff",
    "air-cliff": "Aerial view of Sipi Falls dropping over a curved cliff into a green hollow",
    "air-valley": "Aerial view of Sipi Falls with green farmland stretching beyond the cliff",
    "hero-wide": "Aerial view of Sipi Falls and the green valley around it",
    "stock-family": "A woman with walking poles and a child on a forest trail",
    "stock-view": "A hiker standing on a rocky path and looking over the hills",
    "stock-hiker": "A hiker in an orange top with a backpack among bushes",
    "stock-rest": "A hiker with a backpack resting on a grassy slope",
}

def ver(name):  # changes when the file changes, so browsers never keep an old copy
    return name + "?v=" + hashlib.md5(open(os.path.join(ROOT, name), "rb").read()).hexdigest()[:8]

SMALL = (480, 960)  # extra widths so phones never download the full picture

def variant(n, w):
    """Path of a w-pixel-wide copy of a picture, made if missing or older than the original."""
    src, out = (os.path.join(ROOT, "assets", "img", p) for p in (n + ".webp", f"w/{n}-{w}.webp"))
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(src):
        os.makedirs(os.path.dirname(out), exist_ok=True)
        im = Image.open(src)
        im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(out, quality=70, method=6)
    return f"assets/img/w/{n}-{w}.webp"

HALF = "(max-width:1000px) 100vw, 50vw"

def img(n, cls="", lazy=True, sizes="100vw"):
    w, h = Image.open(os.path.join(ROOT, "assets", "img", n + ".webp")).size
    full = ver(f"assets/img/{n}.webp")
    made = [(ver(variant(n, x)), x) for x in SMALL if w > x * 1.15]
    srcset = f' srcset="{", ".join(f"{u} {x}w" for u, x in made + [(full, w)])}" sizes="{sizes}"' if made else ""
    extra = (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"') + (f' class="{cls}"' if cls else "")
    return f'<img src="{full}"{srcset} alt="{ALT[n]}" width="{w}" height="{h}"{extra}>'

def wa(text=""):
    return WA + ("?text=" + quote(text) if text else "")

def btn(label, href, kind="solid"):
    ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    return f'<a class="btn btn-{kind}" href="{href}"{ext}>{label}</a>'

# ---------- copy: only what the client's chat and photos show ----------
TRIPS = [  # id, kind, name, text, points, picture
    ("first", "Waterfall hike", "First waterfall", "Meet the first waterfall on a hike through Sipi's green landscape. Pause, take photos and enjoy the sound of falling water.",
     ["A hike to the first fall", "Cliffs, mist and green growth", "Ask us about the walk"], "first-fall"),
    ("second", "Waterfall hike", "Second waterfall", "Carry on to the second waterfall, where mist fills the air. When the sun shines, a rainbow may appear in the spray.",
     ["A hike to the second fall", "Wide water over dark rock", "Bring a camera"], "second-fall"),
    ("third", "Waterfall hike", "Third waterfall", "The third waterfall drops past a striking orange cliff. Stand close and feel the power of the water as it falls into the valley below.",
     ["A hike to the third fall", "A tall cliff and an open view", "Wear shoes with grip"], "third-fall"),
    ("abseiling", "On the rope", "Abseiling", "Try abseiling beside a waterfall for an unforgettable view of Sipi. Come down on the rope as the water rushes past.",
     ["1 hour, US$50", "Helmets and ropes", "Tell us if it is your first time"], "ropes"),
]
RATES = [  # name, duration, description, US dollars
    ("Hiking Sipi Falls", "2–4 hrs", "Walk the valley paths and reach one, two or all three waterfalls.", 15),
    ("Abseiling", "1 hr", "Descend on a rope right beside a waterfall — an unforgettable view.", 50),
    ("Sunset viewing", "1–2 hrs", "Watch the sun drop over the valley from the best spot above the falls.", 10),
    ("Coffee tour experience", "2–3 hrs", "Follow a coffee bean from tree to cup on a guided farm walk.", 15),
    ("Mt Elgon hiking", "3–4 hrs", "Hike the lower slopes of Mount Elgon through forest and open farmland.", 15),
    ("Community walks and cultural drama", "3–5 hrs", "Walk with local families and enjoy a live cultural performance.", 20),
]
NEEDS = [r[0] for r in RATES] + ["Hotel booking", "Mt Elgon trekking", "Not sure yet"]
PAGES = [("index.html", "Home"), ("tours.html", "Tours"), ("gallery.html", "Gallery"), ("about.html", "About"), ("contact.html", "Contact")]

def nav(file):
    def link(f, label):
        cur = ' aria-current="page"' if f == file else ""
        return f'<a href="{f}"{cur}>{label}</a>'
    left = "".join(link(*p) for p in PAGES[:3])
    right = "".join(link(*p) for p in PAGES[3:])
    menu = "".join(link(*p) for p in PAGES + [("book.html", "Book a trip")])
    return f'''<header class="nav over" id="nav">
  <button class="burger" id="open" type="button" aria-haspopup="dialog" aria-controls="menu" aria-label="Open menu"><i></i><i></i><i></i></button>
  <nav class="nav-l" aria-label="Main">{left}</nav>
  <a class="brand" href="index.html" aria-label="{NAME}, home"><img src="{ver("assets/logo-160.webp")}" alt="" width="160" height="160"><span><b>Sipi Valley</b><small>Adventures</small></span></a>
  <nav class="nav-r" aria-label="More">{right}<a class="nav-book" href="book.html">Book</a></nav>
</header>
<dialog class="menu" id="menu" aria-label="Menu">
  <button class="menu-x" id="close" type="button" aria-label="Close menu">&times;</button>
  <nav aria-label="Menu">{menu}</nav>
  <p><a href="{CALL}">Call {NUM}</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></p>
</dialog>
<noscript><nav class="nojs">{menu}</nav></noscript>'''

def footer():
    links = "".join(f'<a href="{f}">{l}</a>' for f, l in PAGES + [("book.html", "Book a trip")])
    return f'''<footer class="foot">
  <div class="wrap callback">
    <h2>Request a call back</h2>
    <form id="callback" novalidate>
      <input type="tel" name="phone" placeholder="Your phone number" autocomplete="tel" aria-label="Your phone number" required>
      <button type="submit">Send on WhatsApp</button>
      <p class="msg" role="alert"></p>
    </form>
  </div>
  <div class="wrap foot-cols">
    <div><img class="foot-logo" src="{ver("assets/logo-400.webp")}" alt="{NAME} logo" width="400" height="400" loading="lazy"><p class="foot-name">Sipi Valley Adventures</p><p>Waterfall hikes, abseiling, coffee tours and community walks at Sipi, eastern Uganda.</p></div>
    <nav aria-label="Footer">{links}</nav>
    <div><a href="{CALL}">{NUM}</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a><p>Sipi, eastern Uganda</p></div>
  </div>
  <div class="wrap legal"><p>Aerial video and aerial pictures of Sipi Falls, and the hiker photos on the About, Contact and Tours pages: licensed stock from Magnific. Map: outline &copy; OpenStreetMap contributors; borders geoBoundaries; lakes Natural Earth.</p><p>Website design by <a href="https://www.kyletabura.com" target="_blank" rel="noopener">Kyle Tabura</a>, <a href="https://www.kyletabura.com" target="_blank" rel="noopener">www.kyletabura.com</a></p></div>
</footer>'''

def page(file, title, desc, main):
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0a2a20">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/hero-wide.webp">
<link rel="icon" type="image/png" href="{ver("assets/favicon.png")}">
<link rel="apple-touch-icon" href="{ver("assets/touch-icon.png")}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@300;400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{ver("style.css")}">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{nav(file)}
<main id="main">
{main}
</main>
{footer()}
<a class="wa-float" href="{WA}" target="_blank" rel="noopener">WhatsApp</a>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js" defer></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js" defer></script>
<script src="{ver("main.js")}" defer></script>
</body>
</html>
'''
    with open(os.path.join(ROOT, file), "w", encoding="utf8", newline="\n") as f:
        f.write(html)

def head(title, text=""):
    p = f"<p>{text}</p>" if text else ""
    return f'<div class="heading wrap"><h2>{title}</h2>{p}</div>'

def phero(pic, first, second, text):  # the Hass-site hero: full photo, big headline bottom left
    return f'''<section class="page-hero">{img(pic, lazy=False)}<div class="wrap">
  <h1><span>{first}</span> <em>{second}</em></h1><p>{text}</p>
  <div class="actions">{btn("Book on WhatsApp", wa(f"Hello {NAME}, I would like to book a trip."))}{btn("Call " + NUM, CALL, "ghost")}</div></div></section>'''

def form():
    opts = "".join(f"<option>{v}</option>" for v in NEEDS)
    return f'''<form class="enquiry" id="enquiry" novalidate>
  <label>What would you like to do?<select name="trip">{opts}</select></label>
  <div class="two"><label>Date<input type="date" name="date"></label><label>How many people?<input type="number" name="people" min="1" inputmode="numeric"></label></div>
  <label>Your name<input name="name" autocomplete="name" required></label>
  <label>Anything we should know?<textarea name="notes" rows="3"></textarea></label>
  <p class="msg" role="alert"></p>
  <button class="btn btn-solid" type="submit">Send on WhatsApp</button>
  <p class="note">This opens WhatsApp with your message ready to send.</p>
</form>'''

def enquire(pic="air-valley"):
    return f'''<section class="enquire">{img(pic)}
  <div class="wrap enquire-in">
    <div><h2>Plan your visit</h2><p>Tell us your preferred date and how many people are coming. Ask about the meeting point and timing so we can help you plan.</p>
      <dl><div><dt>Call</dt><dd><a href="{CALL}">{NUM}</a></dd></div><div><dt>WhatsApp</dt><dd><a href="{WA}" target="_blank" rel="noopener">{NUM}</a></dd></div><div><dt>Where</dt><dd>Sipi, eastern Uganda</dd></div></dl></div>
    {form()}
  </div>
</section>'''

def split(i, sid, kind, name, text, pts, pic, actions, level="h2"):
    li = "".join(f"<li>{p}</li>" for p in pts)
    ul = f"<ul>{li}</ul>" if pts else ""
    return f'<article class="split{" flip" if i % 2 else ""}"{f" id={chr(34)}{sid}{chr(34)}" if sid else ""}><div class="split-ph">{img(pic, sizes=HALF)}</div><div class="split-tx"><p class="kind">{kind}</p><{level}>{name}</{level}><p>{text}</p>{ul}<div class="actions">{actions}</div></div></article>'

VIDEO = '<video controls preload="none" playsinline poster="assets/img/flag-abseil.webp" aria-label="Video of an abseiler with the Uganda flag in front of a waterfall"><source src="assets/video/flag-abseil.mp4" type="video/mp4"></video>'
STEPS = [("Message", "Message us on WhatsApp, or call, to start planning."), ("Choose", "Choose the hike, abseiling or both for your visit."),
         ("Agree", "Agree the details that suit your group."), ("Come", "Come ready for a memorable day in Sipi.")]
def numbered(items, cls="steps"):
    return f'<ol class="{cls}">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in items) + "</ol>"

# tourist map of Uganda: paths from tools/map_data.py; town positions are approximate public coordinates
UG = json.load(open(os.path.join(ROOT, "tools", "uganda-map.json")))
ICONS = {  # small line drawings, 24 x 24
    "falls": '<path d="M3 6h5v13M21 4h-5v15M11 7v10M13.5 5v10M6 21c2 0 2-1.5 4-1.5s2 1.5 4 1.5 2-1.5 4-1.5"/>',
    "town": '<path d="M4 21V9l5-3v15M9 21V4l7 3v14M16 21v-9l4 2v7M3 21h18"/>',
    "plane": '<path d="M12 3c1 0 1.500 1 1.500 2v5l7 4v2l-7-2v4l2.500 2v1.500L12 20.500l-4 1V20l2.500-2v-4l-7 2v-2l7-4V5c0-1 .5-2 1.5-2z"/>',
}
PLACES = [  # name, lat, lon, icon, picture, text
    ("Sipi Falls", 1.338, 34.380, "falls", "first-fall", "Our hikes and abseiling are here, on the slopes of Mount Elgon in eastern Uganda."),
    ("Mbale", 1.080, 34.175, "town", "air-valley", "A large town near Sipi. Ask us how to travel up from here."),
    ("Kampala", 0.348, 32.582, "town", "path", "Coming from the capital? Ask us about the journey and the meeting point."),
    ("Entebbe", 0.045, 32.445, "plane", "viewpoint", "Arriving by air? Tell us your date and ask how to reach Sipi."),
]
TOWNS = [("Arua", 3.020, 30.911), ("Gulu", 2.774, 32.299), ("Kitgum", 3.278, 32.887), ("Moroto", 2.534, 34.667), ("Lira", 2.249, 32.900),
         ("Soroti", 1.715, 33.611), ("Masindi", 1.684, 31.715), ("Hoima", 1.431, 31.352), ("Jinja", 0.424, 33.204), ("Fort Portal", 0.671, 30.275),
         ("Kasese", 0.183, 30.083), ("Masaka", -0.340, 31.734), ("Mbarara", -0.607, 30.654), ("Kabale", -1.249, 29.990)]
def mapblock():
    w, h = UG["w"], UG["h"]
    west, east, south, north = UG["bounds"]
    xy = lambda la, lo: ((lo - west) / (east - west) * 100, (north - la) / (north - south) * 100)
    pad = 70
    rings = "".join(f'<use href="#ug-line" class="ring" style="stroke-width:{n}"/><use href="#ug-line" class="gap" style="stroke-width:{n - 2.4}"/>' for n in (130, 94, 60))
    dots = "".join(f'<li style="left:{xy(la, lo)[0]:.2f}%;top:{xy(la, lo)[1]:.2f}%">{n}</li>' for n, la, lo in TOWNS)
    pins, items = "", ""
    for i, (n, la, lo, icon, pic, t) in enumerate(PLACES):
        left, top = xy(la, lo)
        on = "true" if not i else "false"
        svg = f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[icon]}</svg>'
        pins += f'<button type="button" class="pin" style="left:{left:.2f}%;top:{top:.2f}%" data-i="{i}" aria-pressed="{on}" aria-label="{n}"><i>{svg}</i><span>{n}</span></button>'
        items += f'<li><button type="button" data-i="{i}" aria-pressed="{on}" data-name="{n}" data-text="{t}" data-pic="{ver(variant(pic, 480))}">{svg}{n}</button></li>'
    n, _, _, icon, pic, t = PLACES[0]
    go = "https://www.google.com/maps/dir/?api=1&destination=1.33076,34.37428"
    return f'''<section class="mapsec" id="map">
  <div class="map-side">
    <div class="map-photo"><img id="placePic" src="{ver(variant(pic, 480))}" alt="" loading="lazy" decoding="async"></div>
    <h2>Tourist map<b>of Uganda</b></h2>
    <div class="place" aria-live="polite"><span class="badge" id="placeIcon"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[icon]}</svg></span><div><h3 id="placeName">{n}</h3><p id="placeText">{t}</p><a href="{go}" target="_blank" rel="noopener">Directions to Sipi</a></div></div>
    <ul class="places">{items}</ul>
  </div>
  <div class="map-panel"><div class="ug" style="aspect-ratio:{w + 2 * pad:.0f}/{h + 2 * pad:.0f}">
    <svg class="ug-art" viewBox="{-pad} {-pad} {w + 2 * pad:.1f} {h + 2 * pad:.1f}" role="img" aria-label="Map of Uganda with district borders and lakes">
      <defs><path id="ug-line" d="{UG["outline"]}"/><clipPath id="ug-clip"><path d="{UG["outline"]}"/></clipPath></defs>
      {rings}<use href="#ug-line" class="halo"/><use href="#ug-line" class="land"/>
      <g clip-path="url(#ug-clip)"><path class="district" d="{UG["districts"]}"/><path class="region" d="{UG["regions"]}"/><path class="water" d="{UG["water"]}"/></g>
      <use href="#ug-line" class="edge" pathLength="1"/>
    </svg>
    <div class="ug-over" style="left:{pad / (w + 2 * pad) * 100:.2f}%;right:{pad / (w + 2 * pad) * 100:.2f}%;top:{pad / (h + 2 * pad) * 100:.2f}%;bottom:{pad / (h + 2 * pad) * 100:.2f}%"><ul class="towns" aria-label="Towns">{dots}</ul>{pins}</div>
  </div></div>
</section>'''

def rates():
    cards = "".join(f'<li><h3>{n}</h3><p class="time">{t}</p><p class="desc">{d}</p><p class="price"><small>US$</small>{p}</p>{btn("Book now", wa(f"Hello {NAME}, I would like to book: {n} (US${p})."), "solid")}</li>' for n, t, d, p in RATES)
    ask = btn("Ask us", wa(f"Hello {NAME}, I would like to ask about hotel stays or a multi-day Mt Elgon trek."))
    return f'''<section class="rates section" id="rates">
  {head("Trips and prices", "Six ways to explore Sipi. Pick what suits your day and book straight on WhatsApp.")}
  <div class="wrap"><ul class="rate-list">{cards}</ul>
    <div class="rate-more"><p>Hotel stays and multi-day Mt Elgon treks — ask us.</p>{ask}</div></div>
</section>'''

def memories():
    shots = "".join(f"<figure>{img(n, sizes='(max-width:1000px) 42vw, 260px')}</figure>" for n in ["first-fall", "upside-down", "path", "third-fall", "group"])
    return f'''<section class="memories">
  <div class="wrap memories-in"><div class="polas">{shots}</div>
  <div class="memories-tx"><h2>Every <mark>memory</mark> here is different. The next one could be yours.</h2><div class="actions">{btn("Choose your trip", "tours.html", "dark")}</div></div></div>
</section>'''

def journey():
    items = "".join(f"<li><b>{i + 1}</b><div>{img(p, sizes='(max-width:1000px) 80vw, 25vw')}<h3>{a}</h3><p>{t}</p></div></li>" for i, ((a, t), p) in enumerate(zip(STEPS, ["path", "ropes", "group", "viewpoint"])))
    start = btn("Start on WhatsApp", wa(f"Hello {NAME}, I would like to plan a visit."))
    return f'''<section class="journey section">
  <div class="heading wrap"><h2>How booking works</h2><p>Four easy steps from your first message to the water.</p></div>
  <div class="wrap journey-in">
    <svg class="rope-line" viewBox="0 0 1000 112" preserveAspectRatio="none" aria-hidden="true"><path d="M125 28C250 28 250 84 375 84S500 28 625 28S750 84 875 84"/></svg>
    <ol>{items}</ol>
  </div>
  <p class="center">{start}</p>
</section>'''

# ---------- home ----------
tabs = "".join(f'<button type="button" role="tab" id="t{i}" aria-controls="p{i}" aria-selected="{"true" if not i else "false"}" aria-label="{t[2]}"></button>' for i, t in enumerate(TRIPS))
panels = "".join(f'<div class="slide" id="p{i}" role="tabpanel" aria-labelledby="t{i}"><div class="split-ph">{img(p, sizes=HALF)}</div><div class="split-tx"><p class="kind">{kind}</p><h3>{name}</h3><p>{text}</p><div class="actions">{btn("See this trip", f"tours.html#{sid}", "dark")}</div></div></div>' for i, (sid, kind, name, text, _, p) in enumerate(TRIPS))
tiles = "".join(f'<a class="tile" href="tours.html#{sid}"><span><small>{kind}</small><b>{name}</b></span>{img(p, sizes="(max-width:1000px) 50vw, 25vw")}</a>' for sid, kind, name, _, _, p in TRIPS)
ROPE = [("Helmet on", "Get ready for an exciting descent."), ("Clip in", "Fix on to the rope and ask anything first."), ("Lean back", "Take a breath and enjoy the view."), ("Come down", "Feel the water and the thrill as you descend.")]
home = f'''<section class="hero">
  <video id="heroVideo" muted loop playsinline preload="none" poster="assets/img/hero-wide.webp" data-wide="assets/video/hero-wide.mp4" data-tall="assets/video/hero-tall.mp4" data-tall-poster="assets/img/hero-tall.webp" aria-label="Drone footage of Sipi Falls"></video>
  <div class="hero-in">
    <h1><span class="giant" aria-hidden="true">{"".join(f"<i>{c}</i>" for c in "Sipi")}</span><span class="hero-line">Chase the Sipi Falls. Hike to the waterfalls and abseil beside them.</span></h1>
    <div class="hero-act">{btn("Explore the trips", "tours.html")}{btn("Book on WhatsApp", wa(f"Hello {NAME}, I would like to book a trip."), "ghost")}</div>
  </div>
  <button class="pause" id="pause" type="button" hidden>Pause video</button>
</section>
{memories()}
{rates()}
<section class="section">
  {head("Explore Sipi", "Walk into the green hills of eastern Uganda and discover the three waterfalls of Sipi. Feel the cool spray, hear the falls thunder and see the valley from a new angle.")}
  <div class="slides" id="slides">{panels}<div class="dots" role="tablist" aria-label="Highlights">{tabs}</div></div>
  <div class="tiles">{tiles}</div>
</section>
<section class="band">{img("abseil")}
  <div class="wrap band-in"><div><h2>Hike the falls <span>+ Abseil</span></h2><p>Feel the spray, trust the rope and enjoy a thrilling descent beside the waterfall.</p><div class="actions">{btn("Ask about abseiling", wa(f"Hello {NAME}, I would like to ask about abseiling."))}</div></div>{numbered(ROPE, "rope")}</div>
</section>
{mapblock()}
<section class="section">
  {head("On the trail", "Photos and video sent by the Sipi Valley team.")}
  <div class="wrap trail"><figure class="trail-video">{VIDEO}</figure>{"".join(img(n, sizes="(max-width:600px) 50vw, 25vw") for n in ["path", "viewpoint", "group", "upside-down"])}</div>
  <p class="center">{btn("Open the gallery", "gallery.html", "line")}</p>
</section>
{journey()}
{enquire()}'''
page("index.html", f"{NAME} | Sipi Falls hikes and abseiling, Uganda", f"Hike to the Sipi Falls and abseil beside a waterfall with {NAME}. Book on WhatsApp {NUM}.", home)

# ---------- tours ----------
BRING = [("Shoes with grip", "Paths near waterfalls can be wet and slippery."), ("A rain jacket", "Spray and mountain weather can soak you."), ("Water and a snack", "Ask what is available where you will be walking."), ("Your questions", "Ask about timing, meeting point and fitness before you travel.")]
rows = "".join(split(i, sid, kind, name, text, pts, pic, btn("Ask about this", wa(f"Hello {NAME}, I would like to ask about: {name}.")) + btn("Book", "book.html", "line")) for i, (sid, kind, name, text, pts, pic) in enumerate(TRIPS))
page("tours.html", f"Tours | {NAME}", "Sipi Falls hikes from US$15, abseiling US$50, sunset viewing, coffee tours, Mt Elgon hikes and community walks.",
     phero("air-orbit", "Pick your", "trip", "Waterfall hikes, abseiling, sunsets, coffee, Mt Elgon and community walks.")
     + rates() + f'<section class="section flush">{rows}</section><section class="section tint">{head("Before you come")}<div class="wrap before"><figure class="reveal">{img("stock-hiker", sizes=HALF)}</figure>{numbered(BRING)}</div></section>' + enquire())

# ---------- gallery ----------
PH = [("viewpoint", "Hikes", "Looking up at the water"), ("abseil", "Abseiling", "Flying on the rope"), ("air-cliff", "Waterfalls", "The falls from the air"),
      ("second-fall", "Waterfalls", "Second waterfall"), ("path", "Hikes", "The red path in"), ("ropes", "Abseiling", "Three on the ropes"),
      ("third-fall", "Waterfalls", "Third waterfall"), ("upside-down", "Abseiling", "Upside down"), ("first-fall", "Waterfalls", "First waterfall"),
      ("air-valley", "Waterfalls", "Falls and farmland"), ("group", "Hikes", "A group at the falls"), ("air-orbit", "Waterfalls", "Cliff and water")]
flt = "".join(f'<button type="button" data-filter="{c}" aria-pressed="{"true" if c == "All" else "false"}">{c}</button>' for c in ["All", "Waterfalls", "Hikes", "Abseiling"])
figs = "".join(f'<figure data-cat="{c}"><a href="assets/img/{n}.webp" data-lb="{label}">{img(n, sizes="(max-width:600px) 100vw, (max-width:1000px) 50vw, 400px")}</a><figcaption>{label}</figcaption></figure>' for n, c, label in PH)
page("gallery.html", f"Gallery | {NAME}", "Photos and video of Sipi Falls, waterfall hikes and abseiling.",
     phero("air-cliff", "The valley in", "pictures", "Waterfalls, paths and ropes. Tap any photo to see it larger.")
     + f'<section class="section flush"><div class="wrap"><div class="filters" role="group" aria-label="Filter photos">{flt}</div><div class="masonry" id="masonry">{figs}</div></div></section>'
     + f'<section class="section tint">{head("On the rope")}<div class="wrap film">{VIDEO}</div></section>'
     + '<dialog class="lb" id="lb" aria-label="Photo viewer"><img id="lbImg" src="assets/img/abseil.webp" alt=""><div><button type="button" data-step="-1">Previous</button><span id="lbCap"></span><button type="button" data-step="1">Next</button><button type="button" data-step="0">Close</button></div></dialog>'
     + enquire())

# ---------- about ----------
page("about.html", f"About | {NAME}", f"{NAME} offers hiking and abseiling at the Sipi Falls in eastern Uganda.",
     phero("stock-rest", "Made for", "adventurers", "Hiking and abseiling at the Sipi Falls, eastern Uganda.")
     + f'<section class="section flush"><div class="wrap about-grid"><div><p class="big">{NAME} takes visitors hiking to the Sipi Falls and abseiling beside a waterfall in eastern Uganda.</p><p class="sm">Come on foot or on a rope. Stay for the sunset, a coffee tour, a Mt Elgon hike or a community walk.</p></div><figure class="reveal">{img("viewpoint", sizes=HALF)}</figure></div></section>'
     + f'<section class="section flush">'
     + split(0, "", "On foot", "The walk in", "Walk through the valley, along red paths and green slopes, and discover the beauty of Sipi Falls.", [], "path", btn("See the hikes", "tours.html", "dark"))
     + split(1, "", "On the rope", "The way down", "See the waterfall from a thrilling new angle on the rope, with the water right beside you.", [], "upside-down", btn("See abseiling", "tours.html#abseiling", "dark"))
     + f'</section>{journey()}' + enquire("air-cliff"))

# ---------- contact and booking ----------
page("contact.html", f"Contact | {NAME}", f"Call or WhatsApp {NUM} to book a Sipi Falls hike or abseiling.",
     phero("stock-family", "Come to", "Sipi", "Call or message us. Tell us when you want to come and what you want to do.") + enquire("air-orbit") + mapblock())
page("book.html", f"Book a trip | {NAME}", "Choose your trip and date, then send it on WhatsApp.",
     phero("air-valley", "Book a", "trip", "Fill this in and send it on WhatsApp. We will agree the meeting point and time with you.")
     + f'<section class="section flush"><div class="wrap book">{form()}<aside class="talk"><h2>Prefer to talk?</h2><p>Call or send a WhatsApp message.</p><a href="{CALL}">Call {NUM}</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp {NUM}</a><p>Sipi, eastern Uganda</p></aside></div></section>')
print("built")
