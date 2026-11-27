"""Writes the six pages. Edit text here, then run: python tools/build.py  (style.css and main.js are hand-written)."""
import hashlib, os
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

def img(n, cls="", lazy=True):
    w, h = Image.open(os.path.join(ROOT, "assets", "img", n + ".webp")).size
    extra = (' loading="lazy"' if lazy else ' fetchpriority="high"') + (f' class="{cls}"' if cls else "")
    return f'<img src="assets/img/{n}.webp" alt="{ALT[n]}" width="{w}" height="{h}"{extra}>'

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
     ["Abseiling beside a waterfall", "Helmets and ropes", "Tell us if it is your first time"], "ropes"),
]
NEEDS = ["Waterfall hike", "Abseiling", "Hike and abseil", "Not sure yet"]
PAGES = [("index.html", "Home"), ("tours.html", "Tours"), ("gallery.html", "Gallery"), ("about.html", "About"), ("contact.html", "Contact")]

def nav(file):
    def link(f, label):
        cur = ' aria-current="page"' if f == file else ""
        return f'<a href="{f}"{cur}>{label}</a>'
    left = "".join(link(*p) for p in PAGES[:3])
    right = "".join(link(*p) for p in PAGES[3:])
    menu = "".join(link(*p) for p in PAGES + [("book.html", "Book a trip")])
    return f'''<header class="nav{" over" if file in ("index.html", "contact.html") else ""}" id="nav">
  <button class="burger" id="open" type="button" aria-haspopup="dialog" aria-controls="menu" aria-label="Open menu"><i></i><i></i><i></i></button>
  <nav class="nav-l" aria-label="Main">{left}</nav>
  <a class="brand" href="index.html" aria-label="{NAME}, home"><b>Sipi Valley</b><span>Adventures</span></a>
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
    <div><p class="foot-name">Sipi Valley Adventures</p><p>Waterfall hikes and abseiling at Sipi Falls, eastern Uganda.</p></div>
    <nav aria-label="Footer">{links}</nav>
    <div><a href="{CALL}">{NUM}</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a><p>Sipi, eastern Uganda</p></div>
  </div>
  <div class="wrap legal"><p>Aerial video and aerial pictures of Sipi Falls, and the hiker photos at the top of the About, Contact and Booking pages and on Tours: licensed stock from Magnific.</p><p>Website design by <a href="https://www.kyletabura.com" target="_blank" rel="noopener">Kyle Tabura</a>, <a href="https://www.kyletabura.com" target="_blank" rel="noopener">www.kyletabura.com</a></p></div>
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
<link rel="icon" href="assets/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@300;400;700&display=swap" rel="stylesheet">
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

def hero_tours():
    cols = "".join(f'<figure class="col">{img(p, lazy=False)}</figure>' for p in ["first-fall", "ropes", "second-fall"])
    return f'''<section class="h-tours"><div class="wrap h-tours-in">
  <div class="h-copy"><h1>Pick your trip</h1><p>Hike to any of the three waterfalls, or come down beside one on a rope.</p><div class="actions">{btn("Book a trip", "book.html")}</div></div>
  <div class="h-cols">{cols}</div></div></section>'''

def hero_gallery():
    def row(names):
        return '<div class="row">' + "".join(f'<img src="assets/img/{n}.webp" alt="">' for n in names * 2) + "</div>"
    return f'''<section class="h-gallery"><div class="wrap h-copy"><h1>Gallery</h1><p>Waterfalls, paths and ropes. Tap any photo to see it larger.</p></div>
  <div class="rows" aria-hidden="true">{row(["abseil", "air-cliff", "path", "upside-down"])}{row(["third-fall", "group", "air-valley", "viewpoint"])}</div></section>'''

def hero_about():
    return f'''<section class="h-about"><div class="wrap h-about-top"><h1>Made for adventurers</h1><p>Hiking and abseiling at the Sipi Falls, eastern Uganda.</p></div>
  <figure class="grow">{img("stock-view", lazy=False)}</figure></section>'''

def hero_contact():
    return f'''<section class="h-contact">{img("stock-family", lazy=False)}<div class="wrap"><div class="glass"><h1>Come to Sipi</h1><p>Call or message us. Tell us when you want to come and what you want to do.</p>
  <div class="actions">{btn("WhatsApp us", wa(f"Hello {NAME}, I would like to ask about a trip."))}{btn("Call " + NUM, CALL, "line")}</div></div></div></section>'''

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
    <div><h2>Plan your visit</h2><p>Tell us your preferred date and how many people are coming. Ask about the price, meeting point and timing so we can help you plan.</p>
      <dl><div><dt>Call</dt><dd><a href="{CALL}">{NUM}</a></dd></div><div><dt>WhatsApp</dt><dd><a href="{WA}" target="_blank" rel="noopener">{NUM}</a></dd></div><div><dt>Where</dt><dd>Sipi, eastern Uganda</dd></div></dl></div>
    {form()}
  </div>
</section>'''

