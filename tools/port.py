"""Builds the Sipi Valley site on the owner's Hass Construction design. Edit text here, then run: python tools/port.py"""
import os, re
from urllib.parse import quote
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HASS = os.path.expanduser(r"~\buy a house kla\hass-construction")
read = lambda f: open(os.path.join(HASS, f), encoding="utf8").read()
def save(f, s):
    open(os.path.join(ROOT, f), "w", encoding="utf8", newline="\n").write(s)
def must(s, old, new):
    assert old in s, old[:80]
    return s.replace(old, new)
def sub(s, pat, new, count=1):
    s, n = re.subn(pat, lambda m: new, s, count=count, flags=re.S)
    assert n, pat
    return s

NAME = "Sipi Valley Adventures"
NUM, CALL, WA = "0775 715 352", "tel:+256775715352", "https://wa.me/256775715352"

def size(n):
    return Image.open(os.path.join(ROOT, "assets", "img", n + ".webp")).size
def img(n, alt, extra=' loading="lazy"'):
    w, h = size(n)
    return f'<img src="assets/img/{n}.webp" alt="{alt}" width="{w}" height="{h}"{extra}>'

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
}
def pic(n, extra=' loading="lazy"'):
    return img(n, ALT[n], extra)

# ---------- copy: only what the client's chat and photos show ----------
TRIPS = [
 ("first", "First waterfall", "Walk out to the first of the Sipi Falls, where the water drops into a cloud of its own spray. Stop, look up and take your photo.",
  ["A hike to the first fall", "Cliffs, mist and green growth", "Ask us about the walk"], "first-fall"),
 ("second", "Second waterfall", "The second fall comes over the edge in broad white streams. In these photos a rainbow sits right across the spray.",
  ["A hike to the second fall", "Wide water over dark rock", "Bring a camera"], "second-fall"),
 ("third", "Third waterfall", "At the third fall a single thin column pours past an orange cliff and lands among bright green rocks.",
  ["A hike to the third fall", "A tall cliff and an open view", "Wear shoes with grip"], "third-fall"),
 ("abseiling", "Abseiling", "Leave the path and take to the rope. Helmet on, you come down the rock face with the waterfall beside you.",
  ["Abseiling beside a waterfall", "Helmets and ropes", "Tell us if it is your first time"], "ropes"),
]
NEEDS = ["Waterfall hike", "Abseiling", "Hike and abseil", "Not sure yet"]

def swap_common(s):
    """Names, numbers, links and logos shared by every page and by main.js."""
    s = s.replace("https://wa.me/256784114199", WA).replace("wa.me/256784114199", "wa.me/256775715352")
    s = s.replace("tel:+256784114199", CALL).replace("+256 784 114 199", NUM)
    s = s.replace("Hass%20Construction", quote(NAME))
    s = s.replace("Hass Construction Services Ltd. Building for Generations", NAME + ". Hike the falls")
    s = s.replace("Hass Construction Services Ltd", NAME).replace("Hass Construction", NAME)
    s = s.replace("Hass team", "Sipi Valley team").replace("hassChatX", "sipiChatX").replace("sessionStorage.getItem('hass')", "sessionStorage.getItem('sipi')").replace("sessionStorage.setItem('hass', '1')", "sessionStorage.setItem('sipi', '1')")
    s = s.replace("img/logo-dark.png", "assets/logo-dark.svg").replace("img/logo.png", "assets/logo.svg")
    s = s.replace("plan.html", "book.html").replace("Plan your build", "Book a trip").replace(">Plan</a>", ">Book</a>")
    s = re.sub(r'href="services\.html([^"]*)"([^>]*)>Services</a>', r'href="tours.html\1"\2>Tours</a>', s)
    s = re.sub(r'href="projects\.html"([^>]*)>Projects</a>', r'href="gallery.html"\1>Gallery</a>', s)
    s = s.replace("services.html", "tours.html").replace("projects.html", "gallery.html")
    s = s.replace("Bwebajja, Kampala", "Sipi, eastern Uganda")
    # Hass-only content: houses for sale and email address
    s = re.sub(r'<section class="section forsale">.*?</section>', "", s, flags=re.S)
    s = re.sub(r'\s*<a[^>]*href="for-sale\.html"[^>]*>For sale</a>', "", s)
    s = re.sub(r',? or email <a href="mailto:[^"]*">[^<]*</a>', "", s)
    s = re.sub(r'\s*<a href="mailto:[^"]*">[^<]*</a>', "", s)
    return s

