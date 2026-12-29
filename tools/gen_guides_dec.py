#!/usr/bin/env python3
"""Erzeugt die Ratgeber aus der SEO-Runde Dezember 2026 (DE + EN):
- muay-thai-kombinationen.html / en/muay-thai-combinations.html
- mma-striking-training.html / en/mma-striking-training.html
- box-app-checkliste.html / en/boxing-app-checklist.html

Nutzt Kopf/Footer/CSS von tools/gen_technique_pages.py (gleiches Aussehen wie die Technik-Seiten).
Aufruf: python3 tools/gen_guides_dec.py   (ueberschreibt die Zielseiten - Texte hier aendern)
"""
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_technique_pages as g  # noqa: E402

ROOT = g.ROOT
SITE = g.SITE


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


def build(lang, d, other_slug, shells, hub_name):
    l = g.L[lang]
    crumbs = [("Combat Coach", SITE + l["home"]), (hub_name, SITE + l["guides"]), (d["crumb"], g.url(lang, d["slug"]))]
    art, faq, bc = g.article_ld(lang, d, crumbs)
    ld = {"@context": "https://schema.org", "@graph": [art, faq, bc]}
    css, tail = shells[lang]
    de_url = g.url("de", d["slug"] if lang == "de" else other_slug)
    en_url = g.url("en", other_slug if lang == "de" else d["slug"])
    page = g.head(lang, d, en_url, de_url, ld, css)
    toc = "\n".join(f'          <li><a href="#{g.slugify(h)}">{html.escape(h, quote=False)}</a></li>' for h, _ in d["sections"])
    toc += f'\n          <li><a href="#{g.slugify(l["faq"])}">{l["faq"]}</a></li>'
    body = "\n".join(f'      <h2 id="{g.slugify(h)}">{html.escape(h, quote=False)}</h2>\n{c}' for h, c in d["sections"])
    by_of = "von" if lang == "de" else "of"
    page += f"""
  <article>
    <div class="container">
      <nav class="crumb" aria-label="Breadcrumb"><a href="{l['home']}">Combat Coach</a> / <a href="{l['guides']}">{hub_name}</a> / {html.escape(d['crumb'], quote=False)}</nav>
      <h1>{d['h1']}</h1>
      <p class="byline">{l['byline_pre']} <a href="{l['about']}">{l['founder']}</a> {by_of} Combat Coach · {l['updated']}</p>
      <p class="lead">{d['lead']}</p>
      <p class="app-strip">{d['strip'].format(u=g.APP.format(ct='website-guide-top'))}</p>

      <nav class="toc" aria-label="{l['toc']}">
        <p class="toc__title">{l['toc']}</p>
        <ol>
{toc}
        </ol>
      </nav>

{body}

      <h2 id="{g.slugify(l['faq'])}">{l['faq']}</h2>
{g.faq_html(d)}

      <p><strong>{l['read_next']}:</strong> {d['read_next']}</p>

      <div class="cta-box">
        <img src="/assets/logo-128.webp" alt="Combat Coach" width="128" height="127" />
        <h2>{d['cta_h']}</h2>
        <p>{d['cta_p']}</p>
        <a href="{g.APP.format(ct='website-guide')}" class="btn" target="_blank" rel="noopener">{l['cta_btn']}</a>
      </div>
    </div>
  </article>

"""
    page += tail
    return page


# ---------------------------------------------------------------------------
# Muay-Thai-Kombinationen
# ---------------------------------------------------------------------------
GEN_DE = "/box-kombinationen-generator.html?sport=muaythai&level={}"
GEN_EN = "/en/boxing-combo-generator.html?sport=muaythai&level={}"

