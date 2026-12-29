#!/usr/bin/env python3
"""Erzeugt rechtsausleger-boxen.html / en/southpaw-stance.html (29.12.2026).

Aufruf: python3 tools/gen_southpaw.py   (ueberschreibt die Zielseiten - Texte hier aendern)
Begriffe: Rechtsausleger = Southpaw = RECHTER Fuss vorn. Normalauslage/Linksauslage = linker Fuss vorn.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_guides_dec20 as c  # noqa: E402

b, g, table, p, ul = c.b, c.g, c.table, c.p, c.ul
g.DATE = "2026-12-29"
g.L["de"]["updated"] = "Aktualisiert am 29. Dezember 2026"
g.L["en"]["updated"] = "Updated 29 December 2026"


def feet(t):
    """Draufsicht: unten du (rechter Fuss vorn), oben Gegner in Normalauslage (sein linker Fuss vorn)."""
    def foot(x, y, rot, cls):
        return f'<ellipse cx="{x}" cy="{y}" rx="13" ry="27" transform="rotate({rot} {x} {y})" class="{cls}"/>'
    return f"""      <figure class="feet">
        <svg viewBox="0 0 360 330" role="img" aria-label="{t['aria']}">
          {foot(120, 62, 30, 'opp')}{foot(190, 112, 8, 'opp')}
          {foot(190, 205, 0, 'ghost')}{foot(248, 178, -10, 'me')}{foot(172, 268, 25, 'me')}
          <path d="M207 200 L222 193" class="arr"/><path d="M229 190 l-11 -1 l5 9 z" class="arrh"/>
          <text x="20" y="28">{t['opp']}</text><text x="20" y="318">{t['me']}</text>
          <text x="212" y="108" class="s">{t['ol']}</text><text x="268" y="176" class="s">{t['ml'][0]}</text><text x="268" y="194" class="s">{t['ml'][1]}</text>
        </svg>
        <figcaption>{t['cap']}</figcaption>
      </figure>
