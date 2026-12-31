# Übergabe: Combat-Coach-Website

Stand: 10.11.2026 · Live: https://combatcoach.org · Repo: https://github.com/skoenig126-dotcom/combatcoach-website

## 1. Setup auf einem neuen Rechner (z. B. MacBook)

```bash
# 1. Werkzeuge (einmalig)
brew install git gh node python3
gh auth login                      # GitHub, HTTPS, Browser-Login
git config --global user.name  "<Name>"
git config --global user.email "<E-Mail>"

# 2. Repo holen — in einen EIGENEN Ordner, nie in einen Sammelordner mit anderen Dateien
mkdir -p ~/Projects && cd ~/Projects
gh repo clone skoenig126-dotcom/combatcoach-website
cd combatcoach-website

# 3. Optional für tools/ (nur Bildkonvertierung braucht es)
python3 -m pip install pillow

# 4. Lokale Vorschau
python3 -m http.server 8766        # → http://localhost:8766

# 5. Claude Code im Projektordner starten — liest CLAUDE.md automatisch
claude
```

Veröffentlichen = `git push origin main`. GitHub Pages baut automatisch (1–2 Min). **Vor jeder Arbeit `git pull`** (zwischendurch haben andere Sitzungen gepusht).

**Nicht mitgenommen und neu aufzubauen:** Claudes Gedächtnis (liegt lokal pro Rechner), die Sitzungs-Skripte aus dem Chat (relevante liegen jetzt in `tools/`), Blender- und FlutterFlow-Projekte (separat, nicht Teil dieses Repos).

## 2. Aufbau

| Bereich | Dateien |
|---|---|
| Startseiten | `index.html` (DE), `en/index.html` (EN) — Wörterbuch-i18n, EN-Text ist in die EN-Seite eingebacken |
| Ratgeber (je DE + EN) | `boxen-alleine-trainieren` / `train-boxing-alone`, `boxsack-training-anfaenger` / `heavy-bag-training-beginners`, `schattenboxen-kombinationen` / `shadowboxing-combinations`, `kickboxen-training` / `kickboxing-training`, `muay-thai-training` / `muay-thai-training`, `muay-thai-kombinationen` / `muay-thai-combinations` (20 Combos), `mma-striking-training` (DE + EN gleicher Slug; nur Stand-up), `box-app-checkliste` / `boxing-app-checklist`. Die drei letzten erzeugt `tools/gen_guides_dec.py` (überschreibt sie) |
| Tools (je DE + EN) | `box-kombinationen-generator` / `boxing-combo-generator` (zufällige Combos nach Level, Ansage, Namen/Zahlen, URL-Presets) |
| Rundenzeiten (je DE + EN) | `rundenzeiten-boxen` / `boxing-round-length` (Formate aller Sportarten, jede Zeile verlinkt einen voreingestellten Timer) |
| Technik-Seiten (je DE + EN) | Hub `box-techniken` / `boxing-techniques` + 7 Seiten: `boxstellung`, `jab-technik`, `cross-technik`, `haken-boxen-technik`, `uppercut-technik`, `blocken-boxen`, `roundhouse-kick-technik` (EN: `boxing-stance`, `jab-technique`, `cross-punch-technique`, `hook-punch-technique`, `uppercut-technique`, `how-to-block-punches`, `roundhouse-kick-technique`). Erzeugt von `tools/gen_technique_pages.py` (überschreibt die 16 Seiten – Texte dort ändern, nicht im HTML). Clips in `/videos/` |
| Timer (je DE + EN) | `box-timer` / `boxing-timer`, `muay-thai-timer`, `mma-timer`, `tabata-timer` (EN unter `/en/`) |
| Sonstiges | `ratgeber.html` / `en/guides.html` (Hub), `ueber-uns.html` / `en/about.html`, `privacy.html` (clientseitig DE/EN), `legal.html` (Impressum + Nutzungsbedingungen) |
| Technik | `sitemap.xml`, `robots.txt`, `llms.txt`, `CNAME`, `.nojekyll`, `fonts/`, `assets/`, `screenshots/` (PNG-Originale + ausgelieferte WebP), `og-image.png`, `reveal.html` (Intro-Animation, per robots gesperrt) |
| Werkzeuge | `tools/optimize_images.py`, `add_toc.py`, `gen_timer_formats.py` (überschreibt die 6 Format-Timer-Seiten!), `gen_technique_pages.py` (überschreibt die 16 Technik-Seiten!), `gen_guides_dec.py` (überschreibt Muay-Thai-Kombinationen + MMA-Striking, DE+EN), `update_sitemap.py` |

