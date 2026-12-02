# Alle Seiten von Staging und Live holen und vergleichen (nach Angleichen der Domain und der Veröffentlichungs-Marken).
import os, re, sys, glob, subprocess, difflib, concurrent.futures as cf
ST='https://hugo-portfolio-daa8a9.webflow.io'; LV='https://hugosophian.studio'
names=sorted(os.path.basename(f)[2:-5] for f in glob.glob('/home/claude/aktest/chk/all/p_*.html'))
def path(n): return '/' if n=='home' else '/'+n.replace('_','/')
def get(u):
    r=subprocess.run(['curl','-sS','-L','--max-time','40','-o','-','-w','\n%{http_code}',u],capture_output=True)
    t=r.stdout.decode('utf-8','replace'); i=t.rfind('\n'); return t[:i], t[i+1:]
def norm(t):
    t=t.replace(ST,'§').replace(LV,'§').replace('hugo-portfolio-daa8a9.webflow.io','§h').replace('hugosophian.studio','§h')
    t=re.sub(r'<!-- Last Published:[^>]*-->','',t); t=re.sub(r'data-wf-domain="[^"]*"','',t)
    return t
def one(n):
    a,ca=get(ST+path(n)); b,cb=get(LV+path(n))
    open('s_%s.html'%n,'w').write(a); open('l_%s.html'%n,'w').write(b)
    d=[l for l in difflib.unified_diff(norm(b).split('\n'),norm(a).split('\n'),lineterm='',n=0) if not l.startswith(('---','+++','@@'))]
    return n,ca,cb,len(a),len(b),d
with cf.ThreadPoolExecutor(6) as ex: res=list(ex.map(one,names))
gleich=0
for n,ca,cb,la,lb,d in res:
    if not d and ca==cb: gleich+=1; continue
    print('UNTERSCHIED',path(n),'| Status Staging',ca,'Live',cb,'| Zeichen',la,lb,'| Zeilen',len(d))
    for l in d[:14]: print('    ',l[:260])
print('Seiten geholt:',len(res),'| gleich:',gleich,'| Status-Verteilung Staging:',sorted({r[1] for r in res}),'Live:',sorted({r[2] for r in res}))
