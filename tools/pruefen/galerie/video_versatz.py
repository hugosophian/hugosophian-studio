# Sucht in einer Aufnahme Bilder, in denen die ganze Seite gegenüber dem Bild davor senkrecht versetzt gezeichnet ist (kurzes «Blinken»).
import subprocess, numpy as np, sys
V=sys.argv[1]
raw=subprocess.run(['ffmpeg','-v','error','-i',V,'-vf','fps=60,scale=236:-1,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE).stdout
H=511; k=len(raw)//(H*236); f=np.frombuffer(raw[:k*H*236],np.uint8).reshape(k,H,236).astype(np.int16)
out=[]
for i in range(2,k):
    a=f[i-1]; b=f[i]
    if np.abs(a-b)[80:430].mean()<3: continue          # nichts geändert
    if a[150:430].std()<12: continue                    # leere Fläche
    best=(1e9,0)
    for dy in range(-110,111,2):
        if abs(dy)<24: continue
        if dy<0: e=np.abs(b[100:330]-a[100-dy:330-dy]).mean()
        else: e=np.abs(b[100+dy:330+dy]-a[100:330]).mean()
        if e<best[0]: best=(e,dy)
    if best[0]<3.5: out.append((round(i/60,3),best[1]*5,round(float(best[0]),1)))
print(V[-44:], '| Bilder', k, '| versetzte Bilder (Zeit, Versatz in Video-px, Abweichung):'); print('  ', out)
