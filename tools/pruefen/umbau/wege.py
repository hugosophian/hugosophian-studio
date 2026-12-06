# WEGE (6.12.2026, nach Hugos Aufnahme 06:08: Galerie nach «Zurück» ohne Stil und ohne Menü-Knopf).
# Geht einen langen, zufälligen Weg durch die Website: neuer Wechsel, Zurück, Vor, bunt gemischt. So entsteht auch, was die festen Abläufe
# nie fuhren: Zurück, dann ein NEUER Weg (der die Seiten «weiter vorn» im Verlauf abschneidet), dann wieder Zurück.
# Geprüft wird nach jedem Schritt:
#   1. Kommt eine Seite aus dem Hintergrund zurück, fehlt am Dokument nichts von dem, was beim Verlassen daran hing
#      (Klassen und Stil am <html>, Elemente neben dem Body wie Menü und Menü-Knopf, Elemente am Body).
#   2. Jede Seite hat neben sich, was sie nach einem frischen Start hatte (z. B. Menü und Menü-Knopf), und es gibt genau ein Element «Seite».
#   3. Die Adresse ist die erwartete, und die Seite meldet keinen Fehler.
# Aufruf: wege.py <staging|lokal> <handy|pc> [schritte=40] [saat=1] [webkit]
#   lokal = Prüfstand mit dem Code aus dem Repo (stand.py), staging = das veröffentlichte Staging
import asyncio, os, random, sys, json
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import stand
WAS, G = sys.argv[1], sys.argv[2]; arg = sys.argv[3:]; WK = 'webkit' in arg
N = int(([a[9:] for a in arg if a.startswith('schritte=')] or ['40'])[0]); SAAT = int(([a[5:] for a in arg if a.startswith('saat=')] or ['1'])[0])
SEITEN = ['/', '/creator', '/alchemist', '/alchemist-kurz', '/mechanic', '/creator-projects/embroidered-boots', '/singer']
ARTEN = ['', '', 'fade']
# Was am Dokument hängt. Klassen, die nur einen Augenblick lang stehen (Übergang, Tausch, Fernseher, hp-ldpre = Lade-Animation der Startseite läuft noch), zählen nicht.
SIG = """(function(){var R=document.documentElement,D=document;if(!window.hs||!hs.zahl||D.readyState!=='complete')throw new Error('lädt');
function n(e){return e.tagName+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.split(' ')[0]:'')}
function fremd(p){return [].filter.call(p.children,function(e){return !/^(HEAD|BODY|SCRIPT|STYLE|LINK|NOSCRIPT)$/.test(e.tagName)&&!e.hasAttribute('data-hs-fest')&&e.getAttribute('data-barba')!=='container'&&!(e.classList&&e.classList.contains('w-webflow-badge'))}).map(n)}
return {pfad:location.pathname.replace(/\\/$/,'')||'/',idx:(history.state&&history.state.index)||0,ns:R.getAttribute('data-hs'),
 klassen:[].filter.call(R.classList,function(k){return !/^(hs-vt-|hs-tausch|hp-crt-|menu-open|hp-ldpre$)/.test(k)}).sort().join(' '),
 stil:(R.getAttribute('style')||'').replace(/\\s+/g,' ').slice(0,60),html:fremd(R).join(' '),body:fremd(D.body).join(' '),
 seiten:D.querySelectorAll('[data-barba=container]').length,laeuft:!!(window.barba&&barba.transitions.isRunning),w:window.__w||null}})()"""
HAKEN = "(function(){window.hs=window.hs||{};hs.mess=hs.mess||[];if(!window.__wh){window.__wh=1;hs.mess.push(function(w,d){if(w==='wechsel')window.__w={hg:!!d.hintergrund,zur:!!d.zurueck}})}})()"
async def lies(pg):   # lädt die Seite gerade ganz neu, gibt es einen Augenblick lang nichts zu lesen
    for _ in range(40):
        try: return await pg.evaluate(SIG)
        except Exception: await pg.wait_for_timeout(250)
    return await pg.evaluate(SIG)
async def ruhe(pg, pfad=None):
    for i in range(60):
        await pg.wait_for_timeout(150)
        s = await lies(pg)
        if not s['laeuft'] and (pfad is None or s['pfad'] == pfad) and i >= 2: break
    await pg.wait_for_timeout(1300)
    return await lies(pg)
