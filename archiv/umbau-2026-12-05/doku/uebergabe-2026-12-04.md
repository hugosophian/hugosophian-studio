# Übergabe für einen neuen Chat (Stand 4.12.2026, 11:15)

Dieses Dokument reicht, um in einem neuen Chat weiterzumachen. Zuerst lesen: dieses Dokument, dann `claude/technik.md` (Abschnitt «Arbeitsablauf» = Hugos Master Rules). Details zu heute: `claude/menue.md` (Menü-Schleier, Messung der Aufnahmen, Hugos Liste) und `claude/galerie.md` (Hinweis, Vorschau, Schärfe; dort steht bei «Staging» noch @a9c7ba2, richtig ist @38812b6 wie unten).

Es gelten die Projekt-Anweisungen (Abschnitte Sicherheit, Bauen, Zusammenarbeit). Wichtig daraus: neuer oder geänderter Code wird vorher kurz mit Hugo abgestimmt (was, wo, welche Seiten).

## 1. Was wo läuft

| Teil | Staging (hugo-portfolio-daa8a9.webflow.io) | Live (hugosophian.studio) |
|---|---|---|
| Menü (Website-Skript MenueWeich) | **1.14.0** – Unschärfe als Schleier nur über dem sichtbaren Teil, Abschnitt-Knöpfe auf /mechanic gehen wieder | 1.11.0 |
| Galerie (`galerie.min.js`) | **@38812b6caa107cda7566a0b9d474c79702551883**, I `sha384-YsBBJK2SDU9Ntdbra5mGysEDiRjJyHF5oVvGQUzkSpCF7WSzeq7uifz80BzSUXhr` (seit 10:48) | @3e98f8895973da30f818ae3666c31d1b3464d5e1, I `sha384-1WwUbS6aDcwqtwo+8WtAxCuEf2UfJvpbWpudgGJvnDYYKB7DhmPajf7uyILMFegD` |
| Homepage (`home.min.js`) | @747bdf7 (unverändert) | gleich |
| Projektseiten (`projekt.min.js`) | @6157e3e (unverändert) | gleich |
| Alchemist kurz | @ef714b2 (unverändert) | gleich |

**Live wurde heute nichts veröffentlicht.** Hugo hat noch kein «Live» gesagt. Seit 10:48 wurde nichts mehr an der Website oder am Repo geändert (Hugo 11:13: «Stop»). Das Repo steht auf 38812b6, nichts Ungespeichertes.

## 2. Heute gebaut (alles nur auf Staging)

1. **Menü-Zoom ruckartig** → Schleier statt Seiten-Unschärfe (MenueWeich 1.14.0). Hugo 09:50: «funktioniert hervorragend auch hinter den edges».
2. **Abschnitt-Knöpfe im Alchemist-Menü** (/mechanic) wieder gekoppelt (in 1.14.0).
3. **Galerie-Hinweis** schreibt sich mit der leichten Technik um (Baustein `hsSchrift`). Hugo 10:10: «Das ruckeln ist weg».
4. **Galerie-Vorschau**: Bild und «Galerie öffnen» stehen fest, Titel und Text scrollen zusammen unter dem Bild (Hugo 10:25), weiches Ausblenden oben und unten, Perlmutt-Scroll-Leiste (Baustein `hsLeiste`). Lesefeld am Handy 245 px (vorher 191). Die Vorschau holt die 1.5-fache Breite (Handy: 1600-px-Version, vorher 1080).
5. **Karten nach dem Zoomen** (im Test-Chrome gemessen, gleiche Anordnung, Zahl = Kantenschärfe):