MT_DE = dict(
    slug="muay-thai-kombinationen.html", crumb="Muay-Thai-Kombinationen",
    title="Muay-Thai-Kombinationen: 20 Combos, leicht bis schwer", updated="2026-12-29",
    desc="20 Muay-Thai-Kombinationen als Liste, von leicht bis schwer: mit Kicks, Teep, Knien und Ellbogen. Für Boxsack, Pratzen und Schattenboxen erklärt.",
    h1='<span class="accent">Muay-Thai-Kombinationen</span>: 20 Combos nach Ziel sortiert',
    lead="Gute Muay-Thai-Kombinationen verbinden <strong>Schläge, Tritte, Knie und Ellbogen</strong> so, dass eine Technik die nächste vorbereitet: Die Hände ziehen die Deckung hoch, der Kick trifft darunter. Hier sind 20 Kombinationen, sortiert nach dem, was sie erreichen sollen – mit kurzer Erklärung, warum sie funktionieren.",
    strip='Combos auf Ansage statt ablesen: <a href="{u}" target="_blank" rel="noopener">Combat Coach kostenlos im App Store laden</a> – oder sofort im Browser mit dem <a href="/box-kombinationen-generator.html?sport=muaythai&level=beginner">Kombinations-Generator</a>.',
    sections=[
        ("Alle 20 Kombinationen auf einen Blick", "<p>Fang mit der ersten Reihe an und nimm erst Neues dazu, wenn du die Kombinationen flüssig und ohne Pause schlägst. 1 ist der Jab, 2 der Cross, 3 der Haken der Führhand.</p>\n" + table(
            ["Level", "Kombinationen"],
            [["Leicht", "1 – 2 – Low Kick<br>1 – Low Kick<br>1 – Teep<br>Teep – Teep<br>Teep – 1 – 2<br>1 – 2 – Body Kick<br>1 – 2 – Knie"],
             ["Mittel", "1 – 2 – 3 – Low Kick<br>2 – Low Kick (vorderes Bein)<br>2 – Body Kick (vorderes Bein)<br>Teep – Body Kick<br>Teep – 2 – Low Kick<br>Body Kick – 2<br>Check – Low Kick"],
             ["Schwer", "1 – 2 – High Kick<br>1 – 2 – Ellbogen<br>3 – Ellbogen<br>Ellbogen – Knie<br>Parade – 2 – Low Kick<br>Zurücklehnen – Body Kick"]])
         + "<p>Warum jede Kombination funktioniert, steht weiter unten, sortiert nach Ziel.</p>\n"),
        ("Die Notation", "<p>Schläge werden wie im Boxen nummeriert, alles andere mit Namen. So stehen die Kombinationen auch im <a href=\"/box-kombinationen-generator.html?sport=muaythai&level=beginner\">Kombinations-Generator</a>:</p>\n" + table(
            ["Kürzel", "Technik"],
            [["1", "Jab (Führhand)"], ["2", "Cross (Schlaghand)"], ["3", "Haken der Führhand"], ["Low Kick", "Roundhouse auf Oberschenkel oder Wade"], ["Body Kick", "Roundhouse zum Körper"], ["High Kick", "Roundhouse zum Kopf"], ["Teep", "Stoßtritt mit der Fußsohle"], ["Ellbogen / Knie", "Nahdistanz-Techniken"]])
         + "<p>Alle Kombinationen sind für die Normalauslage (linker Fuß vorn) beschrieben. Als Rechtsausleger (rechter Fuß vorn) tauschst du die Seiten.</p>\n"),
        ("Low Kick vorbereiten", "<p>Der Low Kick trifft am besten, wenn der Gegner gerade auf Schläge reagiert. Deshalb kommt er fast immer <strong>am Ende</strong> einer Handkombination.</p>\n" + table(
            ["Kombination", "Warum sie funktioniert"],
            [["1 – 2 – Low Kick", "Der Klassiker: Der Cross hält die Deckung oben, der Kick mit dem hinteren Bein folgt in dieselbe Drehrichtung."],
             ["1 – 2 – 3 – Low Kick", "Der Haken dreht deine Hüfte zurück. So hast du wieder Schwung für den Low Kick mit dem hinteren Bein."],
             ["1 – Low Kick", "Kurz und schnell: Der Jab nimmt die Sicht, der Kick folgt ohne Pause."],
             ["2 – Low Kick (vorderes Bein)", "Gegenläufige Drehung: Der Cross dreht die Hüfte in die eine Richtung, der Kick mit dem vorderen Bein in die andere."],
             ["Teep – 2 – Low Kick", "Der Teep stoppt den Gegner, der Cross zieht seine Deckung hoch, der Low Kick trifft darunter."]])),
        ("Mit dem Teep arbeiten", "<p>Der Teep ist der Jab des Muay Thai: Er hält Distanz, bricht den Rhythmus und öffnet die Deckung für alles, was danach kommt.</p>\n" + table(
            ["Kombination", "Warum sie funktioniert"],
            [["Teep – Teep", "Der erste stoppt, der zweite schiebt nach – trainiert Gleichgewicht auf einem Bein."],
             ["1 – Teep", "Der Jab lenkt nach oben ab, der Teep trifft in den Bauch."],
             ["Teep – 1 – 2", "Teep zum Distanz-Messen, danach mit den Händen hinterher."],
             ["Teep – Body Kick", "Erst wegschieben, dann im richtigen Abstand mit dem Schienbein treffen."]])),
        ("Zum Körper", "<p>Treffer zum Körper ermüden und lassen die Deckung sinken – danach öffnet sich der Kopf.</p>\n" + table(
            ["Kombination", "Warum sie funktioniert"],
            [["2 – Body Kick (vorderes Bein)", "Wie beim Low Kick: Der Cross lädt die Gegendrehung für den Kick mit dem vorderen Bein."],
             ["1 – 2 – Body Kick", "Die Hände ziehen die Arme hoch, der Kick trifft unter den Ellbogen."],
             ["Body Kick – 2", "Der Gegner senkt nach dem Kick den Arm – der Cross geht über die Deckung."],
             ["1 – 2 – High Kick", "Für Fortgeschrittene: Nach zwei Treffern zur Mitte rechnet der Gegner nicht mit dem Kopf."]])),
        ("Ellbogen und Knie in der Nahdistanz", "<p>Wenn die Distanz zu kurz für Kicks ist, entscheiden Ellbogen und Knie. Am Sack mit Bedacht üben – beide Techniken verzeihen schlechte Ausführung nicht.</p>\n" + table(
            ["Kombination", "Warum sie funktioniert"],
            [["1 – 2 – Ellbogen", "Die Geraden bringen dich nah heran, der Ellbogen schließt in der kürzesten Distanz ab."],
             ["3 – Ellbogen", "Aus dem Haken heraus ist der Ellbogen der nächste, noch kürzere Weg."],
             ["1 – 2 – Knie", "Aus der Schlagdistanz einen halben Schritt vor, dann das Knie aus der Hüfte."],
             ["Ellbogen – Knie", "Reine Nahdistanz: Der Ellbogen bricht die Deckung, das Knie geht zur Mitte."]])),
        ("Konter", "<p>Konter trainierst du alleine als Bewegungsablauf: erst die Verteidigung, dann sofort die Antwort. Das Timing gegen echte Angriffe kommt nur mit Partner.</p>\n" + table(
            ["Kombination", "Warum sie funktioniert"],
            [["Check – Low Kick", "Nach dem Abblocken eines Low Kicks mit dem Schienbein steht der Gegner kurz auf einem Bein."],
             ["Parade – 2 – Low Kick", "Jab des Gegners zur Seite lenken, mit dem Cross antworten und mit dem Kick abschließen."],
             ["Zurücklehnen – Body Kick", "Dem Schlag nach hinten ausweichen; das Gewicht liegt hinten und lädt den Kick."]])),
        ("Pratzen, Sack oder Schattenboxen?", "<p>Dieselben Kombinationen trainieren je nach Übung etwas anderes:</p><ul>"
         "<li><strong>An den Pratzen:</strong> Einer hält, einer schlägt. Sprecht vor jeder Runde ab, welche zwei oder drei Kombinationen drankommen. Gut für den Anfang: 1 – 2 – Low Kick, 1 – 2 – Body Kick und Teep – 1 – 2. Der Haltende bleibt fest stehen und gibt leichten Gegendruck. Low Kicks nur mit passendem Polster halten, nie mit dem ungeschützten Bein.</li>"
         "<li><strong>Am <a href=\"/muay-thai-boxsack-training.html\">Boxsack</a>:</strong> Hier übst du Kraft und Distanz. Triff mit dem Schienbein und stell den Fuß nach jedem Kick wieder in die Stellung zurück.</li>"
         "<li><strong>Beim Schattenboxen:</strong> Hier zählen Gleichgewicht und saubere Übergänge. Kick mit halber Kraft, weil nichts den Schwung abfängt. Nimm kurze Kombinationen wie 1 – Teep und 1 – 2 – Knie.</li></ul>\n"),
        ("So trainierst du die Kombinationen", "<p>Nimm dir pro Runde eine Gruppe vor – etwa nur Low-Kick-Setups – und schlag jede Kombination zuerst langsam, dann im Wettkampftempo. Ein bewährter Aufbau mit dem <a href=\"/muay-thai-timer.html?rounds=5&rest=60\">Muay-Thai-Timer</a>:</p>\n" + table(
            ["Runde", "Inhalt"],
            [["1", "Schattenboxen: Low Kick vorbereiten"], ["2", "Schattenboxen: Teep und Körper"], ["3", "Sack: alle Kombinationen gemischt"], ["4", "Sack: Ellbogen und Knie"], ["5", "Auf Ansage: Generator auf Mittel"]])
         + "<p>Für die letzte Runde lässt du dir die Kombinationen zufällig ansagen – auf <a href=\"" + GEN_DE.format("beginner") + "\">Einsteiger</a>, <a href=\"" + GEN_DE.format("intermediate") + "\">Mittel</a> oder <a href=\"" + GEN_DE.format("advanced") + "\">Fortgeschritten</a>. Wie der Roundhouse Kick selbst sauber aussieht, zeigt die <a href=\"/roundhouse-kick-technik.html\">Roundhouse-Kick-Technik im 3D-Video</a>.</p>\n"),
    ],
    faq=[
        ("Welche Muay-Thai-Kombination sollte man zuerst lernen?",
         "Jab – Cross – Low Kick. Sie verbindet Hände und Beine, trainiert die Hüftdrehung und ist die Grundlage für fast alle weiteren Kombinationen."),
        ("Warum endet eine Muay-Thai-Kombination oft mit einem Kick?",
         "Nach den Schlägen ist die Deckung des Gegners oben beschäftigt, der Kick trifft darunter. Außerdem vergrößert ein Kick die Distanz, sodass du nach der Kombination nicht im Gegenangriff stehst."),
        ("Kann man Muay-Thai-Kombinationen alleine trainieren?",
         "Ja, als Schattenboxen und am Sack. Am besten lässt du sie dir ansagen, damit du reagierst statt abzulesen. Konter und Clinch brauchen langfristig einen Partner."),
    ],
    read_next='<a href="/muay-thai-boxsack-training.html">Muay Thai am Boxsack</a> · <a href="/muay-thai-training.html">Muay Thai lernen</a> · <a href="/roundhouse-kick-technik.html">Roundhouse Kick im 3D-Video</a> · <a href="/muay-thai-timer.html">Muay-Thai-Timer</a> · <a href="/kickboxen-training.html">Kickboxen für Anfänger</a>',
    cta_h="Muay Thai mit Ansage",
    cta_p="Combat Coach sagt dir Muay-Thai-Kombinationen mit Kicks, Knien und Ellbogen an und führt deine Runden – zu Hause, am Sack oder im Gym. Jetzt im App Store, Android folgt bald.",
)