async def main():
    z = random.Random(SAAT); fehler = []; hg = 0; abschnitt = 0
    async with async_playwright() as p:
        b = await stand.browser(p, WK); ctx = await stand.kontext(b, G, echt=(WAS == 'staging'), webkit=WK)
        pg = await stand.seite_auf(ctx, '/creator'); await pg.evaluate(HAKEN)
        s = await ruhe(pg, '/creator')
        weg = {s['idx']: s['pfad']}; oben = s['idx']; verlassen = {}; frisch = {s['pfad']: s}
        for i in range(N):
            vor = await pg.evaluate(SIG); verlassen[vor['idx']] = vor
            wahl = z.random(); kann_z = vor['idx'] - 1 in weg; kann_v = vor['idx'] + 1 in weg
            if wahl < 0.38 and kann_z: tat = 'zurück'; ziel_idx = vor['idx'] - 1; await pg.evaluate('window.__w=null;history.back()')
            elif wahl < 0.52 and kann_v: tat = 'vor'; ziel_idx = vor['idx'] + 1; await pg.evaluate('window.__w=null;history.forward()')
            else:
                ziel = z.choice([x for x in SEITEN if x != vor['pfad']]); art = z.choice(ARTEN); tat = 'neu' + (' ' + art if art else ''); ziel_idx = vor['idx'] + 1
                if kann_v: abschnitt += 1; tat += ' (schneidet ab)'
                for k in [k for k in weg if k > vor['idx']]: del weg[k]; verlassen.pop(k, None)
                weg[ziel_idx] = ziel
                await pg.evaluate("window.__w=null;hs.geh(%s,%s)" % (json.dumps(ziel), json.dumps({'art': art} if art else {})))
            soll = weg[ziel_idx]
            s = await ruhe(pg, soll)
            mängel = []
            if not await pg.evaluate('!!window.__wh'):   # der Haken ist weg: Das Dokument wurde ganz neu geladen statt getauscht
                mängel.append('Seite ganz neu geladen (kein Tausch)'); await pg.evaluate(HAKEN)
                weg = {s['idx']: s['pfad']}; verlassen = {}   # der Verlauf des Unterbaus beginnt damit neu
            if s['pfad'] != soll: mängel.append('Adresse %s statt %s' % (s['pfad'], soll)); weg[s['idx']] = s['pfad']
            if s['seiten'] != 1: mängel.append('%d Elemente «Seite»' % s['seiten'])
            aus_hg = bool(s['w'] and s['w']['hg'])
            if aus_hg:
                hg += 1; alt = verlassen.get(s['idx'])
                if alt and alt['pfad'] == s['pfad']:
                    # Es darf nichts FEHLEN. Dazukommen darf etwas: Eine Seite, die mitten in ihrem Start verlassen wurde, startet nach der Rückkehr fertig
                    # (z. B. /alchemist-kurz setzt ak-on erst dann).
                    for name, a, c in zip(('Klassen', 'neben dem Body', 'am Body'), (alt['klassen'], alt['html'], alt['body']), (s['klassen'], s['html'], s['body'])):
                        fehlt = [x for x in a.split(' ') if x and x not in c.split(' ')]
                        if fehlt: mängel.append('%s: nach der Rückkehr fehlt «%s» (beim Verlassen «%s», jetzt «%s»)' % (name, ' '.join(fehlt), a, c))
                    if alt['stil'] and not s['stil']: mängel.append('Stil am <html> fehlt nach der Rückkehr (beim Verlassen «%s»)' % alt['stil'])
            f = frisch.get(s['pfad'])
            if f is None and not aus_hg: frisch[s['pfad']] = s
            elif f and (f['html'], f['body']) != (s['html'], s['body']): mängel.append('neben der Seite «%s | %s», nach frischem Start «%s | %s»' % (s['html'], s['body'], f['html'], f['body']))
            pf = [x for x in pg.fehler if not (WK and '403 (Forbidden)' in x)]; del pg.fehler[:]   # (im Test-WebKit weist der Zugang des Prüfstands einzelne fremde Dateien ab: kein Befund an der Website)
            if pf: mängel += ['Fehler der Seite: ' + x for x in pf[:3]]
            print('%2d %-22s → %-28s idx %d%s%s' % (i + 1, tat, s['pfad'], s['idx'], ' (Hintergrund)' if aus_hg else '', ''.join('\n      !! ' + m for m in mängel)))
            fehler += ['Schritt %d (%s → %s): %s' % (i + 1, tat, s['pfad'], m) for m in mängel]
        await b.close()
    print('\n%s %s, Saat %d: %d Schritte, %d Rückkehren aus dem Hintergrund, %d neue Wege mit Abschneiden, %d Mängel' % (WAS, G, SAAT, N, hg, abschnitt, len(fehler)))
    for f in fehler[:20]: print('  ' + f)
    sys.exit(1 if fehler else 0)
asyncio.run(main())