| Zustand | Handy vorher | Handy neu | Computer vorher | Computer neu |
|---|---|---|---|---|
| Ruhe, 100 % | 8.32 | 8.32 | 5.83 | 5.83 |
| 101 % | 7.24 | 8.27 | 4.81 | 5.79 |
| 103 % | 6.85 | 7.99 | 4.72 | 5.63 |
| nach dem Zoomen zurück auf 100 % | 7.34 (bleibt so) | 8.32 (genau das Ruhebild) | 4.94 (bleibt so) | 5.83 (genau das Ruhebild) |

   In `galerie.js`: Das Ruhebild wird gemalt (`moving` / `rest` in `frame`); jede Zoomstufe ausser genau 100 % malt aus dem schärfsten geladenen Bild (`SRC_ROOM` 1.25, `SRC_MAX` 2.2 in `drawCard`); Tiefenunschärfe erst ab 4 % Zoom (`ZNEAR`). Einrasten auf 100 % nicht eingebaut (Hugo hat es am 25.11. abgewählt; als Option offen: `snapZone: 0.04`).

   **Das hat Hugos Eindruck am iPhone nicht gelöst** (siehe Abschnitt 3, Punkt C).

## 3. Hugos Rückmeldung von 10:57 (iPhone, Chrome, Staging @38812b6) – das will er als Nächstes

Dazu: Aufnahme 10:55 (Vorschau Kuota, Text wird gescrollt, 595 Bilder, alle angesehen) und zwei Bildschirmfotos von 10:56.

**A. Vorschau: «den Fade oben um die Hälfte reduzieren».**
Heute höchstens 1.2 Zeilen (`--pv-top` in `pvScroll`), neu 0.6. Noch nicht gebaut.

**B. Vorschau: «unten siehst du im Video, dass die Buchstaben in der Linie hängen bleiben».**
Befund aus der Aufnahme (Bilder 70, 200, 240): Am unteren Rand des Textfelds sieht man die Oberkanten der nächsten Zeile als gepunktete Linie, bzw. eine halb abgeschnittene, blasse Zeile. Ursache im Code: Der untere Verlauf wird kürzer, je näher das Textende kommt (`--pv-fade` = kleinerer Wert aus 2.2 Zeilen und Rest), und er ist erst im allerletzten Bildpunkt ganz weiss (`linear-gradient(to top, #fff, transparent)`). Abgeschnittene Buchstaben bleiben so sichtbar.
Vorschlag, noch nicht gebaut und noch nicht mit Hugo abgestimmt: Der Verlauf ist schon ein Stück vor dem Rand ganz weiss (letztes Drittel), behält seine Höhe, solange Text folgt, und blendet erst auf dem letzten Stück als Ganzes aus; das Textfeld bekommt unten so viel Luft, dass die letzte Zeile am Ende frei über dem Rand steht.