MT_EN = dict(
    slug="muay-thai-combinations.html", crumb="Muay Thai combos",
    title="Muay Thai Combos: 20 Combinations, Beginner to Advanced", updated="2026-12-29",
    desc="A list of 20 Muay Thai combos from beginner to advanced: kicks, teeps, knees and elbows, each explained. For the heavy bag, pads and shadow boxing.",
    h1='<span class="accent">Muay Thai combos</span>: 20 combinations sorted by goal',
    lead="Good Muay Thai combinations link <strong>punches, kicks, knees and elbows</strong> so that one technique sets up the next: the hands draw the guard up, the kick lands underneath. Here are 20 combinations sorted by what they're meant to achieve – each with a short explanation of why it works.",
    strip='Combos called out instead of read off a list: <a href="{u}" target="_blank" rel="noopener">get Combat Coach free on the App Store</a> – or start right now in your browser with the <a href="/en/boxing-combo-generator.html?sport=muaythai&level=beginner">combo generator</a>.',
    sections=[
        ("All 20 combos at a glance", "<p>Start with the first row and only add new combos once these flow without a pause. 1 is the jab, 2 the cross, 3 the lead hook.</p>\n" + table(
            ["Level", "Combinations"],
            [["Beginner", "1 – 2 – low kick<br>1 – low kick<br>1 – teep<br>Teep – teep<br>Teep – 1 – 2<br>1 – 2 – body kick<br>1 – 2 – knee"],
             ["Intermediate", "1 – 2 – 3 – low kick<br>2 – low kick (lead leg)<br>2 – body kick (lead leg)<br>Teep – body kick<br>Teep – 2 – low kick<br>Body kick – 2<br>Check – low kick"],
             ["Advanced", "1 – 2 – high kick<br>1 – 2 – elbow<br>3 – elbow<br>Elbow – knee<br>Parry – 2 – low kick<br>Lean back – body kick"]])
         + "<p>Why each combo works is explained further down, sorted by goal.</p>\n"),
        ("The notation", "<p>Punches are numbered as in boxing, everything else is named. That's also how the combinations appear in the <a href=\"/en/boxing-combo-generator.html?sport=muaythai&level=beginner\">combo generator</a>:</p>\n" + table(
            ["Code", "Technique"],
            [["1", "Jab (lead hand)"], ["2", "Cross (rear hand)"], ["3", "Lead hook"], ["Low kick", "Roundhouse to the thigh or calf"], ["Body kick", "Roundhouse to the body"], ["High kick", "Roundhouse to the head"], ["Teep", "Push kick with the sole of the foot"], ["Elbow / knee", "Close-range techniques"]])
         + "<p>All combinations are described for an orthodox stance (left foot forward). In southpaw, switch sides.</p>\n"),
        ("Setting up the low kick", "<p>The low kick lands best when your opponent is busy reacting to punches. That's why it almost always comes <strong>at the end</strong> of a hand combination.</p>\n" + table(
            ["Combination", "Why it works"],
            [["1 – 2 – low kick", "The classic: the cross keeps the guard up high, and the rear kick follows in the same direction of rotation."],
             ["1 – 2 – 3 – low kick", "The hook turns your hips back the other way, so you have fresh rotation for the rear-leg low kick."],
             ["1 – low kick", "Short and fast: the jab blocks the view, the kick follows without a pause."],
             ["2 – low kick (lead leg)", "Opposite rotation: the cross turns the hips one way, the lead-leg kick turns them back."],
             ["Teep – 2 – low kick", "The teep stops your opponent, the cross draws the guard up, the low kick lands underneath."]])),
        ("Working with the teep", "<p>The teep is the jab of Muay Thai: it keeps distance, breaks rhythm and opens the guard for whatever comes next.</p>\n" + table(
            ["Combination", "Why it works"],
            [["Teep – teep", "The first one stops, the second pushes on – and trains your balance on one leg."],
             ["1 – teep", "The jab draws attention up, the teep lands in the stomach."],
             ["Teep – 1 – 2", "Teep to measure the distance, then follow with the hands."],
             ["Teep – body kick", "Push away first, then land with the shin at exactly the right range."]])),
        ("To the body", "<p>Body shots drain your opponent and bring the guard down – then the head opens up.</p>\n" + table(
            ["Combination", "Why it works"],
            [["2 – body kick (lead leg)", "As with the low kick: the cross loads the counter-rotation for the lead-leg kick."],
             ["1 – 2 – body kick", "The hands draw the arms up, the kick lands under the elbow."],
             ["Body kick – 2", "Your opponent drops the arm after the kick – the cross goes over the guard."],
             ["1 – 2 – high kick", "For advanced fighters: after two shots to the middle, your opponent doesn't expect the head kick."]])),
        ("Elbows and knees at close range", "<p>When the range is too short for kicks, elbows and knees decide it. Practise them carefully on the bag – both punish sloppy technique.</p>\n" + table(
            ["Combination", "Why it works"],
            [["1 – 2 – elbow", "The straights bring you close, the elbow finishes at the shortest range."],
             ["3 – elbow", "From the hook, the elbow is the next and even shorter path."],
             ["1 – 2 – knee", "Half a step in from punching range, then the knee from the hips."],
             ["Elbow – knee", "Pure close range: the elbow breaks the guard, the knee goes to the middle."]])),
        ("Counters", "<p>On your own, you drill counters as a movement pattern: defence first, then the answer straight away. Timing against real attacks only comes with a partner.</p>\n" + table(
            ["Combination", "Why it works"],
            [["Check – low kick", "After checking a low kick with your shin, your opponent is briefly on one leg."],
             ["Parry – 2 – low kick", "Deflect your opponent's jab, answer with the cross and finish with the kick."],
             ["Lean back – body kick", "Slip the punch backwards; your weight is on the rear leg and loads the kick."]])),
        ("Pads, bag or shadow boxing?", "<p>The same combos train different things depending on where you throw them:</p><ul>"
         "<li><strong>On the pads:</strong> one of you holds, the other strikes. Agree on two or three combos before each round. Good ones to start with are 1 – 2 – low kick, 1 – 2 – body kick and teep – 1 – 2. The holder stands firm and gives a little resistance. Only hold for low kicks with a suitable pad, never with an unprotected leg.</li>"
         "<li><strong>On the <a href=\"/en/muay-thai-heavy-bag-workout.html\">heavy bag</a>:</strong> this is where you work on power and range. Land with the shin and bring your foot back to your stance after every kick.</li>"
         "<li><strong>In shadow boxing:</strong> balance and clean transitions matter most. Kick at half power, because nothing stops your momentum. Use short combos such as 1 – teep and 1 – 2 – knee.</li></ul>\n"),
        ("How to train these combos", "<p>Pick one group per round – say only low-kick set-ups – and throw each combination slowly first, then at fight pace. A proven structure with the <a href=\"/en/muay-thai-timer.html?rounds=5&rest=60\">Muay Thai timer</a>:</p>\n" + table(
            ["Round", "Content"],
            [["1", "Shadowboxing: setting up the low kick"], ["2", "Shadowboxing: teep and body"], ["3", "Bag: all combinations mixed"], ["4", "Bag: elbows and knees"], ["5", "On command: generator on intermediate"]])
         + "<p>For the last round, have the combinations called out at random – on <a href=\"" + GEN_EN.format("beginner") + "\">beginner</a>, <a href=\"" + GEN_EN.format("intermediate") + "\">intermediate</a> or <a href=\"" + GEN_EN.format("advanced") + "\">advanced</a>. For what a clean roundhouse kick looks like, see the <a href=\"/en/roundhouse-kick-technique.html\">roundhouse kick technique in 3D video</a>.</p>\n"),
    ],
    faq=[
        ("Which Muay Thai combo should you learn first?",
         "Jab – cross – low kick. It links hands and legs, trains the hip rotation and is the basis for almost every other combination."),
        ("Why do Muay Thai combos often end with a kick?",
         "After the punches your opponent's guard is busy up high, so the kick lands underneath. A kick also increases the distance, so you aren't standing in the counter after the combination."),
        ("Can you train Muay Thai combos alone?",
         "Yes, as shadowboxing and on the bag. Ideally have them called out so you react instead of reading. Counters and the clinch need a partner in the long run."),
    ],
    read_next='<a href="/en/muay-thai-heavy-bag-workout.html">Muay Thai bag workout</a> · <a href="/en/muay-thai-training.html">Muay Thai for beginners</a> · <a href="/en/roundhouse-kick-technique.html">Roundhouse kick in 3D video</a> · <a href="/en/muay-thai-timer.html">Muay Thai timer</a> · <a href="/en/kickboxing-training.html">Kickboxing for beginners</a>',
    cta_h="Muay Thai with callouts",
    cta_p="Combat Coach calls out Muay Thai combinations with kicks, knees and elbows and runs your rounds – at home, on the bag or in the gym. Now on the App Store, Android coming soon.",
)


