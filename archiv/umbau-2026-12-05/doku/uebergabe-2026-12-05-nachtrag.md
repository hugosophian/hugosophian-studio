# Nachtrag zur Übergabe 5.12.2026, Stand 15:20 – gilt vor `uebergabe-2026-12-05.md` (Stand 11:12)

Beim nächsten Arbeitsblock in die Übergabe einarbeiten und dieses Dokument löschen (Löschen nur mit Hugos Okay).

## Was wo läuft (ändert die Tabelle der Übergabe)

**Seit 5.12., 15:16 sind Live und Staging gleich** (Hugo 15:09: «mach stagging live und ich mache den Umbau in einem anderen Chat»).

| Teil | Live und Staging (seit 15:16) | Davor live (5.12., 08:17 bis 15:16) |
|---|---|---|
| Galerie, /creator, /singer, /model-2027 | **V `88efa48ae076171ac4c3de0c2d93e4e1dde6d28d`, I `sha384-AsJJvpp8zVcLsrJNv47SN05fFVOm7Hw8PqbBf4mZF8HLF0whBRaJqLaa5ykBoFRd`**, Footer `archiv/galerie-footer-2026-12-05-flug-auf-galerie.html` | V `d467618c9a2673cbd0e30a2b620e935ac98e8bc6`, Footer `archiv/galerie-footer-2026-12-05-mini500.html` |
| Website-Head | `archiv/website-head-2026-12-05-uebergang.html` | `archiv/website-head-2026-12-05-mini500.html` |
| Website-Skripte (14 angewendet) | Seitenuebergaenge 1.2.0, SeitenuebergaengeStil 1.4.0, StartseiteVorladen 1.0.0, **SeitenuebergaengeZurueck 2.1.0** (`vt-zurueck.js`, Repo @da05b9d), Footer-Skripte unverändert (MenueWeich 1.16.0) | ohne SeitenuebergaengeZurueck |

**Live-Gang 15:16, Ablauf:** Mess-Anzeige `UebergangMessenStaging` vom Site genommen (bleibt registriert, 2.0.0) → Footer aller drei Galerien auf @88efa48 → zuerst nur webflow.io veröffentlicht und geprüft (/model-2027 Handy, /singer Computer) → live und webflow.io veröffentlicht. Nachgemessen live im Test-Chrome: /creator Handy und Computer, /model-2027 Handy (Flug hin und zurück, Bild beim Seitenwechsel ruhig, Endstand sauber, keine Fehler); Startseite, /mechanic, /alchemist, /alchemist-kurz, /singer, zwei Projektseiten laden ohne Fehler; HTML live gleich den Archiv-Dateien.
**Nicht bestätigt:** Hugo hat keinen iPhone-Test des neuen Flugs (Stand 14:26) gemeldet, bevor er live verlangte. Er prüft live am iPhone (Safari und Chrome).

**Rückweg live:** Footer von /creator, /singer, /model-2027 auf `archiv/galerie-footer-2026-12-05-mini500.html`, Website-Head auf `archiv/website-head-2026-12-05-mini500.html`, `remove_site_script` `seitenuebergaengezurueck`, dann live veröffentlichen.
**Mess-Anzeige wieder einschalten (nur Staging):** `add_site_script` `uebergangmessenstaging` 2.0.0 (header), nur auf webflow.io veröffentlichen; solange sie angewendet ist, nicht live veröffentlichen.

**Grenze:** Webflow lässt 15 angewendete Website-Skripte zu; der Site hat jetzt 14. Registriert, aber nirgends angewendet: `UebergangHaltenStaging 1.0.0` (ID `ueberganghaltenstaging`); löschen nur mit Hugos Okay.

## Regel von Hugo (11:36, auch im Projektgedächtnis)

In jeden ersten Build gehört eine Mess-Anzeige, die im Staging-Link mitläuft, damit seine Aufnahme gleich die Daten zeigt. Beim Live-Gang kommt sie heraus. Nur für Staging.