**C. «Die Bilder sind noch zu unscharf für meinen Geschmack. Du machst es jetzt so, dass beim Laden das Unscharfe ist und dann mit einer schärferen Version ersetzt wird. Der Unterschied ist zu stark und es sieht dadurch zu verschwommen aus.»**
Gemessen, Ursache noch offen:
- Messmethode: Karten auf schwarzem Grund, wie viele Gerätepixel der Übergang von Schwarz auf 80 % der Kartenhelligkeit braucht. 1 bis 3 = volle Dichte. 5 bis 9 = die Zeichenfläche wird wie in einfacher Dichte gezeigt und dreifach vergrössert.
- Hugos Bildschirmfoto 10:27 (Staging @a9c7ba2): 90 von 104 Kartenkanten sind 5 bis 9 Bildpunkte breit. Die Schrift daneben ist scharf.
- Hugos Bildschirmfoto 10:56 (Staging @38812b6): Die Kuota-Karte (810 × 542 Gerätepixel) hat rund 6 Bildpunkte breite Kanten, ihr Inhalt entspricht einem Bild von etwa 270 Bildpunkten Breite, auf 810 vergrössert. Also etwa ein Drittel der Auflösung.
- Hugos Aufnahme 09:04 (live @3e98f88, gleiches iPhone): 69 % der Kanten scharf, 21 % weich.
- Test-Chrome (Handy-Grösse, dreifache Dichte), Staging: 96 von 109 Kanten scharf. Dort ist der Fehler nicht zu sehen.
- Laut Code ist die Zeichenfläche `innerWidth × innerHeight × devicePixelRatio` gross (höchstens 3, Deckel 9 Megapixel). Das müsste am iPhone volle Dichte geben.
- **Vermutungen, nichts davon bestätigt:** (a) der Galerie-Bau seit @a9c7ba2 (Hinweis als eigene Zeichenfläche `hsSchrift`), (b) der Menü-Schleier von MenueWeich 1.14.0 (Element mit `backdrop-filter` neben dem body), (c) ein Zustand statt ein Bau (nach Zoomen oder nach der Vorschau).
- **Nächster Schritt:** nicht raten. Messanzeige `?messen` auf der Galerie-Seite, die am iPhone zeigt: Breite und Höhe der Zeichenfläche, ihre CSS-Grösse, `devicePixelRatio`, Zoom. Dann am iPhone gegeneinander testen: Staging mit altem Galerie-Bau, Staging mit altem Menü.
- Zweiter Teil von Hugos Satz, im Code bestätigt: Die Vorschau öffnet mit der Datei der Karte (800 px) und tauscht sie gegen die 1600er, sobald sie geladen ist (`openPreview` → `sharp`). Den Sprung findet Hugo zu stark. Er will von Anfang an ein schärferes Bild. Wege (noch nicht entschieden): die Vorschau-Datei schon beim Antippen bzw. vorab holen, oder die Karten am Handy mit der 1080er laden.

## 4. Offen, in dieser Reihenfolge

1. **Punkte A, B, C aus Abschnitt 3** (Galerie). C zuerst messen.
2. **Homepage: «Galerie öffnen» / «Werkstatt betreten» mit der leichten Schrift** (Hugo 09:21: «Probieren wir mal»; 09:06: alle Schriften, die sich so bewegen, vereinheitlichen). `hsSchrift` aus `src/gemeinsam/schrift.js` in den Home-Bau nehmen (`GEMEINSAM` in `tools/build.sh`), aktuell `goAnim: false`. Dabei die Home-Scroll-Leiste (`src/home/19-start.js`, `hp-sbar`) auf `hsLeiste` umstellen.
3. **Alchemist kurz: gerade Kanten bei den untersten Pflanzen**, erscheinen beim Scrollen in den Leistungen, Computer und Handy (Hugo 09:04 und 09:21: «Setze deren Ursprung einfach mal tiefer»). Noch nicht nachgestellt. Erst messen, dann bauen.
4. **Projektseite: Bilder tauchen beim Runterscrollen sichtbar auf**, soll so weich sein wie beim Hochscrollen (Hugo 09:14). Sehr sorgfältig, Testversion mit Zahlen auf dem Gerät (`?messen`).
5. **Homepage iPhone: erste Wellen nach dem Laden unscharf**, immer scharf? (Hugo 09:27). Aufnahme 9:26 ist noch nicht ausgewertet.
6. **Homepage Computer: das «C» von MECHANIC fehlt** nach der Rückkehr aus der Creator-Galerie (Hugo 09:29, Foto).
7. **Homepage Computer: Spaltenwechsel so weich wie am Anfang**, das Weisse blendet neuerdings ein. Hugos Idee: Treppen-System, das linke Bild mit dem weissen About liegt immer schon unter dem rechten und klappt nur noch zusammen (Hugo 09:39, Video). Neues Gestaltungsthema: volles Verfahren nach den Arbeitsregeln in `technik.md` (2 bis 3 Richtungen, stärkste wählen, Plan, Hugos Go).
8. **Schrift «Futura Pt» löschen** (seit 3.12. offen, Fonts-API gab Fehler 500). Löschen ist endgültig.
9. **«Live»** für Menü 1.14.0 und Galerie, sobald Hugo am iPhone zufrieden ist (siehe Abschnitt 6).
10. Später: Alchemist kurz auf `hsSchrift` umstellen (hat noch eigenen Code). Menü komplett überarbeiten (Hugos Plan, volles Verfahren).
11. Offene Frage an Hugo: Einrasten der Galerie auf 100 % innerhalb von 4 % (ja oder nein).