# ---------------------------------------------------------------------------
# MMA-Striking (App deckt nur Striking ab - kein Grappling versprechen!)
# ---------------------------------------------------------------------------
MMA_DE = dict(
    slug="mma-striking-training.html", crumb="MMA-Striking",
    title="MMA-Striking zu Hause trainieren: Stellung, Combos, Plan",
    desc="MMA-Striking zu Hause trainieren: was anders ist als im Boxen, Stellung, 10 Kombinationen mit Level Change und ein 3×5-Minuten-Plan mit MMA-Timer.",
    h1='<span class="accent">MMA-Striking</span> zu Hause trainieren',
    lead="MMA-Striking ist nicht einfach Boxen mit Kicks. Kleine Handschuhe, die Gefahr von Takedowns und gefangene Kicks verändern Stellung, Deckung und Kombinationen. Den <strong>Stand-up</strong> – Schläge, Kicks, Knie, Ellbogen, Ausweichen – kannst du zu Hause gut trainieren. <strong>Ringen, Bodenkampf und Clinch-Arbeit</strong> brauchen einen Partner und ein Gym.",
    strip='Schläge und Kicks auf Ansage, Runden im MMA-Format: <a href="{u}" target="_blank" rel="noopener">Combat Coach kostenlos im App Store laden</a> – oder sofort im Browser mit dem <a href="/mma-timer.html">MMA-Timer</a>.',
    sections=[
        ("Was MMA-Striking anders macht", "<ul><li><strong>Kleine Handschuhe:</strong> Mit 4-Unzen-Handschuhen kannst du dich nicht hinter den Fäusten verstecken wie im Boxen. Kopfbewegung und Distanz werden wichtiger.</li><li><strong>Takedown-Gefahr:</strong> Jeder Schlag und jeder Kick kann mit einem Takedown beantwortet werden. Deshalb stehst du etwas breiter und bleibst nach Kombinationen nicht mit dem Gewicht vorn hängen.</li><li><strong>Gefangene Kicks:</strong> Ein hoher, langsamer Kick wird gefangen. Low Kicks und Kicks am Ende einer Handkombination sind sicherer.</li><li><strong>Level Change:</strong> Das Absenken der Hüfte, als würdest du zum Takedown ansetzen, ist eine Finte, die die Hände des Gegners nach unten zieht.</li></ul>\n"),
        ("Die Stellung im MMA", "<p>Die Grundprinzipien sind dieselben wie in der <a href=\"/boxstellung.html\">Boxstellung</a>: Kinn unten, Hände oben, Gewicht auf den Ballen. Die Unterschiede:</p><ul><li>Die Füße stehen etwas breiter und das Gewicht etwas tiefer, damit du einen Takedown abfangen kannst.</li><li>Die Hände sind etwas weiter vorn, um Distanz zu kontrollieren und Griffe abzuwehren.</li><li>Die Hüfte bleibt beweglich – aus der Stellung musst du jederzeit nach hinten absprawlen können.</li></ul>\n"),
        ("10 MMA-Kombinationen für den Stand-up", "<p>Die Kombinationen nutzen Schläge, Kicks, Knie und Level Changes. Level Change und Sprawl übst du als Bewegung ohne Partner.</p>\n" + table(
            ["Kombination", "Wofür"],
            [["1 – 2 – Low Kick", "Das Fundament: Hände oben ablenken, Bein unten treffen."],
             ["1 – 2 – Level Change", "Die Finte zum Takedown zieht die Hände nach unten."],
             ["Level Change – 2", "Nach der Finte ist der Kopf offen – Cross darüber."],
             ["1 – 2 – 3 – Sprawl", "Nach der Kombination sofort die Hüfte zurück, falls der Gegner reinschießt."],
             ["2 – Body Kick (vorderes Bein)", "Gegenläufige Drehung, Kick am Ende statt am Anfang."],
             ["1 – Knie", "Der Jab misst die Distanz, das Knie trifft den Gegner, der reinkommt."],
             ["1 – 2 – Ellbogen", "Aus der Schlagdistanz in die Nahdistanz und mit dem Ellbogen abschließen."],
             ["Teep – 1 – 2", "Der Stoßtritt stoppt den Druck nach vorn, die Hände folgen."],
             ["Ducken – 3 – 2", "Unter dem Schlag durch, mit Haken und Cross antworten."],
             ["Low Kick – 1 – 2 – Seitschritt", "Treffen und aus der Linie gehen, statt geradeaus stehen zu bleiben."]])),
        ("3 × 5 Minuten: dein MMA-Striking-Plan", "<p>MMA-Runden dauern 5 Minuten. Starte mit 3 Runden und 1 Minute Pause im <a href=\"/mma-timer.html\">MMA-Timer</a>:</p>\n" + table(
            ["Runde", "Inhalt"],
            [["1", "Schattenboxen: nur Schläge und Kicks, viel Bewegung zur Seite"],
             ["2", "Schattenboxen: nach jeder Kombination ein Level Change oder Sprawl"],
             ["3", "Sack: Knie, Ellbogen und Low Kicks, letzte Minute Vollgas"]])
         + "<p>Fortgeschrittene steigern auf 5 Runden – das Format eines Titelkampfs. Wie lange MMA-Runden in Wettkämpfen dauern, steht im Ratgeber <a href=\"/rundenzeiten-boxen.html\">Rundenzeiten</a>.</p>\n"),
        ("Was du alleine nicht trainieren kannst", "<p>Ringen, Takedowns, Bodenkampf und Clinch-Kontrolle lernst du nur mit Partner und Trainer. Zu Hause kannst du die Bewegungen vorbereiten – Sprawl, Level Change, Aufstehen – und deine Kondition aufbauen. Wer MMA ernsthaft betreiben will, braucht dafür ein Gym. Combat Coach deckt bewusst nur den Stand-up ab.</p>\n"),
    ],
    faq=[
        ("Kann man MMA zu Hause lernen?",
         "Den Stand-up teilweise: Schläge, Kicks, Knie, Ellbogen und Bewegungen wie Sprawl und Level Change. Ringen und Bodenkampf brauchen einen Partner und ein Gym."),
        ("Ist MMA-Striking anders als Kickboxen?",
         "Ja. Wegen der kleinen Handschuhe und der Takedown-Gefahr stehst du breiter, arbeitest mehr mit Kopfbewegung und setzt Kicks vorsichtiger ein, weil sie gefangen werden können."),
        ("Eignet sich Combat Coach für MMA?",
         "Für das Striking ja: Die App sagt dir Schläge, Kicks, Knie und Ellbogen an und führt Runden im MMA-Format. Grappling und Bodenkampf deckt sie nicht ab."),
    ],
    read_next='<a href="/mma-timer.html">MMA-Timer</a> · <a href="/muay-thai-kombinationen.html">Muay-Thai-Kombinationen</a> · <a href="/box-techniken.html">Techniken im 3D-Video</a> · <a href="/kickboxen-training.html">Kickboxen für Anfänger</a>',
    cta_h="Dein Stand-up mit Ansage",
    cta_p="Combat Coach sagt dir Schläge, Kicks, Knie und Ellbogen an und führt deine Runden – auch im 5-Minuten-Format. Jetzt im App Store, Android folgt bald.",
)

