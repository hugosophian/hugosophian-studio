import json, sys, collections
T = json.load(open('/tmp/spur.json')); E = T['traceEvents'] if isinstance(T, dict) else T
an = [e for e in E if e.get('name') == 'hs-vt-an']; aus = [e for e in E if e.get('name') == 'hs-vt-aus']
if not an: print('kein Übergang in der Spur'); sys.exit()
a = an[-1]; pid, tid, t0 = a['pid'], a['tid'], a['ts']; t1 = [e['ts'] for e in aus if e['ts'] > t0]; t1 = t1[0] if t1 else t0 + 1.5e6
print('Übergang: %.0f ms' % ((t1 - t0) / 1000))
X = [e for e in E if e.get('ph') == 'X' and e.get('pid') == pid and e.get('tid') == tid and e['ts'] + e.get('dur', 0) > t0 - 4e5 and e['ts'] < t1]
def quelle(e):
    d = (e.get('args') or {}).get('data') or {}; b = (e.get('args') or {}).get('beginData') or {}
    u = d.get('url') or d.get('scriptName') or (d.get('stackTrace') or [{}])[0].get('url') or b.get('url') or ''
    f = d.get('functionName') or ''
    return ((f + ' ') if f else '') + (u.split('/')[-1][:60] if u else '') + ((' Zeile %s' % d.get('lineNumber')) if d.get('lineNumber') else '') + ((' %s' % d.get('type')) if d.get('type') else '')
auf = [e for e in X if e['name'] in ('RunTask', 'ThreadControllerImpl::RunTask') and e.get('dur', 0) > 20000]
print('Aufgaben über 20 ms auf dem Haupt-Faden (Zeit ab Start des Übergangs):')
for t in sorted(auf, key=lambda e: e['ts']):
    print('  %+5.0f ms  Dauer %4.0f ms' % ((t['ts'] - t0) / 1000, t['dur'] / 1000))
    kinder = [e for e in X if e is not t and e['ts'] >= t['ts'] and e['ts'] + e.get('dur', 0) <= t['ts'] + t['dur'] and e.get('dur', 0) > 8000 and e['name'] not in ('RunTask', 'ThreadControllerImpl::RunTask')]
    gesehen = []
    for k in sorted(kinder, key=lambda e: -e['dur'])[:7]:
        print('        %4.0f ms  %-28s %s' % (k['dur'] / 1000, k['name'], quelle(k)))
# Summen nach Art im Übergang
S = collections.Counter()
for e in X:
    if e['name'] in ('EvaluateScript', 'FunctionCall', 'Layout', 'UpdateLayoutTree', 'Paint', 'ParseHTML', 'Decode Image', 'Decode LazyPixelRef', 'v8.compile', 'PrePaint', 'Layerize', 'Commit', 'TimerFire', 'FireAnimationFrame', 'EventDispatch', 'HitTest', 'IntersectionObserverController::computeIntersections', 'ParseAuthorStyleSheet', 'XHRReadyStateChange', 'v8.callFunction', 'MinorGC', 'MajorGC', 'ResourceReceivedData', 'ImageDecodeTask'):
        S[e['name']] += e.get('dur', 0)
print('Summen im Zeitraum (ms):', ', '.join('%s %.0f' % (k, v / 1000) for k, v in S.most_common(12)))
