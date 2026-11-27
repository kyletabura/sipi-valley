# Sipi Valley Adventures website

Six pages (index, tours, gallery, about, contact, book) for a tour business at Sipi Falls, Uganda.
Goal: bookings by WhatsApp, form or call. Client lead L029 in the Sanyu CRM.

## Facts (do not invent more)
- Name "Sipi Valley Adventures". WhatsApp 0775 715 352 (chat number; calls on it not confirmed).
- Offers: hiking the Sipi Falls (their photos label a first, second and third waterfall) and abseiling.
- No prices, durations, heights, reviews, years, guide names, email or meeting point given.
- No logo given: `assets/logo*.svg` are a stand-in wordmark made by `tools/port.py`.
- OPEN: the WhatsApp profile name is "sipifallstrekkers.com". That site is branded "Sipi Falls Trekkers" with
  other phone numbers. Not confirmed as theirs, so nothing was taken from it. Kyle to ask.

## Design
Kyle's rule: Hass Construction layout (header, phone menu, hero, call back form), forest green and helmet yellow.
Awwwards references: Red Dot Tours (header, hero), Mammut Expedition Baikal (giant word over action photo),
Travel Sensations (editorial trip pages).
All pictures and the video are the client's own. No stock, no AI images (stock people must be Black if added).
The desktop hero is three client photos side by side (never enlarged); phones show `viewpoint`.

## Build
Pages, `style.css`, `main.js` and logos are GENERATED. Edit `tools/port.py` (text, layout) or `tools/media.py`
(pictures, video), then run `python tools/media.py` and `python tools/port.py`. Never edit outputs.
`port.py` reads `~/buy a house kla/hass-construction`; if that folder changes, its asserts may fail: fix them there.
Wording was written by Claude: Perplexity was blocked by the permission check on 27 Nov 2026.
GSAP, ScrollTrigger, Lenis and Google Fonts load from CDNs.

## Run
`python -m http.server 8140`, then http://localhost:8140

## Live
Not published. Publish, message the client or change the CRM only when Kyle asks.

## Gotchas
- Client media is small (video 368x496, photos 678-1080px wide): never enlarge much.
- `.seq-words span` CSS offset must stay `none`, or GSAP adds its own offset and the words disappear.
- `assets/src/` (WhatsApp originals) is gitignored.
- Footer credit spelling: Kyle Tabura.