MMA_EN = dict(
    slug="mma-striking-training.html", crumb="MMA striking",
    title="MMA Striking at Home: Stance, Combos and a Plan",
    desc="Train MMA striking at home: what's different from boxing, the stance, 10 combinations with level changes and a 3×5-minute plan with an MMA timer.",
    h1='Train <span class="accent">MMA striking</span> at home',
    lead="MMA striking isn't just boxing with kicks. Small gloves, the threat of takedowns and caught kicks change your stance, guard and combinations. You can train the <strong>stand-up</strong> – punches, kicks, knees, elbows, head movement – well at home. <strong>Wrestling, ground fighting and clinch work</strong> need a partner and a gym.",
    strip='Punches and kicks called out, rounds in MMA format: <a href="{u}" target="_blank" rel="noopener">get Combat Coach free on the App Store</a> – or start right now in your browser with the <a href="/en/mma-timer.html">MMA timer</a>.',
    sections=[
        ("What makes MMA striking different", "<ul><li><strong>Small gloves:</strong> with 4 oz gloves you can't hide behind your fists like in boxing. Head movement and distance matter more.</li><li><strong>Takedown threat:</strong> any punch or kick can be answered with a takedown. So you stand a little wider and don't stay leaning forward after combinations.</li><li><strong>Caught kicks:</strong> a high, slow kick gets caught. Low kicks and kicks at the end of a hand combination are safer.</li><li><strong>Level change:</strong> dropping your hips as if shooting for a takedown is a feint that pulls your opponent's hands down.</li></ul>\n"),
        ("The MMA stance", "<p>The principles are the same as in the <a href=\"/en/boxing-stance.html\">boxing stance</a>: chin down, hands up, weight on the balls of your feet. The differences:</p><ul><li>Feet a little wider and weight a little lower, so you can stop a takedown.</li><li>Hands a little further forward to control distance and fight off grips.</li><li>Hips stay mobile – from your stance you must be able to sprawl back at any time.</li></ul>\n"),
        ("10 MMA combinations for the stand-up", "<p>The combinations use punches, kicks, knees and level changes. You practise the level change and sprawl as movements without a partner.</p>\n" + table(
            ["Combination", "What it's for"],
            [["1 – 2 – low kick", "The foundation: distract up high, hit the leg down low."],
             ["1 – 2 – level change", "The takedown feint pulls the hands down."],
             ["Level change – 2", "After the feint the head is open – cross over the top."],
             ["1 – 2 – 3 – sprawl", "Hips back straight after the combination, in case your opponent shoots."],
             ["2 – body kick (lead leg)", "Opposite rotation, kick at the end instead of the start."],
             ["1 – knee", "The jab measures the distance, the knee meets an opponent coming in."],
             ["1 – 2 – elbow", "From punching range into close range, finishing with the elbow."],
             ["Teep – 1 – 2", "The push kick stops forward pressure, the hands follow."],
             ["Duck – 3 – 2", "Under the punch, answer with hook and cross."],
             ["Low kick – 1 – 2 – side step", "Land and step off the line instead of standing straight in front."]])),
        ("3 × 5 minutes: your MMA striking plan", "<p>MMA rounds last 5 minutes. Start with 3 rounds and 1 minute of rest on the <a href=\"/en/mma-timer.html\">MMA timer</a>:</p>\n" + table(
            ["Round", "Content"],
            [["1", "Shadowboxing: punches and kicks only, lots of lateral movement"],
             ["2", "Shadowboxing: a level change or sprawl after every combination"],
             ["3", "Bag: knees, elbows and low kicks, last minute all out"]])
         + "<p>Advanced fighters build up to 5 rounds – the championship format. How long MMA rounds last in competition is covered in <a href=\"/en/boxing-round-length.html\">round times for every sport</a>.</p>\n"),
        ("What you can't train alone", "<p>Wrestling, takedowns, ground fighting and clinch control only come with a partner and a coach. At home you can prepare the movements – sprawl, level change, getting up – and build your conditioning. If you're serious about MMA, you'll need a gym for that. Combat Coach deliberately covers the stand-up only.</p>\n"),
    ],
    faq=[
        ("Can you learn MMA at home?",
         "The stand-up partly: punches, kicks, knees, elbows and movements like the sprawl and level change. Wrestling and ground fighting need a partner and a gym."),
        ("Is MMA striking different from kickboxing?",
         "Yes. Because of the small gloves and the takedown threat you stand wider, rely more on head movement and kick more carefully, since kicks can be caught."),
        ("Is Combat Coach suitable for MMA?",
         "For striking, yes: the app calls out punches, kicks, knees and elbows and runs rounds in MMA format. It doesn't cover grappling or ground fighting."),
    ],
    read_next='<a href="/en/mma-timer.html">MMA timer</a> · <a href="/en/muay-thai-combinations.html">Muay Thai combos</a> · <a href="/en/boxing-techniques.html">Techniques in 3D video</a> · <a href="/en/kickboxing-training.html">Kickboxing for beginners</a>',
    cta_h="Your stand-up with callouts",
    cta_p="Combat Coach calls out punches, kicks, knees and elbows and runs your rounds – including the 5-minute format. Now on the App Store, Android coming soon.",
)


