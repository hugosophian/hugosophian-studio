# Prüfwerkzeuge (Playwright, Test-Chrome)

Skripte, mit denen die Änderungen vom 4.12.2026 nachgemessen wurden. Sie laufen in der Claude-Arbeitsumgebung:
`/usr/bin/google-chrome` mit `--use-gl=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist`, Handy 393×729 @3, Computer 1440×900 @2.
Der Pfad zum Repo steht oben in den Skripten (`REPO`), bei anderem Ort anpassen.

Lokaler Bau über Staging: Das Seitendokument wird abgefangen, der SRI-Wert im Lader durch den der lokalen Datei ersetzt und
`galerie.min.js` aus dem Repo geliefert. So prüft man einen Bau, bevor er auf dem CDN liegt.

## galerie/
- `zoomfest.py [pc|handy] [staging]` – feste Zoomstufen bei gleicher Anordnung (Math.random fest), Schärfe (Kantenmittel) je Stufe,
  dann Klick ins Schwarze: steht wieder genau das Ruhebild (Abstand 0.00)? Ctrl + Mausrad kommt in der Seite durch die
  Bildschirmdichte geteilt an (ist eingerechnet). Der Fingertipp am Handy kommt im Test-Chrome nicht an, der Mausklick schon.
- `zurueck.py [pc|handy] [staging]` – kleine Zoomschritte um 100 % herum (Achtung: Zoomangabe in der Ausgabe ohne Dichte-Korrektur).
- `karten.py` – Karten in Ruhe, live gegen Staging: geladene Bildversionen, Auflösung der Zeichenfläche.
- `vorschau3.py` (lokaler Bau) / `vorschau_st.py` (Staging) – Vorschau am Handy: Bild und «Galerie öffnen» stehen, Titel und Text scrollen, Datei der Vorschau.
- `hinweis.py <alt|neu> [handy|pc]` – Umschreiben des Hinweises, Bildzeiten (im Test-Chrome zu unruhig für einen Beweis).
- `schaerfe.py` – Schärfe der Bildversionen (800 / 1080 / 1600 / Original) gegen das Original.

## menu/
- `schleier.py <basis> [lokal] [seiten]` – Menü-Schleier (MenueWeich 1.14.0): Lage, Höhe, Unschärfe, Seite wächst nicht.
- `abschnitte.py` / `abschn_st.py` – Abschnitt-Knöpfe im Menü von /mechanic.