**Mess-Anzeige (seit 14:26, 2.0.0):** einmal `?flugmessen` an eine Staging-Adresse hängen. Merker `sessionStorage hs-mess`, gilt für den Tab. Oben stehen die letzten sechs Zeilen:
- `FLUG hin 14:26:45 923 ms, Bilder 55, längster 17 ab 422` und `FLUG zurück …`: Flug auf der Galerie-Seite, Dauer, gemalte Bilder, längster Abstand zwischen zwei Bildern in ms und sein Beginn nach dem Start. Gezählt im Haupt-Faden; der Flug selbst läuft daneben, die Aufnahme entscheidet.
- `PRO 14:26:45 warten 248 lief 423 ms, Bilder 17, längster 108 ab 160 | K38 F45`: Wechsel zur Projektseite; `warten` = ms von der Landung bis zum ersten Bild der Projektseite (so lange stand das Bild allein); `lief` = Dauer des Überblendens samt Warten aufs Bild; K = Kacheln, F = geladene Fotos.
- `GAL … S lief …`: Wechsel zur Galerie, `S` = aus dem Speicher des Browsers; `kein Übergang`, `ÜBERSPRUNGEN` wie bisher.
Die Zeilen bis 13:21 (Fassung 1.2.0) hatten `H1/H0` für den Versuch «Halten»; der ist heraus.

## Browser in Hugos Aufnahmen erkennen

Leiste als Pille unten («… webflow.io», bei privatem Tab «— Private») = **Safari**. Adresszeile oben und Symbolleiste unten (← → + Tabs ···) = **Chrome**. Die Aufnahme 12:01 war Safari; ich hatte sie Hugo um 12:24 fälschlich als Chrome gemeldet (um 13:13 berichtigt).

## Messungen am iPhone

Kuota (38 Kacheln):

| Aufnahme | Browser | Flug | Bilder | längster Hänger |
|---|---|---|---|---|
| 12:49 | Safari (privater Tab) | hin, H1 (Collage wartet) | 39 und 44 | 320 und 278 ms (ab 267 und 217 ms) |
| 12:49 | Safari | hin, H0 (wie bisher) | 4 | 959 ms (ab 223 ms) |
| 12:49 | Safari | zurück | 68 bis 71 | 73 bis 114 ms |
| 12:50 | Chrome | hin, H1 | 72 | 31 ms |
| 12:50 | Chrome | hin, H0 | 65 und 67 | 87 und 62 ms |
| 12:50 | Chrome | zurück | 72 bis 74 | 17 bis 35 ms |
| 13:21 | Chrome | hin, H1 (zweimal) | 72 | 23 und 27 ms |
| 13:21 | Chrome | zurück | 72 | 43 ms |

Trash Art Book (20 Kacheln), Aufnahme 13:19, Safari (privater Tab): hin H0 44 Bilder / 304 ms (ab −2 ms, also gleich beim Start), hin H1 60 Bilder / 209 ms (ab −2 ms), zurück 70 bis 72 Bilder / 46 bis 81 ms. Chrome 13:21, Projekt mit 9 Kacheln, hin H0: 72 Bilder / 25 ms.

Aufnahme 12:01 (Safari, ohne Versuch): Kuota 16 Bilder / 727 ms, Trash Art Book 47 / 320 ms, Koga (14, erster Flug) 36 / 478 ms, Celio (6) 71 / 137 ms.

**Befund (Stand 13:36):**
- Das Ruckeln des Hinflugs ist ein Safari-Thema; Chrome am iPhone läuft auch ohne Halten flüssig. Warum der Unterschied, ist offen (der Safari-Tab war privat; ein Lauf im normalen Tab fehlt).
- **Halten allein reicht nicht:** Es bleibt in Safari ein Hänger von 0.2 bis 0.3 s, bei Trash Art Book gleich beim Start, bei Kuota 220 bis 270 ms danach. Der am 13:13 vorgeschlagene Schritt «Warten fest in den Website-Head» ist damit überholt.
- Hugo 13:23: Rückflug in Safari «läuft hervorragend», Hinflug in Safari «laggt immer noch brutal», in Chrome alles flüssig bis auf das Blinken, und die Übergänge «fliessen noch nicht optisch ineinander».
- Gesehen in Chrome 13:21, Rückflug: Start mit dem Blinken; das Bild steht wegen der Kurve `cubic-bezier(.7,0,.2,1)` rund 0.35 s fast still und schrumpft dann schnell; der Text der Projektseite bleibt bis zum Schluss stehen, die Galerie blendet rund 0.4 s darüber ein (Doppelbild). Der Hinflug in Chrome sieht in den Einzelbildern sauber aus (kein Sprung bei der Landung).

## Rückflug, Blinken in Chrome am iPhone

