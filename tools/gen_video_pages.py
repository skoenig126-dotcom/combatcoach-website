#!/usr/bin/env python3
"""Test ab 29.12.2026: eigene Video-Seiten (Video = Hauptinhalt), damit Google die Videos indexieren kann.
jab-video.html, cross-video.html (+ en/). Baut auch die Videos und Untertitel:
    python3 tools/gen_video_pages.py --video   (Clips aneinanderhaengen, .vtt schreiben; braucht ffmpeg)
    python3 tools/gen_video_pages.py           (nur Seiten; ueberschreibt sie - Texte hier aendern)
Kapiteltexte und Ueberschriften kommen aus gen_technique_pages.py.
"""
import html
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_technique_pages as g  # noqa: E402

DATE = "2026-12-29"
UPLOAD = "2026-12-29T14:00:00+01:00"

V = [
    dict(key="jab", file="jab-technique", poster="jab-shoulder",
         de=dict(slug="jab-video.html", crumb="Jab-Video", title="Jab-Video: die Technik in 24 Sekunden mit Kapiteln",
                 desc="Jab-Video in 3D: Stand, Schulter, Deckung und Hüfte in 24 Sekunden. Mit Kapiteln zum Anklicken und deutschen Untertiteln, direkt im Browser.",
                 h1='<span class="accent">Jab-Video</span>: die Technik in 24 Sekunden',
                 vdesc="3D-Video zur Jab-Technik in vier Schritten: Stand, Schulter, Deckung und Hüfte. Mit deutschen Untertiteln.",
                 lead="Das 3D-Video zeigt den Jab in vier Schritten. Die weißen Ringe markieren, worauf du achten sollst. Tipp auf ein Kapitel, um direkt dorthin zu springen.",
                 how="Schau dir ein Kapitel an, stell dich vor den Spiegel und schlag zehn langsame Jabs, bei denen du nur auf diesen einen Punkt achtest. Dann kommt das nächste Kapitel. Zum Schluss schlägst du zehn Jabs in normalem Tempo.",
                 more="Typische Fehler, Übungen und Fragen stehen im Ratgeber",
                 cap=["Füße am Boden, Kinn unten", "Schulter rollt nach vorn und oben", "Die hintere Hand bleibt an der Wange", "Kraft kommt aus Fuß, Knie und Hüfte"]),
         en=dict(slug="jab-video.html", crumb="Jab video", title="Jab Video: Technique in 24 Seconds, With Chapters",
                 desc="Jab technique video in 3D: stance, shoulder, guard and hips in 24 seconds. With clickable chapters and captions, right in your browser.",
                 h1='<span class="accent">Jab video</span>: the technique in 24 seconds',
                 vdesc="3D video of the jab technique in four steps: stance, shoulder, guard and hips. With captions.",
                 lead="This 3D video shows the jab in four steps. The white rings mark what to look for. Tap a chapter to jump straight to it.",
                 how="Watch one chapter, stand in front of a mirror and throw ten slow jabs while thinking about that one point only. Then move on to the next chapter. Finish with ten jabs at normal speed.",
                 more="Common mistakes, drills and questions are in the guide",
                 cap=["Feet on the floor, chin down", "Shoulder rolls forward and up", "Rear hand stays at your cheek", "Power comes from foot, knee and hip"])),
    dict(key="cross", file="cross-technique", poster="cross-hips",
         de=dict(slug="cross-video.html", crumb="Cross-Video", title="Cross-Video: die Schlaghand in 23 Sekunden erklärt",
                 desc="Cross-Video in 3D: Fuß, Hüfte, Deckung und Ellbogen in 23 Sekunden. Mit Kapiteln zum Anklicken und deutschen Untertiteln, direkt im Browser.",
                 h1='<span class="accent">Cross-Video</span>: die Technik in 23 Sekunden',
                 vdesc="3D-Video zur Cross-Technik in vier Schritten: Fuß, Hüfte, Deckung und kompakte Haltung. Mit deutschen Untertiteln.",
                 lead="Das 3D-Video zeigt den Cross, die Gerade der hinteren Hand, in vier Schritten. Die weißen Ringe markieren, worauf du achten sollst. Tipp auf ein Kapitel, um direkt dorthin zu springen.",
                 how="Übe zuerst nur die Drehung: Hände an den Wangen, hinteren Fuß und Hüfte zehnmal eindrehen. Dann kommt der Arm dazu, erst langsam. Zum Schluss schlägst du zehnmal Jab und Cross als Eins-Zwei.",
                 more="Typische Fehler, Übungen und Fragen stehen im Ratgeber",
                 cap=["Die Kraft startet im hinteren Fuß", "Hüfte und Schulter drehen durch", "Die Führhand bleibt am Gesicht", "Ellbogen eng, schnell zurück"]),
         en=dict(slug="cross-video.html", crumb="Cross video", title="Cross Punch Video: Technique in 23 Seconds",
                 desc="Cross punch video in 3D: foot, hips, guard and elbows in 23 seconds. With clickable chapters and captions, right in your browser.",
                 h1='<span class="accent">Cross punch video</span>: the technique in 23 seconds',
                 vdesc="3D video of the cross punch in four steps: foot, hips, guard and staying compact. With captions.",
                 lead="This 3D video shows the cross, the straight punch with your rear hand, in four steps. The white rings mark what to look for. Tap a chapter to jump straight to it.",
                 how="Practise the turn first: hands at your cheeks, turn your back foot and hips in ten times. Then add the arm, slowly to begin with. Finish with ten one-twos, a jab followed by a cross.",
                 more="Common mistakes, drills and questions are in the guide",
                 cap=["Power starts in the back foot", "Hips and shoulders turn through", "Lead hand stays at your face", "Elbows in, back fast"])),
]

