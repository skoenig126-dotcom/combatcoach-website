#!/usr/bin/env python3
"""Erzeugt die Technik-Seiten (DE + EN) mit den 3D-Clips aus /videos.

Die Clips stammen aus den Final-Videos der App (~/Desktop/Blender/Final Videos),
geschnitten auf die Abschnitte mit den weissen Highlight-Ringen (Schnittliste in
HANDOVER.md). Kopf-CSS, Footer und App-Leiste werden aus rundenzeiten-boxen.html bzw.
en/boxing-round-length.html uebernommen, damit alle Ratgeber gleich aussehen.

Aufruf:  python3 tools/gen_technique_pages.py
Danach:  python3 tools/update_sitemap.py  (lastmod)
"""
import html
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://combatcoach.org"
DATE = "2026-12-06"
DATE_DE = "6. Dezember 2026"
DATE_EN = "6 December 2026"
APP = "https://apps.apple.com/app/apple-store/id6744414102?pt=127759282&ct={ct}&mt=8"


def table(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "\n".join("          <tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"""      <div class="table-wrap"><table class="workout">
        <thead><tr>{th}</tr></thead>
        <tbody>
{tr}
        </tbody>
      </table></div>
"""


def duration(clip):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
         str(ROOT / "videos" / f"{clip}.mp4")], capture_output=True, text=True, check=True)
    return round(float(out.stdout.strip()))


def shell(path):
    src = (ROOT / path).read_text(encoding="utf-8")
    css = src[src.index('  <link rel="preload"'):src.index("  </style>")]
    tail = src[src.index("  <footer>"):]
    return css, tail


# Nur fuer Seiten mit Tabelle: zwei Spalten passen auch auf 320 px.
TABLE_CSS = """    @media(max-width:600px){.table-wrap .workout{min-width:0}.table-wrap .workout td:first-child{white-space:normal;width:22%}}
"""

EXTRA_CSS = """    .clip{margin:1.2rem 0 .6rem;border:1px solid var(--border-2);border-radius:var(--radius);overflow:hidden;background:#000}
    .clip video{display:block;width:100%;height:auto;aspect-ratio:16/9;background:#000;cursor:pointer}
    .clip figcaption{padding:.75rem 1rem;font-size:.8rem;color:var(--cream-dim);border-top:1px solid var(--border)}
    .clip .cue{font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--cream);margin-left:.25rem}
    .step{counter-increment:step}
    .steps{counter-reset:step}
    .steps h3::before{content:counter(step) ". ";color:var(--red)}
    .tgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:1rem;margin:1.4rem 0 2rem}
    .tcard{display:block;border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;background:var(--glass);transition:border-color .2s,transform .2s}
    .tcard:hover{border-color:var(--red);transform:translateY(-3px);text-decoration:none}
    .tcard img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}
    .tcard span{display:block;padding:.75rem .95rem .9rem;color:var(--cream-dim);font-size:.82rem;line-height:1.5}
    .tcard strong{display:block;font-size:.95rem;margin-bottom:.2rem}
    .tnav{display:flex;flex-wrap:wrap;gap:.5rem;margin:2.4rem 0 0}
    .tnav a{border:1px solid var(--border-2);border-radius:999px;padding:.35rem .85rem;font-size:.76rem;color:var(--cream-dim)}
    .tnav a:hover{border-color:var(--red);color:var(--cream);text-decoration:none}
    .tnav a[aria-current]{background:var(--red);border-color:var(--red);color:var(--cream)}
"""

CLIP_JS = """  <script>
  (function () {
    var vids = document.querySelectorAll('.clip video');
    var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    vids.forEach(function (v) {
      v.addEventListener('click', function () { if (v.paused) { v.play(); v.dataset.user = ''; } else { v.pause(); v.dataset.user = '1'; } });
    });
    if (still || !('IntersectionObserver' in window)) { vids.forEach(function (v) { v.controls = true; }); return; }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) { if (!v.dataset.user) { var p = v.play(); if (p && p.catch) p.catch(function () { v.controls = true; }); } }
        else { v.pause(); }
      });
    }, { threshold: 0.5 });
    vids.forEach(function (v) { io.observe(v); });
  })();
  </script>