- **Blinken beim Start (Hugo 12:51):** Die ganze Projektseite steht beim Start des Rückflugs ein bis zwei Bilder lang 360 Video-Pixel (rund 120 CSS-Pixel, etwa Statusleiste plus Adresszeile) zu hoch. Aufnahme 12:50: vier von vier Rückflügen. In Safari nie. In den Aufnahmen 10:13 und 11:31 (Chrome, Stand vor @cdc67a3, ohne `vt-zurueck.js`) auch nicht. Werkzeug: `tools/pruefen/galerie/video_versatz.py <Aufnahme>`.
- **`vt-zurueck.js` 1.2.0 hat es nicht behoben:** Aufnahme 13:21, zwei von zwei Rückflügen (bei 3.80 und 21.07 s), gleicher Versatz. Die Vermutung «Umbau des Titelbilds im `pageswap`» war falsch. Ursache weiter unbekannt; hier nicht nachstellbar. Verdächtig bleibt, was mit @cdc67a3 (11:54) dazukam: das benannte Bild ist grösser als sein Kasten und ragt über den oberen Bildrand hinaus; `clip-path`-Bewegung an `::view-transition-image-pair(hs-hero)`.
- 1.2.0 selbst (Umbau im Voraus, Container-Einheiten) ist im Test-Chrome und Test-WebKit geprüft (`tools/pruefen/uebergang/umbau.py`, `wk_umbau.py`): Bild 855×570 im Kasten 393×491 (Kuota), 393×837 (Celio); Grossansicht öffnet; Rückflug in Zeitlupe sauber.
- Galerie-Seite bis @94c00c4: `galerie.js` «RÜCKFLUG», Platzhalter über dem ganzen Foto der Vorschau, `--rt`/`--rx`, `@keyframes hsvc`. Seit @88efa48 (14:26) entfernt; dieser Abschnitt beschreibt nur noch den alten Entwurf.

## Gebaut 13:45 bis 14:26 (Hugo: «Let's go»), live seit 15:16: «Der Flug läuft immer auf der Galerie-Seite»

**Warum:** Der Entwurf bis 13:10 liess das Bild im Seitenübergang zwischen zwei Seiten fliegen, also genau dann, wenn die Projektseite lädt. Dazu malt WebKit dabei das Bild der neuen Seite nicht (Befund 10:55). Fünf Runden Flicken an diesem Entwurf.

**Wie es jetzt läuft**
1. **Hin** (`galerie.js`, Block «BILDFLUG», `flugHin`): Tipp auf «Galerie öffnen» → das Foto wird für einen eigenen Kasten ausgepackt (`decode`), dann fliegt der Kasten `.gx-flug` 0.9 s an den Platz des Titelbilds, darunter blendet `.gx-flug-weiss` in 0.45 s auf Weiss (über allem, auch über dem Menü-Knopf). Nur `transform` und `opacity`, als Web Animation mit 31 Stützpunkten (`flugKeys`): Der Kasten streckt sich ungleich, das Foto darin gleicht es aus und bleibt unverzerrt. Das Foto liegt in seiner Endgrösse im Kasten und ist am Anfang verkleinert (scharf bis zur Landung). Bei der Landung: Stand fest in den Stil, `window.hsVT = { to, type: 'bild' }`, `sessionStorage hs-flug` = { to, von, u, r, t }, `location.href`.
2. **Projektseite** (`vt-zurueck.js` 2.1.0, im Head): liest `hs-flug`; passt es, bekommt `<html>` die Klassen `hs-hero-in` (Titelbild steht sofort, Stil in `vt-head.js`) und `hs-bw`, und der Rückweg wird als `{ to: von, type: 'bild', back: true }` angemeldet. `heroFirst` im Website-Head legt das hereingeflogene Bild wie bisher als Hintergrund in den Kasten.
3. **Seitenwechsel, Art «bild»** (Stil in `vt-zurueck.js`): Die neue Seite steht sofort ganz da (`animation: none`), die alte liegt darüber (`z-index: 1`) und blendet in 0.3 s aus. `hs-bw` hält die alte Seite an, bis das Bild auf der neuen ausgepackt ist und zwei Bilder gemalt sind (höchstens 700 ms).
4. **Zurück** (`flugZurueck`, bei `pageshow` mit `persisted`): Die Galerie kommt aus dem Speicher so, wie sie verlassen wurde, und das Bild fliegt denselben Weg heim (Kurve gleich, Weiss blendet ab 250 ms über 550 ms aus). Der Flug startet gleichzeitig mit dem Überblenden. Kommt die Galerie nicht aus dem Speicher, startet sie neu; der Wechsel blendet dann 0.3 s über (vorher harter Schnitt).
5. **Ohne Flug** (Bewegung reduzieren, Foto fliegt noch in die Vorschau, andere Adresse): Die Seite wechselt sofort, mit dem kurzen Überblenden.
6. Nach der Landung bringt ein Tipp auf die weisse Fläche das Bild zurück in die Vorschau (falls die Projektseite nicht kommt). Solange das Bild fliegt oder gelandet ist, schliesst die Vorschau nicht.