def split(i, sid, kind, name, text, pts, pic, actions, level="h2"):
    li = "".join(f"<li>{p}</li>" for p in pts)
    ul = f"<ul>{li}</ul>" if pts else ""
    return f'<article class="split{" flip" if i % 2 else ""}"{f" id={chr(34)}{sid}{chr(34)}" if sid else ""}><div class="split-ph">{img(pic)}</div><div class="split-tx"><p class="kind">{kind}</p><{level}>{name}</{level}><p>{text}</p>{ul}<div class="actions">{actions}</div></div></article>'

VIDEO = '<video controls preload="none" playsinline poster="assets/img/flag-abseil.webp" aria-label="Video of an abseiler with the Uganda flag in front of a waterfall"><source src="assets/video/flag-abseil.mp4" type="video/mp4"></video>'
STEPS = [("Message", "Message us on WhatsApp, or call, to start planning."), ("Choose", "Choose the hike, abseiling or both for your visit."),
         ("Agree", "Agree the details that suit your group."), ("Come", "Come ready for a memorable day in Sipi.")]
def numbered(items, cls="steps"):
    return f'<ol class="{cls}">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in items) + "</ol>"

# positions from OpenStreetMap (read 27 Nov 2026); which fall the client calls "second" and "third" is not confirmed
PLACES = [  # name, lat, lon, text
    ("First Fall", 1.33811, 34.37994, "The first of the Sipi Falls. Ask us about the walk to it."),
    ("Simba Fall", 1.33715, 34.38477, "One of the falls near Sipi. Ask whether it is on your hike."),
    ("Ngasire Fall", 1.33679, 34.38526, "One of the falls near Sipi. Ask whether it is on your hike."),
    ("Chebukoch Fall", 1.33148, 34.39556, "A waterfall east of the village. Ask whether it is on your hike."),
    ("Sipi village", 1.33076, 34.37428, "Head for Sipi, then ask us for the meeting point when you book."),
]
def mapblock():
    items = "".join(f'<li><button type="button" aria-pressed="{"true" if not i else "false"}" data-lat="{la}" data-lon="{lo}" data-text="{t}"><i>{i + 1}</i><span>{n}</span></button></li>' for i, (n, la, lo, t) in enumerate(PLACES))
    n, _, _, t = PLACES[0]
    directions = btn("Get directions to Sipi", "https://www.google.com/maps/dir/?api=1&destination=1.33076,34.37428", "dark")
    return f'''<section class="mapsec" id="map">
  <div class="wrap map-head"><h2>Explore by waterfall</h2><p>Pick a place to fly to it on the map. Ask us which falls your hike takes in.</p></div>
  <div class="map-wrap">
    <div class="map-box"><div id="sipiMap" role="region" aria-label="Map of waterfalls around Sipi"><p>The map loads here. <a href="https://www.openstreetmap.org/#map=15/1.3349/34.3850" target="_blank" rel="noopener">Open it on OpenStreetMap</a></p></div></div>
    <ol class="places">{items}</ol>
    <div class="place" aria-live="polite"><h3 id="placeName">{n}</h3><p id="placeText">{t}</p>{directions}</div>
  </div>
</section>'''

