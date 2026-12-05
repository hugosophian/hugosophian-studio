# Übergabe 5.12.2026, 11:12 – Galerien und Menü live, Staging mit Übergang, Vorschau und Aufräumen

Dieses Dokument gilt vor den Stand-Abschnitten in `galerie.md` (Stand 07:55), `menue.md` (Stand 4.12., 19:25) und `technik.md` (Tabelle «Was wo läuft», Stand 4.12.). Dort steht für Live noch der Stand vom 3.12.; die Beschreibungen, Messungen und Rückwege dort gelten weiter.

## Was wo läuft

Hugo 08:01: «Und das machst du bitte direkt auf alle Galerien und live damit ich es live testen kann.» 08:24, nach seinem Test am iPhone: «Das sieht alles hervorragend aus.» 09:25 zum Vorschlag Übergang und Aufräumen: «Bitte alles machen was du vorgeschlagen hast.» 10:09 bis 10:50: Wünsche zu Vorschau und Übergang (Abschnitte unten).

| Teil | Live (seit 5.12., 08:17) | Staging (seit 5.12., 11:09) |
|---|---|---|
| Galerie, /creator | V `d467618c9a2673cbd0e30a2b620e935ac98e8bc6`, I `sha384-zqZ1vmEKoecuul3270gowlG0/uqYOhBHnYA1STCt81NDXCVLIL/u8RofSSL7PObr` | **V `075f96778c1c27dd8cf7e54d489c29d821d4ccf3`, I `sha384-IoIsxGdW7hRSNsm8fOohcj8f4CYIW/WnOCH5OnDFf3/B7WdqbXs4HXurN2QPHhjB`** |
| Galerie, /singer, /model-2027 | wie /creator live | wie live |
| Seiten-Footer der Galerien | `archiv/galerie-footer-2026-12-05-mini500.html` | /creator: `archiv/creator-footer-2026-12-05-rueckflug-staging.html` (davor `…-vorschau-staging.html` @e9df904, `…-flug-staging.html` @137d3d8) |
| Website-Head | `archiv/website-head-2026-12-05-mini500.html` (`PG.lib: 500`) | **`archiv/website-head-2026-12-05-uebergang.html`** (davor `…-flug.html`) |
| Menü | MenueWeich 1.16.0 mit Footer `archiv/website-footer-2026-12-04-menue-ohne-zoom-nachher.html` | gleich |
| Startseite, Projektseiten, Alchemist kurz | unverändert (`technik.md`) | gleich |

**Achtung beim nächsten Live-Publish:** Er nimmt den Staging-Stand mit (Website-Head und Footer von /creator). Erst nach Hugos Okay; dann /singer und /model-2027 auf denselben Galerie-Stand heben (gleicher Footer-Text, nur ohne «nur Staging /creator»).

## Galerie, 5.12., über `galerie.md` hinaus

**Live (@d467618)**
- Mini-Bilder zuerst: Karten laden die 500er; `arrive` malt das Kartenbild neu aus der 1600er, `drawCard` blendet in 0.8 s darauf (`sharpFade`); jede Karte, von der Mitte nach aussen (`p.ord`, `pumpDec`), gleich nach der Landung.
- `bitmap` halbiert erst ab dem 3.4-Fachen der Kartengrösse. Ruhebild Test-Chrome: Handy 8.48, Computer 5.79.
- /creator: bis zur ersten Ansicht 342 statt 726 kB; bei 4 Mbit/s beginnt der Knall nach 2.1 statt 3.0 s.

**Nur Staging /creator (seit @137d3d8)**
- Vor dem ersten Knall bleibt die Zeichenfläche winzig (höchstens 64 × 64, `early`); die volle entsteht beim Knall (`freshNow`).
- Die Sicherung `fresh()` ist entfernt. **Am iPhone mit diesem Stand noch nicht mit `?messen` gemessen.**
- Auf webflow.io bleiben Projekt-Links auf webflow.io. «Galerie öffnen» schreibt das fliegende Bild in `sessionStorage hs-flug` ({to, u, r, t}).