**Aufnahmen:** Ein neuer Chat hat die Dateien von heute nicht. Bitte neu anhängen: Aufnahme 10:55 und die zwei Bildschirmfotos von 10:56 (Galerie), zwei Pflanzen-Fotos (09:04), Aufnahme 9:13 (Projektseite), Aufnahme 9:26 (Welle), Foto MECHANI|CREATOR (09:29), Video IMG_0708.mov (Spaltenwechsel). Was aus den Aufnahmen 9:01 bis 9:13 schon gemessen ist, steht in `menue.md` (Menü, Pflanzen) und `galerie.md` (Galerie).

## 5. Regeln (gelten weiter, zusätzlich zu den Projekt-Anweisungen)

- Erst Staging, live nur nach Hugos «Live». Immer den Link mitgeben. Immer Computer und Handy, und sagen, für welches Gerät eine Änderung gilt.
- Sagen, was nicht geprüft ist. Nicht raten: erst messen, dann bauen. Passt etwas nach dem Bau nicht, sofort eine Messanzeige fürs Gerät bauen (`?messen`).
- Nur umsetzen, was Hugo schreibt, ausser es gibt einen besseren Weg (in einem Satz mit Grund nennen). Vor grösseren Änderungen den Weg kurz zusammenfassen. Einfachste Lösung zuerst. Kurz online nach Best Practices schauen, bevor gebaut wird.
- Ein Punkt nach dem anderen, nach jedem Punkt Meldung mit Staging-Link.
- Fragt Hugo «Verstehst du?», zuerst kurze nummerierte Liste.
- Antworten kurz (er schreibt vom Handy), Schweizer Schreibweise mit «ss».
- Pinch-Zoom der Seite bleibt gesperrt, kein Zurück-Wischen am Handy.
- Jede Aufnahme ganz auswerten (Bild für Bild).
- Projekt-Dokument einmal pro Arbeitsblock; vor einer Zeitangabe das Zeit-Werkzeug fragen.
- **Nie** in Webflow «Clean up unused styles» → Delete drücken. **Nie** Assets aufräumen oder löschen. Die letzte klassische Animation («leer») nicht löschen (Designer stürzt ab).
- `messen.js` lädt nur mit `?messen` und ist fest auf Commit `6c162e70329324f25015459eee64d4728af95d1d` gesetzt; kein Adress-Parameter darf anderen Code wählen.

## 6. Technik

**Repo:** `hugosophian/hugosophian-studio` (im neuen Chat mit Schreibrecht anhängen). Bau: `sh tools/build.sh` (home, galerie, alchemist-kurz, projekt; gibt die SRI-Werte aus; `src/gemeinsam/*.js` kommt vor die Bündel in `GEMEINSAM`). `menue-weich.min.js` von Hand: `npx --yes terser menue-weich.js -c -m -f ascii_only=true -o menue-weich.min.js` (Inline-Grenze in Webflow: 2000 Zeichen). Push: `git fetch -q origin main && git rebase -q origin/main && git -c push.negotiate=true push -q origin HEAD`. Commit-Nachrichten enden mit den Attributionszeilen der Sitzung.

**Nach jedem Push:** jede Datei auf jsDelivr und githack gegen ihren SRI-Wert prüfen, erst dann einen Lader umstellen. Liefert jsDelivr eine eigene verkleinerte Kopie, neuen Commit machen.

**Lader:** Galerie im Seiten-Footer von /creator, /singer, /model-2027 (gleicher Text, `V` = Commit, `I` = SRI, darüber der Verlauf als Kommentar). Homepage im Seiten-Head. Projektseiten im Website-Head (`PV` / `PI`).

