# hugosophian-studio

Code für hugosophian.studio (Webflow). Ausgeliefert über jsDelivr:

    https://cdn.jsdelivr.net/gh/hugosophian/hugosophian-studio@<version>/<datei>

In Webflow wird immer eine feste Version eingebunden: die Commit-Nummer statt <version>. So ändert sich die Live-Seite erst, wenn die Nummer in Webflow angepasst wird.

## Aufbau (seit dem Umbau auf Barba.js, 5.12.2026)

Die ganze Website läuft in **einem Dokument**. Der Unterbau `kern.js` (enthält Barba.js 2.10.3) tauscht bei jedem Link nur den Inhalt des
Elements «Seite» (Webflow Designer: Klasse `seite`, `data-barba="container"`, `data-barba-namespace`). Jede Seite hat ein Skript, das sich als
Modul anmeldet (`hs.modul('<namespace>', function (S, wurzel, K) { … })`): `S` ist ihr Lebenszyklus (Ereignisse, Zeitgeber, Zeichenflächen enden mit
der Seite), `wurzel` das Element «Seite», `K` sagt, woher man kommt.

| Namespace | Seiten | Datei |
|---|---|---|
| `start` | / | `home.js` (gebaut aus `src/home/`) |
| `galerie` | /creator, /singer, /model-2027 | `galerie.js` |
| `projekt` | 21 Projektseiten | `projekt.js` |
| `alchemist` | /alchemist | `alchemist.js` |
| `alchemist-kurz` | /alchemist-kurz | `alchemist-kurz.js` |
| `werkstatt` | /mechanic | `werkstatt.js` |
| – | alle | `kern.js` (gebaut aus `src/kern/`: Barba, Lebenszyklus, Fernseher, Wechsel, Menü-Links und kleine Helfer, Start) |

In Webflow steht nur noch: **Website-Head** (der einzige Lader, früher Foto-Code), **Website-Footer** (Menü, Stil der Übergänge) und je Seite ein
**Seiten-Head mit Stil**. Der Text dieser Blöcke liegt unter `webflow/`; Seiten-Footer und die kleinen Website-Skripte sind leer bzw. abgehängt.
Verlassene Seiten bleiben im Hintergrund erhalten (höchstens zwei) und kommen bei Zurück/Vor so wieder, wie sie waren (`src/kern/30-wechsel.js`).

## Arbeitsweise

1. **Ändern:** `src/home/` (Startseite), `src/kern/` (Unterbau), sonst die Datei der Seite direkt. Website-Code: `webflow/`.
2. **Bauen und prüfen:** `sh tools/build.sh --test`
   - setzt home.js und kern.js zusammen, erzeugt die .min.js-Dateien und zeigt die Prüfsummen (SRI)
   - startet die automatische Prüfung der Startseite `tests/run.py` (lädt den Unterbau mit)
3. **Vorher-Nachher im Prüfstand** (`tools/pruefen/umbau/`, braucht Playwright): veröffentlichte Seiten vom Staging, Code aus dem Repo.
   - `gleich.py live lokal handy` · alle Seiten in Ruhe gegen Live (Kästen, Höhe, Bild, Konsole)
   - `folge.py <name> handy <Schritte>` · Bildfolge eines Wechsels, Live oben, neu unten (`neu=staging` nimmt das veröffentlichte Staging)
   - `lauf.py handy <Schritte>` · ein Ablauf mit Zählern nach jedem Schritt
4. **Commit und Push.** Danach jede Datei bei jsDelivr und githack gegen ihre Prüfsumme prüfen.
5. **Website-Head in Webflow:** `python3 tools/webflow.py <Commit-Nummer>` schreibt den fertigen Code nach `.build/webflow/` (V und Prüfsummen eingesetzt).
6. **Nur auf webflow.io veröffentlichen** (https://hugo-portfolio-daa8a9.webflow.io), dort am iPhone testen. Mess-Anzeige der Seitenwechsel:
   einmal `?wechsel` an die Adresse hängen (`wechsel-messen.js`, lädt nur auf webflow.io).
7. **Erst nach OK** auch auf hugosophian.studio veröffentlichen; vorher die Zeilen der Mess-Anzeige aus dem Website-Head nehmen.

### Lader

Ein Lader im Website-Head (Block «UNTERBAU LADEN») für alle Dateien: eine Commit-Nummer `V`, je Datei eine Prüfsumme. Er
- lädt den Unterbau und das Skript der Seite früh (schon im Head)
- prüft jede Datei mit ihrer Prüfsumme (SRI)
- holt dieselbe Datei von githack, falls jsDelivr ausfällt oder die Prüfsumme nicht stimmt; kommt sie von nirgends, zeigt die Seite ihre Notanzeige

### Ordner

| Ordner | Inhalt |
|---|---|
| `src/home/` | home.js in Teilen, in Namensreihenfolge: Kopf, Konfiguration (inkl. Bewegungssystem `MOTION`), CSS, Start, Titel, Effekt (Welle, Andocken, Shader), Zeichnen, Takt, Rückweg, Menü-Knopf, Zur Galerie, Desktop, Handy, About, Close-Knopf, Ladeanimation, Start, Boot |
| `archiv/` | ausgeschalteter Code (Sonne beim About, Appelgren-Wortbewegung), die alte Library (`library.js`, seit 25.11.2026 durch `galerie.js` ersetzt) und frühere Stände des Website-Heads. Wird nicht ausgeliefert. |
| `archiv/webflow-skripte/` | Kopien kleiner Skripte, die nur in Webflow liegen (dort registriert und von Webflow ausgeliefert): ZurueckPosition, SwipeDesktop, WerkstattMenue, LeuchtRing, MenueTipp. Stand 3.12.2026. Nur zur Sicherung – geändert werden sie in Webflow. |
| `projekt.js` | Projektseiten: Collage, Lightbox und «More Projects». Der frühe Teil (kleinere Fotos, klein zuerst, Reihenfolge der scharfen Fotos) steht im Website-Head und heisst dort `pgK`. |
| `tests/` | automatische Prüfung (Playwright, virtuelle Uhr, fester Zufall, Gitterbild), Vergleichsbilder in `tests/baseline/` |
| `src/kern/` | kern.js in Teilen, in Namensreihenfolge: Barba, Lebenszyklus, Fernseher, Wechsel, Rundum (Menü-Links, kleine Helfer), Start |
| `webflow/` | der Code, der in Webflow steht: Website-Head, Website-Footer, Seiten-Heads (mit Platzhaltern für Commit-Nummer und Prüfsummen) |
| `tools/` | Build-Skript, `webflow.py` (setzt Commit-Nummer und Prüfsummen ein), Prüfstand `pruefen/umbau/` |
| `archiv/umbau-2026-12-05/` | Stand vor dem Umbau: `webflow-vorher/` (jeder Code-Block aus Webflow, mit Rückweg), `repo-vorher/` (überflüssig gewordene Dateien), `werkzeuge/` (Einmal-Werkzeuge), `nachweis/` (Vorher-Nachher-Bilder) |

## Verworfene Tests

| Was | Wo |
|---|---|
| Tiefe beim Wischen auf der Startseite (26.11.2026, von Hugo verworfen) | Branch `archiv/tiefe-2026-11-26`: Code, Tiefen-Dateien der vier Fotos und Rechenskripte. Nicht in `main`, wird nicht ausgeliefert. |