# ---------------------------------------------------------------------------
# Box-App-Checkliste (herstellerehrlich: keine Konkurrenz-Apps nennen)
# ---------------------------------------------------------------------------
BA_DE = dict(
    slug="box-app-checkliste.html", crumb="Gute Box-App erkennen",
    title="Welche Box-App passt zu dir? 8 Kriterien zur Auswahl", updated="2026-12-29",
    desc="Timer, Combo-Ansage, Videokurs oder Tracker: Finde heraus, welche Art Box-App zu dir passt. Mit 8 Kriterien, Checkliste und Ein-Wochen-Test.",
    h1='Woran du eine gute <span class="accent">Box-App</span> erkennst',
    lead="Im App Store gibt es Dutzende Box-Apps, und die Screenshots sehen alle ähnlich aus. Ob eine App dich im Training wirklich weiterbringt, zeigt sich erst am Sack. Diese acht Kriterien helfen dir, vorher zu sortieren. <strong>Offen gesagt:</strong> Dieser Ratgeber kommt vom Combat-Coach-Team, wir sind also nicht neutral. Deshalb nennen wir keine anderen Apps und prüfen am Ende unsere eigene App mit denselben Kriterien – auch dort, wo sie nicht punktet.",
    strip='Willst du die Kriterien direkt ausprobieren? <a href="{u}" target="_blank" rel="noopener">Combat Coach kostenlos im App Store laden</a> – oder ohne Download den <a href="/box-timer.html">Box-Timer mit Combo-Ansage</a> im Browser testen.',
    sections=[
        ("Welche Art Box-App passt zu dir?", "<p>Box-Apps lösen sehr verschiedene Aufgaben. Überleg zuerst, was dir im Training fehlt, und such dann nach der passenden Art:</p>\n<div class=\"kinds\">" + table(
            ["Art der App", "Passt gut, wenn …", "Passt weniger, wenn …"],
            [["Rundentimer", "du deinen Plan schon im Kopf hast", "du Ideen für Kombinationen brauchst"],
             ["Combo-Ansage", "du allein am Sack oder im Schattenboxen trainierst", "du die Schläge erst noch lernen musst"],
             ["Videokurse", "du Technik in Ruhe anschauen willst", "du beim Schlagen nicht aufs Handy schauen willst"],
             ["Sensor-Tracker", "du Schlagzahl oder Tempo messen willst", "du kein Zubehör kaufen möchtest"],
             ["KI-Videoanalyse", "du Hinweise zu deiner Technik suchst", "du dir davon einen Ersatz für den Trainer erhoffst"]])
         + "</div><p>Viele Apps mischen mehrere Arten. <strong>Combat Coach</strong> verbindet Rundentimer, Combo-Ansage und 3D-Technikvideos, die Videoanalyse gehört zu Pro. Sensoren unterstützen wir nicht, und bisher gibt es die App nur fürs iPhone. Brauchst du nur einen Timer, reicht unser kostenloser <a href=\"/box-timer.html\">Box-Timer im Browser</a>.</p>\n"),
        ("Die 8 Kriterien", """<h3>1. Sie sagt dir an, was du tun sollst</h3>
<p>Eine Videosammlung ist schnell gebaut. Im Training brauchst du aber etwas, das dich führt, während du schlägst: eine Stimme, die Kombinationen ansagt, und Signale für Rundenbeginn und -ende. Wer zwischen den Runden aufs Handy schauen muss, verliert den Rhythmus.</p>
<h3>2. Runden wie im Gym</h3>
<p>Vorbereitungszeit, Rundenlänge, Pause, Gong – das ist Pflicht. Gut ist, wenn sich die Formate frei einstellen lassen, vom Einsteiger-2-Minuten-Format bis zu 5 × 5 Minuten. Welche Rundenzeiten in welcher Sportart üblich sind, steht im Ratgeber <a href="/rundenzeiten-boxen.html">Rundenzeiten</a>.</p>
<h3>3. Sie passt zu deiner Sportart und deinem Level</h3>
<p>Ein Muay-Thai-Kämpfer braucht Knie und Ellbogen in den Ansagen, ein Box-Einsteiger kurze Zweier- und Dreierkombinationen. Achte darauf, ob du Sportart und Schwierigkeit filtern und eigene Kombinationen anlegen kannst.</p>
<h3>4. Technik wird erklärt, nicht nur gezeigt</h3>
<p>Ein Video in Echtzeit zeigt eine Bewegung, aber nicht, worauf es ankommt. Besser sind Erklärungen mit Fokuspunkten: Wo dreht die Hüfte? Wo bleibt die Deckung? Hilfreich sind Zeitlupe, mehrere Blickwinkel und markierte Körperteile – wie in unseren <a href="/box-techniken.html">Technik-Seiten mit 3D-Clips</a>.</p>
<h3>5. Struktur statt Zufall</h3>
<p>Zufällige Kombinationen sind gut für Reaktion, aber ohne Plan trainierst du immer dasselbe. Eine gute App bietet Trainingspläne, einen Lernpfad oder zumindest gespeicherte Einheiten, damit du dich Woche für Woche steigerst.</p>
<h3>6. Ehrliches Feedback – mit Grenzen</h3>
<p>Manche Apps werten Videos oder Sensordaten aus. Das kann helfen, Fehler zu finden. Seriöse Anbieter sagen aber dazu, dass KI-Feedback keinen Trainer ersetzt. Misstrauisch werden solltest du bei Versprechen wie „Boxen lernen in 30 Tagen“.</p>
<h3>7. Klare Kosten</h3>
<p>Prüfe vor dem Download: Was ist kostenlos, was kostet ein Abo, und wird der Preis vor dem Kauf angezeigt? Bei einer Testphase solltest du wissen, wann sie endet und dass du in den Abo-Einstellungen deines Geräts kündigen kannst.</p>
<h3>8. Datenschutz und Bedienbarkeit</h3>
<p>Lies kurz die Datenschutzerklärung, vor allem wenn du Videos von dir hochlädst. Und prüfe im Training: Sind Zahlen und Ansagen aus zwei Metern lesbar? Kannst du die App mit Handschuhen bedienen – oder musst du gar nicht tippen?</p>
"""),
        ("Checkliste zum Abhaken", "<p>Geh diese Fragen vor dem Download und in der ersten Woche durch:</p>\n" + table(
            ["Kriterium", "Prüffrage"],
            [["Ansage", "Sagt die App Kombinationen per Stimme an, während ich trainiere?"],
             ["Runden", "Kann ich Rundenlänge, Pause und Vorbereitung frei einstellen?"],
             ["Sportart &amp; Level", "Passt der Inhalt zu meiner Disziplin und meinem Können?"],
             ["Technik", "Wird erklärt, worauf es ankommt – nicht nur vorgemacht?"],
             ["Struktur", "Gibt es Pläne oder einen Lernpfad, der sich steigert?"],
             ["Feedback", "Gibt es Feedback, und wird ehrlich gesagt, was es nicht kann?"],
             ["Kosten", "Weiß ich, was gratis ist und was das Abo kostet?"],
             ["Daten &amp; Bedienung", "Ist der Datenschutz klar, und kann ich die App mitten im Training nutzen?"]])),
        ("Der Ein-Wochen-Test", "<p>Screenshots verraten wenig. Teste eine App eine Woche lang so, wie du wirklich trainierst:</p><ul><li><strong>Tag 1:</strong> 3 Runden <a href=\"/schattenboxen-kombinationen.html\">Schattenboxen</a> mit Ansage. Hörst du die Stimme? Kommst du mit dem Tempo mit?</li><li><strong>Tag 3:</strong> 5 Runden am <a href=\"/boxsack-training-anfaenger.html\">Sack</a>. Musstest du zwischendurch aufs Handy schauen?</li><li><strong>Tag 5:</strong> eine Technik lernen. Weißt du danach, worauf du achten musst?</li><li><strong>Tag 7:</strong> Würdest du die nächste Woche wieder mit dieser App planen?</li></ul>\n"),
        ("Ehrlich: Wie Combat Coach dabei abschneidet", "<p>Dieselben Kriterien auf unsere eigene App angewendet – mit dem, was sie kann, und dem, was sie nicht kann:</p>\n" + table(
            ["Kriterium", "Combat Coach"],
            [["Ansage", "Ja: ComboSim ruft Kombinationen per Stimme zu, auch im Sparring-Modus ohne festes Muster."],
             ["Runden", "Ja: Timer-Suite mit Countdown-, Intervall-, Tabata-, Stretching- und Drill-Timern."],
             ["Sportart &amp; Level", "Boxen, Kickboxen und Muay Thai, nach Level gefiltert, plus eigene Combos. MMA nur im Stand-up – kein Grappling, kein Bodenkampf."],
             ["Technik", "3D-Lernvideos mit markierten Fokuspunkten im Combat Camp und im Learning Path."],
             ["Struktur", "Eigene Trainingspläne und Learning Path in Free; KI-Plan-Generator in Pro."],
             ["Feedback", "Strike Lab analysiert ein Video deiner Technik (Pro). KI-Feedback ersetzt kein Coaching vor Ort."],
             ["Kosten", "ComboSim, Sparring, Timer, Drills und Learning Path sind kostenlos; SmartCoach, Strike Lab und KI-Pläne gehören zu Pro. Die App zeigt die Preise vor dem Kauf."],
             ["Verfügbarkeit", "Bisher nur für iPhone; die Android-Version folgt."]])
         + "<p>Ob das zu deinem Training passt, entscheidest du am besten mit dem Ein-Wochen-Test oben.</p>\n"),
        ("Was keine App ersetzt", "<p>Eine App kann ansagen, strukturieren und erklären. Was sie nicht kann: deinen Ellbogen im richtigen Moment korrigieren, dir im Sparring echte Gegenwehr geben oder dir Pratzen halten. Nutze eine App als Ergänzung zum Gym oder als Brücke, wenn du gerade allein trainierst – nicht als Ersatz für einen Trainer. Wie das allein gut funktioniert, steht in <a href=\"/boxen-alleine-trainieren.html\">Boxen alleine trainieren</a>.</p>\n"),
    ],
    faq=[
        ("Welche ist die beste Box-App?",
         "Das hängt davon ab, wie du trainierst. Wichtig sind Ansagen während des Trainings, frei einstellbare Runden, Inhalte für deine Sportart und dein Level und verständliche Technik-Erklärungen. Teste eine App am besten eine Woche lang im echten Training."),
        ("Kann man mit einer App Boxen lernen?",
         "Die Grundlagen und das Training zu Hause: ja, wenn die App Technik erklärt und dich durch Runden führt. Sparring, Partnerübungen und die Korrektur durch einen Trainer ersetzt sie nicht."),
        ("Brauche ich eine kostenpflichtige Box-App?",
         "Für den Anfang nicht unbedingt. Ein Runden-Timer mit Combo-Ansage reicht für viele Einheiten – zum Beispiel unser kostenloser Box-Timer im Browser. Ein Abo lohnt sich, wenn du Pläne, Feedback oder mehr Inhalte willst."),
    ],
    read_next='<a href="/box-timer.html">Box-Timer</a> · <a href="/box-kombinationen-generator.html">Kombinationen-Generator</a> · <a href="/box-techniken.html">Techniken im 3D-Video</a> · <a href="/boxen-alleine-trainieren.html">Boxen alleine trainieren</a>',
    cta_h="Mach den Test mit Combat Coach",
    cta_p="Ansage, Runden, 3D-Technik und Lernpfad – kostenlos zum Ausprobieren. Jetzt im App Store, Android folgt bald.",
)