def form_swap(s):
    opts = "".join(f'<label class="opt"><input type="radio" name="what" value="{v}"><span>{v}</span></label>' for v in NEEDS)
    s = re.sub(r'(<legend>)[^<]*(</legend><div class="opts">).*?(</div></fieldset>)', lambda m: m.group(1) + "What would you like to do?" + m.group(2) + opts + m.group(3), s, flags=re.S)
    s = re.sub(r'<label>How big is the project\?.*?</label>', '<label>How many people?<input type="number" name="size" min="1" inputmode="numeric" placeholder="For example 2"></label>', s, flags=re.S)
    s = re.sub(r'<label>Email \(optional\)<input[^>]*></label>', '', s)
    for a, b in [("1. Your project", "1. Your trip"), ("<h3>Your project</h3>", "<h3>Your trip</h3>"), ("Where is your plot or property?", "Where are you travelling from?"),
                 ("When would you like to start?", "When would you like to come?"), ("Your plans and ideas", "Anything we should know?"), ("Tell us what you have in mind", "First visit, group, questions"),
                 ("your project details", "your trip details")]:
        s = s.replace(a, b)
    return s

def shell(file, title, desc, main):
    source = {"tours.html": "services.html", "gallery.html": "projects.html", "book.html": "plan.html"}.get(file, file)
    src = read(source)
    head = src[:src.index('<main id="main">') + len('<main id="main">')]
    tail = src[src.index('<dialog class="plan-dialog"') if '<dialog class="plan-dialog"' in src else src.index("</main>"):]
    head = sub(head, r"<title>.*?</title>", f"<title>{title}</title>")
    head = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + desc, head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + title, head)
    head = re.sub(r'<meta property="og:image"[^>]*>', '<meta property="og:image" content="assets/img/abseil.webp">', head)
    head = head.replace("#f2efe6", "#0a2a20").replace('<link rel="icon" href="img/logo-dark.png">', '<link rel="icon" href="assets/favicon.svg">')
    head = swap_common(head)
    tail = form_swap(swap_common(tail))
    tail = tail.replace("Project planner", "Trips and questions").replace("Tell us about your plot and what you would like to build.", "Tell us when you want to come and what you want to do.")
    tail = sub(tail, r'<div class="quick">.*?</div>', '<div class="quick"><button type="button" data-q="I would like to book a waterfall hike.">Waterfall hike</button><button type="button" data-q="I would like to book abseiling.">Abseiling</button><button type="button" data-q="Please send me your prices.">Prices</button></div>')
    tail = must(tail, "General construction, renovation and finishing in Sipi, eastern Uganda.", "Waterfall hikes and abseiling at Sipi Falls, eastern Uganda.")
    tail = must(tail, f'<p class="mega" aria-hidden="true">{NAME}</p>', '<p class="mega" aria-hidden="true">Sipi Valley</p>')
    page = head + "\n" + main + "\n" + tail
    page = page.replace('width="94" height="52"', 'width="196" height="48"').replace('width="126" height="70"', 'width="260" height="64"')
    left = re.findall(r"Hass|Bwebajja|build|plot", page)
    assert not left, (file, left)
    save(file, page)

index = read("index.html")
WAICON = re.search(r'<svg viewBox="0 0 24 24" fill="currentColor".*?</svg>', index, re.S).group(0)
def wa_btn(label="Book on WhatsApp", text=""):
    q = "?text=" + quote(text) if text else ""
    return f'<a class="btn btn-primary" href="{WA}{q}" target="_blank" rel="noopener">{WAICON} {label}</a>'
def cta(h):
    return f'<section class="cta section" data-theme="dark"><div class="wrap"><h2 class="h-xl" data-r>{h}</h2><div class="actions" data-r>{wa_btn()}<a class="btn btn-ghost" href="{CALL}">Call {NUM}</a></div></div></section>'
def phero(h, lead):
    return f'<section class="page-hero"><div class="wrap"><h1 data-r>{h}</h1><p class="lead" data-r>{lead}</p></div></section>'
CLOSE = "The falls are<br>waiting."