Seitenpaare sind **statische Einzeldateien je Sprache** (außer den Startseiten). Der Sprachumschalter navigiert zwischen den URLs; `localStorage cc_lang` merkt die Wahl (nur `privacy.html` schaltet clientseitig).

Hosting/DNS: GitHub Pages, Custom Domain `combatcoach.org` (Datei `CNAME`), HTTPS erzwungen. DNS bei IONOS: Apex und `www` → GitHub-IPs `185.199.108–111.153`. **Mail-Einträge nie anfassen.** `privacy.combatcoach.org` und `legal.combatcoach.org` haben keine DNS-Einträge mehr (tot).

## 3. Entscheidungen und Fakten

- **Design:** dunkel, Rot `#E42B24`, Creme `#FFFDE4`, Schwarz `#050505`, Schrift Roboto Mono (lokal, Variable Font `fonts/`), Logos `CombatCoach_Avata_Logo.png` / `Combat_Coach_FontLogo.png`.
- **Positionierung:** „Von Kampfsportlern. Für Kampfsportler." App nicht nur für Anfänger, sondern auch Fortgeschrittene, Profis, Coaches (Pläne erstellen/managen, Timer teilen).
- **Gründer-Story:** seit über 10 Jahren im Kampfsport, aktuell Schwerpunkt Muay Thai, dazu Boxen/Kickboxen. Name nur in JSON-LD, nicht sichtbar.
- **Kontakt:** info@combatcoach.org · Instagram `combat.coach_app` · TikTok `combat.coach_app`. Bluesky ist seit 11.12.2026 auf Wunsch nicht mehr verlinkt. Social-Links sind reine Links, keine eingebetteten Feeds. Postanschrift nur im Impressum.
- **Warteliste:** Formular im CTA beider Startseiten → Formspree `https://formspree.io/f/maeyrnnj` (Konstante `WAITLIST_ENDPOINT` am Ende der Startseiten-Skripte). Einwilligungshinweis am Formular, Abschnitt 4 in `privacy.html`. Die Datenschutz-Zusage „Löschung nach der Start-Mail" ist vom Betreiber zu bestätigen.
- **Store-Status (Stand 01.12.2026):** iOS-App live; Buttons/CTA-Boxen verlinken auf den App-Store-Kampagnenlink (`ct=website-landingpage`, so sieht man Website-Installs in App Store Connect). Android folgt „in den nächsten Wochen": Google-Play-Badge deaktiviert, Warteliste (Formspree) ist für Android. Texte: „Jetzt im App Store, Android folgt bald."
- **Intro (`reveal.html`):** läuft nur bei Direktaufruf ohne Referrer, einmal pro Sitzung (Besucher aus Google sehen sofort Inhalt).
- **Timer:** Browser-only (Web Audio, Web Speech, Wake Lock). Voreinstellung per URL (`?rounds=5&round=180&rest=120&prep=10&sport=muaythai&caller=on&speed=7`), „Link teilen"-Button. Schleife über `setInterval` (nicht `requestAnimationFrame` — das hält in Hintergrund-Tabs an).

## 4. SEO-Erkenntnisse (Search Console, Stand 23./26.10.2026)

- 3 Monate: 93 Klicks, 3.792 Impressionen, Ø-Position von ~21 auf ~10 gestiegen. Mobil 59 % der Impressionen und viel besser (Pos. 9,4) als Desktop (22,8). Deutschland ~41 % der Impressionen, USA/UK zusammen ~25 %.
- Wichtigste Seiten: `/en/` (28 Klicks, Pos. 7), Schattenboxen-DE (23 Klicks), `boxen-alleine-trainieren` (9). Größte ungenutzte Fläche: EN Heavy-Bag-Cluster (~700 Impressionen, Pos. ~29, fast keine Klicks).
- Beste Einzelanfrage: „schattenboxen für anfänger" (106 Impr., Pos. 8,9). Timer-Seiten haben hohe Klickrate (9 %), stehen aber schlecht.
- Wirksame Hebel bisher: Titel in der echten Suchsprache („drills", „Boxsack-Training", „für Anfänger", „combos"), eigene Seiten je Suchintention, FAQ passend zu belegten Anfragen, Inhaltsverzeichnis mit Sprungmarken.
- **FAQ-Rich-Snippets erscheinen nicht** (Google zeigt sie seit 2023 praktisch nur Behörden/Gesundheit) — FAQ bleibt trotzdem als Inhalt sinnvoll.
- Ignorieren: „schattenboxen rätsel", „chinesisches schattenboxen" (Kreuzworträtsel/Tai Chi), „coach a fighter calculator" (fremdes Produkt).
- Indexierungsbericht: 19 indexiert, 8 nicht — alle erklärbar (http/www-Weiterleitungen, `/index.html`-Duplikat, tote Subdomains, `privacy.html` noch nicht gecrawlt). Der einzige echte Fehler (`/en/boxen-alleine-trainieren.html`, 404) ist behoben.
- Marke „combat coach" Pos. ~4, CTR niedrig; hilft nur externe Reichweite (Instagram, Store-Eintrag, Erwähnungen), kein weiterer Code.
- Search-Console-Zugriff ging über „Claude in Chrome" im eingeloggten Browser (Sitemap einreichen, URL-Prüfung → „Indexierung beantragen", ~10/Tag). Eingereicht: Sitemap am 25.10., Indexierung für `muay-thai-timer`, `mma-timer`, `ratgeber`.

