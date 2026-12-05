# Nachher-Bilder und Messungen vom 5.12.2026 (Umbau der ganzen Website auf Barba.js)

Gegenstück zum Zweig `vorher-2026-12-05`. Aufgenommen am veröffentlichten Staging (https://hugo-portfolio-daa8a9.webflow.io),
verglichen mit Live (https://hugosophian.studio = Stand vor dem Umbau). Dieser Zweig enthält nur Vergleichsmaterial und wird von der
Website nicht geladen. Werkzeuge: Zweig `umbau-barba`, `tools/pruefen/umbau/`. Test-Chrome ohne Grafikkarte, Handy 393 × 729,
Computer 1440 × 900; Test-WebKit 26.6.

## 1. Jede Seite in Ruhe (`gleich.py live staging handy|pc`): das ist der Beweis für «optisch gleich»

Fester Zufall, verglichen werden Lage und Grösse aller Elemente, Seitenhöhe, Bild des ersten Fensters, Konsole.
Stand des Staging: Lader V `e03281f038ccb80dff0a4679b254b5b0cabf1a7d` (5.12., 19:17).

- Handy: 29 von 29 Seiten ohne jede Abweichung (`protokolle/ruhe-live-gegen-staging-handy.log`).
- Computer: 28 von 29 (`…-pc.log`). /alchemist-kurz ist eine laufende Szene und weicht auch Live gegen Live ab.

## 2. Bildfolgen jedes Wechsels (`folgen/`, oben Live, unten neu)

`protokolle/folgen-tabelle.md`: je Folge die Abweichung im Endbild (0 bis 255). 24 Folgen in Chrome, 4 in WebKit, alle gegen das
veröffentlichte Staging; Live lief in Chrome mit dem Seiten-Speicher des Browsers (so ist «Zurück» am Gerät).
Unterwegs weichen die Bilder ab, weil Live jede Seite neu lädt und die Zeiten nie gleich sind; verglichen wird, ob dieselben Phasen
in derselben Reihenfolge kommen und wie die Seite am Ende steht.

Endbilder: 22 von 28 Folgen höchstens 0.5. Die übrigen:

| Folge | Endbild | Grund (gemessen) |
|---|---|---|
| `al-kurz`, `al-lang` | 0.9, 1.5 | Nach «Zurück» auf /alchemist zeigt Live den angetippten Knopf noch ohne Rand (der Test-Chrome hält ihn für «berührt»), neu mit Rand. Nur dieser Knopf, im Test-WebKit kein Unterschied (0.1). |
| `pc-galerie-start` | 2.3 | Live hat hier selbst zwei Endstände: zwei Live-Läufe weichen 2.27 voneinander ab, das neue Bild ist gleich dem einen (0.00). |
| `werk-kurz`, `werk-kurz-webkit`, `werk-kurz-zurueck` | 13.0, 13.5, 5.0 | /alchemist-kurz ist eine laufende Szene (schwebende Elemente). |
| `galerie-projekt-webkit` | 176.6 | Der Test-WebKit hat keinen Seiten-Speicher: Live startet die Galerie beim «Zurück» neu (Lichtpunkt, Knall), neu kommt sie mit dem Rückflug in die offene Vorschau zurück, wie in Chrome und am Gerät. Der Hinweg ist gleich (Bilder 1 bis 6). |

Dazu aus dem Prüfstand (Staging-HTML mit denselben Dateien aus dem Repo): vier Folgen mit «Bewegung reduzieren»
(`…-reduziert.jpg`, Endbilder 0.0 bis 0.5), `werk-projekt-webkit`, `projekt-studio-webkit`, `projekt-zu`.

## 3. Nachher-Bilder aller 28 Seiten (`nachher-2026-12-05/`, gleiche Namen wie im Zweig `vorher-2026-12-05`)

Aufgenommen mit `vorher.py` wie die Vorher-Bilder (ohne festen Zufall). `protokolle/vorher-nachher-paare.json`: Abweichung je Paar.
72 von 100 Paaren liegen bei höchstens 2 von 255. Die 28 anderen sagen nichts über den Umbau:

- Galerien «oben» (6 Bilder): Die Karten liegen bei jedem Laden anders (Zufall). /alchemist-kurz «oben» (2): laufende Szene.
- Projektseiten «ganz» (20): Die Ganzseiten-Aufnahme macht das Fenster so hoch wie die Seite; dabei beginnt das Abdunkeln für
  «More Projects», und die Aufnahme trifft es an einer zufälligen Stelle. Gegenprobe an vier Seiten, je zwei Aufnahmen:
  Live gegen Live bis 92.8, Staging gegen Staging bis 139.8, Vorher-Bild gegen Live heute bis 176.8 (dieselbe unveränderte Seite).
  Beim echten Scrollen ist Live gleich Staging: /creator-projects/kids-kicks an drei Stellen (700 px, 1800 px, Seitenende), Abweichung 0.00.

## 4. Dauerlauf und Weiteres (am veröffentlichten Staging)

- 30 Wechsel am Stück über sechs Seiten (Mess-Anzeige `?wechsel`, Knopf «30×»): Handy und Computer, Zähler am Ende wie am Anfang,
  letzte Runde 43 % bzw. 39 % schneller als die erste.
- Tastatur: Link mit Enter öffnen → Titel wechselt, Fokus steht auf der H1 der neuen Seite, die Ansage trägt den neuen Titel, Tab geht
  in der neuen Seite weiter; nach «Zurück» ebenso.
- `tests/run.py` 20 von 20, `tests/kurz_gl.py` und `tests/kurz_finger.py` bestanden.
- Nicht geprüft: echtes iPhone (Safari, Chrome), Vorlese-Programm am Gerät.

## Nachtrag 5.12.2026, 22:40: Hugos iPhone-Test hat drei Dinge gezeigt, die oben als «gleich» durchgingen oder gar nicht geprüft waren

Alles Obige beschreibt den Stand des Staging von 19:17 (V e03281f). Hugos Aufnahmen 20:44 bis 20:50 zeigten:

1. In der Galerie fehlte nach der Ankunft von der Startseite der Hinweis hinten, und die Galerie ruckelte (16 bis 20 statt 60 Bilder je Sekunde
   beim Ziehen). In Abschnitt 2 steckt das in den Endbildern der Folgen über die Galerie als Abweichung 0.4, gewertet als «höchstens 0.5».
   `folgen/hinweis-fehlte-stand-1917.png`: links Live mit Hinweis, rechts Staging ohne. Abschnitt 1 lädt jede Seite frisch und sah es nicht.
2. «Zurück» vom Projekt landete am iPhone auf der Startseite statt in der Galerie. Die Folgen fuhren «Zurück» mit `history.back()`; WebKit
   überspringt Einträge ohne Tipp nur beim Zurück-Knopf und beim Wischen.
3. Die Meldung «ResizeObserver loop» im Test-WebKit war der wachsende Hinweis-Kasten aus Punkt 1.

Behoben auf Staging seit 22:04 (V 470fa21). Neu gemessen am veröffentlichten Staging:
- Jede Seite frisch geladen gegen über den Unterbau erreicht (`ankunft.py`): Handy 28 von 29, Computer 28 von 29 (/alchemist-kurz: laufende Szene).
  Stand 19:17: 25 von 29 (die drei Galerien: Hinweis-Kasten 393 × 9641 statt 393 × 19).
- Ziehen in der Galerie (`ziehen.py`): Stand 19:17 nach Ankunft über die Startseite 167 ms je Bild, Stand 22:04 17 ms (wie frisch geladen).
- Verlauf: jeder Eintrag entsteht 0 bis 2 ms nach dem Tipp in einem echten Tipp-Ereignis; Zurück geht Projekt → Galerie → Startseite.
- Ruhe gegen Live: Handy 28 von 29, Computer 28 von 29. Dauerlauf: Zähler gleich, letzte Runde 43 % bzw. 26 % schneller.
Am iPhone noch nicht bestätigt.
