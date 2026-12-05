"""Build narb.cc into docs/ for GitHub Pages.

    python3 build.py                                              # narb.cc
    python3 build.py --base /narb-site --host narbtech.github.io  # test copy

Text and links come from content.py. The Surety app is surety/app-original.html,
exported from the Framer site; this script patches it to run from GitHub Pages.
"""
import argparse
import hashlib
import html
import json
import os
import re
import shutil
from datetime import date

import content as C

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://narb.cc'  # canonical address, even in test builds


def esc(s):
    return html.escape(s, quote=True)


def read(path):
    with open(os.path.join(ROOT, path), encoding='utf-8') as f:
        return f.read()


def image_size(path):
    if path.endswith('.svg'):
        tag = read(path)[:400]
        w, h = re.search(r'width="([\d.]+)"', tag), re.search(r'height="([\d.]+)"', tag)
        return float(w.group(1)), float(h.group(1))
    from PIL import Image
    with Image.open(os.path.join(ROOT, path)) as im:
        return im.size


def split_text(text):
    """Each letter in its own span, for the letter-by-letter entrance the original site had.
    Words stay together so lines still wrap between words."""
    words, i = [], 0
    for word in text.split(' '):
        words.append('<span class="w">' + ''.join(f'<span class="c" style="--i:{i + k}">{esc(ch)}</span>'
                                                  for k, ch in enumerate(word)) + '</span>')
        i += len(word)
    return ' '.join(words)


def split_heading(tag, text, attrs=''):
    """A heading that reads normally to screen readers and animates letter by letter on screen."""
    return (f'<{tag} {attrs}><span class="sr">{esc(text)}</span>'
            f'<span class="split-text" aria-hidden="true">{split_text(text)}</span></{tag}>')


