# Prüfmuster der Mess-Anzeige in einer iPhone-Aufnahme Bild für Bild: Zeilenwechsel (waagrechte 1-Punkt-Streifen aufgelöst: > 150, verschmiert: < 10)
# Aufruf: video_muster2.py aufnahme.mp4 versatz_y   (versatz_y = Geräte-Bildpunkte vom oberen Bildrand bis zur Oberkante der Seite)
import sys, subprocess, numpy as np
pfad = sys.argv[1]; oy = int(sys.argv[2]); W, H = 1180, 2556
R = {'A': (26, 300), 'F': (26, 268), 'G': (76, 268), 'H': (126, 268), 'I': (176, 268), 'B': (76, 300)}
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', pfad, '-vsync', 'cfr', '-r', '60', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
n = 0
while True:
    buf = p.stdout.read(W * H)
    if len(buf) < W * H: break
    a = np.frombuffer(buf, np.uint8).reshape(H, W).astype(np.float32); out = []
    for k, (x, y) in R.items():
        s = a[oy + y * 3 + 6: oy + y * 3 + 66, x * 3 + 6: x * 3 + 54]
        r = s.mean(1); out.append('%s %5.1f/%3.0f' % (k, np.abs(np.diff(r)).mean(), s.mean()))
    print('%6.3f | %s' % (n / 60, ' | '.join(out))); n += 1