## Vorschau, Wünsche von 10:09 bis 10:49 (nur Staging /creator)

- **Direkt ins Projekt statt Vorschau (Fehler, auch live):** Ab dem Loslassen liegt «Galerie öffnen» unsichtbar schon an seinem Endplatz und ist antippbar (gemessen live ab 2 ms). Tippt man eine Karte genau dort an, trifft der Klick des Antippens den Link. Im Test-Chrome live nachgestellt (1 von 3 Tipps an der Stelle). Abhilfe: Der Klick-Handler von `pvOpen` verwirft Klicks in den ersten 450 ms nach `pvAt`.
- **Alle Vorschauen gleich gross (Handy):** `fitPanel()` setzt unter 768 px `height = max-height` (625 px bei 393 × 729). Computer unverändert.
- **Verlauf über dem Text:** gleich hoch wie unten, 2.2 Zeilen (`pvScroll`, `--pv-top`). Zwischenstand 10:35 war 0.6 Zeilen; das war ein Missverständnis (Hugo 10:49: «du sollst nicht den fade reduzieren mach den genau wie unten aber der Abstand zum Bild soll um die Hälfte gekürzt werden»).
- **Abstand Foto–Titel am Handy halb:** `pvNear()` nimmt am Textblock (`.lib-pv-info`, margin-top) die Hälfte des Abstands zurück. Der Abstand besteht aus dem Gap von `lib-pv-panel` (Designer, Handy 4vw) und, bei Querformaten, dem leeren Rest des fest hohen Bild-Kastens. Gemessen 393 px: Querformat 55 → 27 px, Hochformat 16 → 8 px. Höhe des Fotos wird aus der Form des Kartenbilds gerechnet (das Vorschaubild ist beim Öffnen noch nicht vermessen).
- **«Kleine Kante» am Verlauf:** In Hugos Aufnahme 10:10 stand unter dem unteren Verlauf die nächste Zeile als schwarze Strichreihe (2 bis 3 Gerätepixel). Die Verläufe reichen jetzt über den Rand (oben 1 px, unten 2 px). **Im Test-Chrome gab es den Streifen nie; ob er am iPhone weg ist, zeigt nur Hugos Aufnahme.**

## Übergang Galerie → Projektseite (Hugo 08:54, 10:09, 10:13, 10:50)

**Wie er gebaut ist:** Seitenübergang des Browsers (View Transition zwischen zwei Seiten). `galerie.js` meldet `window.hsVT = {to, el: Vorschaubild, sel: '.pg-hero-media'}` (ohne `type`, darum auf der Projektseite Klasse `hs-vt-fade` plus `hs-hero-in`), Website-Skript Seitenuebergaenge 1.2.0 (`vt-head.js`, 1978 von 2000 Zeichen) gibt beiden Elementen den Namen `hs-hero`. Zurück: die Projektseite meldet `type: 'hero', back: true`, Ziel `.lib-pv-media img` (Galerie: Klasse `hs-vt-hero`); die Galerie muss dafür aus dem Speicher des Browsers kommen (Vorschau offen).

**Wichtigster Befund 5.12., 10:55: WebKit malt das Bild der neuen Seite nicht.** Gemessen mit WebKit 26.6 (Playwright, `/opt/pw-browsers/webkit-2359`, installiert mit `python3 -m playwright install webkit`) auf zwei Probeseiten (`/home/claude/bau/wk_css.py`, `wk_min.py`, nicht im Repo): Während eines Seitenübergangs zwischen zwei Seiten bleibt `::view-transition-new(<Name>)` eines benannten Elements unsichtbar, auch ohne eigenes CSS und auch bei einem einfarbigen Kasten; gemalt werden nur das alte Bild und beide Seiten-Bilder (`root`). Chrome malt beide. Folge: Am iPhone (Safari und Chrome) kann nur das alte Bild fliegen. Deckt sich mit Hugos Aufnahme 10:13 (alter Stand: nur das alte Titelbild schrumpft). Der Stand von 10:35 (das neue Foto fliegt zurück) war am iPhone ein harter Schnitt (Aufnahmen 10:46 und 10:49); warum dort nicht einmal die Seiten überblendeten, ist nicht geklärt. Der echte Ablauf lässt sich im Test-WebKit nicht fahren: Die Galerie kommt dort nicht aus dem Speicher zurück.