"""

# ---------------------------------------------------------------------------
# Inhalte
# ---------------------------------------------------------------------------
# Jede Technik: slug je Sprache, Seitentexte, Schritte (Clip, Cue aus dem Video, Erklaerung),
# Fehler, Training, FAQ. Cues sind die englischen Einblendungen im Clip.
# Optional: updated (ISO-Datum der letzten Textaenderung), sections [(H2, HTML)] nach extra,
# bag (H2, HTML) nach den Fehlern, read_next (HTML-Links) nach den FAQ.

T = []

T.append(dict(
    key="stance",
    de=dict(
        read_next="<a href=\"/rechtsausleger-boxen.html\">Rechtsausleger: Stand und Kombinationen für Southpaws</a> · <a href=\"/beinarbeit-boxen.html\">Beinarbeit im Boxen</a>",
        updated="2026-12-29",
        sections=[
            ("Auslagen und Stellungen im Vergleich",
             "<p>Beim Boxen gibt es zwei Auslagen. Dazu kommt, wie weit du dich zum Gegner eindrehst.</p>" + table(
                 ["Stellung", "So stehst du"],
                 [["Normalauslage", "Linker Fuß und linke Hand vorn, die rechte Hand schlägt hart. Üblich für Rechtshänder."],
                  ["Rechtsauslage", "Rechter Fuß und rechte Hand vorn, die linke Hand schlägt hart. Üblich für Linkshänder, englisch Southpaw."],
                  ["Eher seitlich", "Du bietest wenig Trefferfläche, und dein Jab reicht weit. Dafür hat deine hintere Hand einen längeren Weg."],
                  ["Eher frontal", "Beide Hände kommen schnell ans Ziel, gut für die Nahdistanz. Dafür bist du leichter zu treffen und stehst nach hinten weniger stabil."]])
             + "<p>Fang mit einer mittleren Drehung an: Brust schräg zum Gegner, weder ganz seitlich noch ganz frontal. Mehr zur Rechtsauslage steht unter <a href=\"/rechtsausleger-boxen.html\">Rechtsausleger im Boxen</a>.</p>"),
            ("Boxstellung für Rechtshänder in 5 Schritten",
             "<ol><li>Stell dich schulterbreit und gerade hin.</li><li>Geh mit dem linken Fuß einen normalen Schritt nach vorn. Der seitliche Abstand bleibt.</li><li>Dreh beide Füße leicht nach rechts und heb die rechte Ferse ein wenig an.</li><li>Beug die Knie, bis du locker federn kannst.</li><li>Nimm beide Hände ans Gesicht, die linke etwas weiter vor. Kinn runter, Ellbogen an die Rippen.</li></ol><p>Als Linkshänder machst du dasselbe spiegelverkehrt.</p>"),
            ("Steht deine Stellung? 4 Tests",
             "<ul><li><strong>Federn:</strong> Federe zehnmal vor und zurück. Geht das nicht locker, stehst du zu breit oder auf den Fersen.</li><li><strong>Klebeband:</strong> Kleb eine Linie zwischen deine Füße. Der vordere Fuß bleibt links davon, der hintere rechts. In der Rechtsauslage ist es umgekehrt.</li><li><strong>Leichter Schubs:</strong> Lass dich von jemandem sanft an der Schulter schieben. Du solltest nicht umkippen und keinen großen Schritt brauchen.</li><li><strong>Nach dem Schlag:</strong> Schlag <a href=\"/jab-technik.html\">Jab</a> und <a href=\"/cross-technik.html\">Cross</a>, komm zurück in die Stellung und schau nach unten. Stehen deine Füße wieder wie am Anfang?</li></ul>"),
        ],
        slug="boxstellung.html", nav="Stellung",
        title="Boxstellung lernen: Die richtige Grundstellung (3D)",
        desc="Boxstellung Schritt für Schritt im 3D-Video: Füße, Deckung, Kinn. Mit Auslagen im Vergleich, 4 Tests und den Unterschieden zu Kickboxen und Muay Thai.",
        h1='Die richtige <span class="accent">Boxstellung</span>: Grundstellung im 3D-Video',
        crumb="Boxstellung",
        card="Fußstellung, Deckung, Kinn – die Basis für jeden Schlag.",
        lead="Die Grundstellung ist die Basis für jeden Schlag und jede Verteidigung: <strong>Füße etwa schulterbreit, Führfuß vorn, Knie locker, Kinn unten, Hände oben.</strong> Aus ihr bewegst du dich in jede Richtung, fängst Treffer ab und baust Kraft auf. Jeder Schlag startet hier – und endet wieder hier.",
        steps=[
            ("stance-feet", None, "Füße und Knie",
             "Die Füße stehen etwa schulterbreit, der vordere zeigt nach vorn, der hintere ist leicht nach außen gedreht. Die Knie bleiben locker, das Gewicht liegt auf den Fußballen – so kannst du jederzeit in jede Richtung starten."),
            ("stance-head", None, "Kinn und Hände",
             "Kinn runter, Augen nach vorn auf das Ziel. Die hintere Hand schützt Kiefer und Wangenknochen, die Führhand ist vor dem Gesicht oder leicht gestreckt – bereit für den Jab oder um einen Schlag abzufangen."),
            ("stance-guard", None, "Ellbogen und Unterarme",
             "Die Ellbogen liegen an den Rippen und schützen den Körper, die Unterarme bilden einen Schild. Die Schultern bleiben locker, aber bereit, beim Schlagen oder Verteidigen nach vorn zu rollen. Die Körpermitte ist angespannt."),
        ],
        extra_h2="Boxen, Kickboxen, Muay Thai: drei Stellungen",
        extra="<p>Die Grundprinzipien sind überall gleich, die Gewichtung nicht:</p><ul><li><strong>Boxen:</strong> kompakt und beweglich – etwas tiefer, Gewicht mittig, viel Arbeit auf den Fußballen.</li><li><strong>Kickboxen:</strong> vielseitig und ausbalanciert – etwas schmaler, damit das vordere Bein für Kicks frei ist.</li><li><strong>Muay Thai:</strong> aufrecht – das Gewicht liegt mehr hinten, das vordere Bein ist leicht für Teeps und Checks.</li></ul>",
        mistakes=[
            "<strong>Füße auf einer Linie:</strong> Du verlierst seitlich das Gleichgewicht. Der hintere Fuß steht etwas versetzt.",
            "<strong>Zu breit:</strong> stabil, aber langsam. Wenn du nicht mehr locker nach vorn und hinten federn kannst, ist die Stellung zu breit.",
            "<strong>Auf den Fersen:</strong> Das Gewicht gehört auf die Ballen, sonst startest du jede Bewegung zu spät.",
            "<strong>Kinn hoch:</strong> Bei Müdigkeit wandert das Kinn nach oben – genau dann, wenn du es am meisten schützen musst.",
            "<strong>Hände sinken ab:</strong> Nach jedem Schlag gehören beide Hände zurück ans Gesicht.",
        ],
        train="Stell dich vor einen Spiegel, nimm die Stellung ein und bewege dich 2 Minuten nur vor, zurück und seitlich, ohne dass die Füße zusammenkommen oder sich kreuzen. Danach dieselbe Runde mit Jab. Den <a href=\"/box-timer.html?rounds=3&round=120&rest=60\">Box-Timer</a> stellst du dafür auf 3 × 2 Minuten.",
        faq=[
            ("Welcher Fuß steht beim Boxen vorne?",
             "Bei Rechtshändern meist der linke (Normalauslage oder Linksauslage, englisch orthodox), bei Linkshändern der rechte (Rechtsauslage, englisch southpaw). Die stärkere Hand ist hinten."),
            ("Wie breit soll man beim Boxen stehen?",
             "Etwa schulterbreit, mit etwas Versatz nach vorn und zur Seite. So stehst du stabil und kannst dich trotzdem schnell bewegen."),
            ("Ist die Stellung im Muay Thai anders als im Boxen?",
             "Ja. Im Muay Thai stehst du aufrechter und das Gewicht liegt mehr hinten, damit das vordere Bein frei für Kicks und Checks ist. Im Boxen ist die Stellung kompakter, im Kickboxen liegt sie dazwischen."),
            ("Wie verteilt man das Gewicht beim Boxen?",
             "Am Anfang etwa gleich auf beide Beine. So kommst du in jede Richtung gleich schnell weg. Beim Schlagen verlagert sich das Gewicht kurz, danach kommst du zurück in die Mitte."),
        ],
    ),
    en=dict(
        read_next="<a href=\"/en/southpaw-stance.html\">Southpaw stance: footwork and combinations</a> · <a href=\"/en/boxing-footwork-drills.html\">Boxing footwork drills</a>",
        updated="2026-12-29",
        sections=[
            ("Boxing stances compared",
             "<p>There are two basic boxing stances, orthodox and southpaw. On top of that, you choose how far you turn towards your opponent.</p>" + table(
                 ["Stance", "How you stand"],
                 [["Orthodox", "Left foot and left hand in front, right hand is the power hand. Usual for right-handers."],
                  ["Southpaw", "Right foot and right hand in front, left hand is the power hand. Usual for left-handers."],
                  ["Bladed", "Turned more sideways. You're a smaller target and your jab reaches far, but your rear hand has further to travel."],
                  ["Square", "Turned more to the front. Both hands reach quickly, which helps at close range, but you're easier to hit and less stable backwards."]])
             + "<p>Start in the middle: chest at an angle to your opponent, neither fully sideways nor fully square. If you lead with your right, read the <a href=\"/en/southpaw-stance.html\">southpaw stance guide</a>.</p>"),
            ("Boxing stance for right-handers in 5 steps",
             "<ol><li>Stand upright with your feet shoulder-width apart.</li><li>Take a normal step forward with your left foot. Keep the sideways gap.</li><li>Turn both feet slightly to the right and lift your right heel a little.</li><li>Bend your knees until you can bounce easily.</li><li>Bring both hands to your face, the left a little further out. Chin down, elbows at your ribs.</li></ol><p>If you're left-handed, do the same mirrored.</p>"),
            ("Is your stance right? 4 quick tests",
             "<ul><li><strong>Bounce:</strong> bounce forward and back ten times. If it feels stiff, you're too wide or on your heels.</li><li><strong>Tape line:</strong> put a line of tape between your feet. In orthodox your front foot stays left of it and your back foot right of it. In southpaw it's the other way round.</li><li><strong>Gentle push:</strong> ask someone to push your shoulder lightly. You shouldn't tip over or need a big step.</li><li><strong>After the punch:</strong> throw a <a href=\"/en/jab-technique.html\">jab</a> and a <a href=\"/en/cross-punch-technique.html\">cross</a>, return to your stance and look down. Are your feet back where they started?</li></ul>"),
        ],
        slug="boxing-stance.html", nav="Stance",
        title="Boxing Stance: How to Stand, Orthodox & Southpaw",
        desc="How to stand in boxing: feet, guard and chin step by step in 3D video. Orthodox, southpaw, square and bladed stances compared, plus 4 quick tests.",
        h1='The right <span class="accent">boxing stance</span>: fundamentals in 3D video',
        crumb="Boxing stance",
        card="Feet, guard, chin – the base for every strike.",
        lead="Your stance is the base for every strike and every defence: <strong>feet about shoulder-width apart, lead foot forward, knees soft, chin down, hands up.</strong> From here you move in any direction, absorb impact and generate power. Every punch starts here – and ends here.",
        steps=[
            ("stance-feet", None, "Feet and knees",
             "Feet about shoulder-width apart, lead foot pointing forward, rear foot turned slightly out. Knees stay soft and your weight sits on the balls of your feet, so you can move in any direction at any time."),
            ("stance-head", None, "Chin and hands",
             "Chin tucked, eyes forward on the target. The rear hand guards your jaw and cheekbone, the lead hand sits in front of your face or slightly extended – ready to jab or intercept."),
            ("stance-guard", None, "Elbows and forearms",
             "Elbows stay close to your ribs to protect the body, forearms angled to create a shield. Shoulders relaxed, but ready to roll forward when you strike or defend. Core engaged."),
        ],
        extra_h2="Boxing, kickboxing, Muay Thai: three stances",
        extra="<p>The principles are the same everywhere, the balance is not:</p><ul><li><strong>Boxing:</strong> compact and mobile – a little lower, weight centred, lots of work on the balls of the feet.</li><li><strong>Kickboxing:</strong> versatile and balanced – a little narrower so the lead leg is free to kick.</li><li><strong>Muay Thai:</strong> tall and upright – more weight on the back leg, the lead leg light for teeps and checks.</li></ul>",
        mistakes=[
            "<strong>Feet in one line:</strong> you lose balance sideways. Keep the rear foot slightly offset.",
            "<strong>Too wide:</strong> stable but slow. If you can no longer bounce forward and back easily, your stance is too wide.",
            "<strong>On your heels:</strong> weight belongs on the balls of your feet, otherwise every move starts late.",
            "<strong>Chin up:</strong> when you get tired the chin drifts up – exactly when you need it protected most.",
            "<strong>Hands dropping:</strong> after every punch both hands come back to your face.",
        ],
        train="Stand in front of a mirror, take your stance and move for 2 minutes – forward, back and sideways – without your feet coming together or crossing. Then repeat the round with jabs. Set the <a href=\"/en/boxing-timer.html?rounds=3&round=120&rest=60\">boxing timer</a> to 3 × 2 minutes.",
        faq=[
            ("Which foot goes in front in boxing?",
             "For right-handers usually the left (orthodox stance), for left-handers the right (southpaw). Your stronger hand stays at the back."),
            ("How wide should a boxing stance be?",
             "About shoulder-width, with a little offset forward and to the side. That keeps you stable while still letting you move quickly."),
            ("Is the Muay Thai stance different from boxing?",
             "Yes. In Muay Thai you stand taller with more weight on the back leg, so the lead leg is free for kicks and checks. The boxing stance is more compact; kickboxing sits in between."),
            ("What is a square stance in boxing?",
             "In a square stance your chest and both feet point more towards your opponent. Both hands reach quickly at close range, but you give away a bigger target and are easier to push backwards."),
        ],
    ),
))

T.append(dict(
    key="jab",
    de=dict(
        watch=" Alle vier Schritte am Stück: <a href=\"/jab-video.html\">Jab-Video mit Kapiteln</a>.",
        slug="jab-technik.html", nav="Jab",
        title="Jab richtig schlagen: Technik im 3D-Video",
        desc="Jab richtig schlagen: Stand, Schulter, Deckung und Hüfte – Schritt für Schritt in 3D-Clips, mit typischen Fehlern und einem Drill für Boxen und Kickboxen.",
        h1='<span class="accent">Jab</span> richtig schlagen: Technik im 3D-Video',
        crumb="Jab",
        card="Der schnellste Schlag: misst die Distanz, eröffnet jede Kombination.",
        lead="Der Jab ist der gerade Schlag mit der <strong>Führhand</strong> – der schnellste und wichtigste Schlag im Boxen und Kickboxen. Er misst die Distanz, stört den Gegner und eröffnet fast jede Kombination. Die Kraft kommt nicht aus dem Arm allein, sondern aus <strong>Fuß, Knie und Hüfte</strong>.",
        steps=[
            ("jab-stance", "Feet grounded, chin down", "Füße am Boden, Kinn unten",
             "Beide Füße bleiben am Boden, das Gewicht ist verteilt. Das Kinn bleibt unten, die Augen beim Ziel. Aus dieser Grundstellung startet jeder Jab."),
            ("jab-shoulder", "Roll forward & up", "Schulter nach vorn und oben",
             "Der Arm schießt gerade nach vorn, die Faust dreht kurz vor dem Ziel ein. Die Schulter rollt dabei nach vorn und oben und schützt dein Kinn von der Seite."),
            ("jab-guard", "Keep your guard up", "Deckung oben lassen",
             "Die hintere Hand bleibt die ganze Zeit an der Wange. Wer beim Jab die Schlaghand fallen lässt, öffnet sich für den Konter."),
            ("jab-core", "Foot, knee & hip", "Fuß, Knie und Hüfte",
             "Der Impuls kommt von unten: Der hintere Fuß drückt ab, Knie und Hüfte drehen leicht mit. Danach kommt der Arm auf derselben Linie zurück in die Deckung."),
        ],
        extra_h2="Wofür du den Jab brauchst",
        extra="<ul><li><strong>Distanz kontrollieren:</strong> Der Jab hält den Gegner auf Abstand und zeigt dir, ob du in Reichweite bist.</li><li><strong>Kombinationen vorbereiten:</strong> Fast jede Kombination beginnt mit der 1 – sie öffnet die Deckung für Cross und Haken.</li><li><strong>Tempo bestimmen:</strong> schnell und scharf geschlagen, stört er den Rhythmus des Gegners, ohne dich zu öffnen.</li></ul>",
        mistakes=[
            "<strong>Ausholen:</strong> Zieht die Hand vor dem Schlag zurück oder zur Seite, sieht der Gegner den Jab kommen.",
            "<strong>Hand fallen lassen:</strong> Nach dem Treffer kommt die Hand auf derselben Linie zurück ans Gesicht – nicht nach unten.",
            "<strong>Kinn frei:</strong> Ohne die hochgerollte Schulter und das gesenkte Kinn liegt dein Kinn offen.",
            "<strong>Hintere Hand weg:</strong> Die Schlaghand bleibt an der Wange, auch wenn du nur jabst.",
            "<strong>Reinfallen:</strong> Nicht mit dem Oberkörper über den vorderen Fuß kippen – lieber einen kleinen Schritt mitnehmen.",
        ],
        train="3 Runden à 2 Minuten nur Jab: Einzel-Jab, Doppel-Jab, Jab mit Schritt nach vorn und zurück. Lass dir die Schläge ansagen – im <a href=\"/box-kombinationen-generator.html?sport=boxing&level=beginner\">Kombinations-Generator</a> auf Einsteiger-Level oder mit dem <a href=\"/box-timer.html?rounds=3&round=120&rest=60\">Box-Timer</a>.",
        faq=[
            ("Mit welcher Hand schlägt man den Jab?",
             "Mit der Führhand, also der vorderen Hand. In der Normalauslage (linker Fuß vorn) ist das die linke Hand, in der Rechtsauslage (rechter Fuß vorn) die rechte."),
            ("Dreht man beim Jab die Faust?",
             "Beim klassischen Jab dreht die Faust kurz vor dem Treffer ein, sodass der Handrücken oben ist. Manche Trainer lassen schnelle Stör-Jabs auch mit senkrechter Faust schlagen."),
            ("Wie trainiert man den Jab alleine?",
             "Beim Schattenboxen vor dem Spiegel, am Boxsack und mit einem Timer, der dir die Schläge ansagt. Achte darauf, dass die Hand auf derselben Linie zurückkommt, auf der sie rausgegangen ist."),
        ],
    ),
    en=dict(
        watch=" All four steps in one go: <a href=\"/en/jab-video.html\">jab video with chapters</a>.",
        slug="jab-technique.html", nav="Jab",
        title="How to Throw a Jab: Technique in 3D Video",
        desc="How to throw a jab: stance, shoulder, guard and hips – step by step in 3D clips, with common mistakes and a drill for boxing and kickboxing.",
        h1='How to throw a <span class="accent">jab</span>: technique in 3D video',
        crumb="Jab",
        card="The fastest punch: measures distance, opens every combo.",
        lead="The jab is the straight punch with your <strong>lead hand</strong> – the fastest and most important punch in boxing and kickboxing. It measures distance, disrupts your opponent and opens almost every combination. The power doesn't come from the arm alone but from your <strong>foot, knee and hip</strong>.",
        steps=[
            ("jab-stance", "Feet grounded, chin down", "Feet grounded, chin down",
             "Both feet stay on the ground, weight distributed. Chin stays down, eyes on the target. Every jab starts from this stance."),
            ("jab-shoulder", "Roll forward & up", "Shoulder rolls forward and up",
             "The arm shoots straight out and the fist turns over just before impact. Your shoulder rolls forward and up, covering your chin from the side."),
            ("jab-guard", "Keep your guard up", "Keep your guard up",
             "The rear hand stays on your cheek the whole time. Drop it while you jab and you're open to the counter."),
            ("jab-core", "Foot, knee & hip", "Foot, knee and hip",
             "The drive comes from below: the rear foot pushes, knee and hip turn slightly with it. Then the arm returns along the same line back to your guard."),
        ],
        extra_h2="What the jab is for",
        extra="<ul><li><strong>Control distance:</strong> the jab keeps your opponent at range and tells you whether you're in reach.</li><li><strong>Set up combinations:</strong> almost every combo starts with the 1 – it opens the guard for the cross and hook.</li><li><strong>Set the pace:</strong> thrown fast and sharp, it breaks your opponent's rhythm without opening you up.</li></ul>",
        mistakes=[
            "<strong>Winding up:</strong> if the hand pulls back or out before the punch, your opponent sees it coming.",
            "<strong>Dropping the hand:</strong> after impact the hand returns on the same line to your face – not down.",
            "<strong>Exposed chin:</strong> without the rolled shoulder and a tucked chin, your chin is open.",
            "<strong>Rear hand off:</strong> the rear hand stays on your cheek, even when you only jab.",
            "<strong>Falling in:</strong> don't tip your upper body past the lead foot – take a small step instead.",
        ],
        train="3 rounds of 2 minutes, jab only: single jab, double jab, jab stepping forward and back. Have the punches called out – in the <a href=\"/en/boxing-combo-generator.html?sport=boxing&level=beginner\">combo generator</a> on beginner level or with the <a href=\"/en/boxing-timer.html?rounds=3&round=120&rest=60\">boxing timer</a>.",
        faq=[
            ("Which hand do you jab with?",
             "With your lead hand, the one in front. In an orthodox stance (left foot forward) that's the left hand; in southpaw it's the right."),
            ("Should you turn your fist on a jab?",
             "On the classic jab the fist turns over just before impact, knuckles up. Some coaches also teach quick range-finding jabs with a vertical fist."),
            ("How do you practise the jab alone?",
             "Shadowboxing in front of a mirror, on the heavy bag and with a timer that calls out the punches. Make sure the hand comes back along the same line it went out on."),
        ],
    ),
))

T.append(dict(
    key="cross",
    de=dict(
        watch=" Alle vier Schritte am Stück: <a href=\"/cross-video.html\">Cross-Video mit Kapiteln</a>.",
        slug="cross-technik.html", nav="Cross",
        title="Cross richtig schlagen: Technik im 3D-Video",
        desc="Cross (Gerade der Schlaghand) richtig schlagen: Fuß, Hüfte, Deckung und Ellbogen – Schritt für Schritt in 3D-Clips, mit typischen Fehlern und Drill.",
        h1='<span class="accent">Cross</span> richtig schlagen: Technik im 3D-Video',
        crumb="Cross",
        card="Die Gerade der Schlaghand – Kraft aus Fuß und Hüfte.",
        lead="Der Cross ist der gerade Schlag mit der <strong>hinteren Hand</strong>. Weil sich der ganze Körper mitdreht, ist er der stärkste gerade Schlag. Meist folgt er auf einen Jab – die klassische <strong>Eins-Zwei</strong>. Die Kraft startet im hinteren Fuß und läuft über die Hüfte in den Arm.",
        steps=[
            ("cross-legs", "Force starts here", "Die Kraft startet im Fuß",
             "Der hintere Fuß dreht auf dem Ballen ein, die Ferse geht nach außen, das Knie zeigt nach innen. Das ist der Startpunkt der ganzen Bewegung."),
            ("cross-hips", "Rotate from the hips", "Aus der Hüfte drehen",
             "Hüfte und Schulter drehen von hinten nach vorn durch. Der Arm streckt sich gerade zum Kinn des Gegners – er ist nur das Ende der Kette."),
            ("cross-guard", "Keep your guard up", "Deckung oben lassen",
             "Die Führhand bleibt am Gesicht, solange die Schlaghand unterwegs ist."),
            ("cross-compact", "Stay compact", "Kompakt bleiben",
             "Die Ellbogen bleiben eng, der Schlag geht auf direktem Weg raus und genauso schnell zurück. Nach dem Treffer sofort zurück in die Grundstellung."),
        ],
        extra_h2="Wann du den Cross schlägst",
        extra="<p>Der Cross ist ein Kraftschlag und braucht eine Vorbereitung: einen Jab, eine Finte oder einen Schritt in die richtige Distanz. Allein aus großer Distanz geschlagen, ist er langsam und leicht zu lesen. Als Konter – nachdem du einem Jab ausgewichen bist – ist er einer der wirkungsvollsten Schläge überhaupt.</p>",
        mistakes=[
            "<strong>Flacher hinterer Fuß:</strong> Ohne Drehung auf dem Ballen dreht die Hüfte nicht – der Schlag kommt nur aus dem Arm.",
            "<strong>Ellbogen ausstellen:</strong> Der Ellbogen klappt vor dem Schlag nach außen und verrät ihn.",
            "<strong>Zu weit nach vorn:</strong> Wenn der Kopf über das vordere Knie wandert, bist du aus dem Gleichgewicht und ein leichtes Ziel.",
            "<strong>Führhand fällt:</strong> Beim Cross ist die Führhand deine einzige Deckung.",
            "<strong>Stehen bleiben:</strong> Nach dem Schlag nicht mit gestrecktem Arm stehen bleiben – zurückziehen.",
        ],
        train="2 Runden Eins-Zwei, 2 Runden Eins-Zwei mit anschließendem Schritt zurück. Im <a href=\"/box-kombinationen-generator.html?sport=boxing&level=beginner\">Kombinations-Generator</a> kommen 1-2-Kombinationen auf Einsteiger-Level besonders oft.",
        faq=[
            ("Was ist der Unterschied zwischen Jab und Cross?",
             "Der Jab kommt von der Führhand, ist schnell und misst die Distanz. Der Cross kommt von der hinteren Hand, hat durch die Hüftdrehung mehr Kraft und folgt meist auf den Jab."),
            ("Was bedeutet Eins-Zwei beim Boxen?",
             "Die Kombination Jab – Cross. In der Zahlen-Notation steht 1 für den Jab und 2 für den Cross."),
            ("Woher kommt die Kraft beim Cross?",
             "Aus dem hinteren Fuß und der Drehung der Hüfte. Der Arm überträgt die Kraft nur ins Ziel."),
        ],
    ),
    en=dict(
        watch=" All four steps in one go: <a href=\"/en/cross-video.html\">cross punch video with chapters</a>.",
        slug="cross-punch-technique.html", nav="Cross",
        title="How to Throw a Cross: Technique in 3D Video",
        desc="How to throw a cross (rear straight): foot, hips, guard and elbows – step by step in 3D clips, with common mistakes and a drill.",
        h1='How to throw a <span class="accent">cross</span>: technique in 3D video',
        crumb="Cross",
        card="The rear straight – power from foot and hips.",
        lead="The cross is the straight punch with your <strong>rear hand</strong>. Because your whole body turns into it, it's the most powerful straight punch. It usually follows a jab – the classic <strong>one-two</strong>. The power starts in the rear foot and travels through the hips into the arm.",
        steps=[
            ("cross-legs", "Force starts here", "Force starts in the foot",
             "The rear foot pivots on the ball, heel turning out, knee turning in. That's where the whole movement starts."),
            ("cross-hips", "Rotate from the hips", "Rotate from the hips",
             "Hips and shoulders rotate from back to front. The arm extends straight to your opponent's chin – it's only the end of the chain."),
            ("cross-guard", "Keep your guard up", "Keep your guard up",
             "The lead hand stays at your face while the rear hand is out."),
            ("cross-compact", "Stay compact", "Stay compact",
             "Elbows stay tight, the punch goes out on a direct line and comes back just as fast. Snap right back into your stance after impact."),
        ],
        extra_h2="When to throw the cross",
        extra="<p>The cross is a power punch and needs a set-up: a jab, a feint or a step into range. Thrown on its own from long range it's slow and easy to read. As a counter – after slipping a jab – it's one of the most effective punches there is.</p>",
        mistakes=[
            "<strong>Flat rear foot:</strong> without pivoting on the ball the hips don't turn – the punch is arm only.",
            "<strong>Flaring the elbow:</strong> the elbow swings out before the punch and gives it away.",
            "<strong>Leaning too far:</strong> if your head travels past the lead knee you're off balance and an easy target.",
            "<strong>Dropping the lead hand:</strong> during the cross, the lead hand is your only guard.",
            "<strong>Staying out:</strong> don't leave the arm extended after the punch – bring it back.",
        ],
        train="2 rounds of one-twos, 2 rounds of one-two followed by a step back. In the <a href=\"/en/boxing-combo-generator.html?sport=boxing&level=beginner\">combo generator</a> on beginner level, 1-2 combinations come up especially often.",
        faq=[
            ("What is the difference between a jab and a cross?",
             "The jab comes from the lead hand, is fast and measures distance. The cross comes from the rear hand, carries more power thanks to the hip rotation and usually follows the jab."),
            ("What does one-two mean in boxing?",
             "The combination jab – cross. In number notation, 1 is the jab and 2 is the cross."),
            ("Where does the power in a cross come from?",
             "From the rear foot and the rotation of the hips. The arm only delivers that power to the target."),
        ],
    ),
))

T.append(dict(
    key="hook",
    de=dict(
        slug="haken-boxen-technik.html", nav="Haken",
        title="Haken (Hook) richtig schlagen: Technik im 3D-Video",
        desc="Haken richtig schlagen: Stand, Hüfte, 90-Grad-Arm und zurück in die Deckung – Schritt für Schritt in 3D-Clips, mit typischen Fehlern und Drill.",
        h1='<span class="accent">Haken</span> richtig schlagen: Technik im 3D-Video',
        crumb="Haken",
        card="Eng geschlagen, Arm im rechten Winkel, Kraft aus der Hüfte.",
        lead="Der Haken (englisch <strong>Hook</strong>) ist ein bogenförmiger Schlag, der seitlich an Kopf oder Körper trifft. Er ist ein Schlag für die <strong>Halbdistanz</strong>: eng geschlagen, mit angewinkeltem Arm und Kraft aus der Hüfte – nie weit, immer eng.",
        steps=[
            ("hook-stance", "Grounded, shift lead", "Fest stehen, Gewicht verlagern",
             "Beide Füße fest am Boden. Das Gewicht verlagert sich kurz auf die Seite des Schlags, damit die Hüfte Platz zum Drehen hat."),
            ("hook-hips", "Body follows hip explosion", "Der Körper folgt der Hüfte",
             "Die Hüfte dreht explosiv, Schulter und Arm folgen. Der Fuß auf der Schlagseite dreht dabei auf dem Ballen mit, damit das Knie frei bleibt."),
            ("hook-arm", "Bent at 90° angle", "Arm im 90-Grad-Winkel",
             "Der Arm bleibt im Winkel von etwa 90 Grad, Ellbogen und Faust auf einer Höhe. Nicht ausholen – die Faust geht auf kürzestem Weg ins Ziel."),
            ("hook-return", "Back to stance & guard", "Zurück in Stellung und Deckung",
             "Nach dem Treffer zurück in die Grundstellung, die Hand zurück ans Gesicht. Eine Hand schlägt, die andere schützt – die ganze Zeit."),
        ],
        extra_h2="Wann du den Haken schlägst",
        extra="<p>Der Haken ist ein Schlag für kurze und mittlere Distanz, wenn ein gerader Schlag zu lang wäre. Er geht an der Deckung vorbei zur Schläfe oder zum Kinn – oder tiefer zur Leber und zu den Rippen. Besonders wirkungsvoll ist er nach Jab und Cross, wenn der Gegner die Hände nach vorn zieht.</p>",
        mistakes=[
            "<strong>Ausholen:</strong> Ein weit ausgeholter Haken wird zum Schwinger – langsam und leicht zu sehen.",
            "<strong>Arm öffnet sich:</strong> Wird der Winkel deutlich größer als 90 Grad, verpufft die Kraft.",
            "<strong>Nur aus dem Arm:</strong> Ohne Hüftdrehung fehlt die Kraft, egal wie schnell der Arm ist.",
            "<strong>Fuß dreht nicht mit:</strong> Das belastet das Knie und bremst die Hüfte.",
            "<strong>Andere Hand fällt:</strong> Beim Haken öffnet sich die Gegenseite – die zweite Hand bleibt am Kinn.",
        ],
        train="Auf Mittel-Level im <a href=\"/box-kombinationen-generator.html?sport=boxing&level=intermediate\">Kombinations-Generator</a> kommen 1-2-3 und 3-2 regelmäßig vor. Schlag sie zuerst langsam vor dem Spiegel, dann 3 Runden am Boxsack mit dem <a href=\"/box-timer.html?rounds=3&round=180&rest=60\">Box-Timer</a>.",
        faq=[
            ("Was ist der Unterschied zwischen Haken und Schwinger?",
             "Der Haken ist kurz und eng, mit angewinkeltem Arm. Der Schwinger holt weit aus, ist langsamer und für den Gegner leichter zu sehen."),
            ("Auf welcher Distanz schlägt man einen Haken?",
             "Auf Halbdistanz und im Nahkampf, wenn ein gerader Schlag zu lang wäre – zum Beispiel seitlich an der Deckung des Gegners vorbei."),
            ("Welche Zahl hat der Haken beim Boxen?",
             "In der gängigen Zahlen-Notation steht 3 für den Haken der Führhand und 4 für den Haken der hinteren Hand."),
        ],
    ),
    en=dict(
        slug="hook-punch-technique.html", nav="Hook",
        title="How to Throw a Hook: Technique in 3D Video",
        desc="How to throw a hook: base, hip rotation, 90-degree arm and back to guard – step by step in 3D clips, with common mistakes and a drill.",
        h1='How to throw a <span class="accent">hook</span>: technique in 3D video',
        crumb="Hook",
        card="Tight, arm at a right angle, power from the hips.",
        lead="The <strong>hook</strong> is a curved punch that lands on the side of the head or body. It's a <strong>mid-range</strong> punch: thrown tight, with a bent arm and power from the hips – never wide, always tight.",
        steps=[
            ("hook-stance", "Grounded, shift lead", "Grounded, shift your weight",
             "Both feet firmly on the ground. Your weight shifts briefly to the punching side so the hips have room to turn."),
            ("hook-hips", "Body follows hip explosion", "The body follows the hips",
             "The hips turn explosively, shoulder and arm follow. The foot on the punching side pivots on the ball so the knee stays free."),
            ("hook-arm", "Bent at 90° angle", "Arm bent at 90 degrees",
             "The arm stays at roughly 90 degrees, elbow and fist level. No wind-up – the fist takes the shortest path to the target."),
            ("hook-return", "Back to stance & guard", "Back to stance and guard",
             "After impact, return to your stance with the hand back at your face. One hand strikes, the other shields – the whole time."),
        ],
        extra_h2="When to throw the hook",
        extra="<p>The hook is a punch for short and medium range, where a straight punch would be too long. It goes around the guard to the temple or chin – or lower to the liver and ribs. It's especially effective after a jab and cross, when your opponent's hands come forward.</p>",
        mistakes=[
            "<strong>Winding up:</strong> a wide hook turns into a swing – slow and easy to see.",
            "<strong>Opening the arm:</strong> once the angle goes well past 90 degrees, the power leaks out.",
            "<strong>All arm:</strong> without hip rotation there's no power, however fast the arm is.",
            "<strong>Foot not pivoting:</strong> it strains the knee and blocks the hips.",
            "<strong>Other hand dropping:</strong> the hook opens your other side – keep the second hand on your chin.",
        ],
        train="On intermediate level in the <a href=\"/en/boxing-combo-generator.html?sport=boxing&level=intermediate\">combo generator</a>, 1-2-3 and 3-2 come up regularly. Throw them slowly in front of a mirror first, then 3 rounds on the bag with the <a href=\"/en/boxing-timer.html?rounds=3&round=180&rest=60\">boxing timer</a>.",
        faq=[
            ("What is the difference between a hook and a swing?",
             "The hook is short and tight with a bent arm. A swing winds up wide, is slower and much easier for your opponent to see."),
            ("At what range do you throw a hook?",
             "At mid-range and in close, where a straight punch would be too long – for example around the side of your opponent's guard."),
            ("What number is the hook in boxing?",
             "In common number notation, 3 is the lead hook and 4 is the rear hook."),
        ],
    ),
))

T.append(dict(
    key="uppercut",
    de=dict(
        updated="2026-12-29",
        read_next="<a href=\"/box-kombinationen.html\">Box-Kombinationen mit Nummern</a> · <a href=\"/haken-boxen-technik.html\">Haken richtig schlagen</a> · <a href=\"/box-kombinationen-generator.html?sport=boxing&level=advanced\">Kombinations-Generator</a>",
        sections=[
            ("Vorderer und hinterer Uppercut",
             "<ul><li><strong>Vorderer Uppercut (Nummer 5):</strong> kommt mit der Führhand. Er ist schneller, hat den kürzeren Weg und bereitet oft den Cross vor.</li><li><strong>Hinterer Uppercut (Nummer 6):</strong> kommt mit der Schlaghand. Er hat mehr Kraft, weil sich die hintere Hüfte mitdreht. Dafür bist du auf dieser Seite länger offen.</li></ul><p>Bei beiden bleibt die andere Hand am Gesicht. Lern zuerst den hinteren, da spürst du die Kraft aus dem Bein am besten.</p>"),
            ("5 Kombinationen mit dem Uppercut",
             "<p>Allein geschlagen ist der Uppercut leicht zu sehen. Bereite ihn vor und schlag danach weiter. Die <a href=\"/box-kombinationen.html\">Schlagnummern</a>: 1 Jab, 2 Cross, 3 Haken vorn, 5 Uppercut vorn, 6 Uppercut hinten.</p>" + table(
                 ["Kombination", "Worum es geht"],
                 [["1 – 6", "Der Jab bringt dich heran, der hintere Uppercut geht durch die Mitte."],
                  ["1 – 6 – 3", "Nach dem Uppercut dreht die Hüfte zurück in den Haken."],
                  ["5 – 2", "Der vordere Uppercut hebt das Kinn, der Cross folgt gerade."],
                  ["1 – 2 – 5 – 2", "Erst die Geraden, dann von unten, dann wieder gerade."],
                  ["6 – 3 – 2", "Für die Nahdistanz: Uppercut, Haken, Cross im Wechsel der Seiten."]])),
        ],
        bag=("Uppercut am Boxsack üben",
             "<p>Ein gerader, hängender Boxsack ist für Uppercuts nicht ideal, weil deine Faust an der Seitenfläche entlangrutschen kann. So klappt es trotzdem:</p><ul><li>Stell dich nah an den Sack und schlag schräg nach vorn oben, nicht senkrecht.</li><li>Fang mit halber Kraft an, mit Bandagen und Handschuhen. Das Handgelenk bleibt gerade.</li><li>Triff mit den Knöcheln, nicht mit den Fingern.</li><li>Tut das Handgelenk weh, hör auf und übe den Schlag als Schattenboxen oder an Pratzen weiter.</li></ul>" + table(
                 ["Runde", "Aufgabe (je 2 Minuten)"],
                 [["1", "Schattenboxen: nur Knie beugen und strecken, die Hände bleiben oben"],
                  ["2", "Hinterer Uppercut einzeln, langsam"],
                  ["3", "Vorderer Uppercut einzeln, langsam"],
                  ["4", "1 – 6 und 5 – 2 im Wechsel"]])
             + "<p>Dazwischen eine Minute Pause: <a href=\"/box-timer.html?rounds=4&round=120&rest=60\">Box-Timer mit 4 × 2 Minuten starten</a>.</p>"),
        slug="uppercut-technik.html", nav="Uppercut",
        title="Uppercut beim Boxen: So geht der Schlag (3D-Video)",
        desc="Was ist ein Uppercut und wie schlägst du ihn richtig? Der Aufwärtshaken Schritt für Schritt im 3D-Video, mit 5 Kombinationen und Boxsack-Übungen.",
        h1='<span class="accent">Uppercut</span> richtig schlagen: Technik im 3D-Video',
        crumb="Uppercut",
        card="Von unten durch die Deckung – Kraft aus den Beinen.",
        lead="Der Uppercut, auf Deutsch <strong>Aufwärtshaken</strong>, ist ein Boxschlag von unten nach oben – für die <strong>kurze Distanz</strong>, durch die Deckung zum Kinn oder in den Körper. Er lebt von Explosivität und Timing: Die Kraft kommt aus den <strong>Beinen</strong> und läuft über Hüfte und Schulter nach oben.",
        steps=[
            ("uppercut-knee", "Slightly dip lead knee", "Leicht in die Knie gehen",
             "Leicht in die Knie gehen, statt mit dem Arm auszuholen. Die Beine laden sich dabei wie eine Feder."),
            ("uppercut-legs", "Extend rear leg & drive up", "Bein strecken, nach oben treiben",
             "Das Bein streckt sich und treibt den Körper nach oben. Der Schlag startet im Boden, nicht in der Schulter."),
            ("uppercut-hips", "Hip & shoulder follow", "Hüfte und Schulter folgen",
             "Hüfte und Schulter drehen mit und tragen die Kraft in den Arm."),
            ("uppercut-arm", "Right angle, wrist straight", "Rechter Winkel, gerades Handgelenk",
             "Der Arm bleibt im rechten Winkel, das Handgelenk gerade, die Handfläche zeigt zu dir. Der Schlag endet auf Kinnhöhe – nicht über dem Kopf."),
        ],
        extra_h2="Wann du den Uppercut schlägst",
        extra="<p>Der Uppercut ist ein Schlag für die Innendistanz. Er trifft, wenn der Gegner die Deckung eng vor dem Gesicht hält oder sich nach vorn beugt: Dann geht er zwischen den Armen durch zum Kinn. Weite, ausgeholte Uppercuts aus der Distanz sind dagegen langsam und öffnen dich.</p>",
        mistakes=[
            "<strong>Hand fällt vor dem Schlag:</strong> Wenn die Faust erst nach unten geht, sieht der Gegner den Uppercut kommen.",
            "<strong>Aus zu großer Distanz:</strong> Der Uppercut gehört nach innen – auf Distanz fehlt ihm die Reichweite.",
            "<strong>Zu weit durchziehen:</strong> Der Schlag endet am Kinn, nicht über dem Kopf; sonst bist du offen.",
            "<strong>Abgeknicktes Handgelenk:</strong> Das Handgelenk bleibt gerade, sonst verletzt du dich am Sack.",
            "<strong>Nur aus dem Arm:</strong> Ohne Knie- und Beinarbeit ist der Uppercut kraftlos.",
        ],
        train="Fortgeschrittene Kombinationen mit Uppercut wie 5-3-2 oder 1-6-3 liefert der <a href=\"/box-kombinationen-generator.html?sport=boxing&level=advanced\">Kombinations-Generator</a> auf Fortgeschritten-Level. Schlag den Uppercut am Boxsack zuerst einzeln, mit kurzer Distanz zum Sack.",
        faq=[
            ("Wann setzt man den Uppercut ein?",
             "Auf kurzer Distanz, wenn der Gegner sich nach vorn beugt oder die Deckung eng vor dem Gesicht hält. Der Uppercut geht dann zwischen den Armen durch zum Kinn."),
            ("Ist der Uppercut ein guter Schlag für Anfänger?",
             "Ja, aber erst nach Jab, Cross und Haken. Er braucht Timing und eine stabile Stellung, weil du dich für einen Moment öffnest."),
            ("Welche Zahl hat der Uppercut beim Boxen?",
             "In der gängigen Zahlen-Notation steht 5 für den Uppercut der Führhand und 6 für den Uppercut der hinteren Hand."),
            ("Was bedeutet Uppercut auf Deutsch?",
             "Uppercut heißt auf Deutsch Aufwärtshaken. Gemeint ist ein Schlag, der mit angewinkeltem Arm von unten nach oben geht, meist zum Kinn oder zum Körper."),
        ],
    ),
    en=dict(
        updated="2026-12-29",
        read_next="<a href=\"/en/boxing-combinations.html\">Boxing combinations by number</a> · <a href=\"/en/hook-punch-technique.html\">How to throw a hook</a> · <a href=\"/en/boxing-combo-generator.html?sport=boxing&level=advanced\">Combo generator</a>",
        sections=[
            ("Lead and rear uppercut",
             "<ul><li><strong>Lead uppercut (number 5):</strong> thrown with your front hand. It's quicker, has less distance to cover and often sets up the cross.</li><li><strong>Rear uppercut (number 6):</strong> thrown with your back hand. It has more power because your rear hip turns with it, but you're open on that side for longer.</li></ul><p>With both, the other hand stays at your face. Learn the rear uppercut first, because that's where you feel the leg drive best.</p>"),
            ("5 uppercut combinations",
             "<p>On its own, the uppercut is easy to see. Set it up and keep punching afterwards. The <a href=\"/en/boxing-combinations.html\">punch numbers</a>: 1 jab, 2 cross, 3 lead hook, 5 lead uppercut, 6 rear uppercut.</p>" + table(
                 ["Combination", "What it does"],
                 [["1 – 6", "The jab brings you in, the rear uppercut goes up the middle."],
                  ["1 – 6 – 3", "After the uppercut, your hips turn back into the hook."],
                  ["5 – 2", "The lead uppercut lifts the chin, the cross follows straight."],
                  ["1 – 2 – 5 – 2", "Straights first, then from below, then straight again."],
                  ["6 – 3 – 2", "For close range: uppercut, hook and cross, switching sides."]])),
        ],
        bag=("Uppercuts on the heavy bag",
             "<p>A straight hanging bag isn't ideal for uppercuts, because your fist can slide up the side. Here's how to make it work:</p><ul><li>Stand close and punch forward and up at an angle, not straight up.</li><li>Start at half power, with wraps and gloves on. Keep your wrist straight.</li><li>Land with your knuckles, not your fingers.</li><li>If your wrist hurts, stop and practise the punch in shadow boxing or on pads instead.</li></ul>" + table(
                 ["Round", "Task (2 minutes each)"],
                 [["1", "Shadow boxing: only bend and extend your knees, hands stay up"],
                  ["2", "Rear uppercut on its own, slowly"],
                  ["3", "Lead uppercut on its own, slowly"],
                  ["4", "Alternate 1 – 6 and 5 – 2"]])
             + "<p>Rest one minute in between: <a href=\"/en/boxing-timer.html?rounds=4&round=120&rest=60\">start the boxing timer with 4 × 2 minutes</a>.</p>"),
        slug="uppercut-technique.html", nav="Uppercut",
        title="How to Throw an Uppercut: 3D Video, Combos & Drills",
        desc="How to throw an uppercut step by step in 3D video: knees, legs, hips and arm. With lead and rear uppercut, 5 combinations and heavy bag drills.",
        h1='How to throw an <span class="accent">uppercut</span>: technique in 3D video',
        crumb="Uppercut",
        card="Up through the guard – power from the legs.",
        lead="The uppercut is a punch that travels upward – for <strong>close range</strong>, through the guard to the chin or into the body. It lives on explosiveness and timing: the power comes from your <strong>legs</strong> and travels up through the hips and shoulder.",
        steps=[
            ("uppercut-knee", "Slightly dip lead knee", "Dip the knee slightly",
             "Bend your knees slightly instead of winding up with the arm. Your legs load up like a spring."),
            ("uppercut-legs", "Extend rear leg & drive up", "Extend the leg and drive up",
             "The leg extends and drives your body upward. The punch starts from the ground, not the shoulder."),
            ("uppercut-hips", "Hip & shoulder follow", "Hip and shoulder follow",
             "Hip and shoulder turn with it and carry the power into the arm."),
            ("uppercut-arm", "Right angle, wrist straight", "Right angle, wrist straight",
             "The arm stays at a right angle, wrist straight, palm facing you. The punch finishes at chin height – not above your head."),
        ],
        extra_h2="When to throw the uppercut",
        extra="<p>The uppercut is an inside punch. It lands when your opponent holds a tight guard in front of the face or leans forward: then it goes between the arms to the chin. Wide, wound-up uppercuts from range are slow and leave you open.</p>",
        mistakes=[
            "<strong>Dropping the hand first:</strong> if the fist drops before the punch, your opponent sees the uppercut coming.",
            "<strong>From too far:</strong> the uppercut belongs on the inside – at range it simply doesn't reach.",
            "<strong>Following through too far:</strong> finish at the chin, not above your head, or you're open.",
            "<strong>Bent wrist:</strong> keep the wrist straight or you'll hurt it on the bag.",
            "<strong>All arm:</strong> without knee and leg drive, the uppercut has no power.",
        ],
        train="The <a href=\"/en/boxing-combo-generator.html?sport=boxing&level=advanced\">combo generator</a> on advanced level gives you uppercut combinations like 5-3-2 or 1-6-3. On the bag, throw the uppercut on its own first, standing close.",
        faq=[
            ("When should you throw an uppercut?",
             "At close range, when your opponent leans forward or holds a tight guard in front of the face. The uppercut then goes between the arms to the chin."),
            ("Is the uppercut a good punch for beginners?",
             "Yes, but after the jab, cross and hook. It needs timing and a stable stance, because you open up for a moment."),
            ("What number is the uppercut in boxing?",
             "In common number notation, 5 is the lead uppercut and 6 is the rear uppercut."),
            ("What is the difference between a lead and a rear uppercut?",
             "The lead uppercut comes from your front hand and is quicker. The rear uppercut comes from your back hand and has more power, but it leaves you open for longer."),
        ],
    ),
))

T.append(dict(
    key="block",
    de=dict(
        slug="blocken-boxen.html", nav="Blocken",
        title="Schläge blocken: Deckung & Parade im 3D-Video",
        desc="Schläge richtig blocken: Deckung gegen Geraden, Parade und Ellbogen-Block gegen Haken – im 3D-Video mit Partner, mit typischen Fehlern.",
        h1='Schläge <span class="accent">blocken</span>: Deckung und Parade im 3D-Video',
        crumb="Blocken",
        card="Geraden abfangen, Schläge umlenken, Haken mit dem Unterarm stoppen.",
        lead="Blocken heißt nicht stillhalten. Eine gute Verteidigung startet aus der Grundstellung, bewegt sich <strong>so wenig wie nötig</strong> und bereitet den eigenen Konter vor. Gerade Schläge fängst du mit den Händen ab oder lenkst sie um, Haken mit <strong>Ellbogen und Unterarm</strong>.",
        steps=[
            ("block-guard", "Guard head & body", "Kopf und Körper decken",
             "Gegen gerade Schläge bleiben beide Hände vor dem Gesicht, die Ellbogen decken den Körper. Kleine Bewegung, große Wirkung: Die Hände fangen den Schlag ab, ohne weit herauszugreifen."),
            ("block-parry", "Redirect punches", "Schläge umlenken (Parade)",
             "Bei der Parade lenkt die Hand den Schlag mit einer kurzen Bewegung zur Seite ab, statt ihn hart abzufangen. Danach ist der Weg für deinen Konter frei."),
            ("block-forearm", "Use elbow & forearm", "Ellbogen und Unterarm nutzen",
             "Gegen Haken hebst du den Ellbogen, der Unterarm liegt an der Schläfe. Der Arm fängt den Schlag ab, nicht der Kopf."),
        ],
        extra_h2="Körpertreffer blocken",
        extra="<p>Haken zum Körper fängst du mit den Ellbogen ab: Ellbogen eng an die Rippen, auf der Seite des Schlags leicht nach unten bringen und den Oberkörper ein wenig mitdrehen. Die Hände bleiben dabei oben – wer zum Körper blockt, darf den Kopf nicht freigeben.</p>",
        mistakes=[
            "<strong>Augen zu:</strong> Wer beim Block wegschaut, sieht den nächsten Schlag nicht kommen.",
            "<strong>Herausgreifen:</strong> Die Hand geht dem Schlag nicht entgegen – das öffnet die Deckung.",
            "<strong>Nur blocken:</strong> Ein Block ohne Konter lädt den Gegner ein, weiterzuschlagen.",
            "<strong>Ellbogen offen:</strong> Abstehende Ellbogen geben den Körper frei.",
            "<strong>Verkrampfen:</strong> Eine steife Deckung ermüdet schnell; locker bleiben und erst im Kontakt anspannen.",
        ],
        train="Blocken lernst du am besten mit Partner. Alleine kannst du die Bewegungen beim Schattenboxen festigen: Lass dir Schläge ansagen und baue nach jeder Kombination einen Block oder eine Ausweichbewegung ein. Der <a href=\"/box-kombinationen-generator.html?sport=boxing&level=intermediate\">Kombinations-Generator</a> mischt auf Mittel-Level Ducken und Meiden in die Kombinationen.",
        faq=[
            ("Was ist der Unterschied zwischen Blocken und Parieren?",
             "Beim Blocken fängst du den Schlag mit Handschuh, Unterarm oder Ellbogen ab. Beim Parieren lenkst du ihn mit einer kurzen Handbewegung zur Seite um."),
            ("Wie blockt man Körpertreffer?",
             "Mit den Ellbogen: eng an den Rippen halten, auf der Seite des Schlags leicht nach unten bringen und den Oberkörper ein wenig mitdrehen. Die Hände bleiben oben."),
            ("Kann man Blocken alleine trainieren?",
             "Die Bewegung ja – beim Schattenboxen mit angesagten Kombinationen. Das Timing gegen echte Schläge lernst du nur mit einem Partner."),
        ],
    ),
    en=dict(
        slug="how-to-block-punches.html", nav="Blocking",
        title="How to Block Punches: Guard & Parry in 3D Video",
        desc="How to block punches: guard against straights, parrying, and the elbow block against hooks – in 3D video with a partner, with common mistakes.",
        h1='How to <span class="accent">block punches</span>: guard and parry in 3D video',
        crumb="Blocking",
        card="Catch straights, redirect punches, stop hooks with the forearm.",
        lead="Blocking is never passive. Good defence starts from your stance, uses <strong>minimum movement</strong> and sets up your own counter. Straight punches are caught with the hands or redirected, hooks are stopped with the <strong>elbow and forearm</strong>.",
        steps=[
            ("block-guard", "Guard head & body", "Guard head and body",
             "Against straight punches both hands stay in front of the face and the elbows cover the body. Minimum movement, maximum safety: the hands catch the punch without reaching out for it."),
            ("block-parry", "Redirect punches", "Redirect punches (parry)",
             "When parrying, the hand deflects the punch to the side with a short movement instead of absorbing it. That leaves the path open for your counter."),
            ("block-forearm", "Use elbow & forearm", "Use elbow and forearm",
             "Against hooks, raise the elbow with the forearm against your temple. The arm takes the punch, not your head."),
        ],
        extra_h2="Blocking body shots",
        extra="<p>Hooks to the body are caught with the elbows: keep them tight to the ribs, bring the elbow on the punching side down slightly and turn your upper body a little with it. Your hands stay up – blocking low must never open your head.</p>",
        mistakes=[
            "<strong>Closing your eyes:</strong> look away while blocking and you won't see the next punch.",
            "<strong>Reaching out:</strong> don't go out to meet the punch – it opens your guard.",
            "<strong>Only blocking:</strong> a block without a counter invites your opponent to keep punching.",
            "<strong>Elbows out:</strong> flared elbows leave the body open.",
            "<strong>Tensing up:</strong> a stiff guard tires quickly; stay loose and tense only on contact.",
        ],
        train="Blocking is best learned with a partner. On your own you can drill the movements while shadowboxing: have punches called out and add a block or a slip after every combination. On intermediate level the <a href=\"/en/boxing-combo-generator.html?sport=boxing&level=intermediate\">combo generator</a> mixes ducks and slips into the combos.",
        faq=[
            ("What is the difference between blocking and parrying?",
             "Blocking catches the punch on the glove, forearm or elbow. Parrying deflects it to the side with a short movement of the hand."),
            ("How do you block body shots?",
             "With the elbows: keep them tight to the ribs, bring the elbow on the punching side down slightly and turn your upper body a little. Your hands stay up."),
            ("Can you practise blocking alone?",
             "The movement, yes – while shadowboxing with called-out combinations. Timing against real punches only comes with a partner."),
        ],
    ),
))

T.append(dict(
    key="kick",
    de=dict(
        slug="roundhouse-kick-technik.html", nav="Roundhouse Kick",
        title="Roundhouse Kick lernen: Technik im 3D-Video",
        desc="Roundhouse Kick richtig treten: Schritt, Hüftdrehung, Deckung und Armschwung – im 3D-Video für Kickboxen und Muay Thai, mit typischen Fehlern.",
        h1='<span class="accent">Roundhouse Kick</span> lernen: Technik im 3D-Video',
        crumb="Roundhouse Kick",
        card="Low, Middle, High: Schritt, Hüfte, Schienbein.",
        lead="Der Roundhouse Kick ist der wichtigste Kick im Kickboxen und Muay Thai: ein Tritt im Halbkreis, der je nach Höhe als <strong>Low Kick</strong> (Oberschenkel, Wade), <strong>Middle Kick</strong> (Hüfte, Leber) oder <strong>High Kick</strong> (Kopf) trifft. Getroffen wird mit dem Schienbein für Kraft oder mit dem Spann für Reichweite.",
        steps=[
            ("kick-step", "Small step slightly outside", "Kleiner Schritt nach außen",
             "Ein kleiner Schritt mit dem Standbein nach vorn und leicht nach außen öffnet den Winkel für die Hüfte."),
            ("kick-hips", "Rotate from the hips", "Aus der Hüfte drehen",
             "Auf dem Ballen des Standbeins drehen, die Hüfte dreht durch und zieht das Bein im Bogen ins Ziel."),
            ("kick-guard", "Keep your guard up", "Deckung oben lassen",
             "Eine Hand bleibt am Gesicht. Ein Kick öffnet dich für einen Moment – ohne Deckung wird daraus ein Konter."),
            ("kick-swing", "Swing or distance", "Armschwung oder Distanz",
             "Der Arm der Kickseite schwingt mit nach unten-hinten für mehr Drehung – oder bleibt vorn, um die Distanz zum Gegner zu halten."),
        ],
        extra_h2="Schienbein oder Spann?",
        extra="<p>Das <strong>Schienbein</strong> bringt mehr Kraft und ist stabiler – im Muay Thai ist es Standard. Der <strong>Spann</strong> bringt mehr Reichweite, ist aber verletzungsanfälliger. Schritt, Hüftdrehung und Deckung bleiben bei jeder Höhe gleich. Was sich ändert, sind Ziel, Abstand und Flugbahn – dazu die nächsten drei Abschnitte.</p>",
        updated="2026-12-29",
        sections=[
            ("Low Kick: Oberschenkel und Wade",
             "<p>Der Low Kick ist der kürzeste Weg zum Ziel und der beste Einstieg, weil du dafür kaum Beweglichkeit brauchst.</p>"
             "<ul><li><strong>Ziel:</strong> die Außenseite des Oberschenkels, ein Stück über dem Knie. Der Calf Kick geht auf die Wade unterhalb des Knies. Das Knie selbst ist kein Ziel.</li>"
             "<li><strong>Distanz:</strong> knapp außerhalb der Schlagdistanz. Nach einem Cross stehst du meist schon richtig und musst nicht mehr nachrücken.</li>"
             "<li><strong>Ausführung:</strong> kleiner Schritt nach außen, Standbein auf dem Ballen drehen, Hüfte durchdrehen. Das Schienbein trifft quer oder leicht von oben nach unten.</li>"
             "<li><strong>Darauf achten:</strong> Triff mit dem Schienbein, nicht mit dem Fuß. Hebt dein Gegenüber das Bein zum Check, prallt sonst der Fuß auf ein Schienbein oder Knie. Bereite den Kick deshalb mit den Händen vor.</li></ul>"
             "<p>Low Kicks sind nicht in jedem Kickbox-Regelwerk erlaubt. Frag vor Sparring und Wettkampf nach.</p>"),
            ("Body Kick (Middle Kick): Rippen, Leber, Arme",
             "<p>Der Body Kick, auch Middle Kick genannt, trifft den Rumpf. Im Muay Thai gehört er zu den wichtigsten Techniken.</p>"
             "<ul><li><strong>Ziel:</strong> die Seite zwischen Hüfte und Achsel. Die Leber liegt rechts im Körper. Du erreichst sie also mit deinem linken Bein. Der rechte Kick landet auf der anderen Seite, oft auf Arm und Rippen.</li>"
             "<li><strong>Distanz:</strong> etwa eine Beinlänge, sodass das Schienbein trifft. Landet nur der Fuß, bist du zu weit weg. Landet der Oberschenkel, bist du zu nah.</li>"
             "<li><strong>Ausführung:</strong> Das Knie kommt zuerst hoch, dann dreht die Hüfte über und das Bein schwingt quer ins Ziel. Auf dem Standbein darfst du dich dabei lang machen.</li>"
             "<li><strong>Darauf achten:</strong> Kommt der Kick nur von unten nach oben, streift er am Arm entlang, statt einzuschlagen. Zieh das Bein nach dem Treffer sofort zurück, sonst kann es gefangen werden.</li></ul>"),
            ("High Kick: Kopf und Hals",
             "<p>Der High Kick braucht am meisten Beweglichkeit, Gleichgewicht und Timing. Er kommt dran, wenn dein Body Kick auch müde noch sauber ist.</p>"
             "<ul><li><strong>Ziel:</strong> die Seite von Kopf und Hals.</li>"
             "<li><strong>Distanz:</strong> ähnlich wie beim Body Kick, wenn das Schienbein treffen soll. Mit dem Spann kannst du etwas weiter weg stehen.</li>"
             "<li><strong>Ausführung:</strong> Das Standbein dreht weit auf, die Ferse zeigt beim Treffer ungefähr zum Ziel. Zieh das Knie hoch, bevor du das Bein streckst, und lehn den Oberkörper nur so weit zurück, dass du stabil stehst.</li>"
             "<li><strong>Darauf achten:</strong> Die Höhe kommt aus der Hüfte, nicht aus Schwung im Rücken. Wärm Hüfte und Beinrückseite vorher auf. Im Partnertraining trittst du zum Kopf nur locker und nach Absprache.</li></ul>"
             "<p>Oft bereitet ein Kick den nächsten vor: Wer ein paar Low oder Body Kicks abwehren musste, nimmt die Hände eher runter. Beispiele findest du bei den <a href=\"/kickbox-kombinationen.html#3-kombinationen-mit-high-kick\">Kickbox-Kombinationen mit High Kick</a>.</p>"),
        ],
        bag=("Roundhouse Kick am Boxsack üben",
             "<p>Mit diesen drei Übungen baust du den Kick am Sack auf:</p>"
             "<ul><li><strong>Schritt und Drehung:</strong> Mach nur den Schritt, dreh das Standbein auf und leg das Schienbein langsam an den Sack. Prüf kurz: Ist die Hüfte durchgedreht, ist eine Hand am Gesicht?</li>"
             "<li><strong>Einzelkick mit Rückweg:</strong> Tritt einmal, zieh das Bein zurück und stell dich in die Grundstellung. Erst wenn du ruhig stehst, folgt der nächste Kick.</li>"
             "<li><strong>Doppelkick:</strong> Tritt zweimal mit demselben Bein, der erste Kick locker, der zweite mit voller Drehung. Das übt Gleichgewicht und Rhythmus.</li></ul>"
             "<h3>5 Runden nur für den Kick</h3>"
             "<p>Wärm dich vorher auf und stell den <a href=\"/muay-thai-timer.html?rounds=5&round=120&rest=60\">Muay-Thai-Timer auf 5 × 2 Minuten</a> mit 1 Minute Pause. Wechsle in jeder Runde nach der Hälfte die Seite.</p>"
             "<div class=\"table-wrap\"><table class=\"workout\"><thead><tr><th>Runde</th><th>Inhalt</th></tr></thead><tbody>"
             "<tr><td>1</td><td>Schritt und Drehung, ganz locker auf Hüfthöhe</td></tr>"
             "<tr><td>2</td><td>Low Kicks einzeln, nach jedem Kick zurück in die Stellung</td></tr>"
             "<tr><td>3</td><td>Body Kicks, in den letzten 30 Sekunden als Doppelkick</td></tr>"
             "<tr><td>4</td><td>Jab – Cross – Kick, abwechselnd tief und zum Körper</td></tr>"
             "<tr><td>5</td><td>Freie Höhe: nur so hoch, wie der Kick sauber bleibt</td></tr>"
             "</tbody></table></div>"
             "<p>Für Low Kicks brauchst du einen langen Sack, der fast bis zum Boden reicht. Hängt deiner höher, übe sie im Schattenboxen und tritt am Sack zum Körper. Ein ganzes Workout mit Teep, Knie und Ellbogen steht unter <a href=\"/muay-thai-boxsack-training.html\">Muay Thai am Boxsack</a>.</p>"),
        read_next="<a href=\"/muay-thai-boxsack-training.html\">Muay Thai am Boxsack</a> · <a href=\"/muay-thai-kombinationen.html\">20 Muay-Thai-Kombinationen</a> · <a href=\"/kickbox-kombinationen.html\">18 Kickbox-Kombinationen</a> · <a href=\"/kickboxen-training.html\">Kickboxen für Anfänger</a>",
        mistakes=[
            "<strong>Standbein dreht nicht:</strong> Ohne Drehung auf dem Ballen fehlt die Hüfte – und das Knie wird belastet. Übe die Drehung erst ohne Kick, mit einer Hand an der Wand.",
            "<strong>Zu hoch wollen:</strong> Ein sauberer Low oder Middle Kick ist mehr wert als ein wackeliger High Kick. Geh erst höher, wenn du nach dem Kick ruhig stehen bleibst.",
            "<strong>Deckung fällt komplett:</strong> Beide Hände unten heißt: offen für den Konter. Achte in langsamen Kicks darauf, dass eine Hand die Wange berührt.",
            "<strong>Kick ohne Vorbereitung:</strong> Aus dem Stand getreten, wird der Kick gesehen und abgefangen – lieber nach einer Schlagkombination, zum Beispiel Jab – Cross – Low Kick.",
            "<strong>Falscher Abstand:</strong> Trifft immer nur der Fuß, fehlt der Schritt nach vorn. Miss den Abstand am Sack nach jedem Kick neu, statt stehen zu bleiben.",
            "<strong>Nur aus dem Knie schnappen:</strong> Der Kick klatscht, hat aber wenig Druck. Lass die Hüfte durch das Ziel drehen, statt am Sack abzubremsen.",
            "<strong>Nicht zurück in Stellung:</strong> Nach dem Kick sofort wieder in die <a href=\"/boxstellung.html\">Grundstellung</a>, statt das Bein vorn fallen zu lassen.",
        ],
        train="Ohne Sack übst du den Kick im Schattenboxen: halbes Tempo, saubere Drehung, und das Bein bewusst wieder absetzen. Das Knie soll den Schwung nicht allein bremsen. Sitzt der einzelne Kick, häng ihn an deine Schläge. Passende Kombinationen mit Low Kick und Roundhouse zum Körper liefert der <a href=\"/box-kombinationen-generator.html?sport=kickboxing&level=beginner\">Kombinations-Generator</a> im Kickbox-Modus. Fertig sortiert findest du sie bei den <a href=\"/kickbox-kombinationen.html\">Kickbox-Kombinationen</a> und den <a href=\"/muay-thai-kombinationen.html\">Muay-Thai-Kombinationen</a>.",
        faq=[
            ("Trifft man beim Roundhouse Kick mit dem Schienbein oder dem Fuß?",
             "Beides geht. Das Schienbein bringt mehr Kraft und ist stabiler, der Spann mehr Reichweite. Im Muay Thai ist das Schienbein Standard."),
            ("Wie hoch soll man als Anfänger kicken?",
             "So hoch, wie du sauber und stabil kicken kannst. Low und Middle Kicks sind für Anfänger der bessere Start als High Kicks."),
            ("Warum dreht man beim Kick das Standbein?",
             "Die Drehung auf dem Ballen öffnet die Hüfte. Ohne sie kickst du nur aus dem Bein, verlierst Kraft und belastest das Knie."),
            ("Was ist der Unterschied zwischen Low Kick, Middle Kick und High Kick?",
             "Die Grundbewegung ist dieselbe, nur das Ziel ändert sich: Der Low Kick geht auf Oberschenkel oder Wade, der Middle Kick (Body Kick) auf den Rumpf, der High Kick auf Kopf und Hals. Je höher der Kick, desto mehr Beweglichkeit und Gleichgewicht brauchst du."),
            ("Kann man den Roundhouse Kick ohne Boxsack üben?",
             "Ja. Schritt, Drehung und Gleichgewicht lernst du gut im Schattenboxen oder mit einer Hand an der Wand. Tritt dabei locker, weil nichts den Schwung abfängt. Für Abstand und Treffer brauchst du später Sack oder Pratzen."),
            ("Tut das Schienbein beim Kicken am Anfang weh?",
             "Ein unangenehmer Druck am Schienbein ist am Anfang normal. Fang locker an, steigere dich langsam und nutze bei Bedarf Schienbeinschoner. Stechende oder bleibende Schmerzen sind nicht normal: Dann hör auf und lass es abklären."),
        ],
    ),
    en=dict(
        slug="roundhouse-kick-technique.html", nav="Roundhouse kick",
        title="How to Throw a Roundhouse Kick (3D Video)",
        desc="How to throw a roundhouse kick: step, hip rotation, guard and arm swing – in 3D video for kickboxing and Muay Thai, with common mistakes.",
        h1='How to throw a <span class="accent">roundhouse kick</span>: technique in 3D video',
        crumb="Roundhouse kick",
        card="Low, mid, high: step, hips, shin.",
        lead="The roundhouse kick is the most important kick in kickboxing and Muay Thai: a circular kick that lands as a <strong>low kick</strong> (thigh, calf), <strong>mid kick</strong> (hips, liver) or <strong>high kick</strong> (head), depending on height. You strike with the shin for power or the instep for reach.",
        steps=[
            ("kick-step", "Small step slightly outside", "Small step slightly outside",
             "A small step with the standing leg, forward and slightly outside, opens the angle for your hips."),
            ("kick-hips", "Rotate from the hips", "Rotate from the hips",
             "Pivot on the ball of the standing foot; the hips turn through and pull the leg in an arc into the target."),
            ("kick-guard", "Keep your guard up", "Keep your guard up",
             "One hand stays at your face. A kick opens you up for a moment – without a guard, that becomes a counter."),
            ("kick-swing", "Swing or distance", "Swing or distance",
             "The arm on the kicking side swings down and back for extra rotation – or stays out front to keep distance from your opponent."),
        ],
        extra_h2="Shin or foot?",
        extra="<p>The <strong>shin</strong> gives more power and is more robust – it's the standard in Muay Thai. The <strong>instep</strong> gives more reach but is more prone to injury. The step, hip rotation and guard stay the same at every height. What changes is the target, the distance and the path of the kick, which is what the next three sections cover.</p>",
        updated="2026-12-29",
        sections=[
            ("Low kick: thigh and calf",
             "<p>The low kick takes the shortest path to the target. It's the best place to start because it needs very little flexibility.</p>"
             "<ul><li><strong>Target:</strong> the outside of the thigh, a little above the knee. The calf kick lands on the calf below the knee. The knee itself is not a target.</li>"
             "<li><strong>Distance:</strong> just outside punching range. After a cross you're usually in the right spot already and don't need to close the gap.</li>"
             "<li><strong>How to throw it:</strong> take a small step to the outside, pivot on the ball of the standing foot and turn the hips through. The shin lands level or slightly downwards.</li>"
             "<li><strong>Watch out for:</strong> land with the shin, not the foot. If your opponent lifts the leg to check, your foot would otherwise hit a shin or a knee. That's why you set the kick up with your hands.</li></ul>"
             "<p>Low kicks aren't allowed in every kickboxing rule set. Ask before you spar or compete.</p>"),
            ("Body kick (mid kick): ribs, liver, arms",
             "<p>The body kick, also called the mid or middle kick, lands on the torso. In Muay Thai it's one of the most important techniques.</p>"
             "<ul><li><strong>Target:</strong> the side of the body between hip and armpit. The liver sits on the right side of the body, so you reach it with your left leg. A right kick lands on the other side, often on the arm and ribs.</li>"
             "<li><strong>Distance:</strong> about one leg length, so that the shin lands. If only your foot connects, you're too far away. If your thigh connects, you're too close.</li>"
             "<li><strong>How to throw it:</strong> the knee comes up first, then the hips turn over and the leg swings across into the target. You can rise tall on the standing leg as you do it.</li>"
             "<li><strong>Watch out for:</strong> a kick that only travels upwards slides along the arm instead of landing. Pull the leg back straight after impact, otherwise it can be caught.</li></ul>"),
            ("High kick: head and neck",
             "<p>The high kick needs the most flexibility, balance and timing. Work on it once your body kick stays clean even when you're tired.</p>"
             "<ul><li><strong>Target:</strong> the side of the head and neck.</li>"
             "<li><strong>Distance:</strong> similar to the body kick if you want to land the shin. With the instep you can stand slightly further away.</li>"
             "<li><strong>How to throw it:</strong> the standing foot pivots a long way, with the heel pointing roughly at the target on impact. Bring the knee up before you extend the leg, and lean back only as far as you can stay stable.</li>"
             "<li><strong>Watch out for:</strong> the height comes from the hips, not from throwing your back into it. Warm up your hips and hamstrings first. With a partner, only kick to the head lightly and when you've both agreed to it.</li></ul>"
             "<p>One kick often sets up the next: someone who has had to defend a few low or body kicks is more likely to drop their hands. You'll find examples in the <a href=\"/en/kickboxing-combinations.html#3-combinations-with-the-high-kick\">kickboxing combinations with the high kick</a>.</p>"),
        ],
        bag=("Roundhouse kick drills on the heavy bag",
             "<p>These three drills build the kick up on the bag:</p>"
             "<ul><li><strong>Step and pivot:</strong> take only the step, pivot the standing foot and place your shin on the bag slowly. Check yourself: are the hips turned through, is one hand at your face?</li>"
             "<li><strong>Single kick and reset:</strong> kick once, bring the leg back and return to your stance. Only throw the next kick once you're standing still.</li>"
             "<li><strong>Double kick:</strong> kick twice with the same leg, the first one loose, the second with full rotation. This trains balance and rhythm.</li></ul>"
             "<h3>5 rounds just for the kick</h3>"
             "<p>Warm up first, then set the <a href=\"/en/muay-thai-timer.html?rounds=5&round=120&rest=60\">Muay Thai timer to 5 × 2 minutes</a> with 1 minute of rest. Switch sides halfway through every round.</p>"
             "<div class=\"table-wrap\"><table class=\"workout\"><thead><tr><th>Round</th><th>Content</th></tr></thead><tbody>"
             "<tr><td>1</td><td>Step and pivot, very loose, at hip height</td></tr>"
             "<tr><td>2</td><td>Single low kicks, back to your stance after each one</td></tr>"
             "<tr><td>3</td><td>Body kicks, with double kicks for the last 30 seconds</td></tr>"
             "<tr><td>4</td><td>Jab – cross – kick, alternating low and to the body</td></tr>"
             "<tr><td>5</td><td>Any height: only as high as the kick stays clean</td></tr>"
             "</tbody></table></div>"
             "<p>For low kicks you need a long bag that almost reaches the floor. If yours hangs higher, practise them in shadowboxing and kick to the body on the bag. For a full session with teeps, knees and elbows, see the <a href=\"/en/muay-thai-heavy-bag-workout.html\">Muay Thai heavy bag workout</a>.</p>"),
        read_next="<a href=\"/en/muay-thai-heavy-bag-workout.html\">Muay Thai heavy bag workout</a> · <a href=\"/en/muay-thai-combinations.html\">20 Muay Thai combos</a> · <a href=\"/en/kickboxing-combinations.html\">18 kickboxing combinations</a> · <a href=\"/en/kickboxing-training.html\">Kickboxing for beginners</a>",
        mistakes=[
            "<strong>Standing foot not pivoting:</strong> without turning on the ball the hips stay closed – and the knee takes the strain. Practise the pivot without a kick first, with one hand on a wall.",
            "<strong>Kicking too high:</strong> a clean low or mid kick is worth more than a wobbly high kick. Only go higher once you can stand still after the kick.",
            "<strong>Dropping both hands:</strong> both hands down means open for the counter. In slow kicks, make sure one hand touches your cheek.",
            "<strong>Kicking without a set-up:</strong> thrown cold, the kick gets seen and caught – kick off a punch combination instead, for example jab – cross – low kick.",
            "<strong>Wrong distance:</strong> if only your foot ever lands, the step forward is missing. Find your distance on the bag again after every kick instead of standing still.",
            "<strong>Only snapping from the knee:</strong> the kick slaps but has little weight behind it. Let the hips turn through the target instead of braking at the bag.",
            "<strong>Not resetting:</strong> return to your <a href=\"/en/boxing-stance.html\">stance</a> immediately after the kick instead of letting the leg drop in front.",
        ],
        train="Without a bag, practise the kick in shadowboxing: half speed, a clean pivot, and put the leg back down deliberately. Your knee shouldn't have to stop the swing on its own. Once the single kick works, add it to your punches. The <a href=\"/en/boxing-combo-generator.html?sport=kickboxing&level=beginner\">combo generator</a> in kickboxing mode gives you combinations with low kicks and body kicks. For sorted lists, see the <a href=\"/en/kickboxing-combinations.html\">kickboxing combinations</a> and the <a href=\"/en/muay-thai-combinations.html\">Muay Thai combos</a>.",
        faq=[
            ("Do you kick with the shin or the foot in a roundhouse kick?",
             "Both work. The shin gives more power and is more robust, the instep more reach. In Muay Thai the shin is standard."),
            ("How high should beginners kick?",
             "As high as you can kick cleanly and with balance. Low and mid kicks are a better start for beginners than high kicks."),
            ("Why do you pivot the standing foot?",
             "Pivoting on the ball opens the hips. Without it you kick with the leg only, lose power and strain the knee."),
            ("What is the difference between a low kick, a mid kick and a high kick?",
             "The basic movement is the same, only the target changes: the low kick goes to the thigh or calf, the mid kick (body kick) to the torso, the high kick to the head and neck. The higher the kick, the more flexibility and balance you need."),
            ("Can you practise the roundhouse kick without a heavy bag?",
             "Yes. You can learn the step, pivot and balance well in shadowboxing or with one hand on a wall. Kick loosely, because nothing absorbs the swing. For distance and impact you'll need a bag or pads later on."),
            ("Does kicking hurt your shins at first?",
             "Some uncomfortable pressure on the shin is normal at first. Start light, build up slowly and use shin guards if you need them. Sharp or lasting pain is not normal: stop and have it checked."),
        ],
    ),
))

ORDER = ["stance", "jab", "cross", "hook", "uppercut", "block", "kick"]
BYKEY = {t["key"]: t for t in T}

HUB = dict(
    de=dict(
        slug="box-techniken.html",
        title="Boxtechniken lernen: 7 Grundtechniken im 3D-Video",
        desc="Boxtechniken lernen mit 3D-Clips: Stellung, Jab, Cross, Haken, Uppercut, Blocken und Roundhouse Kick – Schritt für Schritt erklärt, mit typischen Fehlern.",
        h1='<span class="accent">Boxtechniken</span> lernen: 7 Grundtechniken im 3D-Video',
        crumb="Techniken",
        lead="Sieben Grundtechniken für Boxen, Kickboxen und Muay Thai – jede in kurzen 3D-Clips, in denen weiße Ringe genau den Körperteil markieren, auf den es gerade ankommt. Die Clips stammen aus den Lernvideos der Combat-Coach-App.",
        order_h2="In welcher Reihenfolge lernen?",
        order="<ol><li><strong>Stellung</strong> – ohne stabile Basis funktioniert kein Schlag.</li><li><strong>Jab und Cross</strong> – die Eins-Zwei ist das Fundament fast jeder Kombination.</li><li><strong>Haken und Uppercut</strong> – die Schläge für die Halb- und Innendistanz.</li><li><strong>Blocken</strong> – sobald du mit Partner trainierst, brauchst du eine Deckung, die hält.</li><li><strong>Roundhouse Kick</strong> – der erste Kick, wenn du Kickboxen oder Muay Thai trainierst.</li></ol><p>Wenn die Technik sitzt, kommt der nächste Schritt: Kombinationen auf Ansage schlagen. Dafür gibt es den <a href=\"/box-kombinationen-generator.html\">Kombinations-Generator</a> und den <a href=\"/box-timer.html\">Box-Timer</a> im Browser.</p>",
        faq=[
            ("Welche Boxtechniken sollte man zuerst lernen?",
             "Zuerst die Grundstellung, dann Jab und Cross. Haken, Uppercut und Verteidigung bauen darauf auf."),
            ("Kann man Boxtechniken zu Hause lernen?",
             "Die Bewegungen ja – mit Videos, Spiegel und Schattenboxen. Für Korrekturen durch einen Trainer und für Sparring brauchst du langfristig ein Gym."),
        ],
    ),
    en=dict(
        slug="boxing-techniques.html",
        title="Boxing Techniques: 7 Fundamentals in 3D Video",
        desc="Learn boxing techniques with 3D clips: stance, jab, cross, hook, uppercut, blocking and the roundhouse kick – explained step by step, with common mistakes.",
        h1='Learn <span class="accent">boxing techniques</span>: 7 fundamentals in 3D video',
        crumb="Techniques",
        lead="Seven fundamental techniques for boxing, kickboxing and Muay Thai – each in short 3D clips where white rings highlight exactly the body part that matters at that moment. The clips come from the training videos in the Combat Coach app.",
        order_h2="In what order should you learn them?",
        order="<ol><li><strong>Stance</strong> – no punch works without a stable base.</li><li><strong>Jab and cross</strong> – the one-two is the foundation of almost every combination.</li><li><strong>Hook and uppercut</strong> – the punches for mid and close range.</li><li><strong>Blocking</strong> – once you train with a partner, you need a guard that holds.</li><li><strong>Roundhouse kick</strong> – the first kick if you train kickboxing or Muay Thai.</li></ol><p>Once the technique is there, the next step is throwing combinations on command. That's what the <a href=\"/en/boxing-combo-generator.html\">combo generator</a> and the <a href=\"/en/boxing-timer.html\">boxing timer</a> in your browser are for.</p>",
        faq=[
            ("Which boxing techniques should you learn first?",
             "Stance first, then the jab and cross. Hook, uppercut and defence build on those."),
            ("Can you learn boxing techniques at home?",
             "The movements, yes – with videos, a mirror and shadowboxing. For corrections from a coach and for sparring you'll need a gym in the long run."),
        ],
    ),
)

L = dict(
    de=dict(lang="de", home="/", home_name="Combat Coach", get="App laden", byline_pre="Vom", founder="Gründer &amp; Entwickler",
            about="/ueber-uns.html", updated="Aktualisiert am " + DATE_DE, mistakes="Typische Fehler", train="So trainierst du",
            faq="Häufige Fragen", steps_h2="Schritt für Schritt", toc="Auf dieser Seite", cue_label="Einblendung im Clip:", ring_label="Weiß markiert:",
            more_tech="Weitere Techniken", hub_crumb="Techniken",
            strip='3D-Lernvideos zu jeder Technik und Kombinationen auf Ansage: <a href="{u}" target="_blank" rel="noopener">Combat Coach kostenlos im App Store laden</a>.',
            cta_h="Techniken in der App", cta_p="In Combat Coach findest du die kompletten 3D-Lernvideos mit Erklärung – und trainierst die Techniken danach in Runden mit Combo-Ansage. Jetzt im App Store, Android folgt bald.",
            cta_btn="Im App Store laden", read_next="Weiterlesen", generator="/box-kombinationen-generator.html", timer="/box-timer.html",
            guides="/ratgeber.html", guides_name="Ratgeber", video_hint="Clip antippen zum Pausieren.",
            clip_word="Clip"),
    en=dict(lang="en", home="/en/", home_name="Combat Coach", get="Get the app", byline_pre="By the", founder="founder &amp; developer",
            about="/en/about.html", updated="Updated " + DATE_EN, mistakes="Common mistakes", train="How to train it",
            faq="FAQ", steps_h2="Step by step", toc="On this page", cue_label="On-screen cue:", ring_label="Highlighted in white:",
            more_tech="More techniques", hub_crumb="Techniques",
            strip='3D training videos for every technique and combos called out: <a href="{u}" target="_blank" rel="noopener">get Combat Coach free on the App Store</a>.',
            cta_h="Techniques in the app", cta_p="Combat Coach has the full 3D training videos with explanations – then you drill the techniques in rounds with combo callouts. Now on the App Store, Android coming soon.",
            cta_btn="Download on the App Store", read_next="Read next", generator="/en/boxing-combo-generator.html", timer="/en/boxing-timer.html",
            guides="/en/guides.html", guides_name="Guides", video_hint="Tap a clip to pause it.",
            clip_word="Clip"),
)


def url(lang, slug):
    return f"{SITE}/{slug}" if lang == "de" else f"{SITE}/en/{slug}"


def path(lang, slug):
    return f"/{slug}" if lang == "de" else f"/en/{slug}"


def slugify(s):
    s = s.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def nice_date(lang, iso):
    y, m, day = iso.split("-")
    de = "Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split()
    en = "January February March April May June July August September October November December".split()
    return f"{int(day)}. {de[int(m) - 1]} {y}" if lang == "de" else f"{int(day)} {en[int(m) - 1]} {y}"


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def head(lang, d, other_url, de_url, ld, css, more_css=""):
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />

  <title>{html.escape(d['title'], quote=False)}</title>
  <meta name="description" content="{html.escape(d['desc'])}" />
  <meta name="theme-color" content="#000000" />
  <meta name="apple-itunes-app" content="app-id=6744414102" />
  <link rel="canonical" href="{url(lang, d['slug'])}" />
  <link rel="alternate" hreflang="de" href="{de_url}" />
  <link rel="alternate" hreflang="en" href="{other_url if lang == 'de' else url(lang, d['slug'])}" />
  <link rel="alternate" hreflang="x-default" href="{de_url}" />
  <meta property="og:title" content="{html.escape(d['title'])}" />
  <meta property="og:description" content="{html.escape(d['desc'])}" />
  <meta property="og:type" content="article" />
  <meta property="og:url" content="{url(lang, d['slug'])}" />
  <meta property="og:image" content="{d.get('og', SITE + '/og-image.png')}" />
  <meta property="og:site_name" content="Combat Coach" />
  <meta name="twitter:card" content="summary_large_image" />

  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
  </script>

{css}{EXTRA_CSS}{more_css}  </style>
  <script type="speculationrules">{{"prefetch":[{{"where":{{"href_matches":"/*"}},"eagerness":"moderate"}}]}}</script>
</head>
<body>

  <header class="site-header">
    <div class="nav">
      <a href="{L[lang]['home']}" class="brand" aria-label="Combat Coach">
        <img src="/assets/logo-128.webp" alt="Combat Coach" width="128" height="127" />
        <strong>Combat Coach</strong>
      </a>
      <a class="nav-app" href="{APP.format(ct='website-header')}" target="_blank" rel="noopener">{L[lang]['get']}</a>
      <div class="lang-switch" role="group" aria-label="Sprache / Language">
        {'<span class="lang-btn is-active">DE</span>' if lang == 'de' else f'<a class="lang-btn" href="{de_url.replace(SITE, "")}">DE</a>'}
        {f'<a class="lang-btn" href="{other_url.replace(SITE, "")}">EN</a>' if lang == 'de' else '<span class="lang-btn is-active">EN</span>'}
      </div>
    </div>
  </header>
"""


