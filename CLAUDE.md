# Sipi Valley Adventures website

Six static pages (index, tours, gallery, about, contact, book) for a tour business at Sipi Falls, Uganda.
Goal: bookings by WhatsApp, form or call. Client lead L029 in the Sanyu CRM.

## Facts (do not invent more)
- "Sipi Valley Adventures". 0775 715 352 takes calls and WhatsApp (client, 28 Nov).
- Prices (client, 28 Nov), in `RATES` in build.py: Sipi Falls hiking 2-4h $15; abseiling 1h $50; sunset viewing 1-2h
  $10; coffee tour 2-3h $15; Mt Elgon hiking 3-4h $15; community walks and cultural drama 3-5h $20.
  Hotel bookings and Mt Elgon trekking: contact us. No "per person" was said.
- Logo: client's round badge, `assets/src/client/logo.jpg`; `media.py` makes `assets/logo-*.webp` and icons.
- sipifallstrekkers.com is a friend's site: take nothing from it. Client approved the wording.
- Still unknown: meeting point, which falls are "second" and "third", reviews, years, email.
- The rope steps and "before you come" tips are general advice written by Claude.

## Design (Kyle, 27 Nov 2026)
Kyle rejected a first version that copied the Hass design. Keep this one original. His references:
- virginlimitededition.com/ulusaba: full-screen video hero, quiet header, booking strip under the video.
- visitrwanda.com: light/bold fonts, split header, centred headings, split highlight, four-tile row.
  Their font is Proxima Nova (paid); we use Figtree. Swap only if Kyle supplies a Proxima Nova licence.
- privateexplorers.com: ways to explore, numbered picture band, booking steps, enquiry block.
Kept from his standing rules: multi-page, phone menu, "Request a call back" footer form, footer credit.

## Colours and Vita ideas
Kyle disliked an orange palette: use the first version's forest green `#0a2a20`, sage `#b4d3c3`, mist `#f0f4ef`
and helmet yellow `#ffc531` (dark text on yellow). From vita-travel.webflow.io: wide dark map with big heading,
place chips and card; "Hike the falls + Abseil" with stepped numbers.

## Home sections Kyle asked for
After the hero: photo collage (`memories()`, idea from travelworldescape.com). "How booking works" is
`journey()`: photo cards on a rope line. Kyle called the plain numbered circles basic.

## Heroes, motion and map (Kyle, 27 Nov, latest)
- Home hero: giant "Sipi" over the drone video. Do not change.
- Every inner page: the Hass-site hero (`phero()`: full photo, headline bottom left, second line yellow, two
  buttons). The text-only page top was not what Kyle meant.
  Kyle rejected picture heroes, pill-shaped photo columns, the glass card and a scrolling word strip.
- Map: tourist map of Uganda copying tourisme-sumene-artense.com (photo card left; contour rings, halo, district
  and region borders, lakes, town dots, round icon pins right). `mapblock()`; data from `python tools/map_data.py`
  (boundary files in `assets/src/geo`). Keep the data credits in the footer. Town positions are approximate.
- GSAP + ScrollTrigger from cdnjs; content must stay visible without them. Form boxes are rounded.
- Stock photos (Black people only): Magnific 39590141 (premium), 5223524, 5223520, in `stock-*.webp`.
  Footer names where stock is used; keep it true. `stock-view` is unused (a town shows behind the hiker).

## Pictures and video
- Client's own: 9 photos and the flag abseil video (WhatsApp, 25 Nov 2026).
- Magnific stock drone footage of Sipi Falls (real location, no people): items 5916410, 1106723, 1101044.
  Used for `hero-*.mp4`, `hero-*.webp`, `air-*.webp`. The footer says these are stock; keep that line.
- No AI images. Any stock people must be Black. Never present stock people as the client's guests.

## Build
- Pages are GENERATED: edit `tools/build.py`, run `python tools/build.py`. Never edit the HTML.
- `style.css` and `main.js` are hand-written. Re-run build after editing them (it stamps a version on the links).
- `python tools/media.py` remakes pictures and video from `assets/src` (gitignored; needs ffmpeg, Pillow).
- Main wording from Perplexity (27 Nov 2026, Kyle approved), edited to drop guide and safety claims.
  Bring list, map text and bullet points are Claude's: client to confirm.

## Speed
`img()` in build.py makes 480/960px copies in `assets/img/w/` and writes `srcset`; pass `sizes=` for any picture
not shown full width. `vercel.json` caches `/assets` for a week.

## Run
`python -m http.server 8140`, then http://localhost:8140

## Live
https://sipi-valley.vercel.app, repo kyletabura/sipi-valley (private). Pushing to `master` deploys.
Push only when Kyle asks. Published on Kyle's request (27 Nov). Message the client or change the CRM only when Kyle asks.

## Gotchas
- Client media is small (video 368x496, photos 678-1080px wide): never enlarge much.
- `.hero` height leaves room for the booking strip; change both together.
- A hidden preview pane runs animations very slowly; check with the pane visible.
- Footer credit spelling: Kyle Tabura.
