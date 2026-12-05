// Tells the page this script arrived, so the entrance animations may run.
// (If it never arrives, a line in the page head shows everything after three seconds.)
window.narbReady = true;

(function () {
  var root = document.documentElement;
  var calm = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
  var animated = root.classList.contains('js');

  // ---- Hero video. It starts by itself as the page opens. Phones in Low Power Mode
  // refuse that, so it then starts on the first tap instead. The round button pauses it.
  var video = document.querySelector('.hero-video');
  var toggle = document.querySelector('.motion-toggle');
  if (video) {
    var wantPlay = !calm.matches;
    var chose = false;
    var waiting = false;

    var onGesture = function (e) {
      if (toggle && toggle.contains(e.target)) return;
      stopWaiting();
      if (wantPlay && video.paused) play();
    };
    var stopWaiting = function () {
      waiting = false;
      ['touchend', 'click', 'keydown'].forEach(function (t) { window.removeEventListener(t, onGesture, true); });
    };
    var waitForGesture = function () {
      if (waiting) return;
      waiting = true;
      ['touchend', 'click', 'keydown'].forEach(function (t) { window.addEventListener(t, onGesture, true); });
    };
    var play = function () {
      var p = video.play();
      if (p && p.catch) p.catch(waitForGesture);
    };
    var show = function () {
      if (!toggle) return;
      var paused = video.paused;
      toggle.setAttribute('aria-pressed', paused ? 'true' : 'false');
      toggle.setAttribute('aria-label', paused ? toggle.dataset.play : toggle.dataset.pause);
    };

    if (toggle) {
      toggle.hidden = false;
      toggle.addEventListener('click', function () {
        chose = true;
        wantPlay = video.paused;
        if (wantPlay) play(); else video.pause();
      });
    }
    video.addEventListener('play', show);
    video.addEventListener('pause', show);
    if (calm.addEventListener) {
      calm.addEventListener('change', function () {
        if (calm.matches) { wantPlay = false; video.pause(); }
        else if (!chose) { wantPlay = true; play(); }
      });
    }
    if (wantPlay && video.paused) play();
    show();
  }

  // ---- Numbers count up to their value the first time they come into view.
  var countUp = function (el, delay) {
    var final = el.textContent;
    var m = final.match(/^(\D*)(\d[\d,]*(?:\.\d+)?)(.*)$/);
    if (!m) return;
    var target = parseFloat(m[2].replace(/,/g, ''));
    var places = (m[2].split('.')[1] || '').length;
    if (!places && target < 10 && m[3]) places = 1;      // "1M+" counts 0.1M+, 0.2M+ ... then settles on 1M+
    var grouped = m[2].indexOf(',') > -1;
    var fmt = function (n) {
      return n.toLocaleString('en-US', { minimumFractionDigits: places, maximumFractionDigits: places, useGrouping: grouped });
    };
    el.textContent = m[1] + fmt(0) + m[3];
    setTimeout(function () {
      var start = null;
      var step = function (now) {
        if (start === null) start = now;
        var t = Math.min(1, (now - start) / 1400);
        var eased = 1 - Math.pow(1 - t, 3);
        el.textContent = t < 1 ? m[1] + fmt(target * eased) + m[3] : final;
        if (t < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    }, delay);
  };

  // ---- Sections ease in, and headings spell themselves in, as they scroll into view.
  var targets = Array.prototype.slice.call(document.querySelectorAll('[data-reveal], .split:not(.hero-title)'));
  var reveal = function (el, withCount) {
    el.classList.add('is-in');
    var n = el.querySelector('.count');
    if (n && withCount) countUp(n, 150 + (parseFloat(getComputedStyle(el).getPropertyValue('--d')) || 0));
  };
  if (!animated || calm.matches || !('IntersectionObserver' in window)) {
    targets.forEach(function (el) { reveal(el, false); });
  } else {
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        seen.unobserve(entry.target);
        reveal(entry.target, true);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    targets.forEach(function (el) { seen.observe(el); });
  }

  // ---- A soft light follows the pointer across each platform tile.
  if (window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    Array.prototype.forEach.call(document.querySelectorAll('.platform'), function (tile) {
      tile.addEventListener('pointermove', function (e) {
        var r = tile.getBoundingClientRect();
        tile.style.setProperty('--mx', (e.clientX - r.left).toFixed(0) + 'px');
        tile.style.setProperty('--my', (e.clientY - r.top).toFixed(0) + 'px');
      });
    });
  }

  // ---- The live clock in the footer, as on the original site.
  var clock = document.querySelector('[data-clock]');
  if (clock && window.Intl) {
    var out = clock.querySelector('time');
    try {
      var time = new Intl.DateTimeFormat('en-GB', {
        timeZone: clock.getAttribute('data-clock'), hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: false
      });
      var tick = function () {
        out.textContent = time.format(new Date());
        setTimeout(tick, 1000 - (Date.now() % 1000) + 5);
      };
      tick();
      clock.hidden = false;
    } catch (e) { /* an unknown time zone: leave the clock hidden */ }
  }
})();