def memories():
    shots = "".join(f"<figure>{img(n)}</figure>" for n in ["first-fall", "upside-down", "path", "third-fall", "group"])
    return f'''<section class="memories">
  <div class="wrap memories-in"><div class="polas">{shots}</div>
  <div class="memories-tx"><h2>Every <mark>memory</mark> here is different. The next one could be yours.</h2><div class="actions">{btn("Choose your trip", "tours.html", "dark")}</div></div></div>
</section>'''

def journey():
    items = "".join(f"<li><b>{i + 1}</b><div>{img(p)}<h3>{a}</h3><p>{t}</p></div></li>" for i, ((a, t), p) in enumerate(zip(STEPS, ["path", "ropes", "group", "viewpoint"])))
    start = btn("Start on WhatsApp", wa(f"Hello {NAME}, I would like to plan a visit."))
    return f'''<section class="journey section">
  <div class="heading wrap"><h2>How booking works</h2><p>Four easy steps from your first message to the water.</p></div>
  <div class="wrap journey-in">
    <svg class="rope-line" viewBox="0 0 1000 112" preserveAspectRatio="none" aria-hidden="true"><path d="M125 28C250 28 250 84 375 84S500 28 625 28S750 84 875 84"/></svg>
    <ol>{items}</ol>
  </div>
  <p class="center">{start}</p>
</section>'''

def ribbon():
    words = "".join(f"<span>{w}</span>" for w in ["First fall", "Second fall", "Third fall", "Abseil"] * 2)
    return f'<div class="ribbon" aria-hidden="true"><div class="ribbon-track">{words}</div></div>'

# ---------- home ----------
tabs = "".join(f'<button type="button" role="tab" id="t{i}" aria-controls="p{i}" aria-selected="{"true" if not i else "false"}" aria-label="{t[2]}"></button>' for i, t in enumerate(TRIPS))
panels = "".join(f'<div class="slide" id="p{i}" role="tabpanel" aria-labelledby="t{i}"><div class="split-ph">{img(p)}</div><div class="split-tx"><p class="kind">{kind}</p><h3>{name}</h3><p>{text}</p><div class="actions">{btn("See this trip", f"tours.html#{sid}", "dark")}</div></div></div>' for i, (sid, kind, name, text, _, p) in enumerate(TRIPS))
tiles = "".join(f'<a class="tile" href="tours.html#{sid}"><span><small>{kind}</small><b>{name}</b></span>{img(p)}</a>' for sid, kind, name, _, _, p in TRIPS)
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
{ribbon()}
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
  <div class="wrap trail"><figure class="trail-video">{VIDEO}</figure>{img("path")}{img("viewpoint")}{img("group")}{img("upside-down")}</div>
  <p class="center">{btn("Open the gallery", "gallery.html", "line")}</p>
