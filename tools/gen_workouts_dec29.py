#!/usr/bin/env python3
"""Erzeugt die Seiten und PDFs aus der SEO-Runde 29.12.2026 (DE + EN):
- schattenboxen-workout.html / en/shadow-boxing-workout.html           (Player)
- kickboxen-zuhause.html / en/kickboxing-workout-at-home.html          (Player)
- kickboxen-boxsack-training.html / en/kickboxing-heavy-bag-workout.html
- boxsack-trainingsplan.html / en/heavy-bag-workout-plan.html          (4 Wochen, PDF)
- downloads/*.pdf (Trainingsplan + Schlagnummern, je DE/EN; braucht Google Chrome, nur mit --pdf)

Aufruf: python3 tools/gen_workouts_dec29.py [--pdf]   (ueberschreibt die Zielseiten - Texte hier aendern)
"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_guides_dec as b  # noqa: E402
import workout_player as wp  # noqa: E402

g, table = b.g, b.table
g.DATE = "2026-12-29"
g.L["de"]["updated"] = "Aktualisiert am 29. Dezember 2026"
g.L["en"]["updated"] = "Updated 29 December 2026"
MOBILE_CSS = "    @media(max-width:600px){.table-wrap .workout{min-width:0}.table-wrap .workout td:first-child{white-space:normal}}\n"
PDF_CSS = """    .pdf-btn{display:inline-block;background:var(--red);color:var(--cream);font-weight:600;font-size:.85rem;border-radius:999px;padding:.85rem 1.5rem;margin:.2rem .5rem .6rem 0}
    .pdf-btn:hover{text-decoration:none;filter:brightness(1.12)}
"""


def p(t):
    return f"      <p>{t}</p>\n"


def ul(items):
    return "      <ul>\n" + "\n".join(f"        <li>{i}</li>" for i in items) + "\n      </ul>\n"


def ol(items):
    return ul(items).replace("<ul>", "<ol>").replace("</ul>", "</ol>")


def clip(name, label, href, link):
    return f"""      <figure class="clip">
        <video muted loop playsinline preload="none" poster="/videos/{name}.webp" width="960" height="540" aria-label="{label}"><source src="/videos/{name}.mp4" type="video/mp4" /></video>
        <figcaption>{label}. <a href="{href}">{link}</a></figcaption>
      </figure>
