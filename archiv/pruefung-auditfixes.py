# AuditFixes: welche CMS-Einträge blendet das Script aus – live (alt) gegen neue Datei, auf allen Seiten.
# Aufruf: python3 au.py <neue audit-fixes.min.js> [Basis-URL]
import asyncio, json, sys
from playwright.async_api import async_playwright

NEW = sys.argv[1]
BASE = sys.argv[2] if len(sys.argv) > 2 else 'https://hugosophian.studio'
PAGES = """/ /alchemist /alchemist-kurz /alchemist-projects/koga-miyata-custom /alchemist-projects/kuota-bike-design /creator
/creator-projects/black-fila-2 /creator-projects/club-celio-coat /creator-projects/embroidered-boots /creator-projects/iphone-7-plus-case
/creator-projects/kids-kicks /creator-projects/koga-miyata-custom /creator-projects/kuota-bike-design /creator-projects/tattoo-de-hugo
/creator-projects/the-ageless-shack /creator-projects/the-bored-family /creator-projects/tommy-hilfiger-boots /creator-projects/trash-art-book
/mechanic /model-2027 /model/2026 /model/call-me-if-you-get-lost /model/casual /model/intimate /model/previously /singer
/singer-projects/favorites /singer-projects/my-songs-x-pheat""".split()

# Vor den Seiten-Scripts: merken, welche .w-dyn-item das AuditFixes-Script ausblendet (Stack nennt die Datei)
SPY = """(function(){
  window.__af = [];
  var sd = Object.getOwnPropertyDescriptor(HTMLElement.prototype, 'style');
  Object.defineProperty(HTMLElement.prototype, 'style', {configurable: true,
    get: function(){ var el = this, s = sd.get.call(this);
      return new Proxy(s, { set: function(t, k, v){ try { if (k === 'display' && v === 'none' && /auditfixes|audit-fixes/.test(new Error().stack || '')) {
              var a = el.querySelector('a[href]'), n = el.querySelector('h1,h2,h3,h4,[class*=name],[class*=title]');
              window.__af.push((n ? n.textContent.trim().slice(0, 30) : el.className.slice(0, 30)) + ' -> ' + (a ? a.getAttribute('href').replace(location.origin, '') : '')); } } catch (e) {}
            t[k] = v; return true; },
        get: function(t, k){ var v = t[k]; return typeof v === 'function' ? v.bind(t) : v; } }); },
    set: function(v){ return sd.set.call(this, v); }});
})()"""

async def one(ctx, path, new):
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
    if new:
        body = open(NEW, encoding='utf-8').read()
        await pg.route('**/*auditfixes-*.js', lambda r: r.fulfill(body=body, headers={'content-type': 'application/javascript', 'access-control-allow-origin': '*'}))
    try:
        await pg.goto(BASE + path, wait_until='domcontentloaded', timeout=45000)
        await pg.wait_for_timeout(2500)
        af = await pg.evaluate('window.__af')
        used = await pg.evaluate("!!document.querySelector('script[src*=auditfixes]')")
    except Exception as e:
        af = ['FEHLER ' + str(e)[:80]]; used = None
    await pg.close()
    return sorted(af), errs, used

async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    ctx = await b.new_context(viewport={'width': 393, 'height': 713}, is_mobile=True, has_touch=True, device_scale_factor=2)
    await ctx.add_init_script(SPY)
    diff = 0
    for path in PAGES:
        old, e1, u1 = await one(ctx, path, False)
        new, e2, u2 = await one(ctx, path, True)
        mark = 'GLEICH' if old == new else 'ANDERS'
        if old != new: diff += 1
        print(mark, path, '| script', u1, '| alt', old, '| neu', new, ('| Fehler alt ' + str(e1) if e1 else ''), ('| Fehler neu ' + str(e2) if e2 else ''))
    print('Seiten mit Unterschied:', diff, 'von', len(PAGES))
    await b.close()
asyncio.run(main())
