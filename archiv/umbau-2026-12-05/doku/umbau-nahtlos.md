# Umbau: ganze Website auf Barba.js, optisch unverändert – Bauplan, Stand 5.12.2026, 15:40

Arbeitsdokument für die Dauer des Umbaus. Am Ende geht das Bleibende nach `technik.md`, dieses Dokument fällt weg.

## Auftrag

Hugo 5.12., 14:33 bis 14:42 (erster Chat): «Lass es einmal richtig umbauen.» / «… um die Erfahrung smooth und seamless zu gestalten …» / «einmal alles mit Barba, dass jeder Wechsel smooth abläuft, und dann schauen wir, was es zum Verfeinern gibt und welche Transitions ich möchte». Bedingung: «Bleibt optisch denn alles wie bis jetzt?»

Hugo 5.12., 15:23 (dieser Chat, massgebend):
- Umfang: alle 28 Seiten und jeder Wechsel, Handy und Computer. **Barba.js ist gesetzt.** Vorlage ist der heutige Staging-Stand (= Live seit 15:16).
- Nicht in dieser Runde: neue Übergänge und Feineinstellungen.
- Fertig heisst: Liste «Bestanden» auf jeder Seite, mit Vorher-Nachher-Bildern; jeder Wechsel gemessen flüssig (Schwelle unten); alles weg, was der Umbau überflüssig macht (Code, Skripte, Stile, Merker, alte Mess-Anzeigen), Projekt-Doku höchstens 8 Dateien; nach dem Aufräumen alles noch einmal geprüft.
- Aufräumen: nur nachweislich Unnötiges; alles bleibt gesichert und zurückholbar; endgültig löschen erst nach seinem Schlusstest. Keine Assets, kein «Clean up» in Webflow.
- Ablauf: **ein einziges Go** zum Plan und zu dem, was im Designer angelegt wird. Danach in einem Zug, ohne Zwischentests von Hugo. Geht etwas nicht sauber: nicht flicken, nicht anhalten, mit Messung notieren und am Schluss vorlegen. Stopp nur, wenn ohne seinen Entscheid nichts weitergeht.
- Schluss: ganze Website auf Staging, aufgeräumt, mit Mess-Anzeige und Prüfliste für einen Durchgang am iPhone (Safari und Chrome). Dann «Live».

## Stand 15:40

Plan liegt bei Hugo, **Go steht aus. An Website, Webflow und Repo ist nichts geändert.** Gelesen und am echten Stand geprüft (unten), zwei Proben gemacht.

## Übergaben am echten Stand geprüft (5.12., 15:25 bis 15:40)

- Webflow: 14 angewendete Website-Skripte, Namen und Versionen wie im Nachtrag. Registriert und nicht angewendet: UebergangHaltenStaging, UebergangMessenStaging; SwipeDesktop hängt an /mechanic (Seiten-Skript).
- Zuletzt veröffentlicht 5.12., 15:15:37; seither nichts geändert (lastUpdated = lastPublished). Staging und Live liefern auf allen 29 Adressen dasselbe HTML (Unterschied 14 Zeichen: der Domain-Name).
- 46 Seiten in Webflow: 28 veröffentlichte plus 404, 4 Entwürfe, 13 CMS-Vorlagen. 6 Gerüste wie unten.
- Repo `main` @5728861, Zweig `vorher-2026-12-05` @72ea368 vorhanden.
- Galerie-Lader V @88efa48, Startseite @747bdf7, Projektseiten PV @6157e3e, Alchemist kurz @ef714b2: stimmen mit dem veröffentlichten HTML.
- **Nicht stimmig im alten Bauplan:** «alchemist-kurz.js überschreibt requestAnimationFrame» gilt nur für einen Augenblick (`frameOnce`, stellt sofort zurück). Dafür nutzt die Seite `history.pushState({ak:1})` als Sperre gegen das Zurück-Wischen: Das muss mit Barbas Verlauf zusammengeführt werden.