**Galerie, wo was im Code steht (`galerie.js`):** Vorschau-Verläufe: CSS `.gx-pv-scroll::before / ::after`, Höhen in `pvScroll` (`--pv-top`, `--pv-fade`). Vorschau öffnen: `openPreview` (Bild = `sharp(sl)`, Anfrage `sharp(sl, b.width * DPR * 1.5)`). Zeichenfläche: `sizeCanvas` (`DPR`), Kartenbilder: `bitmap`, Malen: `drawCard`. Welche Datei die Karten laden: Website-Head, Block «GALERIE-KARTEN» (`pgLib`: am Handy 0.46 × Bildschirmbreite × 1.3 × Dichte, das ergibt die 800er).

**Webflow:** Site `6992403e102cfd81a327e8b1`, Live-Domain-ID `6998567c1af6a22822bc9e0d`. Seiten: Home `6992403e102cfd81a327e8b8`, /mechanic `69d6349aa323fd5f7f8681db`, /creator `6b0021e720b18add26993f64`, /singer `6b003314785238e6741f032d`, /model-2027 `6b003314f743303c2cb68004`, /alchemist `6b093645ca36de6a16dd548b`, /alchemist-kurz `6b08b499bda4e369288ac751`.
- Staging veröffentlichen: `publish_site` mit `publishToWebflowSubdomain: true, customDomains: []`. Live: `publishToWebflowSubdomain: false, customDomains: ["6998567c1af6a22822bc9e0d"]`. Ein Publish pro Minute, danach 45 bis 70 s warten.
- Website-Skripte, Reihenfolge zählt. Head: seitenuebergaenge 1.2.0, seitenuebergaengestil 1.4.0, startseitevorladen 1.0.0. Footer: zurueckposition 1.0.0, menueweich (Staging 1.14.0 / live 1.11.0), auditfixes 1.4.0, hochformatstil 1.0.0, hochformat 1.0.0, werkstattmenue 1.0.0, leuchtring 1.1.0, menuetipp 1.1.0, galeriemenue 1.7.0, magnetknopf 1.3.0. `add_site_script` schiebt ein Skript ans Ende: danach die Reihenfolge mit `set_site_scripts` wiederherstellen.
- Löschen von Schriften, Assets, registrierten Skripten und Komponenten ist endgültig.

**Wenn Hugo «Live» sagt:** Ein Live-Publish nimmt alles mit, was auf Staging steht, also Menü 1.14.0 und Galerie zusammen. Vorher prüfen, dass sonst nichts Ungewolltes ansteht. Danach auf hugosophian.studio nachmessen und den Rückweg nennen (Galerie: V und I auf @3e98f88 zurück, Menü: menueweich 1.11.0).

**Prüfwerkzeuge:** im Repo unter `tools/pruefen/` (Playwright mit `/usr/bin/google-chrome`, `--use-gl=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist`; Handy 393×729 @3, Computer 1440×900 @2). `galerie/zoomfest.py [pc|handy] [staging]` misst die Schärfe je Zoomstufe bei fester Anordnung, `galerie/vorschau3.py` und `vorschau_st.py` prüfen die Vorschau, `menu/schleier.py` den Menü-Schleier. Bildzeiten sind im Test-Chrome zu unruhig für einen Beweis: dafür `?messen` auf Hugos iPhone. Die Kantenmessung aus Abschnitt 3 C liegt nicht im Repo (kurzes Skript: Zeilen eines Bildschirmfotos durchgehen, Übergänge von Schwarz auf eine helle Fläche suchen, Bildpunkte bis 80 % zählen).

## 7. Startsatz für den neuen Chat

«Lies `claude/uebergabe-2026-12-04.md` und `claude/technik.md`. Mach bei Abschnitt 3 und 4 weiter, Punkt für Punkt, zuerst auf Staging. Punkt C zuerst messen, nicht raten.»