# ---------- home: Hass sections with Sipi words and pictures ----------
m = index[index.index('<main id="main">') + len('<main id="main">'):index.index('<dialog class="plan-dialog"')]
m = swap_common(m)
m = sub(m, r'<div class="hero2-bg">.*?</div>', '<div class="hero2-bg"><picture><source media="(max-width:900px)" srcset="assets/img/viewpoint.webp">' + img("hero", "A visitor at a Sipi waterfall, two abseilers on a rope, and walkers on the path to the falls", ' fetchpriority="high"') + '</picture></div>')
m = sub(m, r'<h1 class="hero2-h">.*?</h1>', '<h1 class="hero2-h"><span class="ln"><span>Walk to the</span></span><span class="ln"><span><em>Sipi Falls</em></span></span></h1>')
m = sub(m, r'<p class="hero2-sub">.*?</p>', '<p class="hero2-sub">Waterfall hikes and abseiling in Sipi, eastern Uganda.</p>')
m = must(m, "> WhatsApp us</a>", "> Book on WhatsApp</a>")
m = sub(m, r'<p data-r>We build apartments.*?</p>', '<p data-r>Three waterfalls, red earth paths and a rope beside the water. Come on foot, and come down on the rope if you dare.</p>')
m = must(m, "See our projects", "See the trips")
m = must(m, 'href="gallery.html">See the trips', 'href="tours.html">See the trips')
m = must(m, "About Hass", "About us")
m = sub(m, r'(?<=<h2 class="seq-words" aria-live="polite">).*?(?=</h2>)', "".join(f"<span>{w}</span>" for w in ["Walk.", "Look.", "Clip in.", "Descend."]))
m = sub(m, r'<div class="seq-caps">.*?</div>', '<div class="seq-caps"><p>Red earth underfoot and the first sound of water.</p><p>Stand below the falls and look straight up.</p><p>Helmet on, hands on the rope, take a breath.</p><p>Come down the rock with the waterfall beside you.</p></div>')
m = sub(m, r'(?<=<div class="seq-frame">).*?(?=</div>\s*</div>\s*</section>)', "".join(f"<figure>{pic(n)}</figure>" for n in ["path", "viewpoint", "ropes", "abseil"]))
m = must(m, "Six trades.<br>One team.", "Three falls.<br>One rope.")
m = must(m, "All services", "All trips")
cards = "".join(f'<a class="car-card" href="tours.html#{sid}" data-i="{i}" aria-label="{name}">{pic(p)}<span class="car-tx"><b>{name}</b><i>{text.split(". ")[0].rstrip(".")}.</i><u>See the details</u></span></a>' for i, (sid, name, text, _, p) in enumerate(TRIPS))
m = sub(m, r'(?<=<div class="car-track" id="carTrack">).*?(?=</div>\s*</div>\s*<div class="car-ui")', cards)
m = must(m, "</b> / 06</span>", "</b> / 04</span>")
m = m.replace('aria-label="Previous service"', 'aria-label="Previous trip"').replace('aria-label="Next service"', 'aria-label="Next trip"')
m = must(m, "Recent work.", "From the trail.")
m = must(m, "All projects", "All photos")
rec = "".join(f'<a class="pcard" href="gallery.html" data-r><div class="ph">{pic(n)}</div><p>{c}<span>{d}</span></p></a>' for n, c, d in [("path", "On the path", "Walking in to the falls"), ("group", "At the water", "Close enough to feel the spray"), ("upside-down", "On the rope", "Upside down, if you like")])
m = sub(m, r'(?<=<div class="cards">).*?(?=</div>\s*</div>\s*</section>)', rec)
m = must(m, "Our approach", "Your day")
m = sub(m, r'<p class="trio-intro">.*?</p>', '<p class="trio-intro">A day in Sipi is more than a photo stop. It is the walk in, the roar of the water and, if you want it, the long look down from a rope.</p>')
stats = "".join(f'<div class="stat" style="--r:{r}deg"><b>{b}</b><span>{t}</span></div>' for r, b, t in [(-5, 3, "Waterfalls to hike to"), (3, 2, "Ways to see them: on foot and on a rope"), (-3, 2, "Ways to book: WhatsApp or a call"), (5, 1, "Short form to plan your visit")])
m = sub(m, r'(?<=<div class="stats">).*?(?=</div>\s*</div>\s*<div class="trio-cards">)', stats)
tc = ""
for i, (lab, title, text, chips, p, href, btn) in enumerate([
    ("Hike", "Waterfall hikes", "Follow the paths to the first, second and third Sipi waterfalls. Pick one, or ask us about seeing all three.", ["First fall", "Second fall", "Third fall"], "viewpoint", "tours.html#first", "See the hikes"),
    ("Abseil", "Abseiling", TRIPS[3][2], ["Rope", "Helmet", "Waterfall views"], "upside-down", "tours.html#abseiling", "See abseiling"),
    ("Book", "Book before you travel", "Send your date and the number of people on WhatsApp. Ask about prices, meeting point and timing before you set off.", ["Date", "People", "Trip", "Questions"], "group", "book.html", "Book a trip")]):
    ch = "".join(f"<li>{c}</li>" for c in chips)
    plan = " data-plan" if href == "book.html" else ""
    tc += f'<article class="tcard" style="--i:{i}"><div class="tcard-tx"><p class="tcard-label">{lab}</p><h3>{title}</h3><p>{text}</p><ul class="chips">{ch}</ul><a class="btn btn-primary" href="{href}"{plan}>{btn}</a></div><figure class="tcard-ph">{pic(p)}</figure></article>'
