# Was der Umbau auf Barba.js (5.12.2026) überflüssig gemacht hat

Hier liegt, was bis zum Umbau im Repo aktiv war und seither nicht mehr gebraucht wird. Nichts davon wird ausgeliefert.
Die alten Fassungen bleiben über ihre Commit-Nummern bei jsDelivr erreichbar; die Website-Skripte in Webflow sind nur abgehängt, nicht gelöscht.
Rückweg zum Stand vor dem Umbau: `../webflow-vorher/LIESMICH.md`.

| Datei | War | Ersetzt durch |
|---|---|---|
| `vt-head.js`, `vt-style.js`, `vt-zurueck.js`, `vt-vorladen.js`, `vt-dunkel.js` | Seitenübergänge zwischen zwei Dokumenten (Website-Skripte Seitenuebergaenge, …Stil, …Zurueck, StartseiteVorladen) | `src/kern/30-wechsel.js`, Stil im Website-Footer (Block «SEITENWECHSEL») |
| `vt-messen.js` | Mess-Anzeige für den alten Übergang | `wechsel-messen.js` |
| `menue-weich.js`, `galerie-menue.js`, `audit-fixes.js`, `hochformat.js`, `hochformat-stil.js`, `magnet-knopf.js` | kleine Website-Skripte (Menü-Links, «zur galerie», «studio», Audit-Korrekturen, Hochformat, Magnet-Knopf) | `src/kern/40-rundum.js` |
| `src/crt-aus.js`, `tools/crt-einsetzen.py` | Fernseher-Aus, dreimal eingesetzt (home.js, galerie.js, galerie-menue.js) | `src/kern/20-crt.js` (eine Fassung, `hs.crt`) |
| `tools/pruefen-uebergang/` | Prüfwerkzeuge für den alten Bildflug über zwei Dokumente | `tools/pruefen/umbau/` |

Die kleinen Skripte, die nur in Webflow lagen (ZurueckPosition, WerkstattMenue, LeuchtRing, MenueTipp, SwipeDesktop), stehen schon unter `archiv/webflow-skripte/`;
ihr Verhalten steckt jetzt in `src/kern/40-rundum.js` und `werkstatt.js`.