## Was heute da ist

| Gerüst | Seiten | direkt in `<body>` (veröffentlicht) | Body-Klasse |
|---|---|---|---|
| Startseite | / | `section.hp`, `div.menu-toggle-wrap`, `nav.menu-panel` | `body` |
| Galerie | /creator, /singer, /model-2027 | `section.lib` | – |
| Alchemist Auswahl | /alchemist | `section.al` | – |
| Alchemist kurz | /alchemist-kurz | `section.ak` | – |
| Werkstatt | /mechanic | `h1.sr-only`, 5 Abschnitte, `div.menu-toggle-wrap`, `nav.menu-panel` | `body-alchemist` |
| Projektseite | 21 Seiten | `h1.sr-only`, `section.pg-section`, `section.ps-section` | `body-project-images` (macht den Body zu Flex) |
| 404 | /404 | `div.utility-page-wrap` | – |

Im Designer liegen auf Projektseiten zusätzlich versteckte alte Elemente direkt im Body (`about-project`, Bilder `project image`); sie werden nicht veröffentlicht und bleiben, wo sie sind (Schutz der Assets).

Code je Seite (veröffentlicht): Website-Head (4 Stile, 4 Skripte, davon eines mit 16 537 Zeichen: Foto-Logik), Website-Footer (3 Stile, 3 Skripte: Menü bauen, Menü, Menü-Knopf). Seiten-Code: Startseite Head (1 Stil, 3 Skripte), Galerien Head (5 Stile, 2 Skripte) und Footer (Lader), /alchemist Head und Footer, /alchemist-kurz Head und Footer, /mechanic Head (5 Stile, 5 Skripte) und Footer (Swiper 8, Vorher-Nachher-Slider, 4 Skripte, das grösste 24 854 Zeichen), Projektseiten Footer (Schliessen-Knopf, 2 Fassungen).

Weitere Befunde:
- Menü: Auf Seiten ohne Menü aus dem Designer baut der Website-Footer eines. Menü und Knopf werden an `<html>` gehängt (neben den Body), der Schleier (`.mw-veil`) auch. Sie liegen damit ausserhalb jedes Containers und müssen bei jedem Wechsel selbst ersetzt werden.
- `webflow.js` enthält nur Grundteile (brand, edit, focus, links, scroll, touch): kein Slider, keine Tabs, keine Interaktionen. Neu starten muss man davon nichts Sichtbares.
- CMS-Links (Projekte, «More Projects», Startseite) sind absolute Adressen auf hugosophian.studio. Auf Staging zeigen sie auf Live; der Unterbau muss sie als eigene Seite behandeln.
- Heutige Wechsel hängen an Seiten-Neuladen und am Speicher des Browsers: `pageshow`/`persisted` (Rückflug, Fernseher wieder an), `sessionStorage` (`hp-return`, `hp-backin`, `hs-flug`, `ak-fly`, `ak-seen`, `al-in`, `hs-vt`, `hs-pos:*`), `window.hsVT`. Das wird Zustand im Unterbau.

## Proben (5.12., ohne Eingriff an der Website)

1. **Hülle ändert nichts** (`/home/claude/bau/probe_huelle.py`): Jede der 29 Seiten wie veröffentlicht und mit einem umschliessenden Element (`display: contents`) um alle Designer-Elemente im Body geladen, mit dem heutigen Code, Handy 393×729 und Computer 1440×900. Verglichen: Lage und Grösse aller Elemente, Seitenhöhe. Ergebnis: 28 Seiten 0 Abweichungen, keine Fehler. /alchemist-kurz weicht in 2 bis 14 Elementen ab, aber genauso zwischen zwei unveränderten Läufen (laufende Szene). Folge: Der Designer-Schritt ist für sich allein gefahrlos, auch mit dem alten Code.
2. **Mechanik** (`/home/claude/bau/probe2/`): Barba 2.10.3 mit Seitenübergang innerhalb eines Dokuments (`document.startViewTransition`), Hülle `display: contents`, Anfrage-Haken, behaltene Seite. Test-Chrome und Test-WebKit 26.6 gleich: Wechsel hin, zurück, vor; Titel und Adresse stimmen; immer genau ein Container; die behaltene Seite kommt beim Zurück mit ihrem Zustand wieder.