T = dict(
    de=dict(ch="Kapitel", how="So übst du mit dem Video", other="Weiteres Video", tracks="Deutsch", by="von"),
    en=dict(ch="Chapters", how="How to practise with the video", other="Another video", tracks="English", by="of"),
)

CSS = """    .watch{margin:1.4rem 0 1rem;border:1px solid var(--border-2);border-radius:var(--radius);overflow:hidden;background:#000}
    .watch video{display:block;width:100%;height:auto;aspect-ratio:16/9;background:#000}
    .chapters{list-style:none;padding:0;margin:1rem 0 2rem;display:grid;gap:.6rem}
    .chapters a{display:flex;gap:.9rem;border:1px solid var(--border);border-radius:var(--radius);padding:.8rem 1rem;color:var(--cream-dim);font-size:.88rem;line-height:1.55}
    .chapters a:hover,.chapters a.on{border-color:var(--red);text-decoration:none}
    .chapters time{color:var(--red);font-weight:600;flex:none}.chapters strong{display:block;color:var(--cream)}
"""

JS = """  <script>
  (function () {
    var v = document.getElementById('watch-video'), as = [].slice.call(document.querySelectorAll('.chapters a'));
    function seek(s) { if (v.readyState) v.currentTime = s; else { v.addEventListener('loadedmetadata', function () { v.currentTime = s; }, { once: true }); v.load(); } }
    var t = parseFloat(new URLSearchParams(location.search).get('t'));
    if (t > 0) seek(t);
    as.forEach(function (a) { a.addEventListener('click', function (e) {
      e.preventDefault(); seek(+a.dataset.t); var p = v.play(); if (p && p.catch) p.catch(function () {});
      v.scrollIntoView({ block: 'center' });
    }); });
    v.addEventListener('timeupdate', function () {
      var on = null; as.forEach(function (a) { if (v.currentTime >= +a.dataset.t - 0.05) on = a; });
      as.forEach(function (a) { a.classList.toggle('on', a === on); });
    });
  })();
  </script>
"""


def exact(name):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 str(g.ROOT / "videos" / f"{name}.mp4")], capture_output=True, text=True, check=True).stdout)


def starts(v):
    """Startzeit jedes Kapitels in Sekunden, dazu das Ende."""
    t, out = 0.0, [0.0]
    for step in g.BYKEY[v["key"]]["de"]["steps"]:
        t += exact(step[0])
        out.append(t)
    return out


def whole(v):
    """Kapitelstart als ganze Sekunde (aufgerundet, sonst zeigt der Sprung noch das alte Kapitel)."""
    return [-int(-round(s, 2) // 1) for s in starts(v)]


def build_videos():
    vids = g.ROOT / "videos"
    for v in V:
        with tempfile.TemporaryDirectory() as tmp:
            lst = Path(tmp) / "l.txt"
            lst.write_text("".join(f"file '{vids / (s[0] + '.mp4')}'\n" for s in g.BYKEY[v["key"]]["de"]["steps"]))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
                            "-movflags", "+faststart", str(vids / f"{v['file']}.mp4")], check=True)
        st = starts(v)
        for lang in ("de", "en"):
            def ts(x):
                return f"00:00:{x:06.3f}"
            cues = "".join(f"{ts(st[i] + .1)} --> {ts(st[i + 1] - .1)} line:6% position:3% align:start size:75%\n{c}\n\n" for i, c in enumerate(v[lang]["cap"]))
            (vids / f"{v['file']}.{lang}.vtt").write_text("WEBVTT\n\n" + cues, encoding="utf-8")


