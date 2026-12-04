# Wooden Heart Events — Thoddoo, Maldives

One-page website for Wooden Heart Events, an event styling team on Thoddoo, Alif Alif Atoll, Maldives: romantic dinners, proposals, local weddings, birthdays and anniversaries, honeymoon décor, picnics and private events.

- Live site: https://woodenartthoddoo.github.io/
- Instagram: https://www.instagram.com/woodenheart_events/
- WhatsApp: +960 770 1470 (set as `WA_NUMBER` in the `<script>` at the bottom of `index.html`)

## Files

- `index.html` — the whole site (HTML, CSS and JavaScript)
- `media/` — Wooden Heart's own photos and videos (WebP photos, MP4 videos)
  - `band-lagoon.mp4` — the team's own top-down drone shot of a couple in the turquoise shallows, slowed and looped, behind the closing "Your unforgettable moment" banner
  - `sunset-kiss`, `vow-ceremony` (About section), `proposal-yes` (Proposal card), `couple-lift`, `family-heart` (Gallery) — high-quality photos from the photographer
  - `hero-aerial-tall.mp4` / `hero-aerial-wide.mp4` (+ `.jpg` posters) — full-screen homepage opening films (only one is downloaded per device): phones play the opening of the client wedding film, AI-upscaled to 1080×1920 (Real-ESRGAN) for clarity (the couple walking hand in hand, smiling, to the beach arch), looped seamlessly; computers play a 14s seamless loop of a Maldives beach drone shot by Mo Eid from Pexels (https://www.pexels.com/video/drone-shot-of-a-beautiful-calm-beach-shore-4188463/), used under the Pexels License (free for commercial use, editing allowed, no attribution required). It is not filmed on Thoddoo, so the site makes no such claim; swap in the brand's own landscape drone film when one is available
  - `palm-arch-dinner` (Romantic dinner card), `heart-hands` (Honeymoon card), `celebrant-ceremony`, `palm-couple` (Gallery) — photographer-quality photos; blurry video stills were removed from all cards
  - Gallery: 20 photos in a masonry layout (whole photos, no cropping), including `beach-embrace`, `beach-walk`, `shore-stroll`, `lagoon-walk`, `aerial-couple`, `aerial-footprints`
  - `card-banquet` (top-down long-table banquet, from the brand's banquet video) and `card-light-tunnel` (upright crop of the light-tunnel photo) — Experience card photos that fill the frame
  - `isl-farms` — a frame from the team's own Thoddoo drone video (Discover Thoddoo tile); the contact card uses `couple-portrait`
  - `act-*.webp` — small photo thumbnails for the Discover Thoddoo activity list, cropped from the brand's own island footage
  - `og-image.jpg` — the preview image shown when the link is shared on WhatsApp, Facebook, etc.
  - `reel-*.mp4` — short vertical clips for the "Moments in motion" section (each clip used once)
  - `still-*.webp` — stills taken from the videos
- `images/` — the client's logo files and browser icons

## Russian version

- `ru/index.html` is generated from `index.html`; do not edit it by hand. After changing any English text, run `python3 tools/build_ru.py`.
- Translations live in `tools/ru_strings.py` (English text → Russian). The build lists any English text that still needs a translation.
- The EN | RU switch is in the header; both pages link to each other with `hreflang` tags and are listed in `sitemap.xml`.

## SEO

- `<head>`: title, description, canonical, robots, Open Graph + Twitter cards (1200×630 `og-image.jpg`), geo tags, hero poster preload
- JSON-LD `@graph`: `LocalBusiness`/`Organization` (address, geo, phone, Instagram, service catalogue), `WebSite`, `WebPage`, `FAQPage` (mirrors the FAQ section; update both together)
- `sitemap.xml` (with image entries) and `robots.txt`; `404.html` for broken links
- After publishing: add the site in Google Search Console and submit `sitemap.xml`; link the site from the Instagram bio and Google Business Profile

## Editing content

Near the bottom of `index.html`:

- `EXPERIENCES` — the 8 experience cards and their "Details" pop-ups
- `PACKAGES` — the package tabs (Romantic Dinners, Proposals, Weddings & Vows, Photoshoots), 3 tiers each
- `GALLERY` — the gallery photos

## To confirm with the client

- Package inclusions, durations and guest numbers are suggestions based on their Instagram work and other Maldives packages. Check them, especially the drone, photographer, Bodu Beru and sandbank options.
- Prices are shown as "Price on request".
- Add real guest reviews only, with permission.