def article_ld(lang, d, crumbs):
    art = {
        "@type": "Article",
        "headline": d["title"],
        "description": d["desc"],
        "image": d.get("og", SITE + "/og-image.png"),
        "author": {"@type": "Person", "name": "Stephan Koenig",
                   "url": SITE + ("/ueber-uns.html" if lang == "de" else "/en/about.html")},
        "publisher": {"@type": "Organization", "name": "Combat Coach",
                      "logo": {"@type": "ImageObject", "url": SITE + "/og-image.png"}},
        "datePublished": DATE, "dateModified": d.get("updated", DATE),
        "mainEntityOfPage": url(lang, d["slug"]), "inLanguage": lang,
    }
    bc = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}
    faq = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}
    return art, faq, bc


def faq_html(d):
    out = []
    for q, a in d["faq"]:
        out.append(f"""      <details>
        <summary><h3>{html.escape(q, quote=False)}</h3><span class="chev" aria-hidden="true"></span></summary>
        <div class="body"><p>{html.escape(a, quote=False)}</p></div>
      </details>""")
    return "\n".join(out)


def tnav(lang, current):
    links = []
    for k in ORDER:
        d = BYKEY[k][lang]
        cur = ' aria-current="page"' if k == current else ""
        links.append(f'<a href="{path(lang, d["slug"])}"{cur}>{html.escape(d["nav"], quote=False)}</a>')
    return '      <nav class="tnav" aria-label="' + L[lang]["more_tech"] + '">' + "".join(links) + "</nav>\n"


