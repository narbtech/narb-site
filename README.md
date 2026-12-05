# narb.cc

Source for [narb.cc](https://narb.cc). The site is plain HTML in `docs/`, served by GitHub Pages from the `main` branch.

## Where things live

- `content.py`: all the text, links, platform cards, news items and the disclaimer. Most edits happen here.
  - Each platform card has `icon_width` (the icon's width in pixels on a 336-pixel tile, as on the original site), `text` and `status` (shown when a mouse points at the tile) and `short` (the one line shown under the icon on phones).
  - `CLOCK` sets the city and time zone of the live clock in the footer.
- `static/site.css` and `static/site.js`: the page styles; the entrance animations; the hero video and its pause button; the counting numbers; the light that follows the pointer over the platform tiles; and the footer clock. Sizes and spacing follow the original Framer site, measured at 1440 and 390 pixels wide.
- `media/`: images, the hero video, the Geist font and the link-preview images in `media/og/`. Refer to files in `content.py` as `media/<file name>`. `narb-wordmark.png` is the logo for dark backgrounds; `narb-wordmark-ink.png` is the same logo for light ones.
- `tools/hero_loop.py`: makes the hero video loop (see below).
- `surety/app-original.html`: the Surety case-file app as exported from the old Framer site. The build patches it so it runs here; edit Surety in this file.
- `surety/img/`: the Surety photographs, copied from Framer so the site never depends on it.
- `data/pages-meta.json`: the title, description and preview image of every Surety page, taken from the Framer site.

## Build and publish

```bash
python3 -m pip install pillow
python3 build.py
```

That writes the whole site to `docs/` for narb.cc. Commit `docs/` with your change and push; GitHub Pages updates the site a minute or two later.

To build a test copy for `narbtech.github.io/narb-site/` instead:

```bash
python3 build.py --base /narb-site --host narbtech.github.io
```

Test builds ask search engines not to index them and point them at narb.cc.

## Page addresses

- `/` and `/disclaimer` are built from `content.py`.
- `/surety` and every `/surety/...` page load the Surety app. Each page has its own title, description and preview image, and the address bar follows the app as you click around. A Surety address with no page of its own (a new case, for example) still opens the app through `404.html`.
- The old Nexus pages (`/nexus`, `/waitlist`, `/nexusblog`, `/nexusprivacy`, ...) and `/notestudo` forward to trynexus.cc and notestudo.com. The list is `REDIRECTS` in `content.py`.

## The hero video

`media/hero.mp4` is a 10-second loop made from the original Framer clip (the teal wave). The clip only drifts one way, so playing it on repeat would jump at the end. Instead the wave sways forward and eases back, slowing to a stop at each end, so the loop has no cut and no crossfade. `media/hero-poster.webp` is its first frame, shown until the video starts.

To remake it from a new clip (`clip.mp4`, 30 frames a second):

```bash
ffmpeg -i clip.mp4 -f rawvideo -pix_fmt yuv420p clip.yuv
python3 tools/hero_loop.py clip.yuv WIDTH HEIGHT FRAMES 10 30 media/hero.mp4 26 6
ffmpeg -i media/hero.mp4 -frames:v 1 -c:v libwebp -quality 80 media/hero-poster.webp
```

`WIDTH`, `HEIGHT` and `FRAMES` are the clip's size and frame count (`ffprobe` shows them). The last number skips that many unsteady frames at the start of the clip. Delete `clip.yuv` afterwards; it is large.

The video starts by itself as the page opens. Visitors whose device asks for reduced motion see the still first frame, and the round button beside the hero pauses or plays it for anyone. Phones in Low Power Mode block videos that start by themselves, so the page starts it on the first tap.
