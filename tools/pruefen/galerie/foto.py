# Bildschirmfoto oder Einzelbild einer Aufnahme vom iPhone ausmessen: Kommt die Galerie-Fläche in voller Auflösung an?
# Aufruf: foto.py bild.png [weitere …]
# Hintergrund (4.12.2026): In Hugos Bildschirmfoto aus Chrome am iPhone hatte die Fläche nur 1 Bildpunkt pro CSS-Pixel und war 3-fach
# aufgezogen. Zwei Zahlen zeigen das:
#   harte Kanten  Anteil der Übergänge Schwarz → Karte, die höchstens 1 Gerätepixel breit sind (scharf: über 80 %, 3-fach aufgezogen: um 10 %)
#   3er-Raster    Anteil der waagrechten Krümmung, der auf eine von drei Spaltenlagen fällt (scharf: um 0.34, 3-fach aufgezogen: 0.65 bis 0.8)
import sys
from PIL import Image
import numpy as np
for pfad in sys.argv[1:]:
    a = np.asarray(Image.open(pfad).convert('L'), dtype=np.float32)
    H = a.shape[0]; y0, y1 = int(H * .17), int(H * .9)   # ohne die Leisten des Browsers oben und unten
    ws = []
    for y in range(y0, y1, 7):
        r = a[y]; dark = r < 6
        for x in range(8, a.shape[1] - 18):
            if dark[x-6:x].all() and r[x+10:x+16].min() > 40:
                seg = r[x-2:x+16]; lo, hi = seg.min(), seg[-6:].mean(); p = (seg - lo) / (hi - lo + 1e-6)
                ws.append(int(np.argmax(p > 0.9)) - int(np.argmax(p > 0.1)))
    ws = np.array(ws); b = a[y0:y1]
    d2 = np.abs(b[:, 2:] - 2 * b[:, 1:-1] + b[:, :-2]) * ((b[:, 1:-1] > 25) & (b[:, 1:-1] < 235))
    ph = [d2[:, i::3].sum() for i in range(3)]
    hart = 100 * float((ws <= 1).mean()) if len(ws) else 0; takt = max(ph) / max(1e-6, sum(ph))
    urteil = 'scharf (volle Auflösung)' if hart > 60 and takt < .5 else '3-fach aufgezogen (1 Bildpunkt pro CSS-Pixel)' if hart < 30 and takt > .55 else 'unklar – Bild ansehen'
    print('%s: %s | %d Kanten, harte Kanten %.0f %%, 3er-Raster %.2f → %s' % (pfad.split('/')[-1], a.shape[::-1], len(ws), hart, takt, urteil))