## 4b. Traffic- und Conversion-Runde (02.12.2026, GSC-Export bis 29.11.)

- 3 Monate: 174 Klicks, ~6.150 Impressionen. Nov: 82 Klicks / 2.660 Impr. / Ø-Pos. 8,4 (Okt 55 / 1.840 / 11,1). Mobil Pos. 8,4, Desktop 16,6.
- Titel/Descriptions sind ausgereizt; Engpass ist Position (EN Heavy Bag Pos. ~25, Timer 20–60) und die Umwandlung in Installs.
- Neu: Smart App Banner (`apple-itunes-app`) auf allen Seiten, „App laden"-Button im Header aller Unterseiten, App-Hinweis unter dem Lead der 10 Ratgeber, Druck-/PDF-Funktion auf den Boxsack-Seiten („boxsack übungen pdf"), Kombinations-Generator (Anfragen „random boxing combo generator", „call out boxing", „shadow boxing combos game").
- **Kampagnen-Tokens (`ct=`) je Platzierung** — in App Store Connect → App Analytics → Kampagnen auswertbar: `website-landingpage` (Startseiten), `website-header`, `website-guide-top`, `website-guide`, `website-timer`, `website-generator`, `website-page` (Hub/Über uns), `website-guide-inline` (App-Links im Ratgeber-Text), `website-guide-interval` (Intervalltimer-Absatz in „Boxen alleine“, DE+EN; darunter in DE Link auf den Frag-Fitty-Appvergleich), `website-stickybar` (mobile App-Leiste), `website-timer-done` / `website-generator-done` (Hinweis nach dem Workout bzw. nach 12 Kombis). Technik-Seiten: `website-technique-top` (Leiste unter dem Lead) und `website-technique` (CTA-Box). Workout-Player: `website-workout-done` (Hinweis nach dem Workout).
- App-Fokus (02.12.): Hero zeigt den ComboSim-Screen statt des Avatars; Hinweis „Kostenlos laden · iPhone · Android folgt“; Sparring-Screenshot (`screenshots/sparring_{de,en}.webp`, Quelle `~/Desktop/CombatCoach_ASO/store-screenshots/raw/ios`). Mobile App-Leiste auf allen Unterseiten (nicht in iOS-Safari, dort Smart App Banner; Android → Warteliste; schließbar pro Sitzung). Leiste und Done-Hinweis stecken in `box-timer`/`boxing-timer` — `tools/gen_timer_formats.py` übernimmt sie in die Format-Timer.
- Auffällig: Konversations-Anfragen aus Googles KI-Modus („are any of the apps free", „welche davon ist kostenlos", „without paying subscription") → Free/Pro klar kommunizieren (FAQ „Ist Combat Coach kostenlos?" existiert).
- Marke (06.12.): Store-Name ab Version 1.5 „Combat Coach: Boxing Timer" → Startseiten-Titel beginnen damit, JSON-LD `alternateName` + `sameAs` App Store (SoftwareApplication und Organization). „Boxing Timer" ist laut Apple Ads der günstigste Install-Begriff (CPA ~0,84 €).
- App deckt bei MMA nur Striking ab (Schläge, Kicks, Knie, Ellbogen), kein Grappling — so formulieren. Tabata/Intervall/HIIT ist nicht Zielgruppe (nicht ausbauen). „Strike Lab" ist auch Name einer fremden App (StrikeLab) — Umbenennung offen.

## 4c. Technik-Seiten mit 3D-Clips (06.12.2026)
- Quelle: `~/Desktop/Blender/Final Videos/*.mp4` (die App-Lernvideos, 1080p). Geschnitten wurden nur Abschnitte mit den **weißen Highlight-Ringen/Klammern** und eingeblendeter Erklärung, je 3,5–8 s, stumm, 960×540, H.264 CRF 27, `+faststart` (26 Clips, zusammen ~4,5 MB) plus Poster-WebP.
- Schnittliste (Quelle | Clip | Start–Ende s): Jab 46.5–51 / 51.5–58.5 / 59.5–64 / 72–80 · Cross 42–49 / 57–64 / 65.5–69.5 / 70.5–75.5 · Hook 44.5–49.5 / 52–57.5 / 59–66 / 66.5–70 · Uppercut 57.5–63 / 64.8–69 / 71–75 / 76.6–83 · Kick 76–84 / 95–103 / 109–113.5 / 115–121 · Block 52–58 / 90–96 / 123–128 · Stance 83–87.5 / 92–98 / 104–112. Bei neuen Video-Fassungen Schnitte neu prüfen (Kamera-Schnitte per `ffmpeg … select='gt(scene,0.1)'`).
- Die Einblendungen im Video sind englisch; DE-Seiten zeigen sie als „Einblendung im Clip: …" und erklären auf Deutsch. Stance-Clips haben keine Einblendung → „Weiß markiert: …".
- Clips starten erst beim Reinscrollen (IntersectionObserver, `preload="none"`), Antippen pausiert; bei `prefers-reduced-motion` nur Controls.
- JSON-LD: Article + VideoObject je Clip + FAQPage + Breadcrumb. Verlinkt aus Ratgeber-Hub, Kickboxen-, Schattenboxen- und Boxsack-Ratgeber (Weiterlesen), Sitemap, llms.txt.
- Inhalte (Cues, Stellung) stammen aus den Video-Einblendungen und dem Stance-Narrations-Transkript; Erklärtexte sind allgemeines Trainerwissen – vom Nutzer fachlich gegenlesen lassen.

## 4d. Muay Thai + MMA-Striking (06.12.2026)
- Neue Ratgeber `muay-thai-kombinationen` / `en/muay-thai-combinations` (20 Combos in Gruppen: Low Kick vorbereiten, Teep, Körper, Ellbogen & Knie, Konter; Plan mit voreingestelltem MT-Timer) und `mma-striking-training` (DE/EN; 10 Combos inkl. Level Change/Sprawl, 3×5-min-Plan). Grappling/Bodenkampf ausdrücklich **nicht** Teil der App – so formuliert.
- Startseiten: neue FAQ `faq.q7`/`faq.a7` („Kann ich Combat Coach für MMA nutzen?") in Markup, beiden Wörterbüchern und FAQPage-JSON-LD.
- Verlinkt aus: Ratgeber-Hubs (Karten + ItemList), Muay-Thai-Ratgeber (Callout + Weiterlesen), Rundenzeiten-Seiten (MMA-Callout), MT-/MMA-Timer (related-Links via `gen_timer_formats.py`), Sitemap, llms.txt.
- Search Console 06.12.: Indexierung beantragt für Technik-Hub, Jab, Cross, Haken, Uppercut (je DE+EN). Tageskontingent erschöpft (auch am Abend noch). `blocken-boxen` war schon indexiert.
- Search Console 07.12.: alle 11 restlichen URLs geprüft. **Indexierung beantragt (3):** boxstellung, box-app-checkliste, en/boxing-app-checklist (zum Prüfzeitpunkt „URL ist Google nicht bekannt“, keine verweisende Sitemap angezeigt). **Bereits indexiert (8):** en/how-to-block-punches, roundhouse-kick-technik, en/roundhouse-kick-technique, en/boxing-stance, muay-thai-kombinationen, en/muay-thai-combinations, mma-striking-training, en/mma-striking-training. **Noch einzureichen: nichts.**

## 4e. Einbettbarer Timer + Generator (06.12.2026, für Backlinks)
- `?embed=1` an jedem Timer (Box, Muay Thai, MMA, Tabata) und am Kombinationen-Generator (DE+EN): Ein Inline-Skript im `<head>` setzt die Klasse `embed` auf `<html>`; CSS blendet Header, Footer, Appbar, Abschluss-CTA und alles außer dem Timer-Block aus. Die Einstellungen sind hinter dem Knopf „Einstellungen“ eingeklappt (Werte kommen aus der URL), damit die Höhe klein bleibt (~400 px auf dem Handy).
- Im Timer-Block steht dann die Zeile „Kostenloser Timer von Combat Coach ↗“ (öffnet die Seite in neuem Tab).
- Abschnitt „Timer/Generator auf deiner Website einbinden“ vor den FAQ: Textfeld mit iframe-Snippet (aktuelle Einstellungen, `allow="screen-wake-lock"`, Höhe 520 Timer / 560 Generator) **plus einem normalen Link** darunter – das ist der eigentliche Backlink.
- Format-Timer übernehmen das alles aus `box-timer.html` über `gen_timer_formats.py` (Block zwischen `<!-- embed -->`-Markern). Änderungen am Einbett-Modus also in den Basisseiten machen und das Skript neu laufen lassen.
- Embed-URLs haben das Canonical der Hauptseite, kein eigenes Indexierungsproblem.

- **Box-App-Checkliste** (`box-app-checkliste` / `en/boxing-app-checklist`, 06.12.): 8 Kriterien, Checkliste, Ein-Wochen-Test, eigene App ehrlich bewertet (inkl. Grenzen: kein Grappling, nur iPhone, KI ersetzt keinen Trainer). **Bewusst keine Konkurrenz-Apps nennen** – Offenlegung im Lead („wir sind nicht neutral“). App-Fakten nur aus den Startseiten-Texten (Free/Pro-Liste); bei Änderungen am Funktionsumfang dort UND in `gen_guides_dec.py` nachziehen.

## 4f. SEO-Runde 17.12.2026 (GSC-Export 6 Monate bis 15.12.)
- Stand: 1.–15.12. = 63 Klicks / 2.803 Impressionen (1.–15.11.: 35 / 1.090).
- Umgesetzt: Technik-Clips + „Kurz gesagt“-Box auf Boxsack-Ratgeber (DE/EN) und Schattenboxen (DE/EN), Links auf die Technik-Seiten. Neuer Titel `en/train-boxing-alone`: „Solo Boxing Training: How to Train Boxing Alone at Home“.
- **Vergleichen ab 15.01.2027** (Ausgangswerte, 6-Monats-Schnitt): boxsack-training-anfaenger Pos. 11,8 / CTR 1,6 %; en/heavy-bag Pos. 25,3 / 0,4 %; schattenboxen Pos. 8,8 / 2,4 %; en/shadowboxing Pos. 8,7 / 2,3 %; en/train-boxing-alone Pos. 8,7 / 0,9 %. Für den Vergleich im Export nur den Zeitraum ab 18.12. wählen.
- Zurückgestellt: „boxing timer“ (Pos. 60), weitere Sprachen. Technik-/MMA-Seiten im Januar neu bewerten.

## 4g. SEO-Runde 20.12.2026 (GSC-Export 3 Monate bis 18.12.)
- 15.–18.12. = 90–121 Impressionen/Tag (Spitze 08.–10.12.: 251–271). Google-Core-Update läuft seit 02.12., bis zu 3 Wochen.
- Drei neue Ratgeber (DE+EN): `box-kombinationen`/`en/boxing-combinations` (Schlagnummern 1–6, 20 Combos), `kickbox-kombinationen`/`en/kickboxing-combinations` (18 Combos), `beinarbeit-boxen`/`en/boxing-footwork-drills` (8 Übungen). Texte in `tools/gen_guides_dec20.py`.
- Verlinkt aus Startseiten (Zeile „Neu:“), Hubs, 8 Ratgebern („Weiterlesen“), Generator, Sitemap, llms.txt. Titel/Texte der Seiten aus 4f bewusst nicht geändert, damit der Vergleich ab 15.01. gilt.
- Beobachten: `kickboxen-training` rankte für „kickbox kombinationen“ (Pos. ~8) – prüfen, ob die neue Seite übernimmt oder beide sich behindern.
- Ergänzt am selben Tag: `muay-thai-boxsack-training`/`en/muay-thai-heavy-bag-workout` (Anfragen „muay thai shadow boxing/pad/bag combos“, Pos. 7–10). Abgrenzung: Rundenpläne fürs Alleintraining; `muay-thai-kombinationen` bleibt die Combo-Sammlung.
- Geplant ab ca. 28.12. (nach dem Core-Update): Roundhouse-Kick-Seiten ausbauen („roundhouse kick“: 70 Impressionen, Pos. 11,5, 0 Klicks). Freigegeben am 20.12.; geplante Aufgabe `combatcoach-roundhouse-ausbau` (28.12., 10:00). **Erledigt, siehe 4i.**
- Inhalte vom Nutzer fachlich gegenlesen lassen.

## 4h. Social-Clips auf den Startseiten (22.12.2026)
- Abschnitt `#social` (DE + EN): drei eigene, selbst gehostete Clips über den Karten für Instagram und TikTok: `videos/social-meet`, `social-bell`, `social-keep-up` (je `.mp4` + Poster `.webp`, 540×960, H.264 mit AAC-Ton, zusammen ~4,9 MB). Quelle: `~/CombatCoachAI/social_pilot/clips/` 00, 04, 01.
- `<video controls playsinline preload="none">`, kein Autoplay; startet ein Clip, pausieren die anderen. Unter 700 px seitlich wischbare Reihe (scrollt nur in sich).
- Texte `social.v.*` in beiden Wörterbüchern beider Seiten; `aria-label` steht fest im Markup je Seite. Texte und Ansagen im Clip sind englisch.
- Bekannt: `tools/update_sitemap.py` erkennt die erste Zeile von `git status` nicht als geändert (`strip()`), dadurch blieb `/en/` alt. Abhilfe: nach dem Commit noch einmal laufen lassen.

## 4i. Roundhouse-Kick-Seiten ausgebaut (28.12.2026)
- `roundhouse-kick-technik` / `en/roundhouse-kick-technique`: neue Abschnitte Low Kick, Body/Middle Kick, High Kick (je Ziel, Distanz, Ausführung, darauf achten), Boxsack-Übungen mit 5×2-min-Rundenplan (Link auf den voreingestellten Muay-Thai-Timer), zwei neue Fehler und Korrekturen bei den alten, drei neue FAQ, „Weiterlesen“. URL, Title, Description und Clips unverändert.
- **Ausgangswerte** (GSC-Export 20.12., Daten bis 18.12.): beide Seiten zusammen 155 Impressionen, 0 Klicks, Positionen ca. 12,4 und 18,9; Anfrage „roundhouse kick“ 70 Impressionen, Pos. 11,5. Für den Vergleich nur den Zeitraum ab 29.12. wählen.
- Google: Das Dezember-Core-Update ist seit 18.12. abgeschlossen. Das nächste ist für Januar 2027 angekündigt – beim Auswerten beachten (auch beim Vergleich ab 15.01. aus 4f).
- `tools/gen_technique_pages.py` kennt jetzt optionale Felder je Seite: `updated`, `sections`, `bag`, `read_next` (nur beim Kick gesetzt; die anderen 14 Seiten bleiben unverändert).
- Offen: Technik-Texte fachlich gegenlesen lassen (kein Trainer hat sie geprüft). Indexierung noch nicht beantragt. Armschwung: Die Kick-Seiten sagen wie der Clip „vorderer Arm“, `muay-thai-training` sagt „Arm der Trittseite“ – klären, was gelten soll.

## 4j. SEO-Runde 29.12.2026 (GSC-Export 3 Monate bis 27.12.)
- Stand: 21.–27.12. = 905 Impressionen / 19 Klicks (Vorwoche 775 / 25). Die acht Seiten vom 20.12. brachten bis 27.12. rund 357 Impressionen; am besten `en/kickboxing-combinations` (138 / 4 Klicks, Pos. 10,5). „boxing footwork“ Pos. 51–58, „boxing timer“ Pos. 61: nicht weiter investieren.
- Neu (DE+EN, Texte in `tools/gen_workouts_dec29.py`): `schattenboxen-workout`/`en/shadow-boxing-workout` und `kickboxen-zuhause`/`en/kickboxing-workout-at-home` (Player mit Ansage, 10/15/20 Min, 2 Level, URL `?min=15&level=2`), `kickboxen-boxsack-training`/`en/kickboxing-heavy-bag-workout`, `boxsack-trainingsplan`/`en/heavy-bag-workout-plan` mit PDFs in `/downloads/` (Trainingsplan, Schlagnummern).
- Abgrenzung: `schattenboxen-kombinationen` bleibt der Lern-Ratgeber, `kickboxen-training` die Technik-Grundlage, `boxsack-training-anfaenger` die Übungssammlung. Beobachten, ob „schattenboxen workout“ (vorher Pos. 8,8) auf die neue Seite wechselt.
- An den Seiten aus 4f nur Links unter „Weiterlesen“ ergänzt, damit der Vergleich ab 15.01. gilt.
- Armschwung geklärt (Nutzer, 29.12.): Es schwingt der **Arm der Kickseite**. Text auf den Kick-Seiten geändert; im Clip `kick-swing` steht weiterhin „Front Arm“ eingeblendet.
- Indexierung am 29.12. beantragt: alle 8 neuen Seiten und beide Roundhouse-Seiten. `en/shadow-boxing-workout` und `kickboxen-zuhause` waren am selben Tag schon indexiert.
- Offen: englischer Boxsack-Ratgeber nach Zielen sortieren (nach dem 15.01.). Technik-Texte fachlich gegenlesen lassen.

## 4k. App-Arten und Southpaw (29.12.2026)
- **Kein Vergleich mit Namen** (Entscheidung Nutzer): Die Box-App-Checkliste hat stattdessen den Abschnitt „Welche Art Box-App passt zu dir?“ und einen neuen Titel (DE + EN). Titelwechsel am 29.12. bei Auswertungen beachten.
- Neu: `rechtsausleger-boxen` / `en/southpaw-stance` (`tools/gen_southpaw.py`, eigene SVG-Draufsicht).
- **Begriffe korrigiert:** Rechtsausleger = Southpaw = RECHTER Fuß vorn. Linker Fuß vorn heißt bei uns „Normalauslage“. Vorher war das auf 5 deutschen Seiten vertauscht.
- Indexierung am 29.12. beantragt: beide Southpaw-Seiten. Bei den zwei Checklisten war das Tageskontingent erschöpft; beide sind bereits indexiert, neu einreichen ist optional.
- FitCraft-Anfrage liegt als Entwurf in `~/Scripts/combatcoach-outreach.md`, nicht verschickt. Keinen Gegenlink anbieten (Linktausch).

## 4l. Test Video-Seiten (29.12.2026)
- Anlass: Die Technik-Seiten melden „Kein Video indexiert“. Google nimmt meist nur Videos auf, die Hauptinhalt der Seite sind.
- Neu: `jab-video`, `cross-video` (je DE + EN, Slug gleich), `tools/gen_video_pages.py`: vier Clips verlustfrei zusammengehängt (24 / 23 s), Kapitel (`?t=`), Untertitel (`videos/*.vtt`), VideoObject mit Clips, Video-Einträge in der Sitemap.
- Auswerten ab etwa Ende Januar: Search Console → Indexierung → Videos, und ob `jab-technik`/`cross-technik` Impressionen an die Video-Seiten verlieren. Nur bei Erfolg ausbauen (Haken, Uppercut; Kick erst mit korrigierter Einblendung).
- Kein YouTube-Kanal geplant (Nutzer, 29.12.).
- Meta-Descriptions der Startseiten auf ≤ 160 gekürzt. `update_sitemap.py` übersieht die erste geänderte Datei nicht mehr.
- Indexierung, Versuch am 30.12. (10:01 Uhr): „Kontingent überschritten“ schon bei der ersten URL, **nichts beantragt**. Offen: `jab-video`, `en/jab-video`, `cross-video`, `en/cross-video`, `box-app-checkliste`, `en/boxing-app-checklist`. `jab-video` war dabei „URL ist Google nicht bekannt“; die beiden Checklisten waren laut 4k schon indexiert, die übrigen drei wurden nicht geprüft.

## 4m. Bestehende Seiten verbessert (29.12.2026)
- Sechs Seiten, die NICHT im Vergleich 4f stecken: `muay-thai-kombinationen`, `boxstellung`, `uppercut-technik` und die EN-Gegenstücke. URLs und Clips unverändert, Titel/Descriptions geändert (nur `boxstellung`: Titel gleich).
- Neu: Muay Thai = Liste aller 20 nach Level, Abschnitt Pratzen/Sack/Schattenboxen, zwei falsche Begründungen zur Hüftdrehung korrigiert; Stellung = Auslagen/seitlich/frontal im Vergleich, 5 Schritte, 4 Tests; Uppercut = Begriff erklärt, vorn/hinten, 5 Kombinationen, Boxsack-Runden.
- **Ausgangswerte** (Export 29.12., 3 Monate; Impressionen / Klicks / Position): en/muay-thai-combinations 164 / 2 / 9,4; muay-thai-kombinationen 40 / 4 / 5,6; en/boxing-stance 128 / 0 / 20,9; boxstellung 92 / 2 / 10,1; uppercut-technik 71 / 0 / 8,5; en/uppercut-technique 50 / 0 / 20,2. Vergleich ab Ende Januar, nur Zeitraum ab 30.12. wählen.
- Texte wurden von keinem Trainer geprüft.
- Danach auch `kickboxen-training` / `en/kickboxing-training` (von Hand gepflegt, kein Generator): neue Abschnitte Grundstellung und erstes Training im Verein, zwei FAQ, Links zu den 3D-Videos, Titel/Description geändert, drei ungenaue Aussagen zum Low Kick korrigiert. **Ausgangswerte:** 157 / 6 / 9,9 und 6 / 0 / 10,8.
- Erneute Indexierung, Versuch am 30.12.: wegen des erschöpften Kontingents (siehe 4l) **nicht beantragt**. Offen: `en/muay-thai-combinations`, `muay-thai-kombinationen`, `en/boxing-stance`, `boxstellung`, `uppercut-technik`, `en/uppercut-technique` (alle schon länger im Index, am 30.12. nicht erneut geprüft).
- Zweiter Versuch am 30.12. (10:25 Uhr), beginnend mit den Kickbox-Seiten: wieder „Kontingent überschritten“ bei der ersten URL, **nichts beantragt**. Offen: `kickboxen-training` („URL ist auf Google“), `en/kickboxing-training` (nicht geprüft) sowie alle 12 URLs aus 4l und 4m. Laut Google frühestens am Folgetag erneut versuchen.
- Dritter Versuch am 31.12. (ab 07:24 Uhr): **11 URLs beantragt** (jeweils „Indexierung wurde beantragt“): `kickboxen-training`, `en/kickboxing-training`, `jab-video`, `en/jab-video`, `cross-video`, `en/cross-video`, `box-app-checkliste`, `en/boxing-app-checklist`, `en/muay-thai-combinations`, `muay-thai-kombinationen`, `en/boxing-stance`. Danach „Kontingent überschritten“. **Noch offen:** `boxstellung` („URL ist auf Google“), `uppercut-technik`, `en/uppercut-technique` (beide nicht geprüft). Die vier Video-Seiten waren vor dem Antrag „URL ist Google nicht bekannt“. Damit sind die Offen-Listen vom 30.12. in 4l und 4m überholt.
- Vierter Versuch am 31.12. (10:01 Uhr): bei `boxstellung` wieder „Kontingent überschritten“, **nichts beantragt**. Die Kickbox-Seiten wurden nicht doppelt eingereicht (schon im dritten Versuch beantragt). **Weiter offen:** `boxstellung`, `uppercut-technik`, `en/uppercut-technique`; laut Google frühestens am Folgetag erneut versuchen.

## 5. Offene Aufgaben (nach Priorität)

1. **Android-Release nachziehen:** Play-Link in beide Startseiten (Badge aktivieren), Wartelisten-Block ersetzen/entfernen, Wording „Jetzt für iOS & Android", Schema `operatingSystem` prüfen, Wartelisten-Mails aus Formspree zum Start versenden.
2. **Datenschutz-URL in App Store Connect / Google Play** muss `https://combatcoach.org/privacy.html` sein (alte Subdomains tot). Optional IONOS-Weiterleitung der Subdomains.
3. **Formspree:** Auftragsverarbeitungsvertrag abschließen, Eingänge prüfen; Datenschutz-Abschnitt 4 vom Betreiber prüfen lassen.
4. **Search Console:** Indexierung beantragen für `/privacy.html`, `/tabata-timer.html`, englische Seiten; nach 2–4 Wochen Daten erneut auswerten (Export „Leistung" + „Seiten") und Titel/Inhalte nachziehen.
5. **App-Screens einbauen:** zwei neue Screens (Drills, Digital Sparring) als WebP in Telefonrahmen; die Platzhalter „Screenshot folgt" (Combat Camp, KI-Plan) warten auf Bilder (`screenshots/combat_camp`, `ai_plan`; `python3 tools/optimize_images.py`).
6. **SEO-Plan (06.12.), noch offen:** (Muay Thai + MMA erledigt s. 4d, Einbetten erledigt s. 4e – Gyms/Vereine/Blogs gezielt darauf hinweisen) Box-App-Checkliste erledigt s. 4e, en-*-Marketing-URL in ASC auf /en/ (nur nach OK).
7. **Ideen, noch offen:** installierbare Timer-PWA (Manifest + vorsichtiger Service Worker, offline im Gym); Technik-Grafiken aus den Blender-Animationen für die Ratgeber (Schlagnummern-System); weitere Ratgeber nach Suchdaten (z. B. „Kickbox-Kombinationen"); Backlinks/Reichweite.

## 6. Gelernte Stolpersteine

- Startseiten: Markup **und** Wörterbuch pflegen (siehe `CLAUDE.md`); relative Links im Wörterbuch → 404 auf `/en/`.
- Einfüge-Skripte mit `str.replace`/Regex: Trefferzahl asserten; gleiche Links kommen mehrfach vor (Byline vs. Footer).
- `.format()` mit Dict-Schlüsseln und lokalen Variablen kollidiert → Namen trennen.
- GitHub Pages: nach dem Push ist der Build für den **neuen** Commit abzuwarten, vorher zeigt `built` noch den alten. Remote-Commits durch Pages-Toggles → `git pull --rebase`.
- PageSpeed-API ohne Key hat kein nutzbares Kontingent; stattdessen Gewicht/Hosts statisch prüfen.
- Vorschau-Browser cached hartnäckig; Test mit `cache:'reload'`.
- Screenshot-Pane hinkt beim Scrollen hinterher — Werte per JS auslesen.
