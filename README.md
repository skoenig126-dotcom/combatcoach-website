# Combat Coach – Website

Statische Website von **Combat Coach** (Boxen, Kickboxen, Muay Thai), live auf https://combatcoach.org
(GitHub Pages, Branch `main`, Push = live). Zweisprachig: Deutsch im Root, Englisch unter `/en/`.
Dunkles Hochkontrast-Design passend zur App (Rot `#E42B24`, Creme `#FFFDE4`, Schwarz).

- **Neu auf einem Rechner?** → `HANDOVER.md` (Setup, Stand, Erkenntnisse, offene Aufgaben)
- **Arbeitsregeln für Claude Code** → `CLAUDE.md`

## Technik in Kürze

- Kein Build-Schritt, kein Framework; CSS inline pro Seite.
- Schrift Roboto Mono lokal in `fonts/`, keine Drittanbieter-Requests (Ausnahme: Formspree für die Warteliste).
- SEO: `canonical`, `hreflang` (DE/EN), JSON-LD, `sitemap.xml`, `robots.txt`, `llms.txt`.
- Lokale Vorschau: `python3 -m http.server 8766` im Repo-Root.

## Werkzeuge (`tools/`)

Reproduzierbare Helfer, nicht Teil der Website (per `robots.txt` von der Indexierung ausgenommen). Aufruf jeweils aus dem Repo-Root:

| Skript | Zweck |
|---|---|
| `tools/optimize_images.py` | erzeugt WebP-Screenshots und das 128-px-Logo aus den PNG-Originalen (nur Pillow) |
| `tools/add_toc.py` | Inhaltsverzeichnis mit Sprungmarken in den Ratgeberseiten (idempotent) |
| `tools/gen_timer_formats.py` | erzeugt die Format-Timer (Muay Thai, MMA, Tabata; DE+EN) aus den Basis-Timern — überschreibt die Zielseiten |
| `tools/gen_technique_pages.py` | erzeugt Technik-Hub + 7 Technik-Seiten (DE+EN) mit den 3D-Clips aus `/videos/` — überschreibt die Zielseiten |
| `tools/gen_guides_dec.py` | erzeugt Muay-Thai-Kombinationen, MMA-Striking und Box-App-Checkliste (DE+EN) — überschreibt die Zielseiten |
| `tools/gen_workouts_dec29.py` | erzeugt Schattenboxen-Workout, Kickboxen zu Hause, Kickboxen am Boxsack, Boxsack-Trainingsplan (DE+EN) und mit `--pdf` die vier PDFs in `downloads/` — überschreibt die Zielseiten |
| `tools/workout_player.py` | Workout-Player (CSS, HTML, JS) für die beiden Mitmach-Seiten |
| `tools/gen_video_pages.py` | erzeugt Jab-Video und Cross-Video (DE+EN), mit `--video` auch MP4 und Untertitel — überschreibt die Zielseiten |
| `tools/gen_southpaw.py` | erzeugt Rechtsausleger-/Southpaw-Seite (DE+EN) — überschreibt die Zielseiten |
| `tools/gen_guides_dec20.py` | erzeugt Box-Kombinationen, Kickbox-Kombinationen, Beinarbeit und Muay Thai am Sack (DE+EN) — überschreibt die Zielseiten |
| `tools/update_sitemap.py` | setzt `lastmod` in `sitemap.xml` aus dem Git-Verlauf |