ICON_ARROW_UP = ('<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M5 11 11 5M6 5h5v5" '
                 'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ICON_ARROW_RIGHT = ('<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M3 8h10M9 4l4 4-4 4" '
                    'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ICON_LINKEDIN = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="2.75" y="2.75" width="18.5" height="18.5" '
                         'rx="3.5" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M7.75 10.25v6.5M7.75 7.3v.05M11.25 16.75v-6.5'
                         'm0 3c0-1.8 1.05-3.1 2.6-3.1 1.55 0 2.4 1.05 2.4 3.05v3.55" fill="none" stroke="currentColor" stroke-width="1.5" '
                         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
ICON_PAUSE = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M5 3.5v9M11 3.5v9" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
ICON_PLAY = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M5 3.2v9.6L12.5 8z" fill="currentColor"/></svg>'


class Site:
    def __init__(self, base, host, out):
        self.bp = base.rstrip('/')
        self.origin = 'https://' + host + self.bp  # where this build is served
        self.preview = self.origin != SITE
        self.out = os.path.join(ROOT, out)
        self.pages = []  # paths for the sitemap
        self.written = []  # every page path, for fix_folder_pages
        css, js = read('static/site.css'), read('static/site.js')
        self.ver = hashlib.sha1((css + js).encode()).hexdigest()[:8]

    # ---- addresses
    def u(self, href):
        """Internal links get the base path; everything else passes through."""
        return self.bp + href if href.startswith('/') else href

    def media(self, path):
        return self.u('/' + path)

    # ---- files
    def write(self, rel, text):
        path = os.path.join(self.out, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)

    def write_page(self, path, text, sitemap=True):
        """Write /a/b as a/b.html, and as a/b/index.html too when a/b/ is also a folder,
        so GitHub Pages serves the same page whichever file it picks."""
        if path == '/':
            self.write('index.html', text)
        else:
            self.write(path.strip('/') + '.html', text)
        self.written.append(path)
        if sitemap:
            self.pages.append(path)

    def fix_folder_pages(self):
        for path in self.written:
            if path == '/':
                continue
            folder = os.path.join(self.out, path.strip('/'))
            if os.path.isdir(folder):
                shutil.copy(folder + '.html', os.path.join(folder, 'index.html'))

    # ---- page shell
    def head(self, path, title, description, og_image=None, canonical=None, noindex=False, extra=''):
        canonical = canonical or SITE + path
        og_image = og_image or self.origin + '/media/og/narb.jpg'
        robots = '<meta name="robots" content="noindex">\n' if (noindex or self.preview) else ''
        return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(canonical)}">
{robots}<meta property="og:type" content="website">
<meta property="og:site_name" content="narb">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{esc(og_image)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{self.u('/favicon.ico')}" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{self.u('/media/favicon-32.png')}">
<link rel="apple-touch-icon" href="{self.u('/media/apple-touch-icon.png')}">
{extra}'''

    def page(self, path, title, description, body, *, header_dark=False, jsonld=None, extra_head='', **kw):
        fonts = ''.join(f'<link rel="preload" href="{self.u("/media/fonts/" + f)}" as="font" type="font/woff2" crossorigin>\n'
                        for f in ('Geist-Regular.woff2', 'Geist-Medium.woff2'))
        ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>\n' if jsonld else ''
        motion = ("<script>document.documentElement.classList.add('js');"
                  "setTimeout(function(){if(!window.narbReady)document.documentElement.classList.remove('js')},3000)</script>\n")
        extra = (f'<meta name="theme-color" content="#010517">\n{motion}{fonts}'
                 f'<link rel="stylesheet" href="{self.u("/assets/site.css")}?v={self.ver}">\n{ld}{extra_head}')
        html_class = ' class="home"' if path == '/' else ''
        return f'''<!doctype html>
<html lang="en"{html_class}>
<head>
{self.head(path, title, description, extra=extra, **kw)}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{self.header(home=(path == '/'), dark=header_dark)}
<main id="main">
{body}
</main>
{self.footer(home=(path == '/'))}
<script src="{self.u('/assets/site.js')}?v={self.ver}" defer></script>
</body>
</html>
'''

    def wordmark(self, on_light):
        # The original logo: navy "n", white "arb." On light headers the white letters become ink.
        f = 'media/narb-wordmark-ink.png' if on_light else 'media/narb-wordmark.png'
        w, h = image_size(f)
        return f'<img src="{self.media(f)}" alt="narb" width="{w}" height="{h}">'

    def header(self, home, dark):
        nav = ''.join(f'<a href="{esc(href if home else self.u("/" + href))}">{esc(label)}</a>' for label, href in C.NAV)
        cls = 'site-header on-media' if home else 'site-header' + (' on-dark' if dark else '')
        return f'''<header class="{cls}">
  <div class="wrap header-row">
    <a class="brand" href="{self.u('/')}" aria-label="narb, home">{self.wordmark(on_light=not (home or dark))}</a>
    <nav class="main-nav" aria-label="Main">{nav}</nav>{self.pill(*C.HERO['button'], 'hdr-pill') if home else ''}
  </div>
</header>'''

    def footer(self, home):
        links = ''.join(f'<li><a href="{esc(self.u(href))}">{esc(label)}</a></li>' for label, href in C.FOOTER_LINKS)
        address = '<br>'.join(esc(line) for line in C.ADDRESS)
        return f'''<footer class="site-footer" id="contact">
  <div class="wrap footer-grid">
    <div class="footer-brand"><a href="{self.u('/')}" aria-label="narb, home">{self.wordmark(on_light=False)}</a></div>
    <nav class="footer-nav" aria-label="Footer"><ul>{links}</ul></nav>
    <div class="footer-contact">
      <h2 class="footer-title">{esc(C.CONTACT['title'])}</h2>
      <div class="footer-cols">
        <div><h3>Address</h3><p class="footer-address">{address}</p></div>
        <div><h3>Contact</h3><p><a href="mailto:{C.EMAIL}">{C.EMAIL}</a><br><a href="{C.LINKEDIN}">LinkedIn</a></p></div>
      </div>
    </div>
  </div>
  <div class="footer-bottom">
    <p class="clock" data-clock="{esc(C.CLOCK['timezone'])}" hidden>{esc(C.CLOCK['city'])} <time></time></p>
    <p class="copyright">©{date.today().year} narb All Rights Reserved</p>
  </div>
</footer>'''

    # ---- home page
    def pill(self, label, href, variant=''):
        return (f'<a class="pill{(" " + variant) if variant else ""}" href="{esc(self.u(href))}">'
                f'<span>{esc(label)}</span><span class="pill-arrow">{ICON_ARROW_UP}</span></a>')

    def home(self):
        H, I = C.HERO, C.INTRO
        logos = ''
        for i, L in enumerate(C.LOGOS):
            w, h = image_size(L['file'])
            logos += (f'<li data-reveal style="--d:{60 * i}ms"><a href="{esc(L["href"])}"><img src="{self.media(L["file"])}" '
                      f'alt="{esc(L["name"])}" width="{L["width"]}" height="{round(L["width"] * h / w)}" loading="lazy" '
                      f'decoding="async"></a></li>')
        paras = ''.join(f'<p data-reveal style="--d:{80 * i}ms">{esc(p)}</p>' for i, p in enumerate(I['paragraphs']))
        stats = ''.join(f'<li data-reveal style="--d:{90 * i}ms"><span class="stat-num"><span class="count" aria-hidden="true">'
                        f'{esc(n)}</span><span class="sr">{esc(n)}</span></span><span class="stat-label">{esc(t)}</span></li>'
                        for i, (n, t) in enumerate(I['stats']))
        platforms = ''
        for i, P in enumerate(C.PLATFORMS):
            w, h = image_size(P['icon'])
            iw = P['icon_width']
            icon = (f'<img src="{self.media(P["icon"])}" alt="" width="{iw}" height="{round(iw * h / w)}" '
                    f'style="width:{iw}px" loading="lazy" decoding="async">')
            platforms += f'''<li data-reveal style="--d:{80 * (i % 3)}ms"><a class="platform dots sh-tile" href="{esc(self.u(P['href']))}">
  <span class="platform-head"><span class="platform-name">{esc(P['name'])}™</span>{ICON_ARROW_RIGHT}</span>
  <span class="platform-art">{icon}</span>
  <span class="sh-foot"><span class="sh-text">{esc(P['text'])}</span><span class="sh-status">{esc(P['status'])}</span></span>
</a></li>'''
        news = ''
        for i, N in enumerate(C.NEWS):
            w, h = image_size(N['image'])
            lead = ' sh-feature' if i == 0 else ' sh-second' if i == 1 else ''
            news += f'''<li class="news-card{lead}" data-reveal style="--d:{60 * (i % 4)}ms">
  <img src="{self.media(N['image'])}" alt="{esc(N['alt'])}" width="{w}" height="{h}" loading="lazy" decoding="async">
  <div class="news-body">
    <p class="news-date">{esc(N['date'])}</p>
    <h3><a href="{esc(N['href'])}">{esc(N['title'])}</a></h3>
    <p>{esc(N['text'])}</p>
    <p class="news-link" aria-hidden="true">{esc(N['link'])} {ICON_ARROW_UP}</p>
  </div>
</li>'''
        P, NI = C.PLATFORMS_INTRO, C.NEWS_INTRO
        N0 = C.NEWS[0]
        lw, lh = image_size(N0['image'])
        latest = f'''<a class="glass dots latest" href="#news">
  <img src="{self.media(N0['image'])}" alt="" width="{lw}" height="{lh}">
  <span class="latest-body"><span class="latest-kicker">Latest · {esc(N0['date'])}</span><span class="latest-title">{esc(N0['title'])}</span></span>
  {ICON_ARROW_UP}
</a>'''
        # The video starts by itself as the page opens, as on the original site. Visitors who asked
        # their device for less motion get the still first frame; the round button pauses it for anyone.
        hold_still = ("<script>(function(v){if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)"
                      "{v.removeAttribute('autoplay');v.autoplay=false;v.pause();}})(document.currentScript.previousElementSibling)</script>")
        body = f'''<section class="hero" aria-labelledby="hero-title">
  <video class="hero-video" autoplay muted loop playsinline preload="auto" disablepictureinpicture disableremoteplayback poster="{self.media('media/hero-poster.webp')}" aria-hidden="true">
    <source src="{self.media('media/hero.mp4')}" type="video/mp4">
  </video>
  {hold_still}
  <div class="hero-shade"></div>
  <div class="wrap hero-inner">
    {split_heading('h1', H['title'], 'id="hero-title" class="split hero-title"')}
    <div class="hero-row">
      <div class="hero-actions" data-hero style="--d:.95s">{latest}</div>
    </div>
  </div>
  <div class="hero-side" data-hero style="--d:1.05s">
    <a class="hero-social" href="{C.LINKEDIN}" aria-label="narb on LinkedIn">{ICON_LINKEDIN}</a>
    <button class="motion-toggle" type="button" hidden aria-label="Pause background video" data-pause="Pause background video" data-play="Play background video">
      <span class="when-playing">{ICON_PAUSE}</span><span class="when-paused">{ICON_PLAY}</span>
    </button>
  </div>
</section>
<section class="logos" aria-label="Programs and partners">
  <div class="logos-line"><ul class="wrap logo-row">{logos}</ul></div>
</section>
<section class="intro" id="about" aria-labelledby="intro-title">
  <div class="wrap"><div class="intro-inner">
    <p class="label" data-reveal>{esc(I['label'])}</p>
    <h2 id="intro-title" data-reveal style="--d:80ms">{esc(I['title'])}</h2>
    <div class="intro-copy">{paras}</div>
    <div class="intro-action" data-reveal style="--d:120ms">{self.pill(*I['button'])}</div>
    <ul class="stats">{stats}</ul>
  </div></div>
</section>
<section class="platforms" id="platforms" aria-labelledby="platforms-title">
  <div class="wrap">
    <div class="row-head">
      <div><p class="label on-dark" data-reveal>{esc(P['label'])}</p>
      {split_heading('h2', P['title'], 'id="platforms-title" class="split"')}</div>
      <p class="lede" data-reveal style="--d:200ms">{esc(P['text'])}</p>
    </div>
    <ul class="sh-grid">{platforms}</ul>
  </div>
</section>
<section class="news" id="news" aria-labelledby="news-title">
  <div class="wrap">
    <p class="label" data-reveal>{esc(NI['label'])}</p>
    <h2 id="news-title" data-reveal style="--d:80ms">{esc(NI['title'])}</h2>
    <ul class="news-grid">{news}</ul>
  </div>
</section>'''
        org = {
            '@context': 'https://schema.org', '@type': 'Organization', 'name': 'narb', 'legalName': C.COMPANY,
            'url': SITE + '/', 'logo': SITE + '/media/apple-touch-icon.png', 'email': C.EMAIL,
            'address': {'@type': 'PostalAddress', 'streetAddress': C.ADDRESS[0], 'addressLocality': 'Lewes',
                        'addressRegion': 'DE', 'postalCode': '19958', 'addressCountry': 'US'},
            'sameAs': [C.LINKEDIN],
        }
        poster = f'<link rel="preload" href="{self.media("media/hero-poster.webp")}" as="image" fetchpriority="high">\n'
        self.write_page('/', self.page('/', C.HOME_META['title'], C.HOME_META['description'], body,
                                       jsonld=org, extra_head=poster))

    # ---- disclaimer
    def disclaimer(self):
        D = C.DISCLAIMER
        sections = ''
        for heading, text in D['sections']:
            sections += (f'<h2>{esc(heading)}</h2>' if heading else '') + f'<p>{esc(text)}</p>\n'
        body = f'''<article class="doc wrap">
  <p class="label">{esc(D['eyebrow'])}</p>
  <h1>{esc(D['title'])}</h1>
  <p class="doc-updated">{esc(D['updated'])}</p>
  {sections}
</article>'''
        M = C.DISCLAIMER_META
        self.write_page('/disclaimer', self.page('/disclaimer', M['title'], M['description'], body))

    def not_found(self):
        body = f'''<div class="doc wrap not-found">
  <p class="label">404</p>
  <h1>We couldn’t find that page.</h1>
  <p>It may have moved when narb.cc left Framer. Try one of these instead:</p>
  <ul class="link-list">
    <li><a href="{self.u('/')}">narb home</a></li>
    <li><a href="{self.u('/#platforms')}">Our platforms</a></li>
    <li><a href="{self.u('/surety')}">Surety case files</a></li>
    <li><a href="https://trynexus.cc/">Nexus at trynexus.cc</a></li>
    <li><a href="mailto:{C.EMAIL}">Email {C.EMAIL}</a></li>
  </ul>
</div>
<div class="surety-fallback" hidden></div>'''
        # Surety addresses that were not built as pages (a new case, a mistyped slug) still open
        # the Surety app, which shows the right page or its own "not found" view.
        script = f'''<script>
(function () {{
  var base = {json.dumps(self.bp)};
  if (location.pathname.indexOf(base + '/surety/') !== 0) return;
  document.documentElement.className += ' surety-mode';
  document.addEventListener('DOMContentLoaded', function () {{
    var box = document.querySelector('.surety-fallback');
    box.hidden = false;
    box.innerHTML = {json.dumps(self.surety_frame())};
    {self.surety_sync_js()}
  }});
}})();
</script>
'''
        self.write('404.html', self.page('/404', 'Page not found | narb', 'This page could not be found on narb.cc.',
                                         body, noindex=True, canonical=SITE + '/', extra_head=script))

    # ---- redirects for pages that moved to other sites
    def redirects(self):
        for path, target in C.REDIRECTS.items():
            host = re.sub(r'^https?://', '', target).split('/')[0]
            text = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>This page moved to {esc(host)}</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{esc(target)}">
<meta http-equiv="refresh" content="0; url={esc(target)}">
<script>location.replace({json.dumps(target)});</script>
<style>body{{font:16px/1.5 system-ui,sans-serif;margin:3rem 1.5rem;color:#1e1e1f}}a{{color:#0b5f73}}</style>
</head>
<body>
<p>This page moved to <a href="{esc(target)}">{esc(host)}</a>.</p>
</body>
</html>
'''
            self.write_page(path, text, sitemap=False)

    # ---- Surety
    def surety_frame(self):
        return (f'<iframe id="surety" title="Surety case files" src="{self.u("/surety/app.html")}" '
                f'allow="clipboard-write"></iframe>')

    def surety_sync_js(self):
        """Keeps the address bar, the tab title and the back button in step with the app."""
        return '''var frame = document.getElementById('surety');
    var ok = /^[a-z0-9-]+(?:\\/[a-z0-9-]+)?$/;
    function current() {
      var p = location.pathname, i = p.indexOf('/surety');
      var r = i < 0 ? '' : p.slice(i + 7).replace(/^\\/+|\\/+$/g, '').replace(/\\.html$/, '').replace(/(^|\\/)index$/, '');
      return r || 'shop';
    }
    window.addEventListener('message', function (e) {
      if (e.source !== frame.contentWindow || e.origin !== location.origin || !e.data || !e.data.surety) return;
      if (e.data.type === 'route' && ok.test(e.data.route)) {
        var path = BASE + (e.data.route === 'shop' ? '/surety' : '/surety/' + e.data.route);
        if (location.pathname !== path) history.pushState({}, '', path);
      }
      if (e.data.title) document.title = e.data.title;
    });
    window.addEventListener('popstate', function () {
      var w = frame.contentWindow, r = current();
      if (typeof w.navigateSurety === 'function') {
        w.navigateSurety(r, false);
        document.title = frame.contentDocument.title;
      } else {
        w.postMessage({ surety: true, type: 'navigate', route: r }, location.origin);
      }
    });'''.replace('BASE', json.dumps(self.bp))

    def surety_app(self):
        s = read('surety/app-original.html')

        def swap(old, new, count=1):
            nonlocal s
            found = s.count(old)
            if found != count:
                raise SystemExit(f'Surety patch: expected {count} of {old[:60]!r}, found {found}')
            s = s.replace(old, new)

        # The app reads its page from the address of the page that embeds it.
        swap('<!--SURETY_INITIAL_ROUTE-->',
             "<script>(function(){try{var p=parent.location.pathname,i=p.indexOf('/surety');"
             "window.__suretyBase=i>0?p.slice(0,i):'';"
             "var r=i<0?'':p.slice(i+7).replace(/^\\/+|\\/+$/g,'').replace(/\\.html$/,'').replace(/(^|\\/)index$/,'');"
             "if(r==='app')r='';window.__suretyInitialRoute=r||'shop';}catch(e){}})();</script>")
        swap("const routePath=r=>'/surety'+(r==='shop'?'':'/'+r);",
             "const routePath=r=>(window.__suretyBase||'')+'/surety'+(r==='shop'?'':'/'+r);")
        swap("parent.location.origin+'/surety/guide/'",
             "parent.location.origin+(window.__suretyBase||'')+'/surety/guide/'")
        # Photographs are served from narb.cc now, not from Framer.
        swap('https://framerusercontent.com/images/', 'img/', count=s.count('https://framerusercontent.com/images/'))
        if 'framerusercontent.com' in s:
            raise SystemExit('Surety patch: a Framer address is left in the app')
        # The privacy page described Framer hosting.
        swap('The signup page is embedded in this Framer site.', 'The signup page is embedded in this site.')
        swap('Framer hosts this website and its assets. The published site sends page-analytics requests to Framer.',
             'GitHub Pages hosts this website and its assets. GitHub processes technical request data, such as IP '
             'addresses, to deliver and protect the site; the site itself runs no analytics.')
        swap('<a href="https://www.framer.com/legal/privacy-statement/" target="_blank" rel="noopener">Framer privacy statement ↗</a>',
             '<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" '
             'target="_blank" rel="noopener">GitHub privacy statement ↗</a>')
        # The waitlist view lost its heading when the signup form replaced it.
        swap("wlDoc.innerHTML='<iframe title=\"Join the Surety waitlist\"",
             "wlDoc.innerHTML='<h1>Waitlist</h1><iframe title=\"Join the Surety waitlist\"")
        # Search engines index the Surety pages, not the bare app they embed.
        swap('<head>\n<title>', '<head>\n<meta name="robots" content="noindex, indexifembedded">\n<title>')
        self.write('surety/app.html', s)
        shutil.copytree(os.path.join(ROOT, 'surety/img'), os.path.join(self.out, 'surety/img'))

    def surety_pages(self):
        meta = json.load(open(os.path.join(ROOT, 'data/pages-meta.json'), encoding='utf-8'))
        imgs = set(os.listdir(os.path.join(ROOT, 'surety/img')))
        S = C.SURETY
        frame = self.surety_frame()
        sync = self.surety_sync_js()
        routes = sorted(p for p in meta if p == '/surety' or p.startswith('/surety/'))
        for path in routes:
            m = meta[path]
            title, description = m.get('title') or S['default_title'], m.get('description') or S['default_description']
            canonical = SITE + path
            if path == '/surety/shop':  # the same page as /surety
                title, canonical = S['default_title'], SITE + '/surety'
            f = (m.get('og_image') or '').split('?')[0].split('/')[-1]
            og = f'{self.origin}/surety/img/{f}' if f in imgs else f'{self.origin}/media/og/surety.png'
            head = self.head(path, title, description, og_image=og, canonical=canonical,
                             extra=f'<meta name="theme-color" content="{S["theme_color"]}">\n')
            text = f'''<!doctype html>
<html lang="en">
<head>
{head}<style>html,body{{margin:0;height:100%;background:#fff}}#surety{{position:fixed;inset:0;width:100%;height:100%;border:0;display:block}}</style>
</head>
<body>
{frame}
<noscript><p style="font:16px/1.5 system-ui,sans-serif;margin:2rem">Surety needs JavaScript. <a href="{self.u('/')}">Back to narb</a></p></noscript>
<script>
(function () {{
    {sync}
}})();
</script>
</body>
</html>
'''
            self.write_page(path, text, sitemap=(path != '/surety/shop'))

    # ---- everything
    def build(self):
        if os.path.isdir(self.out):
            shutil.rmtree(self.out)
        os.makedirs(self.out)
        shutil.copytree(os.path.join(ROOT, 'static'), os.path.join(self.out, 'assets'))
        shutil.copytree(os.path.join(ROOT, 'media'), os.path.join(self.out, 'media'))
        shutil.copy(os.path.join(ROOT, 'media/favicon.ico'), os.path.join(self.out, 'favicon.ico'))
        self.write('.nojekyll', '')
        self.home()
        self.disclaimer()
        self.surety_app()
        self.surety_pages()
        self.redirects()
        self.not_found()
        self.fix_folder_pages()
        today = date.today().isoformat()
        urls = ''.join(f'<url><loc>{SITE}{"" if p == "/" else p}{"/" if p == "/" else ""}</loc><lastmod>{today}</lastmod></url>\n'
                       for p in self.pages)
        self.write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n'
                                  f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
        if not self.preview:
            self.write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
            self.write('CNAME', 'narb.cc\n')
        print(f'Built {len(self.pages)} pages and {len(C.REDIRECTS)} redirects into {os.path.relpath(self.out, ROOT)}/ for {self.origin}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--base', default='', help='path the site is served under, for example /narb-site')
    ap.add_argument('--host', default='narb.cc', help='host the site is served from')
    ap.add_argument('--out', default='docs', help='output folder')
    a = ap.parse_args()
    Site(a.base, a.host, a.out).build()
