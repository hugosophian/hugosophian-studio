# Einmal-Werkzeuge des Umbaus auf Barba.js (5.12.2026)

Beleg, wie der neue Code aus dem alten entstanden ist (lagen während des Umbaus unter `tools/umbau/`). **Nicht mehr laufen lassen:** `webflow_neu.py` und `webflow_neu2.py`
überschreiben die Dateien unter `webflow/`; seit dem Umbau werden diese von Hand gepflegt.

- `modul.py` – wandelt ein altes Seiten-Skript in ein Modul (Zeitgeber, Ereignisse und Beobachter laufen über den Lebenszyklus `S`).
- `webflow_neu.py` – hat Website-Head und -Footer aus dem gesicherten Stand (`archiv/umbau-2026-12-05/webflow-vorher/`) erzeugt.
- `webflow_neu2.py` – hat die Seiten-Heads erzeugt (nur noch Stile, begrenzt mit `html[data-hs="…"]`).
- `lader.html`, `seitenwechsel.html` – die zwei neuen Blöcke, die dabei eingesetzt wurden.