**Weitere Befunde (Prüfwerkzeug `tools/pruefen/uebergang/flug.py`, Zeitlupe `zeitlupe.py <Basis> [pc] [scroll] [rate=0.12] [lokal kopf=archiv/…]`)**
- Er war nie ganz kaputt: Live läuft er hin und zurück. Auf Staging fehlte er, weil die Projekt-Links auf hugosophian.studio zeigten (zwei Domains); /singer und /model-2027 haben das auf Staging weiter.
- Schwachstelle 1, leerer Kasten (Titelbild lädt noch, `hs-hw` hielt das neue Bild an): auf Staging behoben.
- Schwachstelle 2: Kommt die Galerie nicht aus dem Speicher, fällt der Rückflug aus und sie startet mit dem Knall. Nicht angefasst. Wischt man am iPhone zurück (Geste), macht das iPhone seine eigene Animation, ohne Flug (Aufnahme 10:46).
- Schwachstelle 3, Doppelbild hin und zurück, Schwarz auf dem Rückweg: auf Staging behoben (unten).
- Schwachstelle 4, einmal gesehen (nur mit `lokal`): `.pg-hero-media` fehlte im Augenblick `pagereveal`, `vt-head.js` wirft dann einen Fehler und die Seite wird nur eingeblendet. Am veröffentlichten Staging 10 von 10 Läufen mit Flug. Härtung wäre `<link rel="expect" blocking="render" href="#…">` plus ID am Titelbild-Kasten (nicht gebaut; Safari-Unterstützung vorher prüfen).

**Gebaut (nur Staging):**
- Website-Head, `heroFirst`: liest `hs-flug` und legt das hereingeflogene Bild sofort als Hintergrund in `.pg-hero-media`. Stil: `.hs-hw::view-transition-new(hs-hero) { animation-play-state: running !important; }`.
- **Hin** (Website-Head, Block «Bildflug … Feinschliff», Selektor `.hs-hero-in`): Das Foto fliegt allein bis ans Ziel, das Titelbild blendet erst ab 0.88 s darüber; alte Seite aus in 0.6 s, neue ein ab 0.5 s. Passt zu WebKit (dort sieht man ohnehin nur das alte Bild bis zum Schluss).
- **Zurück** (`galerie.js` @075f967, Stichwort «RÜCKFLUG», Klasse `hs-vt-rueck`): Im `pagereveal` der Galerie (nach `vt-head.js`) gibt das Foto der Vorschau den Namen `hs-hero` ab; ein leerer Platzhalter (`<i>`, position fixed) bekommt ihn und liegt genau dort, wo der Ausschnitt des Titelbilds im ganzen Foto sitzt (gerechnet aus Kasten Handy 100vw × 125vw, sonst 33.6vw × 100vh, Foto 116 % hoch, 8 % nach oben). Das alte Titelbild fliegt 0.9 s dorthin und liegt deckungsgleich auf dem Foto; die Galerie (mit dem Foto) blendet ab 0.5 s in 0.4 s ein, die Projektseite bleibt bis 0.9 s stehen (kein Schwarz), dann blendet das gelandete Titelbild in 0.3 s aus. Auf den Probeseiten in WebKit und Chrome gleich; im echten Ablauf im Test-Chrome (Handy, Computer) ohne Doppelbild und ohne Schwarz. **Am iPhone noch nicht gesehen.**
- Im Website-Head stehen noch die vier Rückflug-Regeln von 10:35 (`.hs-vt-hero:not(.hs-hero-in)…`); die Regeln in `galerie.js` schlagen sie über längere Selektoren. Beim Aufräumen aus dem Head nehmen.
- **Sauberer wäre, alles in die Website-Skripte zu ziehen** (`vt-style.js` neue Zeiten, `vt-head.js` ohne `hs-hw`); offen, nach Hugos Okay.
- Bekannt, nicht angefasst: Das hinfliegende Foto ist so scharf wie das Bild der Vorschau in dem Augenblick; tippt man sehr früh, ist das noch die 500er.
- Fallstrick beim Prüfen: Mit `lokal` schaltet der Test-Browser den Zwischenspeicher ab.