def page(v, lang, shells):
    d, l, t = v[lang], g.L[lang], T[lang]
    tech = g.BYKEY[v["key"]][lang]
    st, me = whole(v), g.url(lang, d["slug"])
    hub = g.HUB[lang]
    mp4 = f"{g.SITE}/videos/{v['file']}.mp4"
    dur = round(exact(v["file"]))
    crumbs = [("Combat Coach", g.SITE + l["home"]), (l["hub_crumb"], g.url(lang, hub["slug"])), (d["crumb"], me)]
    video = {
        "@type": "VideoObject", "@id": me + "#video", "name": g.strip_tags(d["h1"]), "description": d["vdesc"],
        "thumbnailUrl": f"{g.SITE}/videos/{v['poster']}.webp", "contentUrl": mp4, "uploadDate": UPLOAD,
        "duration": f"PT{dur}S", "inLanguage": lang, "isFamilyFriendly": True,
        "hasPart": [{"@type": "Clip", "name": s[2], "startOffset": st[i], "endOffset": min(st[i + 1], dur), "url": f"{me}?t={st[i]}"}
                    for i, s in enumerate(tech["steps"])]}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "url": me, "name": d["title"], "description": d["desc"], "inLanguage": lang,
         "datePublished": DATE, "dateModified": DATE, "mainEntity": {"@id": me + "#video"}},
        video,
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}]}
    css, tail = shells[lang]
    d2 = dict(d, og=f"{g.SITE}/videos/{v['poster']}.webp")
    out = g.head(lang, d2, g.url("en", v["en"]["slug"]), g.url("de", v["de"]["slug"]), ld, css, CSS)
    chapters = "\n".join(
        f'        <li><a href="{g.path(lang, d["slug"])}?t={st[i]}" data-t="{st[i]}"><time datetime="PT{st[i]}S">0:{st[i]:02d}</time><span><strong>{html.escape(s[2], quote=False)}</strong>{s[3]}</span></a></li>'
        for i, s in enumerate(tech["steps"]))
    o = next(x for x in V if x is not v)[lang]
    nice = ("Aktualisiert am " if lang == "de" else "Updated ") + g.nice_date(lang, DATE)
    return out + f"""
  <article>
    <div class="container">
      <nav class="crumb" aria-label="Breadcrumb"><a href="{l['home']}">Combat Coach</a> / <a href="{g.path(lang, hub['slug'])}">{l['hub_crumb']}</a> / {d['crumb']}</nav>
      <h1>{d['h1']}</h1>
      <div class="watch">
        <video id="watch-video" controls muted playsinline preload="metadata" poster="/videos/{v['poster']}.webp" width="960" height="540" src="/videos/{v['file']}.mp4" aria-label="{html.escape(g.strip_tags(d['h1']))}"><track kind="captions" src="/videos/{v['file']}.{lang}.vtt" srclang="{lang}" label="{t['tracks']}" default /></video>
      </div>
      <p class="byline">{l['byline_pre']} <a href="{l['about']}">{l['founder']}</a> {t['by']} Combat Coach · {nice}</p>
      <p class="lead">{d['lead']}</p>

      <h2 id="{g.slugify(t['ch'])}">{t['ch']}</h2>
      <ol class="chapters">
{chapters}
      </ol>

      <h2 id="{g.slugify(t['how'])}">{t['how']}</h2>
      <p>{d['how']}</p>
      <p>{d['more']} <a href="{g.path(lang, tech['slug'])}">{html.escape(tech['title'], quote=False)}</a>.</p>
      <p><strong>{t['other']}:</strong> <a href="{g.path(lang, o['slug'])}">{g.strip_tags(o['h1'])}</a></p>

{g.cta(lang)}    </div>
  </article>

""" + tail.replace("</body>", JS + "</body>")


def main():
    if "--video" in sys.argv:
        build_videos()
    shells = {"de": g.shell("rundenzeiten-boxen.html"), "en": g.shell("en/boxing-round-length.html")}
    for v in V:
        for lang in ("de", "en"):
            p = g.ROOT / ("" if lang == "de" else "en") / v[lang]["slug"]
            p.write_text(page(v, lang, shells), encoding="utf-8")
            print(p.relative_to(g.ROOT), "title", len(v[lang]["title"]), "desc", len(v[lang]["desc"]), whole(v))


if __name__ == "__main__":
    main()