BA_EN = dict(
    slug="boxing-app-checklist.html", crumb="Choosing a boxing app",
    title="Which Boxing App Is Right for You? 8 Things to Check", updated="2026-12-29",
    desc="Timer, combo callouts, video classes or punch tracker: find out which type of boxing app fits you. With 8 criteria, a checklist and a one-week test.",
    h1='How to choose a good <span class="accent">boxing app</span>',
    lead="There are dozens of boxing apps on the App Store, and the screenshots all look alike. Whether an app really helps your training only shows on the bag. These eight criteria help you sort them out first. <strong>Full disclosure:</strong> this guide comes from the Combat Coach team, so we're not neutral. That's why we don't name other apps, and at the end we check our own app against the same criteria – including where it falls short.",
    strip='Want to try the criteria right away? <a href="{u}" target="_blank" rel="noopener">Get Combat Coach free on the App Store</a> – or, without downloading anything, test the <a href="/en/boxing-timer.html">boxing timer with combo callouts</a> in your browser.',
    sections=[
        ("Which type of boxing app fits you?", "<p>Boxing apps do very different jobs. First work out what's missing from your training, then look for the type that covers it:</p>\n<div class=\"kinds\">" + table(
            ["Type of app", "A good fit if …", "Less so if …"],
            [["Round timer", "you already have a plan in your head", "you need ideas for combinations"],
             ["Combo callouts", "you train alone on the bag or in shadow boxing", "you still have to learn the punches"],
             ["Video classes", "you want to watch technique at your own pace", "you don't want to look at your phone while punching"],
             ["Punch trackers", "you want to measure punch count or speed", "you don't want to buy extra gear"],
             ["AI video analysis", "you want pointers on your technique", "you hope it will replace a coach"]])
         + "</div><p>Many apps mix several types. <strong>Combat Coach</strong> combines a round timer, combo callouts and 3D technique videos, and video analysis is part of Pro. We don't support sensors, and so far the app is only available for iPhone. If all you need is a timer, our free <a href=\"/en/boxing-timer.html\">boxing timer in the browser</a> will do.</p>\n"),
        ("The 8 criteria", """<h3>1. It tells you what to do</h3>
<p>A video library is easy to build. In training, though, you need something that guides you while you're punching: a voice calling out combinations and signals for the start and end of each round. If you have to look at your phone between rounds, you lose your rhythm.</p>
<h3>2. Rounds like in the gym</h3>
<p>Preparation time, round length, rest, bell – that's the minimum. Ideally the formats are fully adjustable, from a 2-minute beginner format up to 5 × 5 minutes. Which round times are common in each sport is covered in <a href="/en/boxing-round-length.html">round times</a>.</p>
<h3>3. It fits your sport and level</h3>
<p>A Muay Thai fighter needs knees and elbows in the callouts, a boxing beginner short two- and three-punch combinations. Check whether you can filter by sport and difficulty and add your own combinations.</p>
<h3>4. Technique is explained, not just shown</h3>
<p>A real-time video shows a movement, but not what matters. Explanations with focus points are better: where does the hip turn? Where does the guard stay? Slow motion, several angles and highlighted body parts help – like on our <a href="/en/boxing-techniques.html">technique pages with 3D clips</a>.</p>
<h3>5. Structure, not just randomness</h3>
<p>Random combinations are great for reactions, but without a plan you end up training the same thing. A good app offers training plans, a learning path or at least saved sessions, so you progress week by week.</p>
<h3>6. Honest feedback – with limits</h3>
<p>Some apps analyse videos or sensor data. That can help you spot mistakes. Serious providers also tell you that AI feedback doesn't replace a coach. Be wary of promises like “learn boxing in 30 days”.</p>
<h3>7. Clear pricing</h3>
<p>Check before downloading: what's free, what does a subscription cost, and is the price shown before you buy? With a free trial you should know when it ends and that you can cancel in your device's subscription settings.</p>
<h3>8. Privacy and usability</h3>
<p>Skim the privacy policy, especially if you upload videos of yourself. And check during training: can you read the numbers and callouts from two metres away? Can you use the app with gloves on – or do you not need to tap at all?</p>
"""),
        ("Checklist to tick off", "<p>Go through these questions before downloading and during your first week:</p>\n" + table(
            ["Criterion", "Question to ask"],
            [["Callouts", "Does the app call out combinations by voice while I train?"],
             ["Rounds", "Can I freely set round length, rest and preparation time?"],
             ["Sport &amp; level", "Does the content fit my discipline and my skill level?"],
             ["Technique", "Does it explain what matters – not just demonstrate?"],
             ["Structure", "Are there plans or a learning path that progresses?"],
             ["Feedback", "Is there feedback, and is it honest about its limits?"],
             ["Pricing", "Do I know what's free and what the subscription costs?"],
             ["Data &amp; usability", "Is the privacy policy clear, and can I use the app mid-workout?"]])),
        ("The one-week test", "<p>Screenshots tell you little. Test an app for a week the way you actually train:</p><ul><li><strong>Day 1:</strong> 3 rounds of <a href=\"/en/shadowboxing-combinations.html\">shadowboxing</a> with callouts. Can you hear the voice? Can you keep up with the pace?</li><li><strong>Day 3:</strong> 5 rounds on the <a href=\"/en/heavy-bag-training-beginners.html\">heavy bag</a>. Did you have to look at your phone in between?</li><li><strong>Day 5:</strong> learn one technique. Do you know what to focus on afterwards?</li><li><strong>Day 7:</strong> would you plan next week with this app again?</li></ul>\n"),
        ("Honestly: how Combat Coach measures up", "<p>The same criteria applied to our own app – with what it does and what it doesn't:</p>\n" + table(
            ["Criterion", "Combat Coach"],
            [["Callouts", "Yes: ComboSim calls out combinations by voice, also in sparring mode with no fixed pattern."],
             ["Rounds", "Yes: a timer suite with countdown, interval, Tabata, stretching and drill timers."],
             ["Sport &amp; level", "Boxing, kickboxing and Muay Thai, filtered by level, plus your own combos. MMA stand-up only – no grappling, no ground fighting."],
             ["Technique", "3D learning videos with highlighted focus points in Combat Camp and the Learning Path."],
             ["Structure", "Your own training plans and the Learning Path in Free; AI plan generator in Pro."],
             ["Feedback", "Strike Lab analyses a video of your technique (Pro). AI feedback doesn't replace in-person coaching."],
             ["Pricing", "ComboSim, sparring, timers, drills and the Learning Path are free; SmartCoach, Strike Lab and AI plans are part of Pro. The app shows prices before you buy."],
             ["Availability", "iPhone only so far; the Android version is coming."]])
         + "<p>Whether that fits your training is best decided with the one-week test above.</p>\n"),
        ("What no app replaces", "<p>An app can call out, structure and explain. What it can't do: correct your elbow at the right moment, give you real resistance in sparring or hold pads for you. Use an app alongside the gym or as a bridge while you're training alone – not as a replacement for a coach. How to make solo training work is covered in <a href=\"/en/train-boxing-alone.html\">how to train boxing alone</a>.</p>\n"),
    ],
    faq=[
        ("What is the best boxing app?",
         "It depends on how you train. What matters are callouts during training, adjustable rounds, content for your sport and level and clear technique explanations. The best way is to test an app for a week in real training."),
        ("Can you learn boxing with an app?",
         "The basics and training at home: yes, if the app explains technique and guides you through rounds. It doesn't replace sparring, partner drills or corrections from a coach."),
        ("Do I need a paid boxing app?",
         "Not necessarily to start with. A round timer with combo callouts covers many sessions – for example our free boxing timer in the browser. A subscription is worth it if you want plans, feedback or more content."),
    ],
    read_next='<a href="/en/boxing-timer.html">Boxing timer</a> · <a href="/en/boxing-combo-generator.html">Combo generator</a> · <a href="/en/boxing-techniques.html">Techniques in 3D video</a> · <a href="/en/train-boxing-alone.html">Train boxing alone</a>',
    cta_h="Run the test with Combat Coach",
    cta_p="Callouts, rounds, 3D technique and a learning path – free to try. Now on the App Store, Android coming soon.",
)


