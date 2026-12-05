# TAKT einer Aufnahme: wie viele der 60 Bilder pro Sekunde zeigen wirklich etwas Neues? (Bildbereich ohne Mess-Anzeige und Leisten)
# Aufruf: takt.py <Aufnahme> [von bis]   → je halbe Sekunde: neue Bilder, längster Stillstand in ms
import subprocess, sys, numpy as np
f = sys.argv[1]; von = float(sys.argv[2]) if len(sys.argv) > 2 else 0; bis = float(sys.argv[3]) if len(sys.argv) > 3 else 9999
W, H = 118, 256
p = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', 'scale=%d:%d' % (W, H), '-pix_fmt', 'gray', '-f', 'rawvideo', '-'], capture_output=True)
a = np.frombuffer(p.stdout, dtype=np.uint8).reshape(-1, H, W).astype(np.int16)
# Bereiche: oben (y 20–60 von 256 ≈ 8–23 %) und unten (y 150–225 ≈ 59–88 %), ohne Mess-Anzeige (≈ 26–33 %) und Leisten
d = np.abs(a[1:, 150:225, :] - a[:-1, 150:225, :]).mean(axis=(1, 2)) + np.abs(a[1:, 22:60, :] - a[:-1, 22:60, :]).mean(axis=(1, 2))
neu = d > 0.35
n = len(d); t = np.arange(1, n + 1) / 60.0
for s in np.arange(von, min(bis, n / 60.0), 0.5):
    m = (t >= s) & (t < s + 0.5)
    if not m.any(): continue
    k = neu[m]; lang = 0; lauf = 0
    for x in k:
        lauf = 0 if x else lauf + 1; lang = max(lang, lauf)
    print('%5.1f s  neu %2d/30  längster Stillstand %3d ms  Bewegung %5.1f' % (s, int(k.sum()), int((lang + 1) * 1000 / 60), d[m].mean()))
