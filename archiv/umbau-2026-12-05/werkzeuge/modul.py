# EINMALIG (Umbau auf Barba, 5.12.2026): gemeinsame Schritte, mit denen ein Seiten-Skript zum Modul mit Start und Stopp wird.
#   1. Ereignisse an Fenster und Dokument → S.an / S.ab (enden mit der Seite)
#   2. Zeichenflächen → S.neu('canvas') (Speicher wird beim Stopp frei)
#   3. window.setTimeout(…) usw. → ohne «window.» (dann greifen die Namen aus dem Kopf des Moduls: S.zeit, S.bild …)
import re
KOPF = """  // Zeitgeber, Bild-Schleifen und Beobachter dieser Seite laufen über den Lebenszyklus S des Unterbaus (kern.js, Teil 10): Wird die Seite
  // verlassen, enden sie von selbst; liegt sie im Hintergrund, ruhen sie. Darum heissen sie hier wie die des Browsers, sind aber die von S.
  var setTimeout = S.zeit, clearTimeout = S.zeitAus, setInterval = S.takt, clearInterval = S.taktAus, requestAnimationFrame = S.bild, cancelAnimationFrame = S.bildAus,
      MutationObserver = S.Beobachter.Mutation, ResizeObserver = S.Beobachter.Resize, IntersectionObserver = S.Beobachter.Intersection;
"""
def wandle(s):
    z = {}
    def sub(pat, neu, key):
        nonlocal s
        s, n = re.subn(pat, neu, s); z[key] = n
    sub(r'\bwindow\.visualViewport\.addEventListener\(', 'S.an(window.visualViewport, ', 'visualViewport')
    sub(r'\bwindow\.addEventListener\(', 'S.an(window, ', 'window.an')
    sub(r'\bdocument\.addEventListener\(', 'S.an(document, ', 'document.an')
    sub(r'\bwindow\.removeEventListener\(', 'S.ab(window, ', 'window.ab')
    sub(r'\bdocument\.removeEventListener\(', 'S.ab(document, ', 'document.ab')
    sub(r"\bdocument\.createElement\('canvas'\)", "S.neu('canvas')", 'canvas')
    sub(r'\bwindow\.(setTimeout|clearTimeout|setInterval|clearInterval|requestAnimationFrame|cancelAnimationFrame)\(', r'\1(', 'window.zeit')
    sub(r'\bnew window\.(MutationObserver|ResizeObserver|IntersectionObserver)\(', r'new \1(', 'window.beob')
    return s, z
