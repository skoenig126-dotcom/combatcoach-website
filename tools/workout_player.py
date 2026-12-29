"""Workout-Player zum Mitmachen (Runden, Themen, Ansage per Sprachausgabe). Genutzt von gen_workouts_dec29.py.
Alle Texte und Zeiten kommen als Daten herein; keine Drittanbieter, kein Tracking."""
import json

CSS = """    .wo{border:1px solid var(--border-2);border-radius:26px;background:var(--glass-2);padding:clamp(1.1rem,3.5vw,2rem);margin:0 0 2.2rem;text-align:center}
    .wo__opts{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:center;margin-bottom:.6rem}
    .wo__opts button{font-family:var(--font);font-size:.8rem;color:var(--cream-dim);background:transparent;border:1px solid var(--border-2);border-radius:999px;padding:.6rem 1rem;cursor:pointer}
    .wo__opts button[aria-pressed=true]{color:var(--cream);border-color:var(--red);background:rgba(228,43,36,.16)}
    .wo__opts button:disabled{opacity:.45;cursor:default}
    .wo__phase{margin:1.1rem 0 0;color:var(--cream);font-size:.95rem;font-weight:600;min-height:3.4em;display:flex;align-items:center;justify-content:center}
    .wo__clock{font-size:clamp(3.2rem,16vw,6rem);font-weight:700;line-height:1;font-variant-numeric:tabular-nums;color:var(--cream)}
    .wo.is-rest .wo__clock{color:var(--cream-dim)}
    .wo__call{min-height:3.2em;display:flex;align-items:center;justify-content:center;margin:.7rem 0 .2rem;font-size:clamp(1.05rem,4.4vw,1.7rem);line-height:1.35;font-weight:700;color:var(--red)}
    .wo__bar{height:6px;border-radius:6px;background:var(--border);overflow:hidden;margin:.6rem 0 .5rem}
    .wo__bar i{display:block;height:100%;width:0;background:var(--red)}
    .wo__left{font-size:.78rem;color:var(--cream-dim);margin:0}
    .wo__ctl{display:flex;flex-wrap:wrap;gap:.6rem;justify-content:center;margin-top:1.1rem}
    .wo__ctl button{font-family:var(--font);font-weight:600;font-size:.8rem;letter-spacing:.06em;border-radius:999px;padding:.85rem 1.4rem;cursor:pointer;border:1px solid var(--border-2);background:transparent;color:var(--cream-dim)}
    .wo__ctl .wo__go{background:var(--red);border-color:var(--red);color:var(--cream);min-width:9.5rem}
    .wo__note{font-size:.76rem;color:var(--cream-dim);margin:1rem 0 0}
    .wo__done{margin:1rem 0 0}
    .wo button:focus-visible{outline:2px solid var(--cream);outline-offset:2px}
"""

T = {
    "de": dict(len="Dauer", lvl="Level", min="Min", l1="Anfänger", l2="Fortgeschritten", go="Start", pause="Pause", resume="Weiter",
               skip="Überspringen", reset="Von vorn", von="Stimme: an", voff="Stimme: aus", prep="Mach dich bereit", rest="Pause", next="Danach",
               round="Runde", left="noch {t} von {g}", total="{t} insgesamt", ready="{m} Minuten, {n} Runden. Bereit, wenn du es bist.",
               done="Geschafft! Gutes Training.", cta="Neue Kombinationen für jede Runde: Combat Coach im App Store",
               note="Ton an! Die Stimme kommt von deinem Gerät. Lass die Seite im Vordergrund, damit Zeit und Ansagen weiterlaufen.",
               nospeech="Dein Browser hat keine Sprachausgabe. Die Ansagen erscheinen auf dem Bildschirm.", label="Workout-Player"),
    "en": dict(len="Length", lvl="Level", min="min", l1="Beginner", l2="Advanced", go="Start", pause="Pause", resume="Resume",
               skip="Skip", reset="Start over", von="Voice: on", voff="Voice: off", prep="Get ready", rest="Rest", next="Up next",
               round="Round", left="{t} left of {g}", total="{t} in total", ready="{m} minutes, {n} rounds. Ready when you are.",
               done="Done! Good work.", cta="Fresh combinations every round: Combat Coach on the App Store",
               note="Sound on! The voice comes from your device. Keep this page in the foreground so the clock and callouts keep running.",
               nospeech="Your browser has no speech output. Callouts appear on screen instead.", label="Workout player"),
}


def check(cfg):
    """Rechnet nach, ob jede Laenge wirklich aufgeht."""
    for m, p in cfg["plans"].items():
        n = p["rounds"]
        total = p["warm"] + n * p["work"] + (n - 1) * p["rest"] + p["cool"]
        assert total == int(m) * 60, (m, total)
        assert n <= len(cfg["rounds"])