def cta(lang):
    l = L[lang]
    return f"""      <div class="cta-box">
        <img src="/assets/logo-128.webp" alt="Combat Coach" width="128" height="127" />
        <h2>{l['cta_h']}</h2>
        <p>{l['cta_p']}</p>
        <a href="{APP.format(ct='website-technique')}" class="btn" target="_blank" rel="noopener">{l['cta_btn']}</a>
      </div>
"""


def tech_page(t, lang, shells):
    d, l = t[lang], L[lang]
    de, en = t["de"], t["en"]
    hub = HUB[lang]
    d = dict(d, og=f"{SITE}/videos/{d['steps'][0][0]}.webp")
    crumbs = [("Combat Coach", SITE + l["home"]), (l["hub_crumb"], url(lang, hub["slug"])), (d["crumb"], url(lang, d["slug"]))]
    art, faq, bc = article_ld(lang, d, crumbs)
    videos = []
    for clip, cue, h3, text in d["steps"]:
        videos.append({
            "@type": "VideoObject",
            "name": f"{d['crumb']}: {h3}",
            "description": text,
            "thumbnailUrl": f"{SITE}/videos/{clip}.webp",
            "contentUrl": f"{SITE}/videos/{clip}.mp4",
            "uploadDate": DATE + "T08:00:00+01:00",
            "duration": f"PT{duration(clip)}S",
            "inLanguage": lang,
        })
    ld = {"@context": "https://schema.org", "@graph": [art] + videos + [faq, bc]}
    css, tail = shells[lang]
    updated = l["updated"]
    if "updated" in d:
        old = DATE_DE if lang == "de" else DATE_EN
        assert old in updated
        updated = updated.replace(old, nice_date(lang, d["updated"]))
    sections = d.get("sections", [])
    bag = [d["bag"]] if "bag" in d else []

    def toc_items(items):
        return "".join(f"""          <li><a href="#{slugify(h)}">{html.escape(h, quote=False)}</a></li>\n""" for h, _ in items)

    def blocks(items):
        return "".join(f"""      <h2 id="{slugify(h)}">{html.escape(h, quote=False)}</h2>\n      {body}\n\n""" for h, body in items)

    read_next = f"""      <p><strong>{l['read_next']}:</strong> {d['read_next']}</p>\n\n""" if "read_next" in d else ""
    out = [head(lang, d, url("en", en["slug"]), url("de", de["slug"]), ld, css, TABLE_CSS if bag or any("table-wrap" in h for _, h in sections) else "")]
    ids = dict(steps=slugify(l["steps_h2"]), extra=slugify(d["extra_h2"]), mistakes=slugify(l["mistakes"]),
               train=slugify(l["train"]), faq=slugify(l["faq"]))
    out.append(f"""
  <article>
    <div class="container">
      <nav class="crumb" aria-label="Breadcrumb"><a href="{l['home']}">Combat Coach</a> / <a href="{path(lang, hub['slug'])}">{l['hub_crumb']}</a> / {html.escape(d['crumb'], quote=False)}</nav>
      <h1>{d['h1']}</h1>
      <p class="byline">{l['byline_pre']} <a href="{l['about']}">{l['founder']}</a> von Combat Coach · {updated}</p>
      <p class="lead">{d['lead']}</p>
      <p class="app-strip">{l['strip'].format(u=APP.format(ct='website-technique-top'))}</p>

      <nav class="toc" aria-label="{l['toc']}">
        <p class="toc__title">{l['toc']}</p>
        <ol>
          <li><a href="#{ids['steps']}">{l['steps_h2']}</a></li>
          <li><a href="#{ids['extra']}">{html.escape(d['extra_h2'], quote=False)}</a></li>
{toc_items(sections)}          <li><a href="#{ids['mistakes']}">{l['mistakes']}</a></li>
{toc_items(bag)}          <li><a href="#{ids['train']}">{l['train']}</a></li>
          <li><a href="#{ids['faq']}">{l['faq']}</a></li>
        </ol>
      </nav>

      <h2 id="{ids['steps']}">{l['steps_h2']}</h2>
      <p>{l['video_hint']}{d.get('watch', '')}</p>
      <div class="steps">
""")
    if lang == "en":
        out[-1] = out[-1].replace(" von Combat Coach", " of Combat Coach")
    for clip, cue, h3, text in d["steps"]:
        alt = f"{d['crumb']}: {h3}"
        cap = (f"{l['cue_label']} <span class=\"cue\">{html.escape(cue, quote=False)}</span>" if cue
               else f"{l['ring_label']} {html.escape(h3, quote=False)}")
        out.append(f"""        <div class="step">
          <h3>{html.escape(h3, quote=False)}</h3>
          <figure class="clip">
            <video muted loop playsinline preload="none" poster="/videos/{clip}.webp" width="960" height="540" aria-label="{html.escape(alt)}"><source src="/videos/{clip}.mp4" type="video/mp4" /></video>
            <figcaption>{cap}</figcaption>
          </figure>
          <p>{text}</p>
        </div>
""")
    out.append("      </div>\n")
    out.append(f"""
      <h2 id="{ids['extra']}">{html.escape(d['extra_h2'], quote=False)}</h2>
      {d['extra']}

{blocks(sections)}      <h2 id="{ids['mistakes']}">{l['mistakes']}</h2>
      <ul>
{chr(10).join('        <li>' + m + '</li>' for m in d['mistakes'])}
      </ul>

{blocks(bag)}      <h2 id="{ids['train']}">{l['train']}</h2>
      <p>{d['train']}</p>

      <h2 id="{ids['faq']}">{l['faq']}</h2>
{faq_html(d)}

{read_next}{tnav(lang, t['key'])}
{cta(lang)}    </div>
  </article>

""")
    out.append(tail.replace("</body>", CLIP_JS + "</body>"))
    return "".join(out)


