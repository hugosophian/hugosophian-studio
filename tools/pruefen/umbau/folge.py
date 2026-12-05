# BILDFOLGE alt gegen neu (Umbau auf Barba, 5.12.2026): fährt dieselben Schritte einmal auf Live (Stand vor dem Umbau) und einmal im Prüfstand
# (neuer Code, siehe stand.py) und legt die Bildschirmfotos untereinander: oben Live, unten neu. Dazu je Bild die mittlere Abweichung (0 bis 255).
# Die Zeiten sind nie ganz gleich (Live lädt jede Seite neu, der Unterbau tauscht sie): Verglichen wird, ob dieselben Phasen in derselben
# Reihenfolge erscheinen und wie die Seite am Ende steht. Das letzte Bild einer Folge sollte gleich sein (Abweichung klein).
# Aufruf: folge.py <name> <handy|pc> [webkit] [reduziert] [neu=staging] <Schritte wie lauf.py>   («bild» ohne Namen = nächstes Bild der Folge)
import os, subprocess, sys
from PIL import Image, ImageChops, ImageStat
HIER = os.path.dirname(os.path.abspath(__file__)); B = '/home/claude/bau/bilder/'
name, G = sys.argv[1], sys.argv[2]; rest = [a for a in sys.argv[3:] if a != 'neu=staging']
NEU = ['echt=staging'] if 'neu=staging' in sys.argv else []   # neu=staging: die neue Seite ist das veröffentlichte Staging (statt Prüfstand mit Code aus dem Repo)
def lauf(kurz, extra):
    n = [0]; arg = []
    for a in rest:
        if a == 'bild' or a == 'bild:': n[0] += 1; a = 'bild:%s-%s-%02d' % (name, kurz, n[0])
        arg.append(a)
    r = subprocess.run([sys.executable, '-I', os.path.join(HIER, 'lauf.py'), G] + extra + arg, capture_output=True, text=True, timeout=600)
    fehler = [z[:300] for z in (r.stdout + r.stderr).split('\n') if '!!' in z or 'Traceback' in z or 'Error' in z]
    return n[0], fehler, r.stdout.strip().split('\n')[-1][:400]
nL, fL, eL = lauf('L', ['echt=live', 'speicher']); nN, fN, eN = lauf('N', NEU)   # Live mit dem Seiten-Speicher des Browsers: so war «Zurück» am Gerät
print('LIVE  Ende:', eL); [print('   !!', f) for f in fL[:6]]
print('NEU   Ende:', eN); [print('   !!', f) for f in fN[:6]]
ims = [[Image.open('%s%s-%s-%02d.jpg' % (B, name, k, i + 1)).convert('RGB') for i in range(min(nL, nN))] for k in 'LN']
if ims[0]:
    w, h = ims[0][0].size; k = min(1.0, 1900.0 / (len(ims[0]) * (w + 4)))
    s = Image.new('RGB', (len(ims[0]) * (w + 4), 2 * h + 6), (255, 0, 255)); ab = []
    for i in range(len(ims[0])):
        a, b = ims[0][i], ims[1][i]
        if b.size != a.size: b = b.resize(a.size)
        s.paste(a, (i * (w + 4), 0)); s.paste(b, (i * (w + 4), h + 6))
        ab.append(sum(ImageStat.Stat(ImageChops.difference(a, b)).mean) / 3)
    s.resize((int(s.width * k), int(s.height * k))).save('%sfolge-%s.jpg' % (B, name), quality=70)
    print('Abweichung je Bild:', ' '.join('%.1f' % x for x in ab), '→ folge-%s.jpg' % name)
    if ab[-1] > 0.5:   # Endbild nicht gleich: sagen, WO (Kasten um alle Punkte, die sich deutlich unterscheiden), damit man nicht raten muss
        a, b = ims[0][-1], ims[1][-1].resize(ims[0][-1].size); kasten = ImageChops.difference(a, b).convert('L').point(lambda v: 255 if v > 24 else 0).getbbox()
        print('   Endbild weicht ab in', kasten, 'von', a.size)
    for k in 'LN':
        for i in range(max(nL, nN)):
            try: os.remove('%s%s-%s-%02d.jpg' % (B, name, k, i + 1))
            except OSError: pass