Gelernt an Barba 2.10.3 (Quelltext gelesen, MIT-Lizenz, Fassung vom 12.8.2024, 31.8 kB):
- Barba liest die neue Seite mit `innerHTML` in ein Element des laufenden Dokuments. Bilder darin beginnen sofort zu laden. Darum der Anfrage-Haken (`barba.request` umhüllen): Bild-Adressen werden vorher angehalten, die Foto-Logik gibt sie frei.
- Ablauf ohne `sync`: before → beforeLeave → leave (gleichzeitig wird die Seite geholt) → Container einfügen (`nextAdded`) → beforeEnter → enter → afterEnter → alter Container weg → after. Der neue Container kommt an die Stelle des alten.
- Eine behaltene Seite setzt man in `nextAdded` ein (in `before` überschreibt Barba sie wieder).
- Fehler im Wechsel: Barba lädt die Zielseite normal (Notausgang von Haus aus). `timeout` 2000 ms ist zu knapp, höher setzen.
- Wrapper wird nur im laufenden Dokument gesucht: `data-barba="wrapper"` am Body setzt der Code. Container und Namespace müssen im HTML jeder Seite stehen: Designer.

## Entscheide

- Unterbau: Barba.js 2.10.3, fest in die eigene Datei eingebaut (kein zweiter Server, keine fremde Adresse).
- Sichtbare Übergänge: die heutigen Regeln für Seitenübergänge (`::view-transition-…`) laufen weiter, jetzt innerhalb eines Dokuments. Gleiche Regeln, gleiches Bild. Browser ohne diese Funktion wechseln ohne Übergang, wie heute.
- Reihenfolge jedes Wechsels: Abgang auf der ruhenden alten Seite → Tausch unter Deckung, wenn alles geladen ist → Auftritt der neuen Seite (Lehre vom 5.12.: Bewegung gehört auf eine Seite, die nichts zu tun hat).
- Die zuletzt offene Galerie bleibt beim Gang ins Projekt im Hintergrund erhalten (ersetzt den Speicher des Browsers), damit der Rückflug wie heute läuft.
- Ein Lader, eine Commit-Nummer, Prüfsumme je Datei. Seiten-Code in Webflow fällt weg; Verhalten liegt im Repo, Stellwerte und Aussehen bleiben in Webflow (Klassen im Designer, Blöcke «MENÜ» usw. im Website-Code).

## Im Designer (braucht Hugos Go)

- Eine neue Klasse `seite`, einziger Wert `display: contents` (Style-Panel → Custom properties).
- Auf jeder der 29 veröffentlichten Seiten ein Element «Seite» (Div, Klasse `seite`) direkt im Body, Attribute `data-barba="container"` und `data-barba-namespace` = `start` | `galerie` | `projekt` | `alchemist` | `alchemist-kurz` | `werkstatt` | `fehler`. Die sichtbaren Elemente der Seite kommen hinein, Reihenfolge unverändert. Versteckte alte Elemente bleiben im Body.
- /mechanic: zusätzlich `lang="de"` am Element «Seite» (ersetzt die Skript-Zeile im Seiten-Head).
- Sonst nichts: keine Variable, keine Komponente, kein CMS-Feld, keine Interaction, keine bestehende Klasse geändert. Entwürfe und CMS-Vorlagen bleiben unberührt.

## Im Code