**Stellwerte** (`galerie.js`, `CONFIG`): `flugMs` 900, `flugWeiss` 450, `flugAuf` [250, 550], `flugHero` (Kasten des Titelbilds als CSS-Längen: Handy `100vw × 125vw`, sonst `33.6vw × 100vh`), `flugZoom` 1.16. In `vt-zurueck.js`: `ZEIT` (.3s ease), `WARTEN` (700). Die Masse des Titelbilds stehen auch im Website-Head bei `pgWarm` und im Designer an `pg-hero-media` / `pg-hero-img`; ändert Hugo sie dort, hier nachziehen.

**Entfallen:** in `galerie.js` der alte «RÜCKFLUG» (Platzhalter, `clip-path`, `hs-voll`, Regeln `.hs-vt-rueck…`); `vt-zurueck.js` 1.x (Umbau des Titelbilds); der Versuch «Halten». Noch da, aber ohne Wirkung für diesen Weg: im Website-Head die Blöcke «Bildflug … Feinschliff» und `hs-hw` (beim Aufräumen heraus), in `vt-head.js` die Art `hero` (seit 15:16 meldet sie keine Seite mehr an).

**Geprüft** (`tools/pruefen/uebergang/bildflug.py`, am veröffentlichten Staging, Test-Chrome Handy 393×729 und Computer 1440×900, Test-WebKit Handy):
- Platz des Titelbilds: an zehn Fenstergrössen gemessen (`hero_ort.py`), Formel stimmt auf 0.01 px.
- Deckung gelandetes Bild gegen Titelbild der Projektseite: mittlere Abweichung 0.98 von 255 (Handy), 0.35 (Computer), 0.75 (WebKit); Hochformat (Celio) 2.64, Model-Seite 0.94. Nur feine Kanten vom Umrechnen.
- Bild beim Seitenwechsel: mittlere Abweichung je Bild höchstens 1.8 (mit 2.0.0 bis 59: das Bild wurde heller; behoben mit 2.1.0, siehe Lehren).
- Rückflug im Test-Chrome aus dem Speicher: läuft, Endstand sauber (Kasten weg, Foto der Vorschau da). Zweite Runde, Escape und zweiter Tipp im Flug, früher Tipp, Schliessen der Vorschau: in Ordnung (`bildflug_rauch.py`). «Bewegung reduzieren»: kein Flug, kein Überblenden.
- Probe (`probe_live.py`): Eine Animation der neuen Seite läuft in WebKit und Chrome schon während des Überblendens sichtbar mit.
- Test-Chrome, Echtzeit: `warten` 240 bis 540 ms, Überblenden samt Warten 420 bis 520 ms.

**Nicht geprüft / nur Hugos iPhone zeigt es:** ob der Hinflug in Safari jetzt ruhig läuft; wie lang `warten` dort ist; der Rückflug aus dem Speicher in Safari und Chrome am iPhone (im Test-WebKit kommt die Galerie nie aus dem Speicher); ob das Blinken in Chrome weg ist; wie Safaris Leisten auf die weisse Fläche reagieren; Wischgeste zurück.

**Barba.js (Hugo 13:24):** Entscheid vom 20.11. (`technik.md`): Seitenübergänge des Browsers, weil mit Barba jedes Skript (Menü am `<html>`, Startseite, Galerien, Alchemist, /mechanic, Webflow-eigene Teile) bei jedem Wechsel neu starten und aufräumen müsste. Das gilt weiter. Zu optimistisch war die Annahme, der Seitenübergang des Browsers fliege am iPhone gleich gut. Der neue Flug holt den Kern von Barba (Bewegung auf einer ruhenden Seite) ohne Umbau. Reicht er nicht: Barba nur für Galerie ↔ Projekt, als eigenes Vorhaben.

## Frage von Hugo 12:18: «Wieso benutzt du nicht mehr das Repo?»