# Handy: Tabellen ohne Querscrollen, die dreispaltige App-Arten-Tabelle (erste im Text) wird gestapelt
FITS = {"de": ("Passt gut, wenn ", "Passt weniger, wenn "), "en": ("A good fit if ", "Less so if ")}
BA_CSS = """    @media(max-width:600px){{.table-wrap .workout{{min-width:0}}.table-wrap .workout td:first-child{{white-space:normal}}
      .kinds thead{{display:none}}.kinds .workout,.kinds tbody,.kinds tr,.kinds td{{display:block;width:auto}}.kinds tr{{padding:.6rem 0;border-bottom:1px solid rgba(255,253,228,.14)}}.kinds .workout td{{border:0;padding:.2rem 0}}
      .kinds td:nth-child(2)::before{{content:"{0}";color:#FFFDE4}}.kinds td:nth-child(3)::before{{content:"{1}";color:#FFFDE4}}}}
"""
NICE = {"de": {"2026-12-29": "Aktualisiert am 29. Dezember 2026"}, "en": {"2026-12-29": "Updated 29 December 2026"}}


def main():
    shells = {"de": g.shell("rundenzeiten-boxen.html"), "en": g.shell("en/boxing-round-length.html")}
    pages = [("de", MT_DE, MT_EN["slug"], "Ratgeber"), ("en", MT_EN, MT_DE["slug"], "Guides"),
             ("de", MMA_DE, MMA_EN["slug"], "Ratgeber"), ("en", MMA_EN, MMA_DE["slug"], "Guides"),
             ("de", BA_DE, BA_EN["slug"], "Ratgeber"), ("en", BA_EN, BA_DE["slug"], "Guides")]
    for lang, d, other, hub in pages:
        p = ROOT / ("" if lang == "de" else "en") / d["slug"]
        page = build(lang, d, other, shells, hub)
        if "updated" in d:  # spaeter ueberarbeitete Seiten: Datum in Byline und Schema
            old, new = g.L[lang]["updated"], NICE[lang][d["updated"]]
            assert page.count(old) == 1 and f'"dateModified": "{d["updated"]}"' in page
            page = page.replace(old, new)
        if d in (MT_DE, MT_EN):  # Tabellen passen ohne Querscrollen aufs Handy
            i = page.rindex("  </style>", 0, page.index("</head>"))
            page = page[:i] + "    @media(max-width:600px){.table-wrap .workout{min-width:0}.table-wrap .workout td:first-child{white-space:normal}}\n" + page[i:]
        if d in (BA_DE, BA_EN):
            i = page.rindex("  </style>", 0, page.index("</head>"))
            page = page[:i] + BA_CSS.format(*FITS[lang]) + page[i:]
        p.write_text(page, encoding="utf-8")
        print(p.relative_to(ROOT))


if __name__ == "__main__":
    main()
