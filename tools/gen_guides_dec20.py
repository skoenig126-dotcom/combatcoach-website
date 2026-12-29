#!/usr/bin/env python3
"""Erzeugt die Ratgeber aus der SEO-Runde 20.12.2026 (DE + EN):
- box-kombinationen.html / en/boxing-combinations.html
- kickbox-kombinationen.html / en/kickboxing-combinations.html
- beinarbeit-boxen.html / en/boxing-footwork-drills.html
- muay-thai-boxsack-training.html / en/muay-thai-heavy-bag-workout.html

Nutzt build()/table() aus gen_guides_dec.py und die 3D-Clips aus /videos/.
Aufruf: python3 tools/gen_guides_dec20.py   (ueberschreibt die Zielseiten - Texte hier aendern)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_guides_dec as b  # noqa: E402

g, table = b.g, b.table
g.DATE = "2026-12-20"
g.L["de"]["updated"] = "Aktualisiert am 20. Dezember 2026"
g.L["en"]["updated"] = "Updated 20 December 2026"


def clip(name, label, href, link):
    return f"""      <figure class="clip">
        <video muted loop playsinline preload="none" poster="/videos/{name}.webp" width="960" height="540" aria-label="{label}"><source src="/videos/{name}.mp4" type="video/mp4" /></video>
        <figcaption>{label}. <a href="{href}">{link}</a></figcaption>
      </figure>
