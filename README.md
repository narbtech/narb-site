# narb.cc

Source for [narb.cc](https://narb.cc). The site is plain HTML in `docs/`, served by GitHub Pages from the `main` branch.

## Where things live

- `content.py`: all the text, links, platform cards, news items and the disclaimer. Most edits happen here.
- `static/site.css` and `static/site.js`: the page styles and the hero video's pause button.
- `media/`: images, the hero video, the Geist font and the link-preview images in `media/og/`. Refer to files in `content.py` as `media/<file name>`.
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