## Foto-Wächter (seit 5.12., 08:34)

- Geplante Aufgabe «Foto-Wächter hugosophian.studio», jeden Montag 04:43 (Zürich), mit Push-Meldung. Sie ändert nichts, sie prüft und berichtet nur.
- Skript `tools/pruefen/waechter/fotos.py`: liest die Live-Seiten (Startseite, drei Galerien, 19 Projektseiten), fragt von jedem CMS-Foto die Versionen 500, 800, 1080, 1600 an der Asset-Adresse an und vergleicht mit `stand.json`. Alarm nur, wenn eine Version fehlt, die im Stand war. `fotos.py merken` schreibt den Stand neu, `fotos.py schutz` zeigt, welche Fotos auf keiner Seite als Asset stehen.
- Stand 5.12.: 220 CMS-Fotos; Version 500 bei 214, 800 bei 205, 1080 bei 201, 1600 bei 192. Sechs Fotos ohne kleine Version (vier Bilder der Startseite, `Club Celio BW`, eines auf /creator-projects/kids-kicks).
- **Schutz vor «Clean up» ist von aussen nicht belegbar:** 198 der 214 Fotos stehen in den veröffentlichten Seiten nirgends als Asset. Klären im Designer (Assets-Panel, Filter «unbenutzt»), braucht Hugos Chrome oder ein Bildschirmfoto. Bis dahin: nie «Clean up», nie Assets löschen.
- CMS statt Assets hilft nicht: An der CMS-Adresse gibt es keine kleinen Versionen (403).

## Gelernt: jsDelivr direkt nach dem Push

Wird `galerie.min.js` für einen neuen Commit zu früh bei jsDelivr angefragt, verkleinert jsDelivr `galerie.js` selbst und merkt sich das für diesen Commit dauerhaft (andere Prüfsumme; Purge hilft nicht). Darum: nach dem Push 75 s warten und zuerst githack anfragen; stimmt die Prüfsumme bei jsDelivr nicht, einen neuen Commit nehmen.

## Offen (Reihenfolge)

1. Hugo prüft Staging /creator am iPhone: Rückflug über den Zurück-Knopf (nicht die Wischgeste), Hinflug, Abstand Foto–Titel, Verlauf oben, Kante unten, Karte links unten antippen. Bleibt der Rückweg ein harter Schnitt: Mess-Anzeige für den Übergang bauen (läuft er an, wird er übersprungen, wie lange), statt weiter zu raten.
2. Mit seinem Okay live: Website-Head und alle drei Galerien auf @075f967 oder Nachfolger. Der Sprung direkt ins Projekt ist bis dahin live noch möglich.
3. Danach: Mess-Anzeige aus `galerie.js`; Übergangs-Zeiten und `hs-hw` in die Website-Skripte ziehen, Aufhebungen und alte Rückflug-Regeln im Head heraus.
4. Vorschlag an Hugo: Härtung gegen Schwachstelle 4; Gap von `lib-pv-panel` im Designer statt `pvNear` (nur wenn er es dort pflegen will).
5. Schutz der Assets im Designer prüfen.
6. `galerie.md`, `menue.md`, `technik.md`, `projektseiten.md` auf den Live-Stand nachführen.
7. Nicht untersucht: warum das Umsortieren ohne Ladepause läuft (Hugo 08:01); erstes Reinzoomen kurz nach dem Laden am iPhone.
