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
- `weich.py <basis> [lokal|echt] [seiten]` – MenueWeich 1.16.0 (nur Unschärfe, kein Zoom, eine Cubic-Kurve): body wird nie angefasst, Schleier deckt
  den Bildschirm und bleibt in der Seite, Unschärfe 18 px, Verlauf von Schleier und Knöpfen Bild für Bild gegen die Kurve; dazu auf /mechanic
  Abschnitts-Knöpfe, Seitenwechsel, Tastatur, «Bewegung reduzieren». `lokal` legt `archiv/website-footer-2026-12-04-menue-ohne-zoom-nachher.html` über die Seite.
- (Stand 1.15.0, Zoom am body, am 4.12.2026 verworfen) `zoom.py <basis> [lokal|echt] [seiten] [reduziert]` – MenueWeich 1.15.0 (Schleier + Zoom am body): kein Filter am body, Zoom-Stärke, Verlauf Bild
  für Bild gegen die Sollkurve (sanfter Start), Schleier deckt den Bildschirm, Seite und fest stehende Elemente nach dem Schliessen wie vorher.
  `lokal` legt `archiv/website-footer-2026-12-04-menue-zoom-nachher.html` und `menue-weich.min.js` über die Seite, `echt` prüft, was ausgeliefert wird.
  Der scharfe Streifen am unteren und rechten Bildschirmrand in den Bildschirmfotos kommt vom Test-Chrome bei 2- und 3-facher Pixeldichte
  (bei einfacher Dichte ist er weg, mit 1.14.0 war er auch da).
- `zoom_ablauf.py <basis> [lokal|echt]` – Abschnitts-Knöpfe auf /mechanic (erst Zoom zurück, dann gleiten), Seitenwechsel aus dem Menü,
  schnell zu und wieder auf (kein Sprung), Drehen bei offenem Menü, Tastatur.
- `abschnitte.py` / `abschn_st.py` – Abschnitt-Knöpfe im Menü von /mechanic.