def html(lang, app_url):
    t = T[lang]
    return f"""      <section class="wo" id="workout" aria-label="{t['label']}">
        <div class="wo__opts" id="wo-len" role="group" aria-label="{t['len']}"></div>
        <div class="wo__opts" id="wo-lvl" role="group" aria-label="{t['lvl']}"></div>
        <p class="wo__phase" id="wo-phase" aria-live="polite"></p>
        <div class="wo__clock" id="wo-clock" role="timer">0:00</div>
        <div class="wo__call" id="wo-call"></div>
        <div class="wo__bar" aria-hidden="true"><i id="wo-bar"></i></div>
        <p class="wo__left" id="wo-left"></p>
        <div class="wo__ctl">
          <button type="button" class="wo__go" id="wo-go">{t['go']}</button>
          <button type="button" id="wo-skip" hidden>{t['skip']}</button>
          <button type="button" id="wo-reset" hidden>{t['reset']}</button>
          <button type="button" id="wo-voice" aria-pressed="true">{t['von']}</button>
        </div>
        <p class="wo__done" id="wo-done" hidden><a href="{app_url}" target="_blank" rel="noopener">{t['cta']}</a></p>
        <p class="wo__note" id="wo-note">{t['note']}</p>
      </section>
"""


JS = """  <script>
  (function () {
    var C = __CFG__, T = __T__, LANG = '__LANG__';
    var $ = function (id) { return document.getElementById('wo-' + id); };
    var box = document.getElementById('workout');
    var len = C.start, lvl = 0, segs = [], idx = -1, endsAt = 0, remain = 0, nextCue = 0, cueNo = 0, last = '', lastTick = 0;
    var state = 'idle', voice = true, timer = null, ac = null, wake = null;
    var canSpeak = 'speechSynthesis' in window;
    if (!canSpeak) $('note').textContent = T.nospeech;

    function audio() {
      if (!ac) { var A = window.AudioContext || window.webkitAudioContext; if (A) ac = new A(); }
      if (ac && ac.state === 'suspended') ac.resume();
    }
    function tone(f, at, dur, vol, type) {
      if (!ac) return;
      var o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime + at;
      o.type = type; o.frequency.value = f;
      g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(vol, t + 0.01);
      g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
      o.connect(g); g.connect(ac.destination); o.start(t); o.stop(t + dur + 0.1);
    }
    function bell(n) { for (var i = 0; i < n; i++) [784, 1174, 1568].forEach(function (f, k) { tone(f, i * 0.42, 1.1, 0.32 / (k + 1), 'sine'); }); }
    function hush() { if (canSpeak) window.speechSynthesis.cancel(); }
    function say(text) {
      if (!voice || !canSpeak) return;
      try {
        hush();
        var u = new SpeechSynthesisUtterance(text.replace(/ – /g, ', '));
        u.lang = LANG === 'de' ? 'de-DE' : 'en-US';
        window.speechSynthesis.speak(u);
      } catch (e) {}
    }
    function awake(on) {
      try {
        if (on && 'wakeLock' in navigator && !wake) navigator.wakeLock.request('screen').then(function (w) {
          wake = w; w.addEventListener('release', function () { wake = null; });
        }).catch(function () {});
        else if (!on && wake) { wake.release(); wake = null; }
      } catch (e) {}
    }
    document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible' && state === 'run') awake(true); });

    function fmt(ms) { var s = Math.max(0, Math.ceil(ms / 1000)); return Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); }
    function build() {
      var p = C.plans[len]; segs = [{ k: 'prep', name: T.prep, s: 10 }, { k: 'warm', name: C.warm.name, s: p.warm, cues: C.warm.cues }];
      for (var i = 0; i < p.rounds; i++) {
        var r = C.rounds[i], pool = lvl ? r.b.concat(r.a.slice(-1)) : r.a;
        segs.push({ k: 'round', no: i + 1, name: T.round + ' ' + (i + 1) + ': ' + r.name, s: p.work, pool: pool });
        if (i < p.rounds - 1) segs.push({ k: 'rest', name: T.rest, s: p.rest });
      }
      segs.push({ k: 'cool', name: C.cool.name, s: p.cool, cues: C.cool.cues });
    }
    function sum(from) { var t = 0; for (var i = from; i < segs.length; i++) if (segs[i].k !== 'prep') t += segs[i].s; return t * 1000; }
    function idle() {
      build(); state = 'idle'; idx = -1; clearInterval(timer); hush(); awake(false);
      box.classList.remove('is-rest');
      $('phase').textContent = T.ready.replace('{m}', len).replace('{n}', C.plans[len].rounds);
      $('clock').textContent = fmt(sum(0)); $('call').textContent = ''; $('bar').style.width = '0';
      $('left').textContent = ''; $('go').textContent = T.go; $('go').hidden = false;
      $('skip').hidden = $('reset').hidden = $('done').hidden = true; opts();
    }
    function enter(i) {
      idx = i;
      if (i >= segs.length) return finish();
      var s = segs[i], now = performance.now();
      endsAt = now + s.s * 1000; cueNo = 0; last = ''; lastTick = 0;
      box.classList.toggle('is-rest', s.k === 'rest');
      $('phase').textContent = s.name; $('call').textContent = '';
      if (s.k === 'round') { bell(1); say(s.name); nextCue = now + 4500; }
      else if (s.k === 'rest') { bell(2); $('call').textContent = T.next + ': ' + segs[i + 1].name; say(T.rest + '. ' + T.next + ': ' + segs[i + 1].name); }
      else if (s.k === 'cool') { bell(3); say(s.name); nextCue = now + 3500; }
      else { say(s.name); nextCue = now + 3000; }
    }
    function finish() {
      state = 'done'; clearInterval(timer); awake(false); box.classList.remove('is-rest');
      $('phase').textContent = T.done; $('clock').textContent = '0:00'; $('call').textContent = ''; $('left').textContent = '';
      $('bar').style.width = '100%'; $('go').hidden = $('skip').hidden = true; $('reset').hidden = $('done').hidden = false;
      bell(3); say(T.done); opts();
    }
    function cue(s, now) {
      var c;
      if (s.pool) {
        do { c = s.pool[Math.floor(Math.random() * s.pool.length)]; } while (c === last && s.pool.length > 1);
        nextCue = now + C.every[lvl] * 1000;
      } else {
        if (cueNo >= s.cues.length) { nextCue = Infinity; return; }
        c = s.cues[cueNo++]; nextCue = now + s.s * 1000 / s.cues.length;
      }
      last = c; $('call').textContent = c; say(c);
    }
    function loop() {
      if (state !== 'run') return;
      var now = performance.now(), left = endsAt - now, s = segs[idx];
      if (left <= 0) { enter(idx + 1); if (state !== 'run') return; s = segs[idx]; left = endsAt - performance.now(); }
      $('clock').textContent = fmt(left);
      var all = sum(0), rest = (s.k === 'prep' ? 0 : left) + sum(idx + 1);
      $('left').textContent = T.left.replace('{t}', fmt(rest)).replace('{g}', fmt(all));
      $('bar').style.width = (100 * (1 - rest / all)).toFixed(1) + '%';
      var sec = Math.ceil(left / 1000);
      if (sec <= 3 && sec > 0 && sec !== lastTick) { lastTick = sec; tone(880, 0, 0.12, 0.12, 'square'); }
      if ((s.pool || s.cues) && now >= nextCue && left > 2500) cue(s, now);
    }
    function opts() {
      var busy = state === 'run' || state === 'pause';
      [].forEach.call(box.querySelectorAll('[data-len]'), function (b) { b.setAttribute('aria-pressed', b.dataset.len === String(len)); b.disabled = busy; });
      [].forEach.call(box.querySelectorAll('[data-lvl]'), function (b) { b.setAttribute('aria-pressed', b.dataset.lvl === String(lvl)); b.disabled = busy; });
    }
    function add(host, key, val, text, fn) {
      var b = document.createElement('button'); b.type = 'button'; b.dataset[key] = val; b.textContent = text;
      b.addEventListener('click', function () { fn(); idle(); }); host.appendChild(b);
    }
    Object.keys(C.plans).forEach(function (m) { add($('len'), 'len', m, m + ' ' + T.min, function () { len = m; }); });
    [T.l1, T.l2].forEach(function (n, i) { add($('lvl'), 'lvl', i, n, function () { lvl = i; }); });

    $('go').addEventListener('click', function () {
      audio();
      if (state === 'run') {
        state = 'pause'; remain = performance.now(); clearInterval(timer); hush(); awake(false); $('go').textContent = T.resume; return;
      }
      if (state === 'pause') { var d = performance.now() - remain; endsAt += d; nextCue += d; }
      state = 'run'; $('go').textContent = T.pause; $('skip').hidden = $('reset').hidden = false; opts(); awake(true);
      if (idx < 0) enter(0);
      clearInterval(timer); timer = setInterval(loop, 100); loop();
    });
    $('skip').addEventListener('click', function () {
      if (state === 'pause') $('go').click();
      enter(idx + 1); loop();
    });
    $('reset').addEventListener('click', idle);
    $('voice').addEventListener('click', function () {
      voice = !voice; if (!voice) hush();
      this.textContent = voice ? T.von : T.voff; this.setAttribute('aria-pressed', voice);
    });
    var q = new URLSearchParams(location.search);
    if (C.plans[q.get('min')]) len = q.get('min');
    if (q.get('level') === '2') lvl = 1;
    idle();
  })();
  </script>
"""


def js(lang, cfg):
    check(cfg)
    dump = lambda o: json.dumps(o, ensure_ascii=False)  # noqa: E731
    return JS.replace("__CFG__", dump(cfg)).replace("__T__", dump(T[lang])).replace("__LANG__", lang)
