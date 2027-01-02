/*!
 * Swipe hint for every video on the site.
 * In the last N seconds of any <video>, an overlay appears: a box with a play icon, a hand that
 * flicks up, and the text "החלק/החליקי למעלה לסרטון הבא". A swipe up (or mouse wheel down) on the
 * video goes to the next video.
 *
 * Install: put this file on the site and add before </body>:
 *   <script src="/swipe-hint.js" defer></script>
 * Or paste the whole file inside <script>...</script> in the site's "custom code / footer".
 *
 * Options (optional, set BEFORE the script):
 *   <script>window.SwipeHintConfig = { seconds: 5, text: "...", next: function (video) {...} };</script>
 * Opt-out for one video: <video data-no-swipe-hint ...>. Videos with the `loop` attribute
 * (background videos) are skipped automatically.
 */
(function () {
  if (window.__swipeHintLoaded) return;
  window.__swipeHintLoaded = true;

  var cfg = window.SwipeHintConfig || {};
  var SECONDS = cfg.seconds || 5;
  var TEXT = cfg.text || 'החלק/החליקי למעלה לסרטון הבא';
  var MIN_SIZE = cfg.minSize || 200;   // ignore tiny videos (thumbnails, icons)

  var CSS = '\
.sh-host{position:relative}\
.sh{position:absolute;inset:0;z-index:2147483000;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1vh;background:rgba(0,0,0,.35);opacity:0;pointer-events:none;transition:opacity .4s ease;-webkit-user-select:none;user-select:none;direction:rtl;font-family:Heebo,Assistant,Arial,sans-serif}\
.sh.sh-on{opacity:1;pointer-events:auto}\
.sh-stage{position:relative;width:min(64%,320px);aspect-ratio:2/1.45}\
.sh-frame{position:absolute;left:0;right:0;top:6%;height:56%;border:4px solid rgba(255,255,255,.78);border-radius:22px;background:rgba(255,255,255,.26);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);overflow:hidden}\
.sh-track{position:absolute;inset:0;animation:sh-feed 2.6s ease-in-out infinite}\
.sh-slot{height:100%;display:flex;align-items:center;justify-content:center}\
.sh-slot svg{width:20%;height:auto;margin-right:14%}\
.sh-hand{position:absolute;width:34%;left:57%;top:-6%;transform-origin:62% 80%;filter:drop-shadow(0 6px 12px rgba(0,0,0,.35));animation:sh-flick 2.6s cubic-bezier(.4,0,.2,1) infinite}\
.sh-text{color:#fff;font-weight:800;font-size:clamp(16px,4.5vmin,34px);text-align:center;padding:0 16px;text-shadow:0 2px 12px rgba(0,0,0,.65)}\
.sh:not(.sh-on) .sh-track,.sh:not(.sh-on) .sh-hand{animation-play-state:paused}\
@keyframes sh-feed{0%,23%{transform:translateY(0)}37%,99%{transform:translateY(-100%)}100%{transform:translateY(0)}}\
@keyframes sh-flick{0%,23%{transform:rotate(-112deg)}37%{transform:rotate(-12deg) translate(0,-10%)}77%{transform:rotate(-4deg) translate(0,-12%)}100%{transform:rotate(-112deg)}}';

  var PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.2c0-1 1.1-1.6 2-1.1l11 7.1c.8.5.8 1.7 0 2.2L9 19.6c-.9.6-2-.1-2-1.1z" fill="#fff"/></svg>';
  var HAND = '<svg class="sh-hand" viewBox="0 0 124 160" aria-hidden="true">' +
    '<path fill="#fff" d="M38 22 A12 12 0 0 1 62 22 L62 62 C62 52 86 52 86 64 L86 68 C86 58 106 59 106 71 L106 78 ' +
    'C106 70 120 72 120 84 L120 112 C120 136 104 154 80 154 L60 154 C46 154 38 147 32 137 L10 104 C4 95 14 84 24 91 L38 102 Z"/>' +
    '<path d="M62 68 V80 M86 72 V82 M106 82 V90" stroke="#d6d6d6" stroke-width="2" stroke-linecap="round" fill="none"/></svg>';

  function addStyle() {
    var st = document.createElement('style');
    st.textContent = CSS;
    document.head.appendChild(st);
  }

  function allVideos() {
    return Array.prototype.filter.call(document.querySelectorAll('video'), eligible);
  }

  function eligible(v) {
    return !v.hasAttribute('data-no-swipe-hint') && !v.loop;
  }

  // default "next": scroll to the next video on the page and play it
  function goNext(video) {
    if (typeof cfg.next === 'function') return cfg.next(video);
    var list = allVideos();
    var i = list.indexOf(video);
    var nxt = list[i + 1];
    if (!nxt) return;
    nxt.scrollIntoView({ behavior: 'smooth', block: 'center' });
    try { video.pause(); nxt.play(); } catch (e) {}
  }

  function attach(video) {
    if (video.__sh || !eligible(video)) return;
    video.__sh = true;

    var host = video.parentElement;
    if (!host) return;
    if (getComputedStyle(host).position === 'static') host.classList.add('sh-host');

    var hint = document.createElement('div');
    hint.className = 'sh';
    hint.setAttribute('role', 'button');
    hint.setAttribute('aria-label', TEXT);
    hint.innerHTML = '<div class="sh-stage"><div class="sh-frame"><div class="sh-track">' +
      '<div class="sh-slot">' + PLAY + '</div><div class="sh-slot">' + PLAY + '</div></div></div>' +
      HAND + '</div><div class="sh-text"></div>';
    hint.querySelector('.sh-text').textContent = TEXT;
    host.appendChild(hint);

    function update() {
      var big = video.clientWidth >= MIN_SIZE || video.clientHeight >= MIN_SIZE;
      var d = video.duration;
      var show = big && d && isFinite(d) && d > SECONDS && (d - video.currentTime <= SECONDS || video.ended);
      hint.classList.toggle('sh-on', !!show);
    }
    ['timeupdate', 'ended', 'seeked', 'loadedmetadata', 'play'].forEach(function (ev) {
      video.addEventListener(ev, update);
    });

    function next() { hint.classList.remove('sh-on'); goNext(video); }

    var startY = null;
    host.addEventListener('touchstart', function (e) { startY = e.touches[0].clientY; }, { passive: true });
    host.addEventListener('touchend', function (e) {
      if (startY === null) return;
      var dy = startY - e.changedTouches[0].clientY;
      startY = null;
      if (dy > 60 && hint.classList.contains('sh-on')) next();
    });
    hint.addEventListener('wheel', function (e) { if (e.deltaY > 30) next(); }, { passive: true });
    hint.addEventListener('click', next);
  }

  function scan() { Array.prototype.forEach.call(document.querySelectorAll('video'), attach); }

  function start() {
    addStyle();
    scan();
    // videos added later (sliders, feeds, lazy loading)
    new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