m = sub(m, r'(?<=<div class="trio-cards">).*?(?=</div>\s*</div>\s*</section>\s*<section class="finale")', tc)
letters = "".join(f'<span aria-hidden="true">{c}</span>' for c in "ABSEIL")
m = sub(m, r'<div class="finale-pin">.*?</div>', f'<div class="finale-pin">{pic("abseil")}<h2 class="finale-word" aria-label="Abseil">{letters}</h2><p class="finale-line">Meet the falls on a rope.</p></div>')
m = must(m, "Have a plot?<br>Let's build.", CLOSE)
m = m.replace("</svg> WhatsApp us</a>", "</svg> Book on WhatsApp</a>")
shell("index.html", f"{NAME} | Sipi Falls hikes and abseiling, Uganda", f"{NAME}: hike to the Sipi Falls and abseil beside a waterfall in eastern Uganda. Book on WhatsApp {NUM}.", m)

# ---------- tours ----------
VIDEO = '<figure data-r><video controls preload="none" playsinline poster="assets/img/flag-abseil.webp"><source src="assets/video/flag-abseil.mp4" type="video/mp4"></video><figcaption>Abseiling with the Uganda flag</figcaption></figure>'
blocks = ""
for sid, name, text, pts, p in TRIPS:
    w, h = size(p)
    li = "".join(f"<li>{x}</li>" for x in pts)
    blocks += f'<article class="blk" id="{sid}"><div class="ph" data-r style="aspect-ratio:{w}/{h}">{pic(p)}</div><div class="tx" data-r><h2>{name}</h2><p>{text}</p><ul>{li}</ul><div class="actions">{wa_btn("Ask about this", f"Hello {NAME}, I would like to ask about: {name}.")}</div></div></article>'
BRING = [("Shoes with grip", "Paths near waterfalls can be wet and slippery."), ("A rain jacket", "Spray and mountain weather can soak you."), ("Water and a snack", "Ask us what is available where you will be walking."), ("Your questions", "Ask about price, timing, meeting point and fitness before you travel.")]
br = "".join(f'<li class="step" data-r><h3>{a}</h3><p>{b}</p></li>' for a, b in BRING)
tours = (phero("Pick your trip.", "Hike to any of the three Sipi waterfalls, or come down beside one on a rope. Message us for prices and times.")
         + f'<section class="section" style="padding-top:0"><div class="wrap">{blocks}</div></section>'
         + f'<section class="section" style="padding-top:0"><div class="wrap"><div class="sec-head"><h2 class="h-lg" data-r>See it move.</h2></div><div class="vids">{VIDEO}</div></div></section>'
         + f'<section class="section" style="padding-top:0"><div class="wrap"><div class="sec-head"><h2 class="h-lg" data-r>Before you come.</h2></div><ol class="steps">{br}</ol></div></section>' + cta(CLOSE))
shell("tours.html", f"Tours | {NAME}", "Hikes to the first, second and third Sipi waterfalls, and abseiling. Ask for prices on WhatsApp.", tours)

# ---------- gallery ----------
PH = [("viewpoint", "Hikes", "Looking up at the water"), ("abseil", "Abseiling", "Flying on the rope"), ("second-fall", "Waterfalls", "Second waterfall"),
      ("path", "Hikes", "The red path in"), ("ropes", "Abseiling", "Three on the ropes"), ("third-fall", "Waterfalls", "Third waterfall"),
      ("upside-down", "Abseiling", "Upside down"), ("first-fall", "Waterfalls", "First waterfall"), ("group", "Hikes", "A group at the falls")]
