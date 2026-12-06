# Startbilder abgedunkelt – 6.12.2026 (Hugo 08:07: «die Bilder so dunkel wie bei deinem Beispiel», Live 08:26)

Die vier Fotos der Startseite (CMS «Homepage Card», Feld «card image») sind durch abgedunkelte Kopien ersetzt:
jeder Farbwert = 60 % Foto + 40 % Fast-Schwarz (#0b0b0b), gleiche Masse, WebP Qualität 90.
Kein Code und keine Klasse geändert. Grund für «ins Foto gerechnet» statt Filter an der Klasse hp-img:
Die Welle (src/home/05-effekt-welle.js) zeichnet das Foto aus ihrer eigenen Textur und bliebe mit einem Klassen-Filter hell.
Die Helligkeit ist darum im Designer nicht verstellbar; für einen anderen Wert die vier Dateien neu rechnen.

| Eintrag (Slug) | vorher (Asset, liegt unverändert in den Assets) | jetzt (CMS-Datei) | Asset der dunklen Kopie |
|---|---|---|---|
| mechanic | 6a9362193e79e76602cc366c_Velo alchemist.webp | 6b150af290ade54f2a3931dd_…_startbild-mechanic-dunkel.webp | 6b150ac2104ac57c5a090f5e |
| kunst (Creator) | 6a862512d45fefe1c25d13bc_Cmiygl .webp | 6b150af290ade54f2a3931e6_…_startbild-creator-dunkel.webp | 6b150ac2b7ee6220a395487f |
| musik (Singer) | 6a967b20b8e2387ab08d54b9_singer bw.webp | 6b150af290ade54f2a3931e0_…_startbild-singer-dunkel.webp | 6b150ac223583f10deca0f0c |
| persona (Model) | 6a8624fbc7f2ea85a6b312a5_Modell Project Image .webp | 6b150af290ade54f2a3931e3_…_startbild-model-dunkel.webp | 6b150ac36b21758e06862521 |

Zurück: im CMS bei jedem der vier Einträge wieder das alte Foto wählen (Adresse
https://cdn.prod.website-files.com/6a8405b1b45c89314355eedd/<Dateiname oben>), veröffentlichen.

Gleicher Live-Gang: Randleuchten der Welle wieder so kurz wie vor 07:53 (Commit c6942ca, Lader V 2dfe7c1).

## Nachtrag 6.12.2026, 10:50 (Hugo)

- Singer: neues Foto (Hugos PHEAT-Bild, 900 × 1555), gleich abgedunkelt: `startbild-singer-pheat2-dunkel.webp` (Asset 6b152bd0e83f7ae84c9a7181). Vorher `…startbild-singer-dunkel.webp`.
- Creator: gleiches Foto, zugeschnitten (Ausschnitt 205,270 bis 780,1000 aus 788 × 1000), damit der Kopf auf der Höhe der anderen liegt: `startbild-creator2-dunkel.webp`. Vorher `…startbild-creator-dunkel.webp`.
- Computer: das offene Foto wird per Filter wieder so hell wie das Original (06-zeichnen.js, Welle 05-effekt-welle.js uTB).