"""


def p(s):
    return f"      <p>{s}</p>\n"


def drills(rows, watch):
    return "".join(f"      <h3>{n}</h3>\n      <p>{how}. <strong>{watch}</strong> {w}.</p>\n" for n, how, w in rows)


def ul(items):
    return "      <ul>\n" + "".join(f"        <li>{i}</li>\n" for i in items) + "      </ul>\n"


STRIP_DE = 'Combos auf Ansage statt ablesen: <a href="{{u}}" target="_blank" rel="noopener">Combat Coach kostenlos im App Store laden</a> – oder sofort im Browser mit dem <a href="/box-kombinationen-generator.html?sport={s}&level=beginner">Kombinations-Generator</a>.'
STRIP_EN = 'Combos called out instead of read off a list: <a href="{{u}}" target="_blank" rel="noopener">get Combat Coach free on the App Store</a> – or start right now in your browser with the <a href="/en/boxing-combo-generator.html?sport={s}&level=beginner">combo generator</a>.'
K_DE, K_EN = ["Kombination", "Worum es geht"], ["Combination", "What it does"]

# ---------------------------------------------------------------------------
# Box-Kombinationen + Schlagnummern
# ---------------------------------------------------------------------------
BOX_DE = dict(
    slug="box-kombinationen.html", crumb="Box-Kombinationen",
    title="Box-Kombinationen: 20 Combos mit Schlagnummern 1–6",
    desc="Box-Kombinationen mit Nummern: Was 1 bis 6 bedeuten, 20 Combos für Anfänger bis Fortgeschrittene, Körpertreffer, Konter und ein Trainingsplan.",
    h1='<span class="accent">Box-Kombinationen</span>: die Schlagnummern und 20 Combos',
    lead="Im Boxen hat jeder Grundschlag eine Nummer: <strong>1 = Jab, 2 = Cross, 3 = Führhand-Haken, 4 = Schlaghand-Haken, 5 = Führhand-Uppercut, 6 = Schlaghand-Uppercut.</strong> Eine „1-2-3“ ist also Jab, Cross, Haken. Hier findest du 20 Kombinationen in dieser Schreibweise, sortiert nach ihrem Zweck.",
    strip=STRIP_DE.format(s="boxing"),
    sections=[
        ("Die Schlagnummern im Boxen", table(
            ["Nummer", "Schlag (Normalauslage)"],
            [["1", "Jab (links)"], ["2", "Cross (rechts)"], ["3", "Haken der Führhand (links)"],
             ["4", "Haken der Schlaghand (rechts)"], ["5", "Uppercut der Führhand (links)"], ["6", "Uppercut der Schlaghand (rechts)"]])
         + p("Ungerade Zahlen kommen also immer mit der vorderen Hand, gerade mit der hinteren. Als <a href=\"/rechtsausleger-boxen.html\">Rechtsausleger</a> (rechter Fuß vorn) tauschst du links und rechts. Ein „K“ hinter der Zahl steht hier für einen Treffer zum <strong>Körper</strong>: 3K ist der Körperhaken mit der Führhand. Die Zählweise ist weit verbreitet, aber nicht genormt. Frag in einem neuen Gym kurz nach, ob dort dieselben Nummern gelten.")),
        ("5 Grundkombinationen für Anfänger", p("Wenn diese fünf sitzen, hast du das Gerüst für fast alles, was danach kommt.") + table(K_DE, [
            ["1 – 1", "Doppel-Jab: Der erste misst die Distanz, der zweite trifft."],
            ["1 – 2", "Die wichtigste Kombination im Boxen. Der Jab öffnet, der Cross folgt auf derselben Linie."],
            ["1 – 1 – 2", "Mit dem zweiten Jab einen kleinen Schritt nach vorn, damit der Cross ankommt."],
            ["1 – 2 – 1", "Der letzte Jab deckt deinen Rückweg."],
            ["1 – 2 – 3", "Erst gerade, dann von der Seite: Die Deckung muss zwei verschiedene Wege schließen."]])
         + clip("cross-hips", "Cross: Aus der Hüfte drehen", "/cross-technik.html", "Cross-Technik Schritt für Schritt")),
        ("4 Kombinationen mit Haken", p("Cross und Führhand-Haken gehören zusammen: Die Drehung des einen lädt den anderen.") + table(K_DE, [
            ["2 – 3 – 2", "Drei kräftige Schläge, die Hüfte dreht jedes Mal in die Gegenrichtung."],
            ["3 – 2", "Kurz und überraschend, weil kein Jab vorausgeht."],
            ["1 – 2 – 3 – 2", "Die Standardserie am Sack: Bleib beim vierten Schlag genauso sauber wie beim ersten."],
            ["1 – 2 – 3 – 4", "Die 4 nur aus der kurzen Distanz schlagen, sonst bist du offen."]])
         + clip("hook-arm", "Haken: Arm im 90-Grad-Winkel", "/haken-boxen-technik.html", "Haken-Technik Schritt für Schritt")),
        ("4 Kombinationen zum Körper", p("Für Körpertreffer gehst du in die Knie. Wer nur den Oberkörper nach vorn beugt, steht mit dem Kopf im nächsten Schlag.") + table(K_DE, [
            ["1 – 2K", "Jab nach oben, Cross zum Bauch: der einfachste Ebenenwechsel."],
            ["1K – 2", "Umgekehrt: Der Jab zieht die Deckung nach unten, der Cross geht zum Kopf."],
            ["1 – 2 – 3K", "Nach zwei Schlägen zum Kopf sind die Ellbogen oben, die Seite ist frei."],
            ["3K – 3", "Derselbe Haken zweimal, erst tief, dann hoch."]])),
        ("3 Kombinationen mit Uppercut", p("Uppercuts gehören in die kurze Distanz. Von weit außen geschlagen, lassen sie deine Deckung zu lange offen.") + table(K_DE, [
            ["1 – 6 – 3", "Der Uppercut geht durch die Mitte, der Haken kommt danach außen herum."],
            ["6 – 3 – 2", "Aus der Nahdistanz heraus und mit dem Cross wieder auf Abstand."],
            ["1 – 2 – 5 – 2", "Nach dem Cross die Führhand von unten, dann noch einmal gerade."]])
         + clip("uppercut-legs", "Uppercut: Bein strecken, nach oben treiben", "/uppercut-technik.html", "Uppercut-Technik Schritt für Schritt")),
        ("4 Konter-Kombinationen", p("Alleine übst du Konter als festen Ablauf: verteidigen, sofort antworten. Das Timing gegen echte Schläge lernst du nur mit Partner.") + table(K_DE, [
            ["Jab abfangen – 1 – 2", "Den Jab mit der hinteren Handfläche stoppen und direkt zurückschlagen."],
            ["Auspendeln nach außen – 2 – 3", "Am Jab vorbei zur Schlaghandseite, von dort ist der Cross schon geladen."],
            ["Zurückziehen – 2", "Den Jab knapp ins Leere laufen lassen und mit dem Cross antworten, während er zurückgeht."],
            ["1 – 2 – Abtauchen – 2 – 3", "Nach deiner Eins-Zwei unter dem Haken durch und weiterschlagen."]])),
        ("So lernst du Kombinationen richtig", ul([
            "<strong>Langsam anfangen:</strong> Erst in Zeitlupe, dann mit halbem Tempo. Schneller wirst du erst, wenn beide Hände nach jedem Schlag zurück ans Kinn gehen.",
            "<strong>Wenige pro Einheit:</strong> Zwei bis drei Kombinationen reichen. Wiederholungen bringen mehr als Auswahl.",
            "<strong>Mit Bewegung beenden:</strong> Nach dem letzten Schlag ein Schritt zur Seite. Wie das geht, steht im Ratgeber <a href=\"/beinarbeit-boxen.html\">Beinarbeit im Boxen</a>.",
            "<strong>Ansagen lassen:</strong> Wer abliest, reagiert nicht. Der Generator ruft dir Combos zufällig zu."])
         + p('Ein einfacher Aufbau mit dem <a href="/box-timer.html?rounds=4&round=120&rest=60">Box-Timer auf 4 × 2 Minuten</a>:')
         + table(["Runde", "Inhalt"], [["1", "Nur 1 – 2, langsam und sauber"], ["2", "1 – 2 – 3 und 2 – 3 – 2 im Wechsel"], ["3", "Eine Körper-Kombination deiner Wahl"],
             ["4", 'Auf Ansage: Generator auf <a href="/box-kombinationen-generator.html?sport=boxing&level=beginner">Einsteiger</a> oder <a href="/box-kombinationen-generator.html?sport=boxing&level=intermediate">Mittel</a>']])),
    ],
    faq=[
        ("Was bedeutet 1-2-3 beim Boxen?", "Jab, Cross, Haken der Führhand. Die Zahlen stehen für die Grundschläge, damit ein Trainer Kombinationen schnell ansagen kann."),
        ("Welche Box-Kombination sollte man zuerst lernen?", "Die 1-2, also Jab und Cross. Sie trainiert Distanz, Hüftdrehung und den Rückweg zur Deckung und steckt in den meisten längeren Kombinationen."),
        ("Wie viele Schläge sollte eine Kombination haben?", "Für Anfänger zwei bis drei. Längere Serien lohnen sich erst, wenn Stand und Deckung bis zum letzten Schlag stabil bleiben."),
        ("Gelten die Nummern auch für Rechtsausleger (Southpaws)?", "Ja. Die Nummern hängen an Führhand und Schlaghand, nicht an links und rechts. Die 1 ist immer der Jab mit der vorderen Hand."),
    ],
    read_next='<a href="/downloads/schlagnummern-boxen.pdf">Schlagnummern als PDF</a> · <a href="/schattenboxen-workout.html">Schattenboxen-Workout zum Mitmachen</a> · <a href="/schattenboxen-kombinationen.html">Schattenboxen für Anfänger</a> · <a href="/boxsack-training-anfaenger.html">Boxsack-Training für Anfänger</a> · <a href="/kickbox-kombinationen.html">Kickbox-Kombinationen</a> · <a href="/box-techniken.html">Boxtechniken im 3D-Video</a>',
    cta_h="Box-Kombinationen mit Ansage",
    cta_p="Combat Coach sagt dir Kombinationen an, führt deine Runden und passt alles an dein Level an. Jetzt im App Store, Android folgt bald.",
)
BOX_EN = dict(
    slug="boxing-combinations.html", crumb="Boxing combinations",
    title="Boxing Combinations: Punch Numbers 1–6 and 20 Combos",
    desc="Boxing punch numbers explained: what 1 to 6 mean, plus 20 boxing combinations from beginner to advanced, body shots, counters and a training plan.",
    h1='<span class="accent">Boxing combinations</span>: the punch numbers and 20 combos',
    lead="In boxing, every basic punch has a number: <strong>1 = jab, 2 = cross, 3 = lead hook, 4 = rear hook, 5 = lead uppercut, 6 = rear uppercut.</strong> So a “1-2-3” is jab, cross, hook. Here are 20 combinations in that notation, sorted by what they are for.",
    strip=STRIP_EN.format(s="boxing"),
    sections=[
        ("The boxing punch numbers", table(
            ["Number", "Punch (orthodox)"],
            [["1", "Jab (left)"], ["2", "Cross (right)"], ["3", "Lead hook (left)"],
             ["4", "Rear hook (right)"], ["5", "Lead uppercut (left)"], ["6", "Rear uppercut (right)"]])
         + p("Odd numbers are always the lead hand, even numbers the rear hand. In <a href=\"/en/southpaw-stance.html\">southpaw</a>, swap left and right. A “b” after the number means a punch to the <strong>body</strong> here: 3b is the lead hook to the body. The system is widely used but not standardised, so ask at a new gym whether they count the same way.")),
        ("5 basic combinations for beginners", p("Once these five are solid, you have the frame for almost everything that follows.") + table(K_EN, [
            ["1 – 1", "Double jab: the first measures the distance, the second lands."],
            ["1 – 2", "The most important combination in boxing. The jab opens, the cross follows on the same line."],
            ["1 – 1 – 2", "Take a small step in with the second jab so the cross reaches."],
            ["1 – 2 – 1", "The last jab covers your way out."],
            ["1 – 2 – 3", "Straight first, then from the side: the guard has to close two different paths."]])
         + clip("cross-hips", "Cross: Rotate from the hips", "/en/cross-punch-technique.html", "Cross technique step by step")),
        ("4 combinations with hooks", p("The cross and the lead hook belong together: the rotation of one loads the other.") + table(K_EN, [
            ["2 – 3 – 2", "Three hard punches, with the hips turning the opposite way each time."],
            ["3 – 2", "Short and surprising, because there is no jab to announce it."],
            ["1 – 2 – 3 – 2", "The standard bag series: keep the fourth punch as clean as the first."],
            ["1 – 2 – 3 – 4", "Only throw the 4 at close range, otherwise you leave yourself open."]])
         + clip("hook-arm", "Hook: Arm bent at 90 degrees", "/en/hook-punch-technique.html", "Hook technique step by step")),
        ("4 combinations to the body", p("Bend your knees for body shots. If you only lean forward, your head ends up in the path of the next punch.") + table(K_EN, [
            ["1 – 2b", "Jab high, cross to the stomach: the simplest level change."],
            ["1b – 2", "The reverse: the jab pulls the guard down, the cross goes to the head."],
            ["1 – 2 – 3b", "After two punches to the head the elbows are up and the side is open."],
            ["3b – 3", "The same hook twice, first low, then high."]])),
        ("3 combinations with uppercuts", p("Uppercuts belong at close range. Thrown from too far out, they leave your guard open for too long.") + table(K_EN, [
            ["1 – 6 – 3", "The uppercut goes through the middle, the hook then comes around the outside."],
            ["6 – 3 – 2", "Start up close and use the cross to get back to distance."],
            ["1 – 2 – 5 – 2", "After the cross the lead hand comes from below, then straight again."]])
         + clip("uppercut-legs", "Uppercut: Extend the leg and drive up", "/en/uppercut-technique.html", "Uppercut technique step by step")),
        ("4 counter combinations", p("On your own, you practise counters as a fixed pattern: defend, then answer straight away. Timing against real punches only comes with a partner.") + table(K_EN, [
            ["Catch the jab – 1 – 2", "Stop the jab with your rear palm and punch straight back."],
            ["Slip outside – 2 – 3", "Move past the jab towards your rear hand side, where the cross is already loaded."],
            ["Pull back – 2", "Let the jab fall just short and answer with the cross while it returns."],
            ["1 – 2 – roll – 2 – 3", "After your one-two, go under the hook and keep punching."]])),
        ("How to learn combinations properly", ul([
            "<strong>Start slow:</strong> Slow motion first, then half speed. Only speed up once both hands return to your chin after every punch.",
            "<strong>Few per session:</strong> Two or three combinations are enough. Repetition beats variety.",
            "<strong>Finish with movement:</strong> Step off to the side after the last punch. The <a href=\"/en/boxing-footwork-drills.html\">boxing footwork drills</a> show you how.",
            "<strong>Have them called out:</strong> If you read them off a list, you aren't reacting. The generator calls combos at random."])
         + p('A simple structure with the <a href="/en/boxing-timer.html?rounds=4&round=120&rest=60">boxing timer set to 4 × 2 minutes</a>:')
         + table(["Round", "Content"], [["1", "Only 1 – 2, slow and clean"], ["2", "1 – 2 – 3 and 2 – 3 – 2, alternating"], ["3", "One body combination of your choice"],
             ["4", 'On command: generator on <a href="/en/boxing-combo-generator.html?sport=boxing&level=beginner">beginner</a> or <a href="/en/boxing-combo-generator.html?sport=boxing&level=intermediate">intermediate</a>']])),
    ],
    faq=[
        ("What does 1-2-3 mean in boxing?", "Jab, cross, lead hook. The numbers stand for the basic punches so that a coach can call combinations quickly."),
        ("Which boxing combination should you learn first?", "The 1-2, jab and cross. It trains distance, hip rotation and the return to guard, and it is part of most longer combinations."),
        ("How many punches should a combination have?", "Two to three for beginners. Longer series only pay off once your stance and guard stay solid until the last punch."),
        ("Are the punch numbers the same for southpaws?", "Yes. The numbers refer to the lead and rear hand, not to left and right. The 1 is always the jab with the front hand."),
    ],
    read_next='<a href="/downloads/boxing-punch-numbers.pdf">Punch numbers as a PDF</a> · <a href="/en/shadow-boxing-workout.html">Follow-along shadow boxing workout</a> · <a href="/en/shadowboxing-combinations.html">Shadowboxing combos</a> · <a href="/en/heavy-bag-training-beginners.html">Heavy bag drills for beginners</a> · <a href="/en/kickboxing-combinations.html">Kickboxing combinations</a> · <a href="/en/boxing-techniques.html">Boxing techniques in 3D video</a>',
    cta_h="Boxing combinations with callouts",
    cta_p="Combat Coach calls out combinations, runs your rounds and adapts to your level. Now on the App Store, Android coming soon.",
)

# ---------------------------------------------------------------------------
# Kickbox-Kombinationen
# ---------------------------------------------------------------------------
KB_DE = dict(
    slug="kickbox-kombinationen.html", crumb="Kickbox-Kombinationen",
    title="Kickbox-Kombinationen: 18 Combos für Sack & Pratzen",
    desc="18 Kickbox-Kombinationen nach Ziel sortiert: Low Kick, Body Kick, Frontkick, High Kick und Combos, die mit dem Kick beginnen – mit Erklärung und Plan.",
    h1='<span class="accent">Kickbox-Kombinationen</span>: 18 Combos nach Ziel sortiert',
    lead="Eine gute Kickbox-Kombination verbindet Hände und Beine so, dass eines das andere vorbereitet. Die beste für den Anfang ist <strong>Jab – Cross – Low Kick</strong>. Hier sind 18 Kombinationen, sortiert danach, womit du treffen willst, jeweils mit dem Grund, warum sie funktionieren.",
    strip=STRIP_DE.format(s="kickboxing"),
    sections=[
        ("Bevor du loslegst", p('Schläge stehen hier als Nummern: <strong>1 = Jab, 2 = Cross, 3 = Führhand-Haken</strong>. Alle sechs erklärt der Ratgeber <a href="/box-kombinationen.html">Box-Kombinationen</a>. Kicks kommen mit dem hinteren Bein, wenn nichts anderes dabeisteht.')
         + p("Welche Tritte erlaubt sind, hängt vom Regelwerk ab. Low Kicks sind zum Beispiel im K-1-Stil Standard, in anderen Kickbox-Varianten verboten. Für das Training am Sack spielt das keine Rolle, für Sparring und Wettkampf frag deinen Trainer.")),
        ("5 Kombinationen mit Low Kick", table(K_DE, [
            ["1 – 2 – Low Kick", "Der Klassiker: Der Cross bringt das Gewicht aufs vordere Bein, das hintere ist frei zum Treten."],
            ["1 – Low Kick", "Der Jab nimmt kurz die Sicht, der Kick folgt sofort."],
            ["1 – 2 – 3 – Low Kick", "Der Haken dreht die Hüfte zurück und lädt den Kick."],
            ["2 – Low Kick (vorderes Bein)", "Nach dem Cross dreht die Hüfte in die Gegenrichtung. Vorher kurz umsetzen."],
            ["3 – Low Kick", "Zwei kurze Aktionen: oben außen, unten außen."]])
         + clip("kick-step", "Roundhouse Kick: Kleiner Schritt nach außen", "/roundhouse-kick-technik.html", "Roundhouse Kick Schritt für Schritt")),
        ("4 Kombinationen mit Body Kick", p("Der Kick zum Körper trifft, wenn die Arme oben sind. Dafür sorgen die Schläge davor.") + table(K_DE, [
            ["1 – 2 – Body Kick", "Zwei Schläge zum Kopf heben die Ellbogen, der Kick geht darunter."],
            ["1 – 1 – Body Kick", "Der zweite Jab hält den Gegner beschäftigt, während du den Schritt nach außen machst."],
            ["2 – Body Kick (vorderes Bein)", "Gegenläufige Drehung, kommt von der anderen Seite als erwartet."],
            ["Body Kick – 2", "Der Fuß landet vorn, der Cross folgt, solange der Arm des Gegners noch unten ist."]])
         + clip("kick-hips", "Roundhouse Kick: Aus der Hüfte drehen", "/roundhouse-kick-technik.html", "Roundhouse Kick Schritt für Schritt")),
        ("3 Kombinationen mit Frontkick", p("Der Frontkick schafft Abstand. Du nutzt ihn, um zu stoppen oder um aus der Distanz anzufangen.") + table(K_DE, [
            ["Frontkick – 1 – 2", "Wegschieben, dann mit den Händen nachsetzen."],
            ["1 – Frontkick", "Der Jab lenkt nach oben ab, der Tritt geht zum Bauch."],
            ["1 – 2 – Frontkick", "Abschluss, der dich wieder aus der Schlagdistanz bringt."]])),
        ("3 Kombinationen mit High Kick", p("Nur so hoch treten, wie du sicher stehst. Ein sauberer Body Kick bringt mehr als ein wackeliger High Kick.") + table(K_DE, [
            ["1 – 2 – High Kick", "Die Geraden binden die Deckung in der Mitte, der Kick kommt außen herum."],
            ["1 – 2K – High Kick", "Der Cross zum Körper (2K) zieht die Hände nach unten."],
            ["Low Kick – 1 – 2 – High Kick", "Erst tief, dann hoch: Der Gegner schützt noch das Bein."]])),
        ("3 Kombinationen, die mit dem Kick beginnen", p("Wichtig ist, dass der Fuß nach dem Tritt kontrolliert landet. Aus einem schlechten Stand wird kein guter Schlag.") + table(K_DE, [
            ["Low Kick – 2 – 3", "Fuß zurück in die Stellung, dann sofort die Hände."],
            ["Low Kick (vorderes Bein) – 2", "Schneller, kurzer Kick als Auftakt statt eines Jabs."],
            ["Frontkick – Low Kick", "Erst stoppen, dann das belastete Bein treffen."]])),
        ("Trainingsplan: 5 Runden Kickbox-Kombinationen", p('Stell den <a href="/box-timer.html?rounds=5&round=120&rest=60">Box-Timer auf 5 × 2 Minuten</a> mit 1 Minute Pause.')
         + table(["Runde", "Inhalt"], [["1", "Schattenboxen: 1 – 2 – Low Kick, langsam"], ["2", "Low-Kick-Kombinationen, linkes und rechtes Bein"], ["3", "Body Kick und Frontkick im Wechsel"], ["4", "Kombinationen, die mit dem Kick beginnen"],
             ["5", 'Auf Ansage: <a href="/box-kombinationen-generator.html?sport=kickboxing&level=beginner">Einsteiger</a>, <a href="/box-kombinationen-generator.html?sport=kickboxing&level=intermediate">Mittel</a> oder <a href="/box-kombinationen-generator.html?sport=kickboxing&level=advanced">Fortgeschritten</a>']])),
        ("Typische Fehler", ul([
            "<strong>Pause vor dem Kick:</strong> Hand und Bein gehören in einen Ablauf. Der Schritt nach außen passiert, während der letzte Schlag zurückkommt.",
            "<strong>Hände fallen beim Treten:</strong> Mindestens eine Hand bleibt am Kopf.",
            "<strong>Mit dem Fußrücken treffen:</strong> Am Sack mit dem unteren Schienbein treffen, das ist stabiler.",
            "<strong>Zu nah stehen:</strong> Nach zwei Schlägen bist du oft zu dicht dran. Der Schritt nach außen schafft Platz."])),
    ],
    faq=[
        ("Welche Kickbox-Kombination ist die beste für Anfänger?", "Jab – Cross – Low Kick. Sie ist kurz, verbindet Hände und Beine und lässt sich gut im Schattenboxen und am Sack üben."),
        ("Wie übt man Kickbox-Kombinationen ohne Partner?", "Als Schattenboxen und am Sack. Beginne langsam, nimm dir zwei bis drei Kombinationen pro Einheit vor und lass sie dir danach zufällig ansagen."),
        ("Was ist der Unterschied zu Muay-Thai-Kombinationen?", "Im Muay Thai kommen Ellbogen, mehr Knie und der Clinch dazu. Viele Kombinationen aus Schlägen und Roundhouse Kicks funktionieren in beiden Sportarten."),
    ],
    read_next='<a href="/kickboxen-boxsack-training.html">Kickboxen am Boxsack</a> · <a href="/kickboxen-zuhause.html">Kickboxen zu Hause</a> · <a href="/kickboxen-training.html">Kickboxen lernen</a> · <a href="/muay-thai-kombinationen.html">Muay-Thai-Kombinationen</a> · <a href="/roundhouse-kick-technik.html">Roundhouse Kick im 3D-Video</a> · <a href="/box-kombinationen.html">Box-Kombinationen mit Nummern</a>',
    cta_h="Kickboxen mit Ansage",
    cta_p="Combat Coach sagt dir Kickbox-Kombinationen an und führt deine Runden, zu Hause, am Sack oder im Gym. Jetzt im App Store, Android folgt bald.",
)
KB_EN = dict(
    slug="kickboxing-combinations.html", crumb="Kickboxing combinations",
    title="Kickboxing Combinations: 18 Combos for Bag & Pads",
    desc="18 kickboxing combinations sorted by goal: low kick, body kick, front kick, high kick and combos that start with a kick – each explained, plus a plan.",
    h1='<span class="accent">Kickboxing combinations</span>: 18 combos sorted by goal',
    lead="A good kickboxing combination links hands and legs so that one sets up the other. The best one to start with is <strong>jab – cross – low kick</strong>. Here are 18 combinations sorted by the strike you want to land, each with the reason it works.",
    strip=STRIP_EN.format(s="kickboxing"),
    sections=[
        ("Before you start", p('Punches are written as numbers here: <strong>1 = jab, 2 = cross, 3 = lead hook</strong>. The guide to <a href="/en/boxing-combinations.html">boxing combinations</a> explains all six. Kicks use the rear leg unless stated otherwise.')
         + p("Which kicks are allowed depends on the rule set. Low kicks are standard in K-1 style rules, for example, but banned in other kickboxing formats. For bag work that doesn't matter; for sparring and competition, ask your coach.")),
        ("5 combinations with the low kick", table(K_EN, [
            ["1 – 2 – low kick", "The classic: the cross moves your weight onto the lead leg, leaving the rear leg free to kick."],
            ["1 – low kick", "The jab blocks the view for a moment, the kick follows at once."],
            ["1 – 2 – 3 – low kick", "The hook turns your hips back and loads the kick."],
            ["2 – low kick (lead leg)", "After the cross the hips turn the opposite way. Switch your feet briefly first."],
            ["3 – low kick", "Two short actions: outside high, outside low."]])
         + clip("kick-step", "Roundhouse kick: Small step slightly outside", "/en/roundhouse-kick-technique.html", "Roundhouse kick step by step")),
        ("4 combinations with the body kick", p("The body kick lands when the arms are up. The punches before it take care of that.") + table(K_EN, [
            ["1 – 2 – body kick", "Two punches to the head lift the elbows, the kick goes underneath."],
            ["1 – 1 – body kick", "The second jab keeps your opponent busy while you step to the outside."],
            ["2 – body kick (lead leg)", "Opposite rotation, arriving from the less expected side."],
            ["Body kick – 2", "Your foot lands in front and the cross follows while your opponent's arm is still low."]])
         + clip("kick-hips", "Roundhouse kick: Rotate from the hips", "/en/roundhouse-kick-technique.html", "Roundhouse kick step by step")),
        ("3 combinations with the front kick", p("The front kick creates distance. Use it to stop someone or to start from far out.") + table(K_EN, [
            ["Front kick – 1 – 2", "Push away, then follow up with the hands."],
            ["1 – front kick", "The jab draws attention up, the kick goes to the stomach."],
            ["1 – 2 – front kick", "A finish that takes you back out of punching range."]])),
        ("3 combinations with the high kick", p("Only kick as high as you can stand safely. A clean body kick is worth more than a shaky high kick.") + table(K_EN, [
            ["1 – 2 – high kick", "The straight punches hold the guard in the middle, the kick comes around the outside."],
            ["1 – 2b – high kick", "The cross to the body (2b) pulls the hands down."],
            ["Low kick – 1 – 2 – high kick", "Low first, then high: your opponent is still protecting the leg."]])),
        ("3 combinations that start with a kick", p("What matters is that the foot lands under control after the kick. A bad stance never leads to a good punch.") + table(K_EN, [
            ["Low kick – 2 – 3", "Foot back into stance, then straight to the hands."],
            ["Low kick (lead leg) – 2", "A quick, short kick as an opener instead of a jab."],
            ["Front kick – low kick", "Stop them first, then hit the leg that carries the weight."]])),
        ("Training plan: 5 rounds of kickboxing combos", p('Set the <a href="/en/boxing-timer.html?rounds=5&round=120&rest=60">boxing timer to 5 × 2 minutes</a> with 1 minute of rest.')
         + table(["Round", "Content"], [["1", "Shadowboxing: 1 – 2 – low kick, slowly"], ["2", "Low-kick combinations, left and right leg"], ["3", "Body kick and front kick, alternating"], ["4", "Combinations that start with a kick"],
             ["5", 'On command: <a href="/en/boxing-combo-generator.html?sport=kickboxing&level=beginner">beginner</a>, <a href="/en/boxing-combo-generator.html?sport=kickboxing&level=intermediate">intermediate</a> or <a href="/en/boxing-combo-generator.html?sport=kickboxing&level=advanced">advanced</a>']])),
        ("Common mistakes", ul([
            "<strong>Pausing before the kick:</strong> Hand and leg belong in one movement. Step to the outside while the last punch is coming back.",
            "<strong>Dropping the hands while kicking:</strong> At least one hand stays at your head.",
            "<strong>Landing with the top of the foot:</strong> On the bag, hit with the lower shin, which is more stable.",
            "<strong>Standing too close:</strong> After two punches you are often too near. The step to the outside makes room."])),
    ],
    faq=[
        ("What is the best kickboxing combination for beginners?", "Jab – cross – low kick. It is short, links hands and legs and works well in shadowboxing and on the bag."),
        ("How do you practise kickboxing combinations without a partner?", "As shadowboxing and on the bag. Start slowly, pick two or three combinations per session and then have them called out at random."),
        ("What is the difference from Muay Thai combinations?", "Muay Thai adds elbows, more knees and the clinch. Many combinations of punches and roundhouse kicks work in both sports."),
    ],
    read_next='<a href="/en/kickboxing-heavy-bag-workout.html">Kickboxing heavy bag workout</a> · <a href="/en/kickboxing-workout-at-home.html">Kickboxing workout at home</a> · <a href="/en/kickboxing-training.html">Kickboxing for beginners</a> · <a href="/en/muay-thai-combinations.html">Muay Thai combos</a> · <a href="/en/roundhouse-kick-technique.html">Roundhouse kick in 3D video</a> · <a href="/en/boxing-combinations.html">Boxing combinations by number</a>',
    cta_h="Kickboxing with callouts",
    cta_p="Combat Coach calls out kickboxing combinations and runs your rounds, at home, on the bag or in the gym. Now on the App Store, Android coming soon.",
)

# ---------------------------------------------------------------------------
# Beinarbeit
# ---------------------------------------------------------------------------
D_DE, D_EN = ["Richtung", "Dieser Fuß geht zuerst"], ["Direction", "This foot goes first"]
FW_DE = dict(
    slug="beinarbeit-boxen.html", crumb="Beinarbeit im Boxen",
    title="Beinarbeit im Boxen: Grundschritte & 8 Übungen",
    desc="Beinarbeit im Boxen verbessern: die Grundschritte, 8 Übungen ohne Geräte für zu Hause, typische Fehler und ein 15-Minuten-Plan mit Timer.",
    h1='<span class="accent">Beinarbeit im Boxen</span>: Grundschritte und 8 Übungen für zu Hause',
    lead="Die wichtigste Regel der Beinarbeit: <strong>Der Fuß, der näher an der Bewegungsrichtung steht, geht zuerst, der andere zieht gleich weit nach.</strong> So bleibt dein Stand immer gleich breit und du kannst jederzeit schlagen. Hier sind die Grundschritte, acht Übungen ohne Geräte und ein fertiger 15-Minuten-Plan.",
    strip='Runden, Pausen und Kombinationen auf Ansage: <a href="{u}" target="_blank" rel="noopener">Combat Coach kostenlos im App Store laden</a> – oder sofort im Browser mit dem <a href="/box-timer.html">Box-Timer</a>.',
    sections=[
        ("Die Grundschritte", p("Ausgangspunkt ist immer die <a href=\"/boxstellung.html\">Boxstellung</a>: Füße etwa schulterbreit, Knie locker, Gewicht auf den Fußballen. Die Tabelle gilt für die Normalauslage (linker Fuß vorn), als <a href=\"/rechtsausleger-boxen.html\">Rechtsausleger</a> tauschst du links und rechts.")
         + table(D_DE, [["Vorwärts", "linker (vorderer) Fuß"], ["Rückwärts", "rechter (hinterer) Fuß"], ["Nach links", "linker Fuß"], ["Nach rechts", "rechter Fuß"]])
         + p("Die Schritte sind klein, etwa eine halbe Fußlänge bis eine Fußlänge. Die Füße gleiten knapp über dem Boden, kreuzen sich nie und kommen nie zusammen.")
         + clip("stance-feet", "Boxstellung: Füße und Knie", "/boxstellung.html", "Boxstellung Schritt für Schritt")),
        ("Der Pivot: aus der Linie drehen", p("Beim Pivot bleibt der vordere Fußballen am Boden und wird zum Drehpunkt. Der hintere Fuß schwingt herum, bis du wieder in deiner Stellung stehst, nur in einem neuen Winkel. Ein Achtel bis ein Viertel Kreis reicht. So stehst du nach einer Kombination nicht mehr dort, wo der Konter hingeht.")),
        ("8 Übungen für bessere Beinarbeit", drills([
            ["1. Das Quadrat", "Vier Schritte vor, vier nach rechts, vier zurück, vier nach links", "Der Stand ist nach jedem Schritt gleich breit"],
            ["2. Linie vor und zurück", "Auf einer Bodenfuge vor- und zurückgleiten, die Linie läuft zwischen den Füßen", "Die Füße stehen nie hintereinander auf der Linie"],
            ["3. Federn und Stopp", "Locker federn, alle paar Sekunden in der Stellung einfrieren", "Beim Stopp stehst du sofort stabil"],
            ["4. Im Kreis", "Um eine Wasserflasche kreisen, eine Runde links, eine rechts", "Blick und Führfuß bleiben auf die Flasche gerichtet"],
            ["5. Pivot-Serie", "Jab, dann Pivot, wieder Jab", "Nach der Drehung bist du sofort schlagbereit"],
            ["6. Rein – raus", "Schritt vor mit Jab, sofort Schritt zurück", "Nicht stehen bleiben, um das Ergebnis anzusehen"],
            ["7. Raus im Winkel", "1 – 2 schlagen, danach ein Schritt zur Seite", "Erst der Fuß, der in die Richtung zeigt"],
            ["8. Seilspringen", "Locker im Wechselschritt", "Leise landen, nur auf den Ballen"]], "Achte darauf:")
         + p("Die Übungen 1 bis 4 machst du zuerst ohne Schläge. Erst wenn die Füße von allein laufen, kommen die Hände dazu.")),
        ("15-Minuten-Plan für zu Hause", p('Du brauchst etwa zwei mal zwei Meter Platz. Stell den <a href="/box-timer.html?rounds=5&round=120&rest=60">Box-Timer auf 5 × 2 Minuten</a> mit 1 Minute Pause.')
         + table(["Runde", "Inhalt"], [["1", "Quadrat und Linie, ohne Schläge"], ["2", "Kreis, nach einer Minute die Richtung wechseln"], ["3", "Rein – raus mit Jab"], ["4", "Pivot-Serie und 1 – 2 mit Schritt zur Seite"], ["5", 'Freies Schattenboxen oder Combos aus dem <a href="/box-kombinationen-generator.html?sport=boxing&level=beginner">Generator</a>, nach jeder Kombination den Platz wechseln']])
         + p("Zwei- bis dreimal pro Woche reicht. Du kannst den Plan auch als Aufwärmen vor dem Sack nutzen.")),
        ("Typische Fehler", ul([
            "<strong>Füße kreuzen:</strong> In diesem Moment hast du keinen Stand. Lieber zwei kleine Schritte als ein großer.",
            "<strong>Füße kommen zusammen:</strong> Der zweite Fuß zieht nur so weit nach, wie der erste gegangen ist.",
            "<strong>Zu viel hüpfen:</strong> Wer in der Luft ist, kann weder schlagen noch ausweichen. Federn ja, springen nein.",
            "<strong>Auf den Boden schauen:</strong> Der Blick bleibt vorn. Kontrolliere die Füße lieber im Spiegel oder per Handyvideo.",
            "<strong>Immer geradeaus zurück:</strong> Nach ein bis zwei Schritten rückwärts einen Winkel nehmen."])),
        ("Unterschiede zu Kickboxen und Muay Thai", p("Mit Kicks im Spiel stehst du etwas höher, damit das vordere Bein schnell hochkommt. Im Muay Thai ist die Bewegung oft ruhiger und das Gewicht liegt etwas weiter hinten, um Low Kicks abzublocken. Die Grundregel bleibt gleich: kleine Schritte, nie kreuzen.")),
    ],
    faq=[
        ("Wie kann ich meine Beinarbeit beim Boxen verbessern?", "Übe die Grundschritte zwei- bis dreimal pro Woche für 10 bis 15 Minuten, zuerst ohne Schläge. Danach verbindest du jeden Schritt mit einem Jab und jede Kombination mit einem Schritt zur Seite."),
        ("Welcher Fuß geht beim Boxen zuerst?", "Der Fuß, der näher an der Bewegungsrichtung steht. Vorwärts der vordere, rückwärts der hintere, nach links der linke, nach rechts der rechte."),
        ("Ist Seilspringen gut für die Beinarbeit?", "Ja, für Rhythmus, Waden und leichtes Landen. Die eigentlichen Boxschritte ersetzt es nicht, die musst du extra üben."),
        ("Kann man Beinarbeit ohne Geräte trainieren?", "Ja. Etwa zwei mal zwei Meter freier Boden und eine Bodenfuge als Linie genügen. Eine Koordinationsleiter ist nicht nötig."),
    ],
    read_next='<a href="/boxstellung.html">Boxstellung im 3D-Video</a> · <a href="/box-kombinationen.html">Box-Kombinationen mit Nummern</a> · <a href="/schattenboxen-kombinationen.html">Schattenboxen für Anfänger</a> · <a href="/boxen-alleine-trainieren.html">Boxen alleine trainieren</a>',
    cta_h="In Bewegung bleiben, auf Ansage",
    cta_p="Combat Coach führt deine Runden und sagt dir Kombinationen an, damit du den Blick vorn behältst. Jetzt im App Store, Android folgt bald.",
)
FW_EN = dict(
    slug="boxing-footwork-drills.html", crumb="Boxing footwork",
    title="Boxing Footwork: Basic Steps & 8 Drills for Home",
    desc="Improve your boxing footwork: the basic steps, 8 drills you can do at home without equipment, common mistakes and a 15-minute plan with a timer.",
    h1='<span class="accent">Boxing footwork</span>: basic steps and 8 drills for home',
    lead="The most important rule of footwork: <strong>the foot closest to the direction you are moving goes first, the other follows by the same distance.</strong> That keeps your stance the same width, so you can punch at any moment. Here are the basic steps, eight drills without equipment and a ready-made 15-minute plan.",
    strip='Rounds, rest and combos on command: <a href="{u}" target="_blank" rel="noopener">get Combat Coach free on the App Store</a> – or start right now in your browser with the <a href="/en/boxing-timer.html">boxing timer</a>.',
    sections=[
        ("The basic steps", p("You always start from your <a href=\"/en/boxing-stance.html\">boxing stance</a>: feet about shoulder-width apart, knees soft, weight on the balls of your feet. The table is for orthodox (left foot forward); in <a href=\"/en/southpaw-stance.html\">southpaw</a>, swap left and right.")
         + table(D_EN, [["Forward", "left (front) foot"], ["Backward", "right (back) foot"], ["To the left", "left foot"], ["To the right", "right foot"]])
         + p("Keep the steps small, about half a foot length to one foot length. The feet glide just above the floor, never cross and never come together.")
         + clip("stance-feet", "Boxing stance: Feet and knees", "/en/boxing-stance.html", "Boxing stance step by step")),
        ("The pivot: turning off the line", p("In a pivot, the ball of the front foot stays on the floor and becomes the turning point. The back foot swings around until you are in your stance again, just at a new angle. An eighth to a quarter of a circle is enough. After a combination, you are no longer standing where the counter is going.")),
        ("8 boxing footwork drills", drills([
            ["1. The square", "Four steps forward, four right, four back, four left", "Your stance is the same width after every step"],
            ["2. Line forward and back", "Glide forward and back along a line on the floor, with the line between your feet", "Your feet never stand one behind the other on the line"],
            ["3. Bounce and freeze", "Bounce lightly and freeze in your stance every few seconds", "You are stable the moment you stop"],
            ["4. The circle", "Circle around a water bottle, one round left, one round right", "Eyes and front foot keep pointing at the bottle"],
            ["5. Pivot series", "Jab, pivot, jab again", "You are ready to punch right after the turn"],
            ["6. In and out", "Step in with a jab, step straight back out", "Don't stay to admire your work"],
            ["7. Exit at an angle", "Throw 1 – 2, then step to the side", "The foot on that side moves first"],
            ["8. Skipping rope", "Relaxed, alternating feet", "Land quietly, only on the balls of your feet"]], "Watch for:")
         + p("Do drills 1 to 4 without punches first. Add the hands once your feet move without thinking.")),
        ("A 15-minute footwork workout at home", p('You need roughly two by two metres (about 7 × 7 ft). Set the <a href="/en/boxing-timer.html?rounds=5&round=120&rest=60">boxing timer to 5 × 2 minutes</a> with 1 minute of rest.')
         + table(["Round", "Content"], [["1", "Square and line, no punches"], ["2", "Circle, change direction after one minute"], ["3", "In and out with the jab"], ["4", "Pivot series and 1 – 2 with a step to the side"], ["5", 'Free shadowboxing or combos from the <a href="/en/boxing-combo-generator.html?sport=boxing&level=beginner">generator</a>, changing position after every combination']])
         + p("Two to three times a week is enough. You can also use the plan as a warm-up before bag work.")),
        ("Common mistakes", ul([
            "<strong>Crossing your feet:</strong> At that moment you have no base. Take two small steps instead of one big one.",
            "<strong>Feet coming together:</strong> The second foot only follows as far as the first one went.",
            "<strong>Bouncing too much:</strong> In the air you can neither punch nor evade. Stay springy, but don't jump.",
            "<strong>Looking at the floor:</strong> Keep your eyes forward. Check your feet in a mirror or on a phone video instead.",
            "<strong>Always backing up in a straight line:</strong> After one or two steps back, take an angle."])),
        ("Differences in kickboxing and Muay Thai", p("With kicks in play you stand a little taller so the front leg can come up quickly. In Muay Thai, movement is often calmer and the weight sits slightly further back to check low kicks. The basic rule stays the same: small steps, never cross.")),
    ],
    faq=[
        ("How can I improve my boxing footwork?", "Practise the basic steps two to three times a week for 10 to 15 minutes, without punches at first. Then link every step with a jab and every combination with a step to the side."),
        ("Which foot moves first in boxing?", "The foot closest to the direction you are moving. Forward it is the front foot, backward the back foot, to the left the left foot, to the right the right foot."),
        ("Is skipping rope good for footwork?", "Yes, for rhythm, calves and light landings. It doesn't replace the actual boxing steps, which you need to practise separately."),
        ("Can you train footwork without equipment?", "Yes. About two by two metres of free floor and a line on the ground are enough. You don't need an agility ladder."),
    ],
    read_next='<a href="/en/boxing-stance.html">Boxing stance in 3D video</a> · <a href="/en/boxing-combinations.html">Boxing combinations by number</a> · <a href="/en/shadowboxing-combinations.html">Shadowboxing combos</a> · <a href="/en/train-boxing-alone.html">Solo boxing training</a>',
    cta_h="Keep moving, on command",
    cta_p="Combat Coach runs your rounds and calls out combinations so you can keep your eyes forward. Now on the App Store, Android coming soon.",
)

# ---------------------------------------------------------------------------
# Muay Thai am Sack + Schattenboxen (Plan fuers Alleintraining)
# ---------------------------------------------------------------------------
MS_DE = dict(
    slug="muay-thai-boxsack-training.html", crumb="Muay Thai am Sack",
    title="Muay Thai am Boxsack & Schattenboxen: 2 Workouts",
    desc="Muay Thai alleine trainieren: ein 30-Minuten-Workout am Boxsack, 11 Minuten Schattenboxen ohne Geräte, passende Combos, Sack-Tipps und typische Fehler.",
    h1='<span class="accent">Muay Thai am Boxsack</span> und im Schattenboxen: 2 fertige Workouts',
    lead="Für Muay Thai alleine brauchst du zwei Dinge: <strong>Schattenboxen für saubere Bewegung und den Sack für Distanz und Treffer.</strong> Hier sind zwei fertige Workouts: 30 Minuten am Boxsack und 11 Minuten Schattenboxen ohne Geräte, Runde für Runde mit passenden Kombinationen.",
    strip='Runden und Kombinationen auf Ansage: <a href="{u}" target="_blank" rel="noopener">Combat Coach kostenlos im App Store laden</a> – oder sofort im Browser mit dem <a href="/muay-thai-timer.html">Muay-Thai-Timer</a>.',
    sections=[
        ("Workout 1: 30 Minuten Muay Thai am Boxsack", p('Fünf Minuten aufwärmen, sechs Runden, zwei Minuten auslaufen. Stell den <a href="/muay-thai-timer.html?rounds=6&round=180&rest=60">Muay-Thai-Timer auf 6 × 3 Minuten</a> mit 1 Minute Pause. Wenn dir drei Minuten zu lang sind, nimm <a href="/muay-thai-timer.html?rounds=6&round=120&rest=60">6 × 2 Minuten</a>.')
         + table(["Runde", "Inhalt"], [
            ["1", "Distanz: nur Jab und Teep, nach jeder Aktion wieder raus"],
            ["2", "Roundhouse Kicks, einzeln und sauber, nach der Hälfte die Seite wechseln"],
            ["3", "Hände und Kick: 1 – 2 – Body Kick, dann 1 – 1 – 2 – Low Kick"],
            ["4", "Teep – Schritt zurück – Roundhouse Kick: Abstand immer neu finden"],
            ["5", "Nahdistanz: Knie am Sack, dazwischen kontrollierte Ellbogen"],
            ["6", 'Auf Ansage: <a href="/box-kombinationen-generator.html?sport=muaythai&level=beginner">Einsteiger</a> oder <a href="/box-kombinationen-generator.html?sport=muaythai&level=intermediate">Mittel</a>']])
         + p("Als Anfänger startest du mit den Runden 1 bis 3 und nimmst alle ein bis zwei Wochen eine Runde dazu.")
         + clip("kick-hips", "Roundhouse Kick: Aus der Hüfte drehen", "/roundhouse-kick-technik.html", "Roundhouse Kick Schritt für Schritt")),
        ("Workout 2: 11 Minuten Muay-Thai-Schattenboxen", p('Vier Runden ohne Geräte, gut für zu Hause oder als Aufwärmen vor dem Sack. Stell den <a href="/muay-thai-timer.html?rounds=4&round=120&rest=60">Muay-Thai-Timer auf 4 × 2 Minuten</a> mit 1 Minute Pause.')
         + table(["Runde", "Inhalt"], [
            ["1", "Nur Stand und Schritte, dazu ab und zu ein Jab"],
            ["2", "Hände und Teep, jeden Tritt kontrolliert zurücksetzen"],
            ["3", "Kombinationen mit Roundhouse Kick in halbem Tempo"],
            ["4", "Frei: Stell dir einen Gegner vor, der auch zurückschlägt"]])
         + p("Ohne Sack bremst nichts deinen Kick. Tritt deshalb locker, dreh nach dem Kick einmal durch oder setz das Bein bewusst wieder ab. Das Knie soll den Schwung nie allein stoppen.")),
        ("6 Muay-Thai-Combos für Sack und Schattenboxen", p("1 = Jab, 2 = Cross, 3 = Führhand-Haken. Alle sechs funktionieren mit und ohne Sack.")
         + table(K_DE, [
            ["1 – 1 – 2 – Low Kick", "Der zweite Jab bringt dich in Reichweite für Cross und Kick."],
            ["1 – 2 – 3 – Body Kick", "Der Haken holt die Hüfte zurück und lädt den Kick."],
            ["Teep – 1 – 2 – Low Kick", "Erst Abstand, dann Hände, dann Bein."],
            ["1 – 2 – Teep", "Nach den Schlägen schiebst du dich wieder auf Distanz."],
            ["Body Kick – 1 – 2", "Den Fuß sauber absetzen, dann sofort schlagen."],
            ["1 – 2 – Knie – Schritt zurück", "Rein, treffen, wieder raus."]])
         + p('Mehr Auswahl mit Erklärungen, sortiert nach Ziel: <a href="/muay-thai-kombinationen.html">20 Muay-Thai-Kombinationen</a>.')),
        ("So triffst du den Sack richtig", ul([
            "<strong>Roundhouse Kick:</strong> Mit dem unteren bis mittleren Schienbein treffen, nicht mit dem Fußrücken. Das Standbein dreht mit.",
            "<strong>Teep:</strong> Mit dem Fußballen in die Mitte drücken. Schwingt der Sack gerade weg, hast du die Mitte getroffen, dreht er sich, warst du daneben.",
            "<strong>Knie:</strong> Nah heran, Hüfte nach vorn schieben, auf dem Standbein leicht hochkommen.",
            "<strong>Ellbogen:</strong> Langsam und locker. Am Sack geht es um den Weg, nicht um Härte.",
            "<strong>Timing:</strong> Triff den Sack, wenn er auf dich zukommt oder ruhig hängt, statt ihm hinterherzulaufen."])),
        ("Welcher Boxsack passt für Muay Thai?", p("Für Low Kicks und Knie ist ein langer Sack praktisch, der fast bis zum Boden reicht, oft als Thai-Sack oder Bananensack verkauft. An einem kurzen Boxsack kannst du trotzdem gut üben: Hände, Teeps, Body Kicks und Knie funktionieren, den Low Kick trainierst du dann im Schattenboxen.")
         + p("Trag Bandagen und Handschuhe. Wenn deine Schienbeine noch nicht an den Sack gewöhnt sind, helfen Schienbeinschoner am Anfang.")),
        ("Typische Fehler beim Training alleine", ul([
            "<strong>Nur auf Kraft gehen:</strong> Zwei harte Kicks und dann Pause bringen wenig. Ein gleichmäßiges Tempo über die Runde ist nützlicher.",
            "<strong>Hände unten lassen:</strong> Der Sack schlägt nicht zurück, deshalb fällt die Deckung hier am schnellsten.",
            "<strong>Vor dem Sack stehen bleiben:</strong> Nach jeder Kombination den Platz wechseln.",
            "<strong>Nur die starke Seite treten:</strong> Plane für das schwächere Bein genauso viel Zeit ein.",
            "<strong>Weitertreten bei Schmerzen:</strong> Druck am Schienbein ist am Anfang normal, stechende Schmerzen sind es nicht. Dann hör auf und lass es abklären, wenn es bleibt."])),
    ],
    faq=[
        ("Kann man Muay Thai alleine am Boxsack lernen?", "Technik, Ausdauer und Kombinationen kannst du am Sack gut üben. Timing, Verteidigung und Clinch brauchen einen Partner, und ein Trainer erkennt Fehler, die du selbst nicht siehst."),
        ("Wie oft sollte man Muay Thai am Sack trainieren?", "Für Anfänger sind zwei Einheiten pro Woche ein guter Start. So haben Schienbeine, Handgelenke und Hüfte Zeit, sich an die Belastung zu gewöhnen."),
        ("Wie lange dauert eine Runde am Sack?", "Im Muay Thai sind drei Minuten üblich. Anfänger beginnen besser mit zwei Minuten und einer Minute Pause."),
        ("Bringt Schattenboxen im Muay Thai etwas?", "Ja. Du trainierst Stand, Gleichgewicht und Übergänge zwischen Händen und Beinen, ohne dass der Sack Fehler verdeckt."),
    ],
    read_next='<a href="/muay-thai-kombinationen.html">20 Muay-Thai-Kombinationen</a> · <a href="/muay-thai-training.html">Muay Thai lernen</a> · <a href="/roundhouse-kick-technik.html">Roundhouse Kick im 3D-Video</a> · <a href="/beinarbeit-boxen.html">Beinarbeit im Boxen</a>',
    cta_h="Dein Muay-Thai-Training auf Ansage",
    cta_p="Combat Coach führt deine Runden und sagt dir Muay-Thai-Kombinationen an, am Sack oder im Schattenboxen. Jetzt im App Store, Android folgt bald.",
)
MS_EN = dict(
    slug="muay-thai-heavy-bag-workout.html", crumb="Muay Thai bag workout",
    title="Muay Thai Heavy Bag & Shadow Boxing: 2 Workouts",
    desc="Train Muay Thai alone: a 30-minute heavy bag workout, 11 minutes of shadow boxing without equipment, matching combos, bag tips and common mistakes.",
    h1='<span class="accent">Muay Thai heavy bag</span> and shadow boxing: 2 ready-made workouts',
    lead="To train Muay Thai alone you need two things: <strong>shadow boxing for clean movement and the bag for distance and impact.</strong> Here are two ready-made workouts: 30 minutes on the heavy bag and 11 minutes of shadow boxing without equipment, round by round with matching combos.",
    strip='Rounds and combos on command: <a href="{u}" target="_blank" rel="noopener">get Combat Coach free on the App Store</a> – or start right now in your browser with the <a href="/en/muay-thai-timer.html">Muay Thai timer</a>.',
    sections=[
        ("Workout 1: 30-minute Muay Thai heavy bag workout", p('Five minutes of warm-up, six rounds, two minutes to cool down. Set the <a href="/en/muay-thai-timer.html?rounds=6&round=180&rest=60">Muay Thai timer to 6 × 3 minutes</a> with 1 minute of rest. If three minutes is too long, use <a href="/en/muay-thai-timer.html?rounds=6&round=120&rest=60">6 × 2 minutes</a>.')
         + table(["Round", "Content"], [
            ["1", "Distance: only jab and teep, move back out after every action"],
            ["2", "Roundhouse kicks, single and clean, switch sides halfway"],
            ["3", "Hands and kick: 1 – 2 – body kick, then 1 – 1 – 2 – low kick"],
            ["4", "Teep – step back – roundhouse kick: find your distance again each time"],
            ["5", "Close range: knees on the bag with controlled elbows in between"],
            ["6", 'On command: <a href="/en/boxing-combo-generator.html?sport=muaythai&level=beginner">beginner</a> or <a href="/en/boxing-combo-generator.html?sport=muaythai&level=intermediate">intermediate</a>']])
         + p("As a beginner, start with rounds 1 to 3 and add one round every week or two.")
         + clip("kick-hips", "Roundhouse kick: Rotate from the hips", "/en/roundhouse-kick-technique.html", "Roundhouse kick step by step")),
        ("Workout 2: 11 minutes of Muay Thai shadow boxing", p('Four rounds without equipment, good for home or as a warm-up before the bag. Set the <a href="/en/muay-thai-timer.html?rounds=4&round=120&rest=60">Muay Thai timer to 4 × 2 minutes</a> with 1 minute of rest.')
         + table(["Round", "Content"], [
            ["1", "Only stance and steps, with a jab now and then"],
            ["2", "Hands and teep, bring every kick back under control"],
            ["3", "Combos with the roundhouse kick at half speed"],
            ["4", "Freestyle: imagine an opponent who hits back"]])
         + p("Without a bag, nothing stops your kick. So kick loosely, and either spin all the way through or put the leg down deliberately. Your knee should never have to stop the swing on its own.")),
        ("6 Muay Thai combos for bag and shadow boxing", p("1 = jab, 2 = cross, 3 = lead hook. All six work with or without a bag.")
         + table(K_EN, [
            ["1 – 1 – 2 – low kick", "The second jab brings you into range for the cross and the kick."],
            ["1 – 2 – 3 – body kick", "The hook brings your hips back and loads the kick."],
            ["Teep – 1 – 2 – low kick", "Distance first, then hands, then leg."],
            ["1 – 2 – teep", "After the punches you push yourself back to distance."],
            ["Body kick – 1 – 2", "Put the foot down cleanly, then punch straight away."],
            ["1 – 2 – knee – step back", "In, land, out again."]])
         + p('For more choice with explanations, sorted by goal, see <a href="/en/muay-thai-combinations.html">20 Muay Thai combos</a>.')),
        ("How to hit the bag properly", ul([
            "<strong>Roundhouse kick:</strong> Land with the lower to middle shin, not the top of the foot. The standing leg turns with you.",
            "<strong>Teep:</strong> Push into the centre with the ball of your foot. If the bag swings straight back, you hit the middle; if it spins, you missed it.",
            "<strong>Knee:</strong> Get close, push the hips forward and rise slightly on the standing leg.",
            "<strong>Elbow:</strong> Slow and loose. On the bag it is about the path, not the power.",
            "<strong>Timing:</strong> Hit the bag when it comes towards you or hangs still, instead of chasing it."])),
        ("Which heavy bag is right for Muay Thai?", p("For low kicks and knees, a long bag that almost reaches the floor is practical, often sold as a Thai bag or banana bag. You can still train well on a short boxing bag: hands, teeps, body kicks and knees all work, and you practise the low kick in shadow boxing.")
         + p("Wear hand wraps and gloves. If your shins aren't used to the bag yet, shin guards help at the start.")),
        ("Common mistakes when training alone", ul([
            "<strong>Only going for power:</strong> Two hard kicks followed by a break won't do much. A steady pace through the round is more useful.",
            "<strong>Dropping your hands:</strong> The bag doesn't hit back, which is why your guard slips fastest here.",
            "<strong>Standing still in front of the bag:</strong> Change position after every combination.",
            "<strong>Only kicking with your strong side:</strong> Plan just as much time for the weaker leg.",
            "<strong>Kicking through pain:</strong> Pressure on the shin is normal at first, sharp pain is not. Stop, and have it checked if it doesn't go away."])),
    ],
    faq=[
        ("Can you learn Muay Thai alone on a heavy bag?", "You can practise technique, conditioning and combos well on the bag. Timing, defence and the clinch need a partner, and a coach spots mistakes you can't see yourself."),
        ("How often should you do a Muay Thai bag workout?", "Two sessions a week are a good start for beginners. That gives your shins, wrists and hips time to get used to the load."),
        ("How long is a round on the bag?", "Three minutes is common in Muay Thai. Beginners do better with two minutes and one minute of rest."),
        ("Is shadow boxing useful for Muay Thai?", "Yes. You train stance, balance and the transitions between hands and legs without the bag hiding mistakes."),
    ],
    read_next='<a href="/en/muay-thai-combinations.html">20 Muay Thai combos</a> · <a href="/en/muay-thai-training.html">Muay Thai for beginners</a> · <a href="/en/roundhouse-kick-technique.html">Roundhouse kick in 3D video</a> · <a href="/en/boxing-footwork-drills.html">Boxing footwork drills</a>',
    cta_h="Your Muay Thai training on command",
    cta_p="Combat Coach runs your rounds and calls out Muay Thai combos, on the bag or in shadow boxing. Now on the App Store, Android coming soon.",
)

# Zweispaltige Tabellen passen aufs Handy: Mindestbreite aufheben, erste Spalte darf umbrechen
MOBILE_CSS = "    @media(max-width:600px){.table-wrap .workout{min-width:0}.table-wrap .workout td:first-child{white-space:normal}}\n"

PAIRS = [(BOX_DE, BOX_EN), (KB_DE, KB_EN), (FW_DE, FW_EN), (MS_DE, MS_EN)]


def main():
    shells = {"de": g.shell("rundenzeiten-boxen.html"), "en": g.shell("en/boxing-round-length.html")}
    for de, en in PAIRS:
        for lang, d, other, hub in (("de", de, en["slug"], "Ratgeber"), ("en", en, de["slug"], "Guides")):
            page = b.build(lang, d, other, shells, hub)
            assert page.count("</body>") == 1
            page = page.replace("</body>", g.CLIP_JS + "</body>")
            i = page.rindex("  </style>", 0, page.index("</head>"))
            page = page[:i] + MOBILE_CSS + page[i:]
            out = g.ROOT / ("" if lang == "de" else "en") / d["slug"]
            out.write_text(page, encoding="utf-8")
            print(out.relative_to(g.ROOT), "title", len(d["title"]), "desc", len(d["desc"]))


if __name__ == "__main__":
    main()