ph = read("projects.html")
lb = re.search(r'<dialog class="lb" id="lb".*?</dialog>', ph, re.S).group(0)
btn_inner = re.search(r'<button type="button" aria-label="View [^"]*">(.*?)</button>', ph, re.S).group(1)
flt = "".join(f'<button type="button" data-filter="{c}" aria-pressed="{"true" if c == "All" else "false"}">{c}</button>' for c in ["All", "Waterfalls", "Hikes", "Abseiling"])
figs = "".join(f'<figure data-cat="{c}">{pic(n)}<button type="button" aria-label="View {a} larger">{btn_inner}</button><figcaption>{a}</figcaption></figure>' for n, c, a in PH)
shell("gallery.html", f"Gallery | {NAME}", "Photos and video from waterfall hikes and abseiling at Sipi Falls.",
      phero("The valley in pictures.", "Waterfalls, paths and ropes. Tap any photo to see it larger.")
      + f'<section class="section" style="padding-top:0"><div class="wrap"><div class="filters" role="group" aria-label="Filter photos">{flt}</div><div class="masonry" id="masonry">{figs}</div></div></section><section class="section" style="padding-top:0"><div class="wrap"><div class="vids">{VIDEO}</div></div></section>' + lb + cta(CLOSE))

# ---------- about ----------
STEPS = [("Message", "Say hello on WhatsApp, or call, and tell us you want to visit."), ("Choose", "Pick a waterfall hike, abseiling or both."), ("Agree", "Settle the date, price, meeting point and number of people."), ("Come", "Meet us in Sipi and set off for the water.")]
st = "".join(f'<li class="step" data-r><h3>{a}</h3><p>{b}</p></li>' for a, b in STEPS)
about = phero("Boots, rope and water.", "A small adventure business for the Sipi Falls in eastern Uganda.") + f'''<section class="section" style="padding-top:0"><div class="wrap about-grid"><div class="about-tx"><p class="big" data-r>{NAME} takes visitors hiking to the Sipi Falls and abseiling beside the water.</p><p class="sm" data-r>The walk gives you the valley slowly: red paths, green slopes and the sound of water getting louder. The rope gives you the same cliff from a very different angle.</p></div><figure class="about-img" data-r>{pic("path")}</figure></div></section>
<section class="section" style="padding-top:0"><div class="wrap"><div class="sec-head"><h2 class="h-lg" data-r>How booking works.</h2></div><ol class="steps">{st}</ol></div></section>
<section class="section" style="padding-top:0"><div class="wrap two"><figure data-r>{pic("viewpoint")}</figure><figure data-r>{pic("upside-down")}</figure></div></section>''' + cta(CLOSE)
shell("about.html", f"About | {NAME}", f"{NAME} offers hiking and abseiling at the Sipi Falls in eastern Uganda.", about)

# ---------- contact ----------
c = read("contact.html")
c = c[c.index('<main id="main">') + len('<main id="main">'):c.index('<dialog class="plan-dialog"')]
c = swap_common(c)
c = sub(c, r'<h1 data-r>.*?</h1>', "<h1 data-r>Come to Sipi.</h1>")
c = sub(c, r'<p class="lead" data-r>.*?</p>', '<p class="lead" data-r>Call or message us on WhatsApp. Tell us when you want to come and what you want to do.</p>')
c = sub(c, r'<dl>.*?</dl>', f'<dl><div><dt>Call or WhatsApp</dt><dd>{NUM}</dd></div><div><dt>Where</dt><dd>Sipi, eastern Uganda</dd></div><div><dt>What we do</dt><dd>Hikes to the Sipi Falls and abseiling</dd></div></dl>')
c = sub(c, r'(?<=<select name="type">).*?(?=</select>)', "".join(f"<option>{v}</option>" for v in NEEDS))
c = must(c, "What do you need?", "What would you like to do?")
c = must(c, "Tell us about the project", "Tell us about your visit")
c = must(c, "Plot location, size, timeline", "Date, number of people, questions")
c = c.replace("</svg> WhatsApp us</a>", "</svg> Book on WhatsApp</a>")
shell("contact.html", f"Contact | {NAME}", f"Call or WhatsApp {NUM} to book a Sipi Falls hike or abseiling.", c)

