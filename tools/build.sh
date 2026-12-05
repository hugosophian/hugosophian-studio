#!/bin/sh
# Baut die ausgelieferten Dateien aus den Quellteilen und zeigt die Prüfsummen (SRI) für den Lader im Website-Head.
#   sh tools/build.sh            bauen
#   sh tools/build.sh --test     bauen und danach die automatische Prüfung (tests/run.py)
# home.js entsteht aus src/home/*.js, kern.js aus src/kern/*.js (in Namensreihenfolge zusammengesetzt) – Änderungen immer dort machen.
# Seit dem Umbau auf Barba (5.12.2026) gibt es EINEN Lader (Website-Head, Block «UNTERBAU LADEN»): eine Commit-Nummer V für alle Dateien,
# je Datei eine Prüfsumme. tools/webflow.py setzt beides in webflow/website-head.html ein.
set -e
cd "$(dirname "$0")/.."
cat src/home/*.js > home.js
cat src/kern/*.js > kern.js
mkdir -p .build
GEMEINSAM="galerie"   # diese Dateien bekommen die gemeinsamen Bausteine aus src/gemeinsam/ vorangestellt (heute: schrift.js = hsSchrift)
DATEIEN="kern home galerie projekt alchemist alchemist-kurz werkstatt wechsel-messen"
for f in $DATEIEN; do
  [ -f "$f.js" ] || continue
  sed '/\/\/ <test>/,/\/\/ <\/test>/d' "$f.js" > ".build/$f.js"   # Haken für die Prüfskripte (zwischen // <test> und // </test>) gehören nicht in die ausgelieferte Datei
  case " $GEMEINSAM " in *" $f "*) cat src/gemeinsam/*.js ".build/$f.js" > ".build/$f.tmp" && mv ".build/$f.tmp" ".build/$f.js";; esac   # gemeinsame Bausteine davor setzen
  npx --yes terser ".build/$f.js" -c -m -f ascii_only=true,comments='/^!/' -o "$f.min.js"
done
echo "Prüfsummen (I im Lader):"
: > .build/sri.txt
for f in $DATEIEN; do
  [ -f "$f.min.js" ] || continue
  s="sha384-$(openssl dgst -sha384 -binary "$f.min.js" | openssl base64 -A)"
  echo "  $f.min.js  $s"; echo "$f $s" >> .build/sri.txt
done
[ "$1" = "--test" ] && python3 tests/run.py
echo "Nach dem Commit: python3 tools/webflow.py <Commit-Nummer> setzt V und die Prüfsummen in webflow/website-head.html. Zuerst nur auf webflow.io veröffentlichen."