Aller Code liegt weiter im Repo. Die grossen Dateien (`galerie.js`, `projekt.js`, `home.js`) lädt die Seite von dort. Die kleinen `vt-…`-Skripte müssen im Head vor dem ersten Bild laufen; darum liegen sie als Website-Skripte in Webflow (höchstens 2000 Zeichen, höchstens 15 Stück), ihre Quelle mit Kommentaren im Repo. Der Website-Head liegt in Webflow, jede Fassung im Repo unter `archiv/`.

## Gelernt

- **Erfahrung, von Hugo um 13:42 zum Abspeichern bestimmt (beim Einarbeiten nach `technik.md`, «Lehren» und «Was nicht geht»; steht auch im Projektgedächtnis):** Ein Bild im Seitenübergang zwischen zwei Seiten fliegen zu lassen, ruckelt in Safari am iPhone, weil es genau dann fliegt, wenn die neue Seite lädt. Die Arbeit der neuen Seite zurückzuhalten, reicht allein nicht. Bewegung gehört auf eine Seite, die gerade nichts zu tun hat. Zum Vorgehen: Hilft eine Korrektur nach zwei Runden nicht, nicht weiter flicken, sondern den Entwurf hinterfragen, das offen sagen und den üblichen Weg für den Effekt (hier Barba.js) offen abwägen.
- **Überblenden zweier Seiten, die dasselbe Bild zeigen:** Eine eigene `animation`-Regel an `::view-transition-old/new` schaltet die Misch-Art des Browsers ab; blenden dann beide gegeneinander, scheint der Grund durch und das Bild wird heller. Richtig: neue Seite sofort voll, alte darüber ausblenden. Und: Die neue Seite hat ein Bild aus dem Speicher in den ersten Bildern noch nicht ausgepackt; die alte Seite muss so lange stehen bleiben (`animation-play-state: paused`).
- Im Test-Chrome warten `page.screenshot` und `page.evaluate`, solange ein Seitenwechsel läuft; Bildschirmfotos dann über CDP (`Page.captureScreenshot`, liefert Dichte 1).
- jsDelivr: nach dem Push 150 s warten, zuerst `raw.githubusercontent.com` und githack anfragen; bei falscher Prüfsumme Folge-Commit.
- Prüfwerkzeuge `flug.py` und `zeitlupe.py`: `skript=a.min.js,b.min.js`, `ohne=teil`, Argument mit `?`; `wk_flug.py` (Hinflug in WebKit), `spur.py`/`spur_lesen.py` (Haupt-Faden im Flug, Chrome).
- WebKit für Tests: `python3 -m playwright install webkit`. Die Galerie kommt dort beim Zurück nicht aus dem Speicher; der echte Rückflug lässt sich nur auf Probeseiten prüfen (`/home/claude/bau/wk_umbau.py`, `wk_voll.py`), der Hinflug geht.
- `git add` mit einer gelöschten Datei in der Liste bricht ganz ab; danach `git status` prüfen.
- Aufnahmen auswerten: Mess-Streifen mit `ffmpeg … crop=1180:330:0:120` (Safari) bzw. `…:0:290` (Chrome) ausschneiden; Flüge mit `fps=20…30` und `tile` als Bildreihe.

## Offen

1. Hugo prüft live am iPhone, Safari und Chrome: https://hugosophian.studio/creator (Projekt öffnen, zurück; zwei Projekte). Stört etwas: Aufnahme, dann Mess-Anzeige auf Staging einschalten (oben) oder Rückweg.
2. Umbau auf nahtlose Seitenwechsel: läuft laut Hugo in einem anderen Chat weiter; Stand und Bauplan in `umbau-nahtlos.md`.
3. Aufräumen (nach dem iPhone-Test): Website-Head (alte Bildflug-Regeln, `hs-hw`), alte Mess-Anzeige der Galerie (`?messen`) aus `galerie.js`, registrierte, nicht angewendete Skripte `UebergangHaltenStaging` und `UebergangMessenStaging` (löschen nur mit Hugos Okay), `galerie.md`/`technik.md`/`projektseiten.md`/`menue.md` nachführen, diesen Nachtrag in die Übergabe einarbeiten.
4. Beobachtung: /singer zeigt am Handy im ersten Fenster fast nur Schwarz (2 Projekte, weit auseinander), live wie Staging; Hugo gefragt 14:55, keine Antwort.
