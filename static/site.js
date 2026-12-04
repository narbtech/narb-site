// The hero video plays only when the visitor has not asked for less motion,
// and the round button beside it pauses or resumes it.
(function () {
  var video = document.querySelector('.hero-video');
  var toggle = document.querySelector('.motion-toggle');
  if (!video || !toggle) return;
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)');
  var userPaused = false;

  function show(paused) {
    toggle.setAttribute('aria-pressed', paused ? 'true' : 'false');
    toggle.setAttribute('aria-label', paused ? toggle.dataset.play : toggle.dataset.pause);
  }
  function play() {
    video.preload = 'auto';
    var p = video.play();
    if (p && p.catch) p.catch(function () { show(true); });
    show(false);
  }
  function pause() { video.pause(); show(true); }

  toggle.hidden = false;
  toggle.addEventListener('click', function () {
    userPaused = !video.paused;
    if (userPaused) pause(); else play();
  });
  calm.addEventListener && calm.addEventListener('change', function () {
    if (calm.matches) pause(); else if (!userPaused) play();
  });
  if (calm.matches) show(true); else play();
})();
