#!/bin/sh
# Baut die ausgelieferten Dateien aus den Quellteilen und zeigt die Prüfsummen (SRI) für die Lader in Webflow.
#   sh tools/build.sh            bauen
#   sh tools/build.sh --test     bauen und danach die automatische Prüfung (tests/run.py)
# home.js entsteht aus src/home/*.js (in Namensreihenfolge zusammengesetzt) – Änderungen immer in src/home/ machen.
set -e
cd "$(dirname "$0")/.."
cat src/home/*.js > home.js
mkdir -p .build
GEMEINSAM="galerie"   # diese Dateien bekommen die gemeinsamen Bausteine aus src/gemeinsam/ vorangestellt (heute: schrift.js = hsSchrift)
for f in home galerie alchemist-kurz projekt; do   # die anderen Dateien stecken als Inline-Skripte in Webflow (dort von Hand aktualisieren)
  [ -f "$f.js" ] || continue
  sed '/\/\/ <test>/,/\/\/ <\/test>/d' "$f.js" > ".build/$f.js"   # Haken für die Prüfskripte (zwischen // <test> und // </test>) gehören nicht in die ausgelieferte Datei
  case " $GEMEINSAM " in *" $f "*) cat src/gemeinsam/*.js ".build/$f.js" > ".build/$f.tmp" && mv ".build/$f.tmp" ".build/$f.js";; esac   # gemeinsame Bausteine davor setzen
  npx --yes terser ".build/$f.js" -c -m -f ascii_only=true -o "$f.min.js"
done
echo "Prüfsummen (I im Lader):"
for f in home.min.js galerie.min.js alchemist-kurz.min.js projekt.min.js; do
  echo "  $f  sha384-$(openssl dgst -sha384 -binary "$f" | openssl base64 -A)"
done
[ "$1" = "--test" ] && python3 tests/run.py
echo "Nach dem Commit: V im Lader = neue Commit-Nummer, I = Prüfsumme oben (projekt.min.js: PV und PI im Website-Head). Zuerst nur auf webflow.io veröffentlichen."