</section>
{journey()}
{enquire()}'''
page("index.html", f"{NAME} | Sipi Falls hikes and abseiling, Uganda", f"Hike to the Sipi Falls and abseil beside a waterfall with {NAME}. Book on WhatsApp {NUM}.", home)

# ---------- tours ----------
BRING = [("Shoes with grip", "Paths near waterfalls can be wet and slippery."), ("A rain jacket", "Spray and mountain weather can soak you."), ("Water and a snack", "Ask what is available where you will be walking."), ("Your questions", "Ask about price, timing, meeting point and fitness before you travel.")]
rows = "".join(split(i, sid, kind, name, text, pts, pic, btn("Ask about this", wa(f"Hello {NAME}, I would like to ask about: {name}.")) + btn("Book", "book.html", "line")) for i, (sid, kind, name, text, pts, pic) in enumerate(TRIPS))
page("tours.html", f"Tours | {NAME}", "Hikes to the first, second and third Sipi waterfalls, and abseiling. Ask for prices on WhatsApp.",
     hero_tours()
     + f'<section class="section">{rows}</section><section class="section tint">{head("Before you come")}<div class="wrap before"><figure class="reveal">{img("stock-rest")}</figure>{numbered(BRING)}</div></section>' + enquire())

# ---------- gallery ----------
PH = [("viewpoint", "Hikes", "Looking up at the water"), ("abseil", "Abseiling", "Flying on the rope"), ("air-cliff", "Waterfalls", "The falls from the air"),
      ("second-fall", "Waterfalls", "Second waterfall"), ("path", "Hikes", "The red path in"), ("ropes", "Abseiling", "Three on the ropes"),
      ("third-fall", "Waterfalls", "Third waterfall"), ("upside-down", "Abseiling", "Upside down"), ("first-fall", "Waterfalls", "First waterfall"),
      ("air-valley", "Waterfalls", "Falls and farmland"), ("group", "Hikes", "A group at the falls"), ("air-orbit", "Waterfalls", "Cliff and water")]
flt = "".join(f'<button type="button" data-filter="{c}" aria-pressed="{"true" if c == "All" else "false"}">{c}</button>' for c in ["All", "Waterfalls", "Hikes", "Abseiling"])
figs = "".join(f'<figure data-cat="{c}"><a href="assets/img/{n}.webp" data-lb="{label}">{img(n)}</a><figcaption>{label}</figcaption></figure>' for n, c, label in PH)
page("gallery.html", f"Gallery | {NAME}", "Photos and video of Sipi Falls, waterfall hikes and abseiling.",
     hero_gallery()
     + f'<section class="section"><div class="wrap"><div class="filters" role="group" aria-label="Filter photos">{flt}</div><div class="masonry" id="masonry">{figs}</div></div></section>'
     + f'<section class="section tint">{head("On the rope")}<div class="wrap film">{VIDEO}</div></section>'
     + '<dialog class="lb" id="lb" aria-label="Photo viewer"><img id="lbImg" src="assets/img/abseil.webp" alt=""><div><button type="button" data-step="-1">Previous</button><span id="lbCap"></span><button type="button" data-step="1">Next</button><button type="button" data-step="0">Close</button></div></dialog>'
     + enquire())

# ---------- about ----------
page("about.html", f"About | {NAME}", f"{NAME} offers hiking and abseiling at the Sipi Falls in eastern Uganda.",
     hero_about()
     + f'<section class="section">{head("Boots, rope and water", f"{NAME} takes visitors hiking to the Sipi Falls and abseiling beside a waterfall in eastern Uganda.")}'
     + split(0, "", "On foot", "The walk in", "Walk through the valley, along red paths and green slopes, and discover the beauty of Sipi Falls.", [], "path", btn("See the hikes", "tours.html", "dark"))
     + split(1, "", "On the rope", "The way down", "See the waterfall from a thrilling new angle on the rope, with the water right beside you.", [], "upside-down", btn("See abseiling", "tours.html#abseiling", "dark"))
     + f'</section>{journey()}' + enquire("air-cliff"))

# ---------- contact and booking ----------
page("contact.html", f"Contact | {NAME}", f"Call or WhatsApp {NUM} to book a Sipi Falls hike or abseiling.",
     hero_contact() + enquire("air-orbit") + mapblock())
page("book.html", f"Book a trip | {NAME}", "Choose your trip and date, then send it on WhatsApp.",
     f'<section class="book wrap"><div class="book-pic">{img("stock-hiker", lazy=False)}<div><h1>Book a trip</h1><p>Fill this in and send it on WhatsApp. We will agree the price, meeting point and time with you.</p></div></div>{form()}</section>')
print("built")
