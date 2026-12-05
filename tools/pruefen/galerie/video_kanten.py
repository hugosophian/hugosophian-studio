# Aufnahme vom iPhone Bild für Bild ausmessen: harte Kartenkanten (wie foto.py) und Bewegung (mittlere Änderung zum Vorbild).
# Aufruf: video_kanten.py aufnahme.mp4 [schritt]
import sys, subprocess, numpy as np
from numpy.lib.stride_tricks import sliding_window_view as sw
pfad = sys.argv[1]; schritt = int(sys.argv[2]) if len(sys.argv) > 2 else 2
W, H = 1180, 2556
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', pfad, '-vsync', 'cfr', '-r', '60', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
y0, y1 = int(H * .17), int(H * .9); vor = None; n = 0
while True:
    buf = p.stdout.read(W * H)
    if len(buf) < W * H: break
    n += 1
    if (n - 1) % schritt: continue
    a = np.frombuffer(buf, np.uint8).reshape(H, W).astype(np.float32)
    b = a[y0:y1:7]
    dark = sw(b < 6, 6, axis=1).all(-1)            # dark[:, i] = Spalten i..i+5 dunkel
    hell = sw(b, 6, axis=1).min(-1) > 40           # hell[:, i] = Spalten i..i+5 hell
    L = b.shape[1]; xs = np.arange(8, L - 18)
    ok = dark[:, xs - 6] & hell[:, xs + 10]
    rr, cc = np.nonzero(ok); ws = []
    for r, c in zip(rr, cc):
        x = xs[c]; seg = b[r, x-2:x+16]; lo = seg.min(); hi = seg[-6:].mean(); q = (seg - lo) / (hi - lo + 1e-6)
        ws.append(int(np.argmax(q > .9)) - int(np.argmax(q > .1)))
    ws = np.array(ws); hart = 100 * float((ws <= 1).mean()) if len(ws) else -1
    kl = a[y0:y1:4, ::4]; bew = float(np.abs(kl - vor).mean()) if vor is not None else 0; vor = kl
    print('%6.3f s | Kanten %5d | hart %5.1f %% | Bewegung %6.2f | hell %5.1f' % ((n - 1) / 60, len(ws), hart, bew, kl.mean()))