- Repo neu: `kern.js` (Barba, Lebenszyklus, Übergänge, Menü, kleine Helfer), `alchemist.js`, `werkstatt.js`. Umgebaut auf `start(wurzel, kontext)` / `stopp()` (Galerie zusätzlich `pause()` / `weiter()`): `home.js`, `galerie.js`, `projekt.js`, `alchemist-kurz.js`. Ereignisse an Fenster und Dokument über ein Abbruch-Signal, Schleifen und Zeitgeber über Helfer, 3D-Flächen geben ihren Kontext frei, Klassen am `<html>` werden zurückgenommen.
- Webflow: Website-Head und -Footer neu (früher Lader, erste Stile je Seite, Foto-Logik mit Zugang für den Unterbau; Stellwert-Blöcke bleiben). Seiten-Code der 28 Seiten geleert. 14 Website-Skripte und SwipeDesktop abgehängt (bleiben registriert).
- Sicherung vor jedem Eingriff: Repo `archiv/umbau-2026-12-05/` (jeder Head, Footer, Seiten-Code, Liste der Skripte mit Versionen). Rückweg: diese Stände zurückschreiben, Skripte wieder anwenden; die Elemente «Seite» können bleiben (Probe 1).
- Mess-Anzeige: eigene Datei, lädt nur auf webflow.io mit `?messen`; beim Live-Gang fällt die Zeile weg.

## «Bestanden» heisst

- Vorher-Nachher-Bilder gleich: ruhende Seiten unter fester Schwelle (mittlere Abweichung höchstens 2 von 255, Kästen aller Elemente gleich), bewegte Auftritte mit gleicher Bildfolge gegen Live (Live bleibt bis zum Schluss der alte Stand).
- Konsole ohne Fehler.
- 30 Wechsel hintereinander: Zähler (Ereignisse, Schleifen, Zeitgeber, 3D-Flächen, Knoten) am Ende wie am Anfang, letzter Wechsel höchstens 20 % langsamer als der erste.
- Zurück und Vor stellen Ort und Zustand wieder her.
- Tastatur, Vorlese-Programm (Fokus auf die neue Seite, Titel angesagt), «Bewegung reduzieren».
- Jede Adresse lässt sich direkt aufrufen wie heute.
- **Flüssig (Vorschlag an Hugo):** während einer Bewegung kein Abstand zwischen zwei Bildern über 50 ms; Stillstand unter Deckung (Lichtpunkt, gelandetes Bild) höchstens 400 ms bei vorgeladener Seite. Im Test-Browser gilt das für den Haupt-Faden (er rechnet ohne Grafikkarte); am iPhone zeigt es die Mess-Anzeige.

## Etappen

0. Sichern; Bildfolgen aller heutigen Wechsel von Live aufnehmen.
1. Designer: Klasse und 29 Elemente «Seite»; auf Staging; Nachweis mit dem alten Code (Kästen, Vorher-Bilder).
2. Unterbau, Menü, Projektseiten, Galerien (Bildflug hin und zurück).
3. Startseite (Lade-Animation, Fernseher, Lichtpunkt, Knall, Rückweg).
4. /alchemist, /alchemist-kurz, /mechanic.
5. Aufräumen, Doku auf höchstens 8 Dateien, alles noch einmal prüfen, Dauerlauf, Mess-Anzeige, Prüfliste.

## Offen und Risiken

- Hugos Go.
- Nur am iPhone prüfbar: Bildtakt mit echter Grafikkarte, Safaris Leisten, Wischgeste zurück (Safari zeigt dabei ein eigenes Abbild; mit einem Verlauf im selben Dokument kann sich das anders anfühlen als heute), Speicher bei vielen Wechseln mit 3D-Flächen.
- Sperre gegen Zurück-Wischen auf /alchemist-kurz (eigene Verlaufs-Einträge) mit Barbas Verlauf zusammenführen.
- Vorher-Nachher-Slider auf /mechanic (fremdes Skript) startet nur beim Laden: beim Wechsel neu starten.
- Solange gebaut wird: nichts live veröffentlichen, nichts Zweites am Webflow-Projekt.
- Aus dem Nachtrag weiter offen: Hugos iPhone-Test des Bildflugs (live seit 15:16); /singer am Handy im ersten Fenster fast schwarz.
