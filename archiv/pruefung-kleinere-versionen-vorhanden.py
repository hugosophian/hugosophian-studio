# Alle Galerie-Fotos (pg-img) und Titelbilder (pg-hero-img) der Projektseiten: gibt es beim Asset die kleineren Versionen?
import re, glob, subprocess, json, concurrent.futures as cf, collections
SITE='https://cdn.prod.website-files.com/6992403e102cfd81a327e8b1/'
RX=re.compile(r'^https://cdn\.prod\.website-files\.com/6a8405b1b45c89314355eedd/(?:[0-9a-f]{24}_)*([0-9a-f]{24}_.+)\.(webp|jpe?g|png)$',re.I)
imgs=collections.OrderedDict()
for f in sorted(glob.glob('s_*.html')):
    t=open(f,encoding='utf-8').read()
    for tag in re.findall(r'<img\b[^>]*>',t):
        c=re.search(r'class="([^"]*)"',tag); s=re.search(r'\bsrc="([^"]+)"',tag)
        if not c or not s: continue
        k='pg-img' if re.search(r'\bpg-img\b',c.group(1)) else 'pg-hero-img' if 'pg-hero-img' in c.group(1) else None
        if k: imgs.setdefault(s.group(1),(k,f[2:-5]))
print('Fotos:',len(imgs),collections.Counter(v[0] for v in imgs.values()))
def get(u):
    r=subprocess.run(['curl','-sS','-o','/dev/null','-r','0-0','--max-time','25','-w','%{http_code} %{size_download}','-D','-',u],capture_output=True).stdout.decode('utf-8','replace')
    code=r.strip().split('\n')[-1].split(' ')[0]; m=re.search(r'content-range: bytes \d+-\d+/(\d+)',r,re.I)
    return code, int(m.group(1)) if m else -1
def one(item):
    u,(k,page)=item; m=RX.match(u)
    if not m: return u,k,page,None
    base=SITE+m.group(1).replace('%25','%'); ext=m.group(2); out={'orig':get(base+'.'+ext)}
    for w in (800,1080,1600,2000,2600,3200): out[w]=get('%s-p-%d.%s'%(base,w,ext))
    return u,k,page,out
with cf.ThreadPoolExecutor(10) as ex: res=list(ex.map(one,imgs.items()))
json.dump(res,open('varianten.json','w'))
nom=[r for r in res if r[3] is None]; print('Adresse passt nicht zum Muster:',len(nom)); [print('   ',r[2],r[0][-70:]) for r in nom[:8]]
codes=collections.Counter(); miss=collections.defaultdict(list)
for u,k,page,o in res:
    if not o: continue
    for w in ('orig',800,1080,1600,2000,2600,3200):
        codes[(w,o[w][0])]+=1
        if o[w][0] not in ('200','206'): miss[w].append((page,k,u[-46:],o['orig']))
for w in ('orig',800,1080,1600,2000,2600,3200): print(' %5s:'%w,{c:n for (ww,c),n in codes.items() if ww==w})
for w in ('orig',1600,2600):
    print('fehlt',w,len(miss[w])); [print('    ',x) for x in miss[w][:12]]
tot=collections.Counter()
for u,k,page,o in res:
    if o and k=='pg-img':
        for w in ('orig',1600,2600): tot[w]+=max(o[w][1],0) if o[w][0] in('200','206') else max(o['orig'][1],0)
print('Summe Galerie-Fotos in MB: Original %.1f | 1600er %.1f | 2600er %.1f'%(tot['orig']/1e6,tot[1600]/1e6,tot[2600]/1e6))