# ---------- booking page ----------
p = read("plan.html")
p = p[p.index('<main id="main">') + len('<main id="main">'):p.index('</main>')]
p = p[:p.index('<dialog class="plan-dialog"')] if '<dialog class="plan-dialog"' in p else p
p = form_swap(swap_common(p))
p = sub(p, r'<h1 data-r>.*?</h1>', "<h1 data-r>Book a trip.</h1>")
p = sub(p, r'<p class="lead" data-r>.*?</p>', '<p class="lead" data-r>Two quick steps, then your message opens in WhatsApp ready to send.</p>')
p = sub(p, r'<aside class="plan-side".*?</aside>', f'<aside class="plan-side" data-r><h3>Prefer to talk?</h3><p>Call or send a WhatsApp message.</p><a href="{CALL}">{NUM}</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a><p>Sipi, eastern Uganda</p></aside>')
shell("book.html", f"Book a trip | {NAME}", "Choose your trip and date, then send it on WhatsApp.", p)

# ---------- styles: Hass layout in forest, mist and helmet yellow ----------
css = read("style.css")
for old, new in [("#f2efe6", "#f0f4ef"), ("#e6e4d4", "#dfe9e1"), ("#0b0f0d", "#07130f"), ("#0e2a23", "#0a2a20"), ("#163f35", "#124434"), ("#c1d0a6", "#b4d3c3"), ("#e5f075", "#ffc531"), ("#545b57", "#47594f")]:
    css = css.replace(old, new).replace(old.upper(), new)
css = sub(css, r"/\* hallmark.*?\*/", "/* Sipi Valley, built on the owner's Hass Construction design. */")
css += """
/* Sipi additions */
@media (max-width:900px){.chat{display:none}}
@media (max-width:900px){.car-pin{padding-bottom:76px}}
/* gsap owns the word offsets; a CSS offset here would be added on top and hide them */
.seq-words span:not(:first-child){transform:none}
.no-anim .seq-words span{transform:none!important}
.logo{width:196px;height:48px}.logo img{height:48px;width:auto}
.foot .brand img{width:auto;height:64px}
@media (max-width:560px){.logo{width:156px;height:38px}.logo img{height:38px}}
.hero2-bg img{object-position:50% 40%}
@media (max-width:900px){.hero2-bg img{object-position:62% 40%}}
.finale-pin>img{object-position:50% 70%}
.vids{display:grid;grid-template-columns:minmax(0,368px);justify-content:center}
.vids video{width:100%;aspect-ratio:368/496;border-radius:var(--r);background:var(--deep)}
.vids figcaption{padding-top:10px;font-weight:600;text-align:center}
"""
save("style.css", css)

js = swap_common(read("main.js"))
for old, new in [("I would like to plan a build.", "I would like to book a trip."), ("Please choose what you would like to build.", "Please choose what you would like to do."),
                 ("'Project: '", "'Trip: '"), ("'Start: '", "'Date: '"), ("'Size: '", "'People: '"), ("'Where: '", "'Coming from: '"), ("'Plans: '", "'Notes: '"),
                 ("f.email.value ? 'Email: ' + f.email.value : ''", "''"), ("I would like to chat about a project.", "I would like to ask about a trip.")]:
    js = must(js, old, new)
# page headings already reveal through [data-r]; the second tween left them invisible
js = sub(js, r"gsap\.from\('\.page-hero h1', \{[^}]*\}\);", "")
save("main.js", js)

# ---------- logo: no client logo yet, so a simple wordmark ----------
def mark(accent, ink):
    return f'<circle cx="60" cy="60" r="58" fill="{accent}"/><path d="M18 46h26v50M102 38H76v58" fill="none" stroke="{ink}" stroke-width="9" stroke-linejoin="round"/><path d="M53 40v48M64 40v58" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
def logo(path, text, accent, ink):
    save(path, f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 490 120" width="490" height="120">{mark(accent, ink)}<g font-family="\'Segoe UI\', Helvetica, Arial, sans-serif" fill="{text}"><text x="138" y="68" font-size="64" font-weight="700" textLength="340" lengthAdjust="spacingAndGlyphs">Sipi Valley</text><text x="141" y="108" font-size="30" font-weight="600" textLength="336" lengthAdjust="spacing">ADVENTURES</text></g></svg>')
logo("assets/logo.svg", "#ffffff", "#ffc531", "#0a2a20")
logo("assets/logo-dark.svg", "#0a2a20", "#0a2a20", "#ffc531")
save("assets/favicon.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">{mark("#ffc531", "#0a2a20")}</svg>')
print("built")