"""


# Jede Laenge geht genau auf (workout_player.check rechnet nach)
PLANS = {
    "10": dict(warm=120, rounds=3, work=120, rest=30, cool=60),
    "15": dict(warm=120, rounds=4, work=120, rest=60, cool=120),
    "20": dict(warm=180, rounds=5, work=120, rest=60, cool=180),
}


def plan_table(lang, rounds):
    head = ["Runde", "Thema"] if lang == "de" else ["Round", "Theme"]
    return table(head, [[str(i + 1), r["name"]] for i, r in enumerate(rounds)])


def r(name, a, b_):
    return dict(name=name, a=a, b=b_)


# ---------------------------------------------------------------------------
# 1. Schattenboxen-Workout
# ---------------------------------------------------------------------------
SB_CFG_DE = dict(start="15", every=[8, 6], plans=PLANS,
    warm=dict(name="Aufwärmen", cues=["Locker auf der Stelle federn", "Schultern kreisen", "Kleine Schritte vor und zurück", "Lockere Jabs in die Luft"]),
    rounds=[
        r("Jab und Schritte", ["Jab", "Doppel-Jab", "Jab – Schritt zurück", "Jab – Schritt zur Seite"], ["Doppel-Jab – Schritt zur Seite", "Schritt vor – Jab – Schritt zurück", "Jab – Jab – Jab"]),
        r("Jab und Cross", ["Jab – Cross", "Doppel-Jab – Cross", "Jab – Cross – Schritt zurück"], ["Jab – Cross – Jab", "Doppel-Jab – Cross – Schritt zur Seite", "Jab – Cross – Jab – Cross"]),
        r("Der Haken kommt dazu", ["Jab – Cross – Haken", "Jab – Haken", "Haken – Cross"], ["Cross – Haken – Cross", "Jab – Cross – Haken – Cross", "Jab – Cross – Körperhaken"]),
        r("Verteidigen und antworten", ["Meiden – Cross", "Jab – Cross – Meiden", "Deckung – Jab – Cross"], ["Meiden – Cross – Haken", "Jab – Cross – Meiden – Cross", "Deckung – Cross – Haken – Cross"]),
        r("Alles gemischt", ["Jab – Cross", "Jab – Cross – Haken", "Doppel-Jab – Cross", "Meiden – Cross"], ["Jab – Cross – Haken – Cross", "Doppel-Jab – Cross – Körperhaken", "Meiden – Cross – Haken", "Jab – Cross – Meiden – Cross"]),
    ],
    cool=dict(name="Auslaufen", cues=["Arme locker ausschütteln", "Ruhig weitergehen und atmen", "Schultern dehnen"]))
SB_CFG_EN = dict(start="15", every=[8, 6], plans=PLANS,
    warm=dict(name="Warm-up", cues=["Bounce lightly on the spot", "Circle your shoulders", "Small steps forward and back", "Easy jabs in the air"]),
    rounds=[
        r("Jab and steps", ["Jab", "Double jab", "Jab – step back", "Jab – step to the side"], ["Double jab – step to the side", "Step in – jab – step back", "Jab – jab – jab"]),
        r("Jab and cross", ["Jab – cross", "Double jab – cross", "Jab – cross – step back"], ["Jab – cross – jab", "Double jab – cross – step to the side", "Jab – cross – jab – cross"]),
        r("Add the hook", ["Jab – cross – hook", "Jab – hook", "Hook – cross"], ["Cross – hook – cross", "Jab – cross – hook – cross", "Jab – cross – body hook"]),
        r("Defend and answer", ["Slip – cross", "Jab – cross – slip", "Guard up – jab – cross"], ["Slip – cross – hook", "Jab – cross – slip – cross", "Guard up – cross – hook – cross"]),
        r("Everything mixed", ["Jab – cross", "Jab – cross – hook", "Double jab – cross", "Slip – cross"], ["Jab – cross – hook – cross", "Double jab – cross – body hook", "Slip – cross – hook", "Jab – cross – slip – cross"]),
    ],
    cool=dict(name="Cool-down", cues=["Shake out your arms", "Keep walking and breathe", "Stretch your shoulders"]))

SB_DE = dict(
    slug="schattenboxen-workout.html", crumb="Schattenboxen-Workout", player=SB_CFG_DE,
    title="Schattenboxen-Workout zum Mitmachen: 10, 15, 20 Min",
    desc="Schattenboxen-Workout mit Ansage: Länge und Level wählen, Start drücken, mitmachen. Runden, Pausen und Kombinationen laufen direkt im Browser, gratis.",
    h1='<span class="accent">Schattenboxen-Workout</span> zum Mitmachen: 10, 15 oder 20 Minuten',
    lead="Wähle Länge und Level, drück auf Start und box mit. <strong>Die Stimme sagt dir jede Kombination an, der Timer führt dich durch Aufwärmen, Runden und Pausen.</strong> Du brauchst etwa zwei mal zwei Meter Platz und sonst nichts.",
    strip='Jede Runde neue Kombinationen: <a href="{u}" target="_blank" rel="noopener">Combat Coach kostenlos im App Store laden</a> – oder gleich hier mitmachen.',
    sections=[
        ("So ist das Workout aufgebaut", p("Jede Runde dauert zwei Minuten und hat ein Thema. So übst du erst einzelne Schläge und setzt sie danach zusammen.")
         + plan_table("de", SB_CFG_DE["rounds"])
         + ul(["<strong>10 Minuten:</strong> 2 Minuten Aufwärmen, Runde 1 bis 3 mit 30 Sekunden Pause, 1 Minute Auslaufen",
               "<strong>15 Minuten:</strong> 2 Minuten Aufwärmen, Runde 1 bis 4 mit 1 Minute Pause, 2 Minuten Auslaufen",
               "<strong>20 Minuten:</strong> 3 Minuten Aufwärmen, alle 5 Runden mit 1 Minute Pause, 3 Minuten Auslaufen"])
         + p("Vor dem Start hast du zehn Sekunden, um dich hinzustellen. Auf dem Level Anfänger kommt etwa alle acht Sekunden eine Ansage, auf Fortgeschritten alle sechs, mit längeren Kombinationen.")),
        ("Was die Ansagen bedeuten", ul([
            "<strong>Jab:</strong> gerader Schlag mit der vorderen Hand",
            "<strong>Cross:</strong> gerader Schlag mit der hinteren Hand",
            "<strong>Haken:</strong> seitlicher Schlag mit der vorderen Hand, der Ellbogen bleibt angewinkelt",
            "<strong>Körperhaken:</strong> derselbe Haken, nur tiefer. Geh dafür in die Knie",
            "<strong>Meiden:</strong> den Kopf ein kleines Stück zur Seite nehmen, als würde ein gerader Schlag vorbeigehen",
            "<strong>Deckung:</strong> beide Hände ans Gesicht, Ellbogen an den Körper"])
         + clip("jab-guard", "Jab: Deckung halten", "/jab-technik.html", "Jab-Technik Schritt für Schritt")
         + p('Neu dabei? Dann lies zuerst <a href="/schattenboxen-kombinationen.html">Schattenboxen für Anfänger</a>. Dort findest du Stand, Schlagnummern und einen 4-Wochen-Plan.')),
        ("Welche Länge und welches Level passen zu dir?", ul([
            "<strong>Erste Wochen:</strong> 10 Minuten auf Anfänger, zwei- bis dreimal pro Woche",
            "<strong>Die Kombinationen sitzen:</strong> 15 Minuten auf Anfänger",
            "<strong>Du kommst gut mit:</strong> 15 oder 20 Minuten auf Fortgeschritten",
            "<strong>Als Aufwärmen vor dem Boxsack:</strong> 10 Minuten mit halbem Tempo"])
         + p("Kommst du bei den Ansagen nicht hinterher, lass einzelne aus. Eine saubere Kombination bringt mehr als drei hektische.")),
        ("Darauf solltest du achten", ul([
            "<strong>Nicht ganz durchstrecken:</strong> Ohne Treffer bremst nur dein Arm. Lass den Ellbogen am Ende minimal gebeugt.",
            "<strong>Hände zurück ans Kinn:</strong> nach jedem Schlag, auch wenn niemand zurückschlägt.",
            "<strong>In Bewegung bleiben:</strong> Zwischen den Ansagen gehst du weiter, statt stehen zu bleiben.",
            "<strong>Keine Hanteln:</strong> Schnelle Schläge mit Gewicht belasten Schultern und Ellbogen und verändern den Schlag."])),
    ],
    faq=[
        ("Wie lange sollte ein Schattenboxen-Workout dauern?", "Für Anfänger reichen 10 Minuten mit Aufwärmen. Später sind 15 bis 20 Minuten ein gutes Maß, allein oder als Aufwärmen vor dem Boxsack."),
        ("Kann man jeden Tag Schattenboxen machen?", "Lockeres Schattenboxen ja. Bei harten Einheiten plane Ruhetage ein und hör auf, wenn Schultern oder Ellbogen wehtun."),
        ("Brauche ich Handschuhe zum Schattenboxen?", "Nein. Schattenboxen geht mit bloßen Händen. Bandagen und Handschuhe brauchst du erst am Boxsack."),
        ("Warum höre ich keine Ansage?", "Prüfe die Lautstärke und den Stummschalter am Handy. Die Stimme kommt von deinem Gerät. Hat dein Browser keine Sprachausgabe, stehen die Kombinationen trotzdem groß auf dem Bildschirm."),
    ],
    read_next='<a href="/schattenboxen-kombinationen.html">Schattenboxen für Anfänger</a> · <a href="/kickboxen-zuhause.html">Kickbox-Workout zum Mitmachen</a> · <a href="/box-kombinationen.html">Box-Kombinationen mit Nummern</a> · <a href="/boxen-alleine-trainieren.html">Boxen alleine trainieren</a>',
    cta_h="Jede Runde neue Kombinationen",
    cta_p="Combat Coach sagt dir Kombinationen passend zu deinem Level an und führt durch deine Runden. Jetzt im App Store, Android folgt bald.",
)
SB_EN = dict(
    slug="shadow-boxing-workout.html", crumb="Shadow boxing workout", player=SB_CFG_EN,
    title="Shadow Boxing Workout: Follow Along for 10, 15 or 20 Min",
    desc="A shadow boxing workout with voice callouts: pick a length and level, press start and follow along. Rounds, rest and combos run in your browser, free.",
    h1='<span class="accent">Shadow boxing workout</span> to follow along: 10, 15 or 20 minutes',
    lead="Pick a length and a level, press start and box along. <strong>The voice calls every combination and the timer takes you through warm-up, rounds and rest.</strong> All you need is about two by two metres (6 × 6 ft) of space.",
    strip='New combinations every round: <a href="{u}" target="_blank" rel="noopener">Get Combat Coach free on the App Store</a> – or start right here.',
    sections=[
        ("How the workout is built", p("Every round lasts two minutes and has a theme. You practise single punches first, then put them together.")
         + plan_table("en", SB_CFG_EN["rounds"])
         + ul(["<strong>10 minutes:</strong> 2-minute warm-up, rounds 1 to 3 with 30 seconds of rest, 1-minute cool-down",
               "<strong>15 minutes:</strong> 2-minute warm-up, rounds 1 to 4 with 1 minute of rest, 2-minute cool-down",
               "<strong>20 minutes:</strong> 3-minute warm-up, all 5 rounds with 1 minute of rest, 3-minute cool-down"])
         + p("You get ten seconds to set up before it starts. On the beginner level there is a callout about every eight seconds. On advanced it is every six, with longer combinations.")),
        ("What the callouts mean", ul([
            "<strong>Jab:</strong> straight punch with the front hand",
            "<strong>Cross:</strong> straight punch with the back hand",
            "<strong>Hook:</strong> punch from the side with the front hand, elbow bent",
            "<strong>Body hook:</strong> the same hook, but lower. Bend your knees to get there",
            "<strong>Slip:</strong> move your head slightly to the side, as if a straight punch were going past",
            "<strong>Guard up:</strong> both hands to your face, elbows against your body"])
         + clip("jab-guard", "Jab: Keep your guard", "/en/jab-technique.html", "Jab technique step by step")
         + p('New to this? Start with <a href="/en/shadowboxing-combinations.html">shadowboxing combos for beginners</a>. It covers the basics, the punch numbers and a 4-week plan.')),
        ("Which length and level should you pick?", ul([
            "<strong>First weeks:</strong> 10 minutes on beginner, two or three times a week",
            "<strong>The combinations feel natural:</strong> 15 minutes on beginner",
            "<strong>You keep up easily:</strong> 15 or 20 minutes on advanced",
            "<strong>As a warm-up before the bag:</strong> 10 minutes at half speed"])
         + p("If you can't keep up with the callouts, skip a few. One clean combination is worth more than three rushed ones.")),
        ("What to watch out for", ul([
            "<strong>Don't lock your elbow:</strong> with nothing to hit, only your arm stops the punch. Keep a slight bend at the end.",
            "<strong>Hands back to your chin:</strong> after every punch, even though nobody is hitting back.",
            "<strong>Keep moving:</strong> between callouts you keep stepping instead of standing still.",
            "<strong>No dumbbells:</strong> fast punches with weights strain your shoulders and elbows and change the punch."])),
    ],
    faq=[
        ("How long should a shadow boxing workout be?", "For beginners, 10 minutes including the warm-up is enough. Later, 15 to 20 minutes works well, on its own or as a warm-up before the heavy bag."),
        ("Can you shadow box every day?", "Light shadow boxing, yes. Plan rest days around hard sessions, and stop if your shoulders or elbows hurt."),
        ("Do I need gloves for shadow boxing?", "No. You can shadow box with bare hands. You need wraps and gloves once you hit a bag."),
        ("Why can't I hear the callouts?", "Check the volume and the silent switch on your phone. The voice comes from your device. If your browser has no speech output, the combinations still appear in large text on screen."),
    ],
    read_next='<a href="/en/shadowboxing-combinations.html">Shadowboxing combos for beginners</a> · <a href="/en/kickboxing-workout-at-home.html">Follow-along kickboxing workout</a> · <a href="/en/boxing-combinations.html">Boxing combinations by number</a> · <a href="/en/train-boxing-alone.html">Solo boxing training</a>',
    cta_h="New combinations every round",
    cta_p="Combat Coach calls out combinations for your level and runs your rounds. Now on the App Store, Android coming soon.",
)

# ---------------------------------------------------------------------------
# 2. Kickboxen zu Hause
# ---------------------------------------------------------------------------
KH_CFG_DE = dict(start="15", every=[9, 7], plans=PLANS,
    warm=dict(name="Aufwärmen", cues=["Locker auf der Stelle federn", "Hüfte kreisen", "Beine locker vor und zurück schwingen", "Knie abwechselnd hochziehen"]),
    rounds=[
        r("Nur die Hände", ["Jab", "Jab – Cross", "Doppel-Jab – Cross"], ["Jab – Cross – Haken", "Cross – Haken – Cross", "Jab – Cross – Jab"]),
        r("Low Kick dazu", ["Low Kick", "Jab – Low Kick", "Jab – Cross – Low Kick"], ["Jab – Cross – Haken – Low Kick", "Low Kick – Cross", "Doppel-Jab – Low Kick"]),
        r("Frontkick und Abstand", ["Frontkick", "Jab – Frontkick", "Frontkick – Schritt zurück"], ["Frontkick – Jab – Cross", "Jab – Cross – Frontkick", "Frontkick – Cross – Low Kick"]),
        r("Knie und Body Kick", ["Knie", "Jab – Cross – Knie", "Body Kick"], ["Jab – Cross – Body Kick", "Doppel-Jab – Body Kick", "Cross – Haken – Knie"]),
        r("Alles gemischt", ["Jab – Cross – Low Kick", "Jab – Frontkick", "Jab – Cross – Knie", "Low Kick"], ["Jab – Cross – Haken – Low Kick", "Frontkick – Jab – Cross", "Jab – Cross – Body Kick", "Cross – Haken – Knie"]),
    ],
    cool=dict(name="Auslaufen", cues=["Ruhig weitergehen und atmen", "Hüftbeuger dehnen", "Waden und Oberschenkel dehnen"]))
KH_CFG_EN = dict(start="15", every=[9, 7], plans=PLANS,
    warm=dict(name="Warm-up", cues=["Bounce lightly on the spot", "Circle your hips", "Swing your legs forward and back", "Lift your knees one after the other"]),
    rounds=[
        r("Hands only", ["Jab", "Jab – cross", "Double jab – cross"], ["Jab – cross – hook", "Cross – hook – cross", "Jab – cross – jab"]),
        r("Add the low kick", ["Low kick", "Jab – low kick", "Jab – cross – low kick"], ["Jab – cross – hook – low kick", "Low kick – cross", "Double jab – low kick"]),
        r("Front kick and distance", ["Front kick", "Jab – front kick", "Front kick – step back"], ["Front kick – jab – cross", "Jab – cross – front kick", "Front kick – cross – low kick"]),
        r("Knee and body kick", ["Knee", "Jab – cross – knee", "Body kick"], ["Jab – cross – body kick", "Double jab – body kick", "Cross – hook – knee"]),
        r("Everything mixed", ["Jab – cross – low kick", "Jab – front kick", "Jab – cross – knee", "Low kick"], ["Jab – cross – hook – low kick", "Front kick – jab – cross", "Jab – cross – body kick", "Cross – hook – knee"]),
    ],
    cool=dict(name="Cool-down", cues=["Keep walking and breathe", "Stretch your hip flexors", "Stretch your calves and thighs"]))

KH_DE = dict(
    slug="kickboxen-zuhause.html", crumb="Kickboxen zu Hause", player=KH_CFG_DE,
    title="Kickboxen zu Hause: 8 Übungen & Workout ohne Geräte",
    desc="Kickboxen zu Hause trainieren: Workout mit Ansage zum Mitmachen (10, 15 oder 20 Minuten), 8 Übungen ohne Geräte und ein 4-Wochen-Einstieg.",
    h1='<span class="accent">Kickboxen zu Hause</span>: Workout zum Mitmachen und 8 Übungen ohne Geräte',
    lead="Kickboxen geht auch im Wohnzimmer. <strong>Drück auf Start und mach mit: Die Stimme sagt dir Schläge und Kicks an.</strong> Darunter findest du acht Übungen, mit denen du Stand, Kicks und Kombinationen einzeln verbesserst.",
    strip='Kickbox-Kombinationen passend zu deinem Level: <a href="{u}" target="_blank" rel="noopener">Combat Coach kostenlos im App Store laden</a> – oder gleich hier mitmachen.',
    sections=[
        ("Bevor du anfängst", ul([
            "<strong>Platz:</strong> etwa zweieinhalb mal zweieinhalb Meter. Streck einmal das Bein in alle Richtungen aus, bevor du loslegst.",
            "<strong>Boden:</strong> rutschfest. Barfuß oder mit Sportschuhen, nicht auf Socken.",
            "<strong>Höhe:</strong> Ohne Ziel trittst du mit halbem Tempo und höchstens auf Hüfthöhe. So bleibt das Knie geschützt.",
            "<strong>Beide Seiten:</strong> Kicks kommen mit dem hinteren Bein. Wechsle nach der halben Runde die Stellung."])),
        ("So ist das Workout aufgebaut", plan_table("de", KH_CFG_DE["rounds"])
         + p("Die Runden dauern zwei Minuten. Mit 10 Minuten machst du Runde 1 bis 3, mit 15 Minuten Runde 1 bis 4, mit 20 Minuten alle fünf. Aufwärmen, Pausen und Auslaufen sind eingerechnet.")),
        ("8 Kickbox-Übungen für zu Hause", ol([
            "<strong>Stellung und Schritte:</strong> eine Minute vor, zurück und zur Seite gehen, ohne dass sich die Füße kreuzen.",
            "<strong>Jab – Cross aus der Bewegung:</strong> ein Schritt vor, zwei Schläge, ein Schritt zurück.",
            "<strong>Einbeinstand:</strong> Knie hochziehen und 20 Sekunden halten, Hände am Kinn. Das ist die Basis für jeden Kick.",
            "<strong>Standbein drehen:</strong> nur den Fuß und die Hüfte drehen, noch ohne Kick, zehnmal pro Seite.",
            "<strong>Low Kick in Zeitlupe:</strong> Schritt nach außen, Hüfte drehen, Bein führen, kontrolliert absetzen. Fünfmal pro Seite.",
            "<strong>Frontkick:</strong> Knie hoch, Hüfte vor, Fuß gerade nach vorn schieben und zurückziehen. Zehnmal pro Seite.",
            "<strong>Knie:</strong> Hände oben zusammenführen, Hüfte nach vorn schieben, Knie hochziehen. Zehnmal pro Seite.",
            "<strong>Jab – Cross – Low Kick:</strong> die wichtigste Kombination, erst langsam, dann flüssig."])
         + clip("kick-hips", "Roundhouse Kick: Aus der Hüfte drehen", "/roundhouse-kick-technik.html", "Roundhouse Kick Schritt für Schritt")),
        ("Dein Einstieg in 4 Wochen", table(["Woche", "Training"], [
            ["1", "2 × pro Woche: Übungen 1 bis 4, danach 10 Minuten Workout auf Anfänger"],
            ["2", "2 × pro Woche: Übungen 3 bis 6, danach 10 Minuten Workout auf Anfänger"],
            ["3", "3 × pro Woche: Übungen 5 bis 8, danach 15 Minuten Workout auf Anfänger"],
            ["4", "3 × pro Woche: 20 Minuten Workout, davon einmal auf Fortgeschritten"]])
         + p("Lass zwischen zwei Einheiten mindestens einen Tag frei.")),
        ("Was zu Hause nicht geht", p('Technik, Ausdauer und Kombinationen kannst du allein gut üben. Abstand zu einem Gegner, Timing und Verteidigung lernst du nur mit Partner und Trainer. Wenn du einen Sack hast, mach mit dem <a href="/kickboxen-boxsack-training.html">Kickbox-Training am Boxsack</a> weiter. Alle Grundtechniken erklärt <a href="/kickboxen-training.html">Kickboxen für Anfänger</a>.')),
    ],
    faq=[
        ("Kann man Kickboxen zu Hause ohne Boxsack trainieren?", "Ja. Mit Schattenboxen und Kicks in die Luft übst du Stand, Gleichgewicht und Kombinationen. Tritt dabei kontrolliert und nicht mit voller Kraft, weil kein Ziel den Kick bremst."),
        ("Wie oft sollte ich als Anfänger Kickboxen trainieren?", "Zwei- bis dreimal pro Woche mit einem freien Tag dazwischen. So können sich Hüfte, Knie und Schultern an die Bewegungen gewöhnen."),
        ("Welche Übung ist für den Anfang am wichtigsten?", "Der Einbeinstand mit hochgezogenem Knie. Wer dabei ruhig steht, kann Kicks kontrollieren und danach sofort weiterschlagen."),
        ("Stört Kickboxen die Nachbarn?", "Schattenboxen ist leise, solange du nicht springst. Lass das Federn weg, setz die Füße weich auf und leg eine rutschfeste Matte unter."),
    ],
    read_next='<a href="/kickboxen-training.html">Kickboxen für Anfänger</a> · <a href="/kickbox-kombinationen.html">Kickbox-Kombinationen</a> · <a href="/kickboxen-boxsack-training.html">Kickboxen am Boxsack</a> · <a href="/schattenboxen-workout.html">Schattenboxen-Workout zum Mitmachen</a>',
    cta_h="Dein Kickbox-Training auf Ansage",
    cta_p="Combat Coach sagt dir Kickbox-Kombinationen passend zu deinem Level an und führt durch deine Runden. Jetzt im App Store, Android folgt bald.",
)
KH_EN = dict(
    slug="kickboxing-workout-at-home.html", crumb="Kickboxing at home", player=KH_CFG_EN,
    title="Kickboxing Workout at Home: Follow Along, No Equipment",
    desc="A kickboxing workout at home with voice callouts: follow along for 10, 15 or 20 minutes, plus 8 drills without equipment and a 4-week start.",
    h1='<span class="accent">Kickboxing workout at home</span>: follow along, plus 8 drills without equipment',
    lead="You can train kickboxing in your living room. <strong>Press start and follow along: the voice calls your punches and kicks.</strong> Below you'll find eight drills to improve your balance, kicks and combinations one at a time.",
    strip='Kickboxing combinations for your level: <a href="{u}" target="_blank" rel="noopener">Get Combat Coach free on the App Store</a> – or start right here.',
    sections=[
        ("Before you start", ul([
            "<strong>Space:</strong> about 2.5 by 2.5 metres (8 × 8 ft). Stretch your leg out in every direction once before you begin.",
            "<strong>Floor:</strong> non-slip. Barefoot or in trainers, not in socks.",
            "<strong>Height:</strong> without a target, kick at half speed and no higher than your hips. That protects your knee.",
            "<strong>Both sides:</strong> kicks come from the back leg. Switch your stance halfway through the round."])),
        ("How the workout is built", plan_table("en", KH_CFG_EN["rounds"])
         + p("Rounds last two minutes. With 10 minutes you do rounds 1 to 3, with 15 minutes rounds 1 to 4 and with 20 minutes all five. Warm-up, rest and cool-down are included.")),
        ("8 kickboxing drills for home", ol([
            "<strong>Stance and steps:</strong> move forward, back and sideways for one minute without crossing your feet.",
            "<strong>Jab – cross on the move:</strong> one step in, two punches, one step out.",
            "<strong>One-leg stand:</strong> lift your knee and hold it for 20 seconds, hands at your chin. This is the base for every kick.",
            "<strong>Pivot the standing foot:</strong> turn only your foot and hip, no kick yet, ten times per side.",
            "<strong>Slow-motion low kick:</strong> step out, turn the hip, guide the leg, put it down under control. Five times per side.",
            "<strong>Front kick:</strong> knee up, hips forward, push the foot straight out and pull it back. Ten times per side.",
            "<strong>Knee:</strong> bring your hands together up high, push your hips forward and lift the knee. Ten times per side.",
            "<strong>Jab – cross – low kick:</strong> the most important combination, slow first, then smooth."])
         + clip("kick-hips", "Roundhouse kick: Rotate from the hips", "/en/roundhouse-kick-technique.html", "Roundhouse kick step by step")),
        ("Your first 4 weeks", table(["Week", "Training"], [
            ["1", "Twice a week: drills 1 to 4, then the 10-minute workout on beginner"],
            ["2", "Twice a week: drills 3 to 6, then the 10-minute workout on beginner"],
            ["3", "Three times a week: drills 5 to 8, then the 15-minute workout on beginner"],
            ["4", "Three times a week: the 20-minute workout, once on advanced"]])
         + p("Leave at least one day off between two sessions.")),
        ("What you can't learn at home", p('You can work on technique, conditioning and combinations by yourself. Distance to an opponent, timing and defence need a partner and a coach. If you have a bag, move on to the <a href="/en/kickboxing-heavy-bag-workout.html">kickboxing heavy bag workout</a>. All the basic techniques are in <a href="/en/kickboxing-training.html">kickboxing for beginners</a>.')),
    ],
    faq=[
        ("Can you train kickboxing at home without a bag?", "Yes. Shadowboxing with kicks trains your stance, balance and combinations. Kick under control rather than at full power, because no target stops the leg."),
        ("How often should beginners train kickboxing?", "Two to three times a week with a day off in between. That gives your hips, knees and shoulders time to get used to the movements."),
        ("Which drill matters most at the start?", "The one-leg stand with the knee lifted. If you can stand still there, you can control your kicks and punch right after them."),
        ("Is kickboxing at home noisy for the neighbours?", "Shadowboxing is quiet as long as you don't jump. Skip the bouncing, place your feet softly and use a non-slip mat."),
    ],
    read_next='<a href="/en/kickboxing-training.html">Kickboxing for beginners</a> · <a href="/en/kickboxing-combinations.html">Kickboxing combinations</a> · <a href="/en/kickboxing-heavy-bag-workout.html">Kickboxing heavy bag workout</a> · <a href="/en/shadow-boxing-workout.html">Follow-along shadow boxing workout</a>',
    cta_h="Your kickboxing training, called out",
    cta_p="Combat Coach calls out kickboxing combinations for your level and runs your rounds. Now on the App Store, Android coming soon.",
)

# ---------------------------------------------------------------------------
# 3. Kickboxen am Boxsack
# ---------------------------------------------------------------------------
KS_DE = dict(
    slug="kickboxen-boxsack-training.html", crumb="Kickboxen am Boxsack",
    title="Kickboxen am Boxsack: 30-Minuten-Workout & 8 Übungen",
    desc="Kickbox-Training am Boxsack: ein 30-Minuten-Workout Runde für Runde, 8 Übungen für Schläge und Kicks, der richtige Abstand und typische Fehler.",
    h1='<span class="accent">Kickboxen am Boxsack</span>: 30-Minuten-Workout und 8 Übungen',
    lead="Am Sack lernst du, was in der Luft nicht geht: <strong>Abstand, sauberes Treffen und den Wechsel zwischen Händen und Beinen.</strong> Hier ist ein fertiges Workout über sechs Runden, dazu acht Übungen, aus denen du dir eigene Runden baust.",
    strip='Kickbox-Kombinationen am Sack ansagen lassen: <a href="{u}" target="_blank" rel="noopener">Combat Coach kostenlos im App Store laden</a> – oder sofort im Browser mit dem <a href="/box-timer.html?rounds=6&round=180&rest=60&sport=kickboxing">Timer mit Kickbox-Ansage</a>.',
    sections=[
        ("Das 30-Minuten-Workout", p('Fünf Minuten aufwärmen, sechs Runden à drei Minuten mit einer Minute Pause, zwei Minuten auslaufen. Stell den <a href="/box-timer.html?rounds=6&round=180&rest=60&caller=off">Timer auf 6 × 3 Minuten</a>.')
         + table(["Runde", "Inhalt"], [
            ["1", "Nur Hände: 1 – 2 und 1 – 2 – 3, danach jedes Mal raus aus der Distanz"],
            ["2", "Low Kicks einzeln, nach der Hälfte die Stellung wechseln"],
            ["3", "1 – 2 – Low Kick, dann 1 – 2 – 3 – Low Kick"],
            ["4", "Frontkick zum Abstandhalten, sofort danach 1 – 2"],
            ["5", "1 – 2 – Body Kick, in der letzten Minute Knie aus der Nähe"],
            ["6", 'Auf Ansage: <a href="/box-kombinationen-generator.html?sport=kickboxing&level=beginner">Einsteiger</a> oder <a href="/box-kombinationen-generator.html?sport=kickboxing&level=intermediate">Mittel</a>']])
         + p('1 = Jab, 2 = Cross, 3 = Haken der Führhand. Kicks kommen mit dem hinteren Bein. <strong>Als Anfänger</strong> nimmst du die Runden 1 bis 4 mit je <a href="/box-timer.html?rounds=4&round=120&rest=60&caller=off">zwei Minuten</a>.')),
        ("8 Kickbox-Übungen am Sack", ol([
            "<strong>Abstand messen:</strong> Jab ausstrecken, Low Kick antippen, Frontkick ansetzen. Merk dir, wo du für jede Technik stehst.",
            "<strong>Low-Kick-Serie:</strong> fünf Kicks pro Bein, dazwischen jedes Mal zurück in die Stellung.",
            "<strong>Hand und Bein:</strong> 1 – 2 – Low Kick ohne Pause zwischen Cross und Kick.",
            "<strong>Kick zuerst:</strong> Low Kick, Fuß sauber absetzen, dann 2 – 3.",
            "<strong>Stoppen:</strong> Sack anschieben und mit dem Frontkick bremsen, wenn er zurückkommt.",
            "<strong>Oben und unten:</strong> 1 – 2 zum Kopf, Low Kick, dann 1 – 2 zum Kopf und Body Kick.",
            "<strong>Schwächere Seite:</strong> eine ganze Runde in der anderen Stellung, mit halbem Tempo.",
            "<strong>Zehn Sekunden Tempo:</strong> zehn Sekunden schnelle Hände, zwanzig Sekunden locker bewegen, dann ein sauberer Kick."])
         + clip("kick-step", "Roundhouse Kick: Kleiner Schritt nach außen", "/roundhouse-kick-technik.html", "Roundhouse Kick Schritt für Schritt")),
        ("Der richtige Abstand zum Sack", p("Für Schläge stehst du so, dass die Faust mit fast gestrecktem Arm trifft. Für Kicks brauchst du etwa eine Beinlänge, damit das untere Schienbein ankommt und nicht der Fuß. Deshalb gehört zu jeder Kombination aus Händen und Beinen ein kleiner Schritt nach außen.")
         + p("Merkst du, dass dein Fußrücken trifft, stehst du zu weit weg. Drückst du den Sack nur, stehst du zu nah.")),
        ("Ausrüstung und Schutz", ul([
            "<strong>Bandagen und Handschuhe:</strong> immer, auch wenn du hauptsächlich trittst.",
            "<strong>Schienbeinschoner:</strong> am Anfang sinnvoll, bis sich die Schienbeine an den Sack gewöhnt haben.",
            "<strong>Sack:</strong> Für Low Kicks ist ein langer Sack praktisch. An einem kurzen übst du Body Kicks, Frontkicks und Knie, den Low Kick im Schattenboxen.",
            "<strong>Standfläche:</strong> trocken und rutschfest. Das Standbein muss sich drehen können."])),
        ("Typische Fehler", ul([
            "<strong>Kick nach langer Pause:</strong> Der Schritt nach außen beginnt, während die letzte Hand zurückkommt.",
            "<strong>Hände fallen beim Treten:</strong> Eine Hand bleibt am Kopf.",
            "<strong>Standfuß dreht nicht:</strong> Dann fehlt der Hüfte der Weg, und das Knie bekommt die Drehung ab.",
            "<strong>Jeder Kick mit voller Kraft:</strong> Nach zwei Runden wird die Technik schlecht. Bleib bei etwa zwei Dritteln.",
            "<strong>Weitermachen bei Schmerzen:</strong> Bei stechenden Schmerzen in Schienbein, Knie oder Handgelenk aufhören und abklären lassen, wenn sie bleiben."])),
    ],
    faq=[
        ("Welcher Boxsack eignet sich zum Kickboxen?", "Am praktischsten ist ein langer Sack, der bis auf Oberschenkelhöhe oder tiefer reicht. Dann kannst du auch Low Kicks üben."),
        ("Kann ich mit einem Standboxsack Kickboxen trainieren?", "Für lockere Schläge, Frontkicks und leichte Body Kicks ja. Bei harten Kicks kann er kippen oder wandern, deshalb lieber auf Technik als auf Kraft gehen."),
        ("Wie oft sollte man am Sack treten?", "Zwei Einheiten pro Woche sind für Anfänger genug. Schienbeine und Füße brauchen Zeit, um sich an den Aufprall zu gewöhnen."),
        ("Mit welchem Teil des Beins trifft man den Sack?", "Beim Low Kick und Body Kick mit dem unteren bis mittleren Schienbein, beim Frontkick mit dem Fußballen."),
    ],
    read_next='<a href="/kickbox-kombinationen.html">Kickbox-Kombinationen</a> · <a href="/kickboxen-zuhause.html">Kickboxen zu Hause ohne Geräte</a> · <a href="/muay-thai-boxsack-training.html">Muay Thai am Boxsack</a> · <a href="/roundhouse-kick-technik.html">Roundhouse Kick im 3D-Video</a>',
    cta_h="Deine Runden am Sack, auf Ansage",
    cta_p="Combat Coach führt deine Runden und sagt dir Kickbox-Kombinationen an, während du auf den Sack schaust. Jetzt im App Store, Android folgt bald.",
)
KS_EN = dict(
    slug="kickboxing-heavy-bag-workout.html", crumb="Kickboxing bag workout",
    title="Kickboxing Heavy Bag Workout: 30 Minutes + 8 Drills",
    desc="A kickboxing heavy bag workout, round by round: 30 minutes, 8 bag drills for punches and kicks, the right distance and common mistakes to avoid.",
    h1='<span class="accent">Kickboxing heavy bag workout</span>: 30 minutes and 8 drills',
    lead="The bag teaches you what the air can't: <strong>distance, clean contact and switching between hands and legs.</strong> Here is a complete six-round workout, plus eight drills to build your own rounds from.",
    strip='Get kickboxing combos called out at the bag: <a href="{u}" target="_blank" rel="noopener">Get Combat Coach free on the App Store</a> – or use the <a href="/en/boxing-timer.html?rounds=6&round=180&rest=60&sport=kickboxing">timer with kickboxing callouts</a> in your browser.',
    sections=[
        ("The 30-minute workout", p('Five minutes of warm-up, six three-minute rounds with one minute of rest, two minutes to cool down. Set the <a href="/en/boxing-timer.html?rounds=6&round=180&rest=60&caller=off">timer to 6 × 3 minutes</a>.')
         + table(["Round", "What to do"], [
            ["1", "Hands only: 1 – 2 and 1 – 2 – 3, then step out of range every time"],
            ["2", "Single low kicks, switch your stance halfway"],
            ["3", "1 – 2 – low kick, then 1 – 2 – 3 – low kick"],
            ["4", "Front kick to keep the distance, 1 – 2 right after it"],
            ["5", "1 – 2 – body kick, knees up close for the last minute"],
            ["6", 'Called out: <a href="/en/boxing-combo-generator.html?sport=kickboxing&level=beginner">beginner</a> or <a href="/en/boxing-combo-generator.html?sport=kickboxing&level=intermediate">intermediate</a>']])
         + p('1 = jab, 2 = cross, 3 = lead hook. Kicks come from the back leg. <strong>As a beginner</strong>, do rounds 1 to 4 for <a href="/en/boxing-timer.html?rounds=4&round=120&rest=60&caller=off">two minutes each</a>.')),
        ("8 kickboxing drills for the bag", ol([
            "<strong>Find your distance:</strong> extend the jab, tap a low kick, place a front kick. Remember where you stand for each one.",
            "<strong>Low kick series:</strong> five kicks per leg, back to your stance after each one.",
            "<strong>Hand to leg:</strong> 1 – 2 – low kick with no gap between the cross and the kick.",
            "<strong>Kick first:</strong> low kick, put the foot down cleanly, then 2 – 3.",
            "<strong>Stop the bag:</strong> push it away and stop it with a front kick when it swings back.",
            "<strong>High and low:</strong> 1 – 2 to the head, low kick, then 1 – 2 to the head and a body kick.",
            "<strong>Weaker side:</strong> one full round in the other stance at half speed.",
            "<strong>Ten-second bursts:</strong> ten seconds of fast hands, twenty seconds of easy movement, then one clean kick."])
         + clip("kick-step", "Roundhouse kick: Small step slightly outside", "/en/roundhouse-kick-technique.html", "Roundhouse kick step by step")),
        ("The right distance to the bag", p("For punches, stand so that your fist lands with the arm almost straight. For kicks you need about one leg length, so that your lower shin lands and not your foot. That's why every hand-to-leg combination includes a small step to the outside.")
         + p("If the top of your foot lands, you're too far away. If you only push the bag, you're too close.")),
        ("Gear and protection", ul([
            "<strong>Hand wraps and gloves:</strong> always, even if you mostly kick.",
            "<strong>Shin guards:</strong> useful at the start, until your shins get used to the bag.",
            "<strong>Bag:</strong> a long bag is best for low kicks. On a short one, train body kicks, front kicks and knees, and practise low kicks in shadowboxing.",
            "<strong>Floor:</strong> dry and non-slip, but your standing foot must be able to turn."])),
        ("Common mistakes", ul([
            "<strong>A long pause before the kick:</strong> the step to the outside starts while your last hand is coming back.",
            "<strong>Dropping your hands when you kick:</strong> one hand stays at your head.",
            "<strong>Not turning the standing foot:</strong> your hip has nowhere to go and your knee takes the twist.",
            "<strong>Every kick at full power:</strong> your technique falls apart after two rounds. Stay at about two thirds.",
            "<strong>Training through pain:</strong> stop if you feel a sharp pain in your shin, knee or wrist, and get it checked if it doesn't go away."])),
    ],
    faq=[
        ("Which punching bag is best for kickboxing?", "A long bag that reaches thigh height or lower is the most practical. It lets you train low kicks as well."),
        ("Can I use a free-standing bag for kickboxing?", "For light punches, front kicks and easy body kicks, yes. Hard kicks can tip or move it, so focus on technique rather than power."),
        ("How often should you kick the bag?", "Two sessions a week are enough for beginners. Your shins and feet need time to get used to the impact."),
        ("Which part of the leg hits the bag?", "For low kicks and body kicks, the lower to middle shin. For front kicks, the ball of the foot."),
    ],
    read_next='<a href="/en/kickboxing-combinations.html">Kickboxing combinations</a> · <a href="/en/kickboxing-workout-at-home.html">Kickboxing at home without equipment</a> · <a href="/en/muay-thai-heavy-bag-workout.html">Muay Thai bag workout</a> · <a href="/en/roundhouse-kick-technique.html">Roundhouse kick in 3D video</a>',
    cta_h="Your bag rounds, called out",
    cta_p="Combat Coach runs your rounds and calls out kickboxing combinations while you keep your eyes on the bag. Now on the App Store, Android coming soon.",
)

# ---------------------------------------------------------------------------
# 4. Boxsack-Trainingsplan (Seite und PDF aus denselben Daten)
# ---------------------------------------------------------------------------
WEEKS_DE = [
    ("Woche 1", 3, "Rhythmus und gerade Schläge", [
        ("Tag 1: Technik", ["Nur 1", "Nur 2", "1 – 2, langsam"]),
        ("Tag 2: Kombinationen", ["1 – 2", "1 – 1 – 2", "Beide im Wechsel"]),
        ("Tag 3: Bewegung", ["Um den Sack gehen, dabei 1", "1 – 2, dann Schritt zur Seite", "Frei, nur mit 1 und 2"])]),
    ("Woche 2", 4, "Der Haken kommt dazu", [
        ("Tag 1: Technik", ["1 und 2 einzeln", "Nur 3", "1 – 2 – 3, langsam", "1 – 2 – 3"]),
        ("Tag 2: Kombinationen", ["1 – 2", "1 – 2 – 3", "3 – 2", "Alle drei im Wechsel"]),
        ("Tag 3: Bewegung", ["1 aus der Bewegung", "1 – 2, Schritt zur Seite", "1 – 2 – 3, Schritt zur Seite", "Frei mit 1, 2 und 3"])]),
    ("Woche 3", 5, "Zum Körper und mehr Tempo", [
        ("Tag 1: Technik", ["1 – 2", "1 – 2 – 3", "1 – 2K", "1 – 2 – 3K", "Kopf und Körper im Wechsel"]),
        ("Tag 2: Kombinationen", ["1 – 1 – 2", "2 – 3 – 2", "1 – 2 – 3 – 2", "1 – 2 – 3K", "Auf Ansage"]),
        ("Tag 3: Bewegung", ["Um den Sack gehen, dabei 1", "Sack anschieben, beim Zurückkommen 1 – 2", "1 – 2 – 3, Schritt zur Seite", "10 Sek. schnell, 20 Sek. locker", "Frei"])]),
    ("Woche 4", 6, "Alles zusammen", [
        ("Tag 1: Technik", ["1 – 2", "1 – 2 – 3", "1 – 2 – 3 – 2", "1 – 2K", "1 – 2 – 3K", "Alles langsam und sauber"]),
        ("Tag 2: Kombinationen", ["2 – 3 – 2", "3 – 2", "1 – 2 – 3 – 2", "1 – 2 – 3K", "Auf Ansage", "Auf Ansage"]),
        ("Tag 3: Bewegung", ["Um den Sack gehen, dabei 1", "Sack anschieben, beim Zurückkommen 1 – 2", "Kopf und Körper im Wechsel", "10 Sek. schnell, 20 Sek. locker", "10 Sek. schnell, 20 Sek. locker", "Frei"])]),
]
WEEKS_EN = [
    ("Week 1", 3, "Rhythm and straight punches", [
        ("Day 1: Technique", ["1 only", "2 only", "1 – 2, slow"]),
        ("Day 2: Combinations", ["1 – 2", "1 – 1 – 2", "Alternate both"]),
        ("Day 3: Movement", ["Circle the bag, throw 1", "1 – 2, then step to the side", "Free round, 1 and 2 only"])]),
    ("Week 2", 4, "Add the hook", [
        ("Day 1: Technique", ["1 and 2, one at a time", "3 only", "1 – 2 – 3, slow", "1 – 2 – 3"]),
        ("Day 2: Combinations", ["1 – 2", "1 – 2 – 3", "3 – 2", "Alternate all three"]),
        ("Day 3: Movement", ["1 on the move", "1 – 2, step to the side", "1 – 2 – 3, step to the side", "Free round with 1, 2 and 3"])]),
    ("Week 3", 5, "Body shots and more pace", [
        ("Day 1: Technique", ["1 – 2", "1 – 2 – 3", "1 – 2b", "1 – 2 – 3b", "Alternate head and body"]),
        ("Day 2: Combinations", ["1 – 1 – 2", "2 – 3 – 2", "1 – 2 – 3 – 2", "1 – 2 – 3b", "Called out"]),
        ("Day 3: Movement", ["Circle the bag, throw 1", "Push the bag, 1 – 2 as it swings back", "1 – 2 – 3, step to the side", "10 sec fast, 20 sec easy", "Free round"])]),
    ("Week 4", 6, "Put it all together", [
        ("Day 1: Technique", ["1 – 2", "1 – 2 – 3", "1 – 2 – 3 – 2", "1 – 2b", "1 – 2 – 3b", "Everything slow and clean"]),
        ("Day 2: Combinations", ["2 – 3 – 2", "3 – 2", "1 – 2 – 3 – 2", "1 – 2 – 3b", "Called out", "Called out"]),
        ("Day 3: Movement", ["Circle the bag, throw 1", "Push the bag, 1 – 2 as it swings back", "Alternate head and body", "10 sec fast, 20 sec easy", "10 sec fast, 20 sec easy", "Free round"])]),
]
for _w in (WEEKS_DE, WEEKS_EN):
    for _n, _r, _t, _days in _w:
        assert len(_days) == 3 and all(len(x) == _r for _, x in _days), _n


def weeks_html(lang, weeks):
    out = ""
    timer = "/box-timer.html" if lang == "de" else "/en/boxing-timer.html"
    head = ["Tag", "Runden"] if lang == "de" else ["Day", "Rounds"]
    for name, n, theme, days in weeks:
        link = f'<a href="{timer}?rounds={n}&round=120&rest=60&caller=off">{n} × 2 ' + ("Minuten, 1 Minute Pause" if lang == "de" else "minutes, 1 minute of rest") + "</a>"
        rows = [[d.split(": ")[1], "<br>".join(f"{i}. {x}" for i, x in enumerate(rs, 1))] for d, rs in days]
        out += f"      <h3>{name}: {theme}</h3>\n" + p(("Timer: " if lang == "de" else "Timer: ") + link) + table(head, rows)
    return out


def pdf_link(href, text):
    return f'<a class="pdf-btn" href="{href}" type="application/pdf">{text}</a>'


BP_DE = dict(
    slug="boxsack-trainingsplan.html", crumb="Boxsack-Trainingsplan",
    title="Boxsack-Trainingsplan als PDF: 4 Wochen für Anfänger",
    desc="Boxsack-Trainingsplan für Anfänger als PDF, gratis und ohne Anmeldung: 4 Wochen, 3 Tage pro Woche, jede Runde vorgegeben. Zum Ausdrucken und Abhaken.",
    h1='<span class="accent">Boxsack-Trainingsplan</span> für Anfänger: 4 Wochen, auch als PDF',
    lead="Drei Einheiten pro Woche, jede unter 30 Minuten, und jede Runde hat eine klare Aufgabe. <strong>Lade den Plan als PDF herunter, druck ihn aus und hak jede Runde ab.</strong> Kostenlos und ohne E-Mail-Adresse.",
    strip='Die Runden mit „Auf Ansage“ übernimmt die App: <a href="{u}" target="_blank" rel="noopener">Combat Coach kostenlos im App Store laden</a> – oder der <a href="/box-kombinationen-generator.html">Kombinations-Generator</a> im Browser.',
    sections=[
        ("PDFs herunterladen", p(pdf_link("/downloads/boxsack-trainingsplan.pdf", "Trainingsplan (PDF, 2 Seiten)") + pdf_link("/downloads/schlagnummern-boxen.pdf", "Schlagnummern (PDF, 1 Seite)"))
         + p("Beide Dateien sind im Format A4 und auch schwarz-weiß gut lesbar. Du darfst sie im Verein oder im Gym aushängen und weitergeben.")),
        ("So benutzt du den Plan", ul([
            "<strong>Vorher:</strong> 4 Minuten Schattenboxen, Schultern und Handgelenke lockern",
            "<strong>Runden:</strong> 2 Minuten arbeiten, 1 Minute Pause",
            "<strong>Danach:</strong> 4 Minuten auslaufen, Schultern und Unterarme dehnen",
            "<strong>Pause:</strong> zwischen zwei Trainingstagen mindestens ein freier Tag, zum Beispiel Montag, Mittwoch, Freitag",
            "<strong>Schutz:</strong> immer Bandagen und Boxhandschuhe"])
         + p("Mit Aufwärmen und Auslaufen dauert eine Einheit in Woche 1 etwa 16 Minuten und in Woche 4 etwa 25 Minuten.")),
        ("Was die Zahlen bedeuten", p('1 = Jab, 2 = Cross, 3 = Haken der Führhand. Ein K heißt: zum Körper. Alle sechs Nummern und 20 Kombinationen stehen unter <a href="/box-kombinationen.html">Box-Kombinationen</a>.')
         + clip("cross-hips", "Cross: Aus der Hüfte drehen", "/cross-technik.html", "Cross-Technik Schritt für Schritt")),
        ("Der Plan: Woche 1 bis 4", weeks_html("de", WEEKS_DE)),
        ("Nach den 4 Wochen", ul([
            "<strong>Es war zu schwer:</strong> Wiederhole Woche 3 und 4 im selben Tempo.",
            "<strong>Es war gut machbar:</strong> Bleib bei sechs Runden und verlängere sie auf 3 Minuten.",
            '<strong>Du willst Abwechslung:</strong> Nimm die 10 Übungen aus dem <a href="/boxsack-training-anfaenger.html">Boxsack-Training für Anfänger</a> dazu.'])
         + p("Schmerzen in Handgelenk, Ellbogen oder Schulter sind kein Trainingsreiz. Mach dann eine Pause und lass sie abklären, wenn sie bleiben.")),
    ],
    faq=[
        ("Ist der Boxsack-Trainingsplan kostenlos?", "Ja. Du kannst beide PDFs direkt herunterladen, ohne Anmeldung und ohne E-Mail-Adresse."),
        ("Wie oft sollte man als Anfänger am Boxsack trainieren?", "Zwei- bis dreimal pro Woche mit mindestens einem Tag Pause dazwischen. Der Plan ist auf drei Einheiten ausgelegt. Schaffst du nur zwei, lass Tag 3 weg."),
        ("Kann ich den Plan ohne Boxsack machen?", "Zum größten Teil. Die Kombinationen funktionieren auch im Schattenboxen. Nur die Runden, in denen der Sack schwingt, ersetzt du durch eine freie Runde."),
        ("Wie lang sollte eine Runde für Anfänger sein?", "Zwei Minuten mit einer Minute Pause. Drei-Minuten-Runden kommen, wenn die Technik auch am Ende noch sauber ist."),
    ],
    read_next='<a href="/boxsack-training-anfaenger.html">Boxsack-Training für Anfänger</a> · <a href="/schattenboxen-workout.html">Schattenboxen-Workout zum Mitmachen</a> · <a href="/box-kombinationen.html">Box-Kombinationen mit Nummern</a> · <a href="/box-timer.html">Box-Timer</a>',
    cta_h="Der Plan sagt was, die App sagt wann",
    cta_p="Combat Coach führt deine Runden am Sack und sagt dir Kombinationen passend zu deinem Level an. Jetzt im App Store, Android folgt bald.",
)
BP_EN = dict(
    slug="heavy-bag-workout-plan.html", crumb="Heavy bag plan",
    title="Heavy Bag Workout Plan (PDF): 4 Weeks for Beginners",
    desc="A free 4-week heavy bag workout plan for beginners as a printable PDF, no sign-up: 3 days a week, every round planned. Print it and tick off your rounds.",
    h1='<span class="accent">Heavy bag workout plan</span> for beginners: 4 weeks, with printable PDF',
    lead="Three sessions a week, each under 30 minutes, and every round has a clear task. <strong>Download the plan as a PDF, print it and tick off your rounds.</strong> Free, no email address needed.",
    strip='The app handles the “called out” rounds: <a href="{u}" target="_blank" rel="noopener">Get Combat Coach free on the App Store</a> – or use the <a href="/en/boxing-combo-generator.html">combo generator</a> in your browser.',
    sections=[
        ("Download the PDFs", p(pdf_link("/downloads/heavy-bag-workout-plan.pdf", "Workout plan (PDF, 2 pages)") + pdf_link("/downloads/boxing-punch-numbers.pdf", "Punch numbers (PDF, 1 page)"))
         + p("Both files are A4, print fine on US Letter with “fit to page” and stay readable in black and white. You're welcome to hang them up in your gym or share them.")),
        ("How to use the plan", ul([
            "<strong>Before:</strong> 4 minutes of shadowboxing, loosen your shoulders and wrists",
            "<strong>Rounds:</strong> 2 minutes of work, 1 minute of rest",
            "<strong>After:</strong> 4 minutes to cool down, stretch your shoulders and forearms",
            "<strong>Days off:</strong> at least one between two sessions, for example Monday, Wednesday, Friday",
            "<strong>Protection:</strong> always wear hand wraps and boxing gloves"])
         + p("Including warm-up and cool-down, a session takes about 16 minutes in week 1 and about 25 minutes in week 4.")),
        ("What the numbers mean", p('1 = jab, 2 = cross, 3 = lead hook. A “b” after the number means to the body. You\'ll find all six numbers and 20 combos under <a href="/en/boxing-combinations.html">boxing combinations</a>.')
         + clip("cross-hips", "Cross: Rotate from the hips", "/en/cross-punch-technique.html", "Cross technique step by step")),
        ("The plan: weeks 1 to 4", weeks_html("en", WEEKS_EN)),
        ("After the 4 weeks", ul([
            "<strong>It was too hard:</strong> repeat weeks 3 and 4 at the same pace.",
            "<strong>It went well:</strong> stay at six rounds and make them 3 minutes long.",
            '<strong>You want variety:</strong> add the 10 drills from <a href="/en/heavy-bag-training-beginners.html">heavy bag drills for beginners</a>.'])
         + p("Pain in your wrist, elbow or shoulder is not a training effect. Take a break and get it checked if it doesn't go away.")),
    ],
    faq=[
        ("Is the heavy bag workout plan free?", "Yes. You can download both PDFs directly, without signing up or leaving an email address."),
        ("How often should a beginner train on the heavy bag?", "Two to three times a week with at least one day off in between. The plan is built for three sessions. If you only manage two, leave out day 3."),
        ("Can I follow the plan without a bag?", "Mostly, yes. The combinations work in shadowboxing too. Just replace the rounds with a swinging bag with a free round."),
        ("How long should a round be for beginners?", "Two minutes with one minute of rest. Move to three-minute rounds once your technique stays clean until the end."),
    ],
    read_next='<a href="/en/heavy-bag-training-beginners.html">Heavy bag drills for beginners</a> · <a href="/en/shadow-boxing-workout.html">Follow-along shadow boxing workout</a> · <a href="/en/boxing-combinations.html">Boxing combinations by number</a> · <a href="/en/boxing-timer.html">Boxing timer</a>',
    cta_h="The plan says what, the app says when",
    cta_p="Combat Coach runs your bag rounds and calls out combinations for your level. Now on the App Store, Android coming soon.",
)

PAIRS = [(SB_DE, SB_EN), (KH_DE, KH_EN), (KS_DE, KS_EN), (BP_DE, BP_EN)]

# ---------------------------------------------------------------------------
# PDFs
# ---------------------------------------------------------------------------
PRINT_CSS = """@font-face{font-family:RM;src:url(__FONT__) format('woff2');font-weight:100 700}
@page{size:A4;margin:13mm 14mm}*{box-sizing:border-box;margin:0;padding:0}
body{font:9.6pt/1.4 RM,monospace;color:#111}header{display:flex;align-items:center;gap:4mm;border-bottom:1.2mm solid #E42B24;padding-bottom:3mm;margin-bottom:4mm}
header img{width:14mm;height:14mm;background:#111;border-radius:3mm;padding:1mm}h1{font-size:16pt;line-height:1.2}header p{font-size:9pt;color:#444}
.how{border:.3mm solid #999;border-radius:2mm;padding:2.5mm 3.5mm;margin-bottom:4mm;font-size:9pt}
section{break-inside:avoid;margin-bottom:5mm}h2{font-size:12pt;margin-bottom:1.5mm}h2 span{font-weight:400;font-size:9pt;color:#444}
.days{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}.day{border:.3mm solid #999;border-radius:2mm;padding:2.5mm}
h3{font-size:9.4pt;margin-bottom:1.5mm}ul{list-style:none}.day li{padding:1mm 0 1mm 5.5mm;position:relative;border-top:.2mm solid #ddd}
.day li::before{content:"";position:absolute;left:0;top:1.7mm;width:3.2mm;height:3.2mm;border:.3mm solid #333}
.date{margin-top:2mm;font-size:8.4pt;color:#444}.brk{break-before:page}footer{font-size:8.4pt;color:#444;border-top:.3mm solid #999;padding-top:2mm}a{color:#B51C16}
table{width:100%;border-collapse:collapse;margin-bottom:5mm}th,td{text-align:left;padding:1.9mm 2mm;border-bottom:.25mm solid #bbb}th{font-size:8.6pt;color:#444}
.big td{font-size:12pt}.big td:first-child{font-size:20pt;font-weight:700;color:#E42B24;width:18mm}.two{display:grid;grid-template-columns:1fr 1fr;gap:6mm}.two td:first-child{font-weight:700;white-space:nowrap}"""


def pdf_docs():
    de, en = {}, {}
    for lang, weeks, out in (("de", WEEKS_DE, de), ("en", WEEKS_EN, en)):
        d = lang == "de"
        home = "combatcoach.org/" + ("boxsack-trainingsplan.html" if d else "en/heavy-bag-workout-plan.html")
        secs = ""
        for i, (name, n, theme, days) in enumerate(weeks):
            dd = "".join(f'<div class="day"><h3>{t}</h3><ul>' + "".join(f"<li>{x}</li>" for x in rs) + f'</ul><p class="date">{"Datum" if d else "Date"}: ________</p></div>' for t, rs in days)
            secs += f'<section{" class=brk" if i == 2 else ""}><h2>{name}: {theme} <span>· {n} × 2 {"Min., 1 Min. Pause" if d else "min, 1 min rest"}</span></h2><div class="days">{dd}</div></section>'
        how = ("<b>So geht’s:</b> 4 Min. aufwärmen, Runden abhaken, 4 Min. auslaufen. Zwischen zwei Trainingstagen ein freier Tag. Immer mit Bandagen und Boxhandschuhen.<br><b>1</b> = Jab · <b>2</b> = Cross · <b>3</b> = Haken der Führhand · <b>K</b> = zum Körper · <b>Auf Ansage</b> = App oder combatcoach.org/box-kombinationen-generator.html"
               if d else "<b>How it works:</b> 4 min warm-up, tick off your rounds, 4 min cool-down. One day off between sessions. Always wear wraps and gloves.<br><b>1</b> = jab · <b>2</b> = cross · <b>3</b> = lead hook · <b>b</b> = to the body · <b>Called out</b> = app or combatcoach.org/en/boxing-combo-generator.html")
        out["plan"] = ("Boxsack-Trainingsplan: 4 Wochen" if d else "Heavy Bag Workout Plan: 4 Weeks", "Für Anfänger · 3 Tage pro Woche" if d else "For beginners · 3 days a week", f'<div class="how">{how}</div>{secs}', home)
        nums = ([("1", "Jab", "vordere Hand, gerade"), ("2", "Cross", "hintere Hand, gerade"), ("3", "Haken", "vordere Hand"), ("4", "Haken", "hintere Hand"), ("5", "Uppercut", "vordere Hand"), ("6", "Uppercut", "hintere Hand")]
                if d else [("1", "Jab", "front hand, straight"), ("2", "Cross", "back hand, straight"), ("3", "Hook", "front hand"), ("4", "Hook", "back hand"), ("5", "Uppercut", "front hand"), ("6", "Uppercut", "back hand")])
        k = "K" if d else "b"
        groups = ([("Für den Anfang", ["1 – 1", "1 – 2", "1 – 1 – 2", "1 – 2 – 1", "1 – 2 – 3"]), ("Mit Haken", ["3 – 2", "2 – 3 – 2", "1 – 2 – 3 – 2", "1 – 2 – 3 – 4"]), ("Zum Körper", [f"1 – 2{k}", f"1{k} – 2", f"1 – 2 – 3{k}", f"3{k} – 3"]), ("Mit Uppercut", ["1 – 6 – 3", "6 – 3 – 2", "1 – 2 – 5 – 2"])]
                  if d else [("To start with", ["1 – 1", "1 – 2", "1 – 1 – 2", "1 – 2 – 1", "1 – 2 – 3"]), ("With hooks", ["3 – 2", "2 – 3 – 2", "1 – 2 – 3 – 2", "1 – 2 – 3 – 4"]), ("To the body", [f"1 – 2{k}", f"1{k} – 2", f"1 – 2 – 3{k}", f"3{k} – 3"]), ("With uppercuts", ["1 – 6 – 3", "6 – 3 – 2", "1 – 2 – 5 – 2"])])
        body = '<table class="big">' + "".join(f"<tr><td>{a}</td><td><b>{x}</b></td><td>{y}</td></tr>" for a, x, y in nums) + "</table>"
        body += f'<div class="how">{"Ungerade = vordere Hand, gerade = hintere Hand. Das gilt für Rechts- und Linksausleger. K = zum Körper. Manche Gyms zählen anders, frag kurz nach." if d else "Odd = front hand, even = back hand, for orthodox and southpaw alike. b = to the body. Some gyms count differently, so ask."}</div>'
        body += '<div class="two">' + "".join(f"<section><h2>{t}</h2><table>" + "".join(f"<tr><td>{c}</td></tr>" for c in cs) + "</table></section>" for t, cs in groups) + "</div>"
        out["num"] = ("Schlagnummern im Boxen" if d else "Boxing Punch Numbers", "1 bis 6 und 16 Kombinationen" if d else "1 to 6 and 16 combinations", body, "combatcoach.org/" + ("box-kombinationen.html" if d else "en/boxing-combinations.html"))
    return {"boxsack-trainingsplan": ("de",) + de["plan"], "schlagnummern-boxen": ("de",) + de["num"],
            "heavy-bag-workout-plan": ("en",) + en["plan"], "boxing-punch-numbers": ("en",) + en["num"]}


def make_pdfs():
    out = g.ROOT / "downloads"
    out.mkdir(exist_ok=True)
    font = next((g.ROOT / "fonts").glob("*.woff2"))
    css = PRINT_CSS.replace("__FONT__", font.as_uri())
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    with tempfile.TemporaryDirectory() as tmp:
        for name, (lang, title, sub, body, home) in pdf_docs().items():
            src = Path(tmp) / (name + ".html")
            src.write_text(f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{title} | Combat Coach</title><style>{css}</style></head><body><header><img src="{(g.ROOT / "assets/logo-128.webp").as_uri()}" alt="Combat Coach"><div><h1>{title}</h1><p>{sub}</p></div></header>{body}<footer>Combat Coach · <a href="https://{home}">{home}</a></footer></body></html>', encoding="utf-8")
            subprocess.run([chrome, "--headless=new", "--allow-file-access-from-files", f"--user-data-dir={tmp}/prof", "--no-pdf-header-footer", "--virtual-time-budget=3000", f"--print-to-pdf={out / (name + '.pdf')}", src.as_uri()], check=True, capture_output=True, timeout=60)
            print("downloads/" + name + ".pdf", (out / (name + ".pdf")).stat().st_size)


def main():
    shells = {"de": g.shell("rundenzeiten-boxen.html"), "en": g.shell("en/boxing-round-length.html")}
    for de, en in PAIRS:
        for lang, d, other, hub in (("de", de, en["slug"], "Ratgeber"), ("en", en, de["slug"], "Guides")):
            page = b.build(lang, d, other, shells, hub)
            css, script = MOBILE_CSS, g.CLIP_JS
            if "player" in d:
                css += wp.CSS
                script += wp.js(lang, d["player"])
                toc = '      <nav class="toc"'
                assert page.count(toc) == 1
                page = page.replace(toc, wp.html(lang, g.APP.format(ct="website-workout-done")) + "\n" + toc)
            if "pdf-btn" in page:
                css += PDF_CSS
            assert page.count("</body>") == 1
            page = page.replace("</body>", script + "</body>")
            i = page.rindex("  </style>", 0, page.index("</head>"))
            page = page[:i] + css + page[i:]
            out = g.ROOT / ("" if lang == "de" else "en") / d["slug"]
            out.write_text(page, encoding="utf-8")
            print(out.relative_to(g.ROOT), "title", len(d["title"]), "desc", len(d["desc"]))
    if "--pdf" in sys.argv:
        make_pdfs()


if __name__ == "__main__":
    main()
