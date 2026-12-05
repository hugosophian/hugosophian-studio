# Stand vor dem Umbau auf Barba.js (5.12.2026, veröffentlicht 15:15, Staging = Live)

Wortgleich aus dem veröffentlichten HTML geschnitten (`tools/pruefen/umbau/sichern.py`), an /alchemist-kurz gegen Webflow geprüft.

- `website-head.html`, `website-footer.html`: Website-Code (Site settings → Custom code).
- `seite-head-….html`, `seite-footer-….html`: Seiten-Code. Welche Seite welchen Block hat: `seiten.json`.
- `skripte.json`: angewendete Website-Skripte mit Version und Ort, in der Reihenfolge von Webflow; dazu das Seiten-Skript von /mechanic.

**Rückweg:** Website-Head und -Footer und jeden Seiten-Block zurückschreiben (`set_site_freeform_code`, `set_page_freeform_code`),
`set_site_scripts` mit der Liste aus `skripte.json`, `add_page_script` SwipeDesktop auf /mechanic, dann veröffentlichen.
Die Elemente «Seite» im Designer können bleiben: Mit dem alten Code ändern sie nichts (gemessen an allen 29 Seiten).