"""


CSS = """    @media(max-width:360px){.table-wrap .workout td,.table-wrap .workout th{padding-left:.25rem;padding-right:.25rem}}
    .feet{margin:1.5rem 0;border:1px solid rgba(255,253,228,.14);border-radius:16px;padding:1rem;background:rgba(255,253,228,.03)}
    .feet svg{display:block;width:100%;max-width:440px;margin:0 auto}
    .feet text{fill:#FFFDE4;font:600 15px 'Roboto Mono',monospace}.feet .s{font-size:12px;font-weight:400}
    .feet .me{fill:#E42B24}.feet .opp{fill:#8d8b80}.feet .ghost{fill:none;stroke:#E42B24;stroke-width:2;stroke-dasharray:4 4}
    .feet .arr{stroke:#FFFDE4;stroke-width:2.5}.feet .arrh{fill:#FFFDE4}
    .feet figcaption{margin-top:.75rem;font-size:.85rem;opacity:.8;text-align:center}
"""

DE = dict(
    slug="rechtsausleger-boxen.html", crumb="Rechtsausleger (Southpaw)",
    title="Rechtsausleger im Boxen: Southpaw-Stand & Kombos",
    desc="Rechtsausleger (Southpaw) im Boxen: Stand mit rechtem Fuß vorn, die Regel mit dem äußeren Fuß, 8 Kombinationen und ein 20-Minuten-Training für allein.",
    h1='<span class="accent">Rechtsausleger</span> im Boxen: Stand, Winkel und Kombinationen für Southpaws',
    lead="Als Rechtsausleger, englisch Southpaw, stehst du <strong>mit dem rechten Fuß und der rechten Hand vorn</strong>. Die linke Hand ist deine Schlaghand. Die meisten Rechtsausleger sind Linkshänder. Hier findest du den Stand, den wichtigsten Winkel gegen Boxer in Normalauslage, acht Kombinationen und ein Training für allein.",
    strip='Combos auf Ansage, auch für Southpaws: <a href="{u}" target="_blank" rel="noopener">Combat Coach kostenlos im App Store laden</a> – oder sofort im Browser mit dem <a href="/box-kombinationen-generator.html?sport=boxing&level=beginner">Kombinations-Generator</a>.',
    sections=[
        ("Rechtsausleger oder Linksausleger?", p("Der Name richtet sich nach der Seite, die vorn steht, nicht nach der starken Hand. Das sorgt oft für Verwirrung:")
         + table(["Begriff", "Vorn", "Schlaghand"], [
             ["Rechtsausleger (Southpaw)", "rechter Fuß, rechte Hand", "links"],
             ["Linksausleger (Normalauslage, orthodox)", "linker Fuß, linke Hand", "rechts"]])
         + p("Bist du Linkshänder, fang als Rechtsausleger an. Bist du dir unsicher, stell dich in beide Positionen und schlag jeweils zehn Geraden mit der hinteren Hand. Nimm die Seite, auf der du stabiler stehst und lockerer schlägst, und bleib am Anfang dabei.")),
        ("Der Stand Schritt für Schritt", ul([
            "<strong>Füße:</strong> rechter Fuß vorn, linker hinten, etwa schulterbreit. Die Füße stehen nicht auf einer Linie.",
            "<strong>Fußspitzen:</strong> beide zeigen schräg nach vorn, die hintere Ferse ist leicht angehoben.",
            "<strong>Knie:</strong> locker gebeugt, das Gewicht ungefähr gleich verteilt.",
            "<strong>Hände:</strong> rechte Hand vorn auf Kinn- bis Augenhöhe, linke Hand am Kinn.",
            "<strong>Kinn:</strong> leicht gesenkt, die Ellbogen nah am Körper."])
         + p('Das ist die gespiegelte <a href="/boxstellung.html">Boxstellung</a>. Unsere 3D-Clips dort zeigen die Normalauslage, tausche beim Nachmachen links und rechts.')),
        ("Der äußere Fuß: dein wichtigster Winkel", p("Stehst du einem Boxer in Normalauslage gegenüber, liegen eure vorderen Füße fast voreinander. <strong>Setz deinen rechten Fuß außen neben seinen linken.</strong> Dann zeigt deine linke Gerade durch die Mitte auf ihn, und du stehst weiter weg von seiner rechten Schlaghand.")
         + feet(dict(aria="Draufsicht: Dein rechter vorderer Fuß steht außen neben dem linken vorderen Fuß des Gegners", opp="Gegner (Normalauslage)", me="Du (Rechtsausleger)", ol="sein linker Fuß", ml=("dein rechter", "Fuß: hier"), cap="Blick von oben: kleiner Schritt nach rechts vorn, dann die linke Gerade."))
         + ul(["Mach den Schritt klein. Ein zu weiter Schritt kostet dich den Stand.",
               "Der hintere Fuß zieht gleich nach.",
               "Dein Gegner will dasselbe. Der äußere Fuß ist ein Vorteil, keine Garantie: Die Deckung bleibt oben."])),
        ("8 Kombinationen für Rechtsausleger", p('Die <a href="/box-kombinationen.html">Schlagnummern</a> bleiben gleich, weil sie sich nach vorderer und hinterer Hand richten: <strong>1</strong> ist dein rechter Jab, <strong>2</strong> die linke Gerade, <strong>3</strong> der rechte Haken. Ein K heißt: zum Körper.')
         + table(["Kombination", "Mit welcher Hand"], [
             ["1 – 2", "Jab rechts, Gerade links"],
             ["1 – 1 – 2", "Jab rechts, Jab rechts, Gerade links"],
             ["Schritt nach außen – 2", "rechter Fuß außen, Gerade links"],
             ["1 – 2K", "Jab rechts, Gerade links zum Körper"],
             ["2 – 3", "Gerade links, Haken rechts"],
             ["1 – 2 – 3", "Jab rechts, Gerade links, Haken rechts"],
             ["3 – 2", "Haken rechts, Gerade links"],
             ["1 – 2 – 3 – 2", "Jab rechts, Gerade links, Haken rechts, Gerade links"]])
         + p("Beim Kickboxen und Muay Thai passt dazu der Kick mit dem hinteren, also linken Bein: Jab rechts, dann Roundhouse Kick links. Gegen die Normalauslage geht er auf die offene Seite.")),
        ("20 Minuten Training für allein", p('Fünf Runden à 2 Minuten mit 1 Minute Pause, dazu 3 Minuten Aufwärmen und 3 Minuten Auslaufen. Die Runden zählt der <a href="/box-timer.html?rounds=5&round=120&rest=60&prep=10">Box-Timer</a>. Kleb dir für die Fußarbeit einen Streifen Klebeband auf den Boden. Er steht für den linken Fuß deines Gegners.')
         + table(["Runde", "Aufgabe"], [
             ["1", "Stand und Schritte: vor, zurück, zur Seite. Nach jedem Schritt kurz prüfen, ob der Stand stimmt."],
             ["2", "Nur der rechte Jab: einzeln, doppelt, mit Schritt"],
             ["3", "Rechter Fuß außen neben das Klebeband, dann 2. Zurück und wieder von vorn."],
             ["4", "1 – 2, 2 – 3 und 1 – 2 – 3 im Wechsel"],
             ["5", "Frei boxen oder Kombinationen auf Ansage"]])
         + p('Für Runde 5 kannst du den <a href="/box-kombinationen-generator.html?sport=boxing&level=beginner">Kombinations-Generator</a> auf „Zahlen“ stellen. Zahlen gelten für beide Auslagen. In der App wählst du in den Einstellungen Southpaw als Auslage.')),
        ("Typische Fehler", ul([
            "<strong>Nur auf die linke Gerade warten:</strong> Ohne Jab ist sie leicht zu erkennen. Bring den rechten Jab zuerst.",
            "<strong>Gerade nach hinten ausweichen:</strong> Geh lieber zur Seite, am besten nach rechts, weg von der Schlaghand eines Boxers in Normalauslage.",
            "<strong>Rechte Hand fallen lassen:</strong> Nach jedem Jab zurück ans Gesicht, sonst ist der Weg für seinen linken Haken frei.",
            "<strong>Ständig wechseln:</strong> Lern erst eine Auslage sicher, bevor du die andere übst."])),
        ("Du boxt gegen einen Rechtsausleger?", p("Dann gilt alles gespiegelt. Setz deinen <strong>linken Fuß außen neben seinen rechten</strong>. Geh eher nach links, weg von seiner linken Schlaghand. Deine rechte Gerade und der linke Haken sind hier besonders nützlich. Rechne damit, dass sich eure vorderen Hände oft berühren, und übe die Situation mit einem Partner im Gym.")),
    ],
    faq=[
        ("Was ist ein Rechtsausleger?", "Ein Rechtsausleger steht mit dem rechten Fuß und der rechten Hand vorn. Die linke Hand ist die Schlaghand. Im Englischen heißt er Southpaw."),
        ("Sind alle Rechtsausleger Linkshänder?", "Nein, aber die meisten. Manche Rechtshänder stellen ihre starke Hand bewusst nach vorn, zum Beispiel für einen kräftigen Jab."),
        ("Ist die Rechtsauslage ein Vorteil?", "Sie kann einer sein, weil viele Boxer seltener gegen Rechtsausleger trainieren. Den Winkel mit dem äußeren Fuß können aber beide nutzen. Saubere Grundlagen zählen mehr."),
        ("Soll ich als Rechtshänder in die Rechtsauslage wechseln?", "Für den Anfang eher nicht. Lern erst die Normalauslage. Später kannst du die andere Seite im Schattenboxen dazunehmen."),
        ("Gelten Schlagnummern auch für Rechtsausleger?", "Ja. 1 ist immer der Jab mit der vorderen Hand, 2 die Gerade mit der hinteren. Bei dir ist die 1 also rechts und die 2 links."),
    ],
    read_next='<a href="/boxstellung.html">Boxstellung im 3D-Video</a> · <a href="/beinarbeit-boxen.html">Beinarbeit im Boxen</a> · <a href="/box-kombinationen.html">Box-Kombinationen mit Nummern</a> · <a href="/schattenboxen-workout.html">Schattenboxen-Workout zum Mitmachen</a>',
    cta_h="Kombinationen für deine Auslage",
    cta_p="Stell in Combat Coach Southpaw ein und trainiere Kombinationen auf Ansage. Jetzt im App Store, Android folgt bald.",
)

EN = dict(
    slug="southpaw-stance.html", crumb="Southpaw stance",
    title="Southpaw Stance: Footwork, Combos & Solo Workout",
    desc="Southpaw stance explained: right foot forward, the outside foot rule against orthodox boxers, 8 southpaw combinations and a 20-minute solo workout.",
    h1='<span class="accent">Southpaw stance</span>: footwork, angles and combinations',
    lead="In the southpaw stance you stand <strong>with your right foot and right hand in front</strong>. Your left is the power hand. Most southpaws are left-handed. Here is the stance, the key angle against orthodox boxers, eight combinations and a workout you can do alone.",
    strip='Combos called out, for southpaws too: <a href="{u}" target="_blank" rel="noopener">get Combat Coach free on the App Store</a> – or start right now in your browser with the <a href="/en/boxing-combo-generator.html?sport=boxing&level=beginner">combo generator</a>.',
    sections=[
        ("Southpaw or orthodox?", p("The two stances mirror each other. What counts is which side is in front:")
         + table(["Stance", "In front", "Power hand"], [
             ["Southpaw", "right foot, right hand", "left"],
             ["Orthodox", "left foot, left hand", "right"]])
         + p("If you're left-handed, start as a southpaw. If you're not sure, try both stances and throw ten straight punches with your back hand in each. Pick the side where you stand more firmly and punch more loosely, and stick with it at the start.")),
        ("The stance step by step", ul([
            "<strong>Feet:</strong> right foot in front, left foot behind, about shoulder-width apart. They don't stand on one line.",
            "<strong>Toes:</strong> both point diagonally forward, with the back heel slightly raised.",
            "<strong>Knees:</strong> soft, with your weight spread about evenly.",
            "<strong>Hands:</strong> right hand in front between chin and eye level, left hand at your chin.",
            "<strong>Chin:</strong> slightly down, elbows close to your body."])
         + p('This is the regular <a href="/en/boxing-stance.html">boxing stance</a> mirrored. Our 3D clips there show orthodox, so swap left and right as you copy them.')),
        ("The outside foot: your most important angle", p("When you face an orthodox boxer, your front feet are almost toe to toe. <strong>Place your right foot just outside their left foot.</strong> Now your left straight points through the middle at them, and you are further from their right hand.")
         + feet(dict(aria="View from above: your right front foot is just outside your opponent's left front foot", opp="Opponent (orthodox)", me="You (southpaw)", ol="their left foot", ml=("your right", "foot here"), cap="View from above: a small step forward and to the right, then the left straight."))
         + ul(["Keep the step small. Step too wide and you lose your stance.",
               "Your back foot follows right away.",
               "Your opponent wants the same thing. The outside foot is an advantage, not a guarantee, so keep your guard up."])),
        ("8 southpaw combinations", p('The <a href="/en/boxing-combinations.html">punch numbers</a> stay the same because they follow your front and back hand: <strong>1</strong> is your right jab, <strong>2</strong> your left straight, <strong>3</strong> your right hook. A “b” means to the body.')
         + table(["Combination", "Which hand"], [
             ["1 – 2", "right jab, left straight"],
             ["1 – 1 – 2", "right jab, right jab, left straight"],
             ["Step outside – 2", "right foot outside, left straight"],
             ["1 – 2b", "right jab, left straight to the body"],
             ["2 – 3", "left straight, right hook"],
             ["1 – 2 – 3", "right jab, left straight, right hook"],
             ["3 – 2", "right hook, left straight"],
             ["1 – 2 – 3 – 2", "right jab, left straight, right hook, left straight"]])
         + p("In kickboxing and Muay Thai, add the kick with your back leg, the left: right jab, then left roundhouse kick. Against an orthodox opponent it goes to the open side.")),
        ("A 20-minute solo workout", p('Five 2-minute rounds with 1 minute of rest, plus a 3-minute warm-up and a 3-minute cool-down. The <a href="/en/boxing-timer.html?rounds=5&round=120&rest=60&prep=10">boxing timer</a> counts the rounds. For the footwork, put a strip of tape on the floor. It stands for your opponent\'s left foot.')
         + table(["Round", "Task"], [
             ["1", "Stance and steps: forward, back, sideways. Check your stance after every step."],
             ["2", "Right jab only: single, double, with a step"],
             ["3", "Right foot outside the tape, then 2. Step back and start again."],
             ["4", "Alternate 1 – 2, 2 – 3 and 1 – 2 – 3"],
             ["5", "Box freely or follow called combinations"]])
         + p('For round 5, set the <a href="/en/boxing-combo-generator.html?sport=boxing&level=beginner">combo generator</a> to “Numbers”. Numbers work for both stances. In the app, choose Southpaw as your stance in the settings.')),
        ("Common mistakes", ul([
            "<strong>Only waiting to throw the left:</strong> without a jab it's easy to read. Lead with your right jab.",
            "<strong>Backing up in a straight line:</strong> step to the side instead, ideally to your right, away from an orthodox boxer's power hand.",
            "<strong>Dropping the right hand:</strong> bring it back to your face after every jab, or you leave a path for their left hook.",
            "<strong>Switching all the time:</strong> get solid in one stance before you practise the other."])),
        ("Boxing against a southpaw", p("Everything is mirrored. Place your <strong>left foot just outside their right foot</strong>. Move more to your left, away from their left hand. Your straight right and your left hook are especially useful here. Expect your front hands to touch a lot, and practise this with a partner at the gym.")),
    ],
    faq=[
        ("What is a southpaw stance?", "In a southpaw stance your right foot and right hand are in front, and your left hand is the power hand. It mirrors the orthodox stance."),
        ("Are all southpaws left-handed?", "No, but most are. Some right-handers put their strong hand in front on purpose, for example to get a powerful jab."),
        ("Is southpaw an advantage?", "It can be, because many boxers train less often against southpaws. But both boxers can use the outside foot angle. Clean basics matter more."),
        ("Should a right-hander switch to southpaw?", "Not at the start. Learn orthodox first. Later you can add the other side in shadow boxing."),
        ("Do punch numbers work for southpaws?", "Yes. 1 is always the jab with the front hand and 2 the straight with the back hand. For you, 1 is the right and 2 is the left."),
    ],
    read_next='<a href="/en/boxing-stance.html">Boxing stance in 3D video</a> · <a href="/en/boxing-footwork-drills.html">Boxing footwork drills</a> · <a href="/en/boxing-combinations.html">Boxing combinations by number</a> · <a href="/en/shadow-boxing-workout.html">Follow-along shadow boxing workout</a>',
    cta_h="Combinations for your stance",
    cta_p="Set Combat Coach to southpaw and train with called combinations. Now on the App Store, Android coming soon.",
)


def main():
    shells = {"de": g.shell("rundenzeiten-boxen.html"), "en": g.shell("en/boxing-round-length.html")}
    for lang, d, other, hub in (("de", DE, EN["slug"], "Ratgeber"), ("en", EN, DE["slug"], "Guides")):
        page = b.build(lang, d, other, shells, hub)
        i = page.rindex("  </style>", 0, page.index("</head>"))
        page = page[:i] + c.MOBILE_CSS + CSS + page[i:]
        out = g.ROOT / ("" if lang == "de" else "en") / d["slug"]
        out.write_text(page, encoding="utf-8")
        print(out.relative_to(g.ROOT), "title", len(d["title"]), "desc", len(d["desc"]))


if __name__ == "__main__":
    main()