def hub_page(lang, shells):
    d, l = HUB[lang], L[lang]
    d = dict(d, og=f"{SITE}/videos/jab-shoulder.webp")
    crumbs = [("Combat Coach", SITE + l["home"]), (d["crumb"], url(lang, d["slug"]))]
    art, faq, bc = article_ld(lang, d, crumbs)
    il = {"@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": BYKEY[k][lang]["title"],
         "url": url(lang, BYKEY[k][lang]["slug"])} for i, k in enumerate(ORDER)]}
    ld = {"@context": "https://schema.org", "@graph": [art, il, faq, bc]}
    css, tail = shells[lang]
    cards = []
    for k in ORDER:
        td = BYKEY[k][lang]
        clip = td["steps"][0][0] if k != "jab" else "jab-shoulder"
        cards.append(f"""        <a class="tcard" href="{path(lang, td['slug'])}">
          <img src="/videos/{clip}.webp" alt="{html.escape(td['crumb'])}" width="960" height="540" loading="lazy" decoding="async" />
          <span><strong>{html.escape(td['nav'], quote=False)}</strong>{html.escape(td['card'], quote=False)}</span>
        </a>""")
    page = head(lang, d, url("en", HUB["en"]["slug"]), url("de", HUB["de"]["slug"]), ld, css)
    by = f"{l['byline_pre']} <a href=\"{l['about']}\">{l['founder']}</a> {'von' if lang == 'de' else 'of'} Combat Coach · {l['updated']}"
    page += f"""
  <article>
    <div class="container">
      <nav class="crumb" aria-label="Breadcrumb"><a href="{l['home']}">Combat Coach</a> / {d['crumb']}</nav>
      <h1>{d['h1']}</h1>
      <p class="byline">{by}</p>
      <p class="lead">{d['lead']}</p>
      <p class="app-strip">{l['strip'].format(u=APP.format(ct='website-technique-top'))}</p>

      <div class="tgrid">
{chr(10).join(cards)}
      </div>

      <h2 id="{slugify(d['order_h2'])}">{d['order_h2']}</h2>
      {d['order']}

      <h2 id="{slugify(l['faq'])}">{l['faq']}</h2>
{faq_html(d)}

      <p><strong>{l['read_next']}:</strong> <a href="{l['guides']}">{l['guides_name']}</a> · <a href="{l['generator']}">{'Kombinations-Generator' if lang == 'de' else 'Combo generator'}</a> · <a href="{l['timer']}">{'Box-Timer' if lang == 'de' else 'Boxing timer'}</a> · {'<a href="/jab-video.html">Jab-Video</a> · <a href="/cross-video.html">Cross-Video</a>' if lang == 'de' else '<a href="/en/jab-video.html">Jab video</a> · <a href="/en/cross-video.html">Cross punch video</a>'}</p>

{cta(lang)}    </div>
  </article>

"""
    page += tail
    return page


def main():
    shells = {"de": shell("rundenzeiten-boxen.html"), "en": shell("en/boxing-round-length.html")}
    written = []
    for t in T:
        for lang in ("de", "en"):
            p = ROOT / ("" if lang == "de" else "en") / t[lang]["slug"]
            p.write_text(tech_page(t, lang, shells), encoding="utf-8")
            written.append(p)
    for lang in ("de", "en"):
        p = ROOT / ("" if lang == "de" else "en") / HUB[lang]["slug"]
        p.write_text(hub_page(lang, shells), encoding="utf-8")
        written.append(p)
    for p in written:
        print(p.relative_to(ROOT))


if __name__ == "__main__":
    main()
