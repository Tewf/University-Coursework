#!/usr/bin/env bash
# Rebuild submission/alpes-advisor/ from solution/alpes-advisor/, holding only
# the items the Moodle page allows; then zip it with:
#   cd submission && zip -r alpes-advisor.zip alpes-advisor
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
src="$here/../solution/alpes-advisor"
out="$here/alpes-advisor"
rm -rf "$out"
mkdir -p "$out"/{fol,resolution,prolog,asp,notebook}
cp -r "$src/data" "$out/data"
cp "$src/fol/axioms.md" "$out/fol/"
cp "$src/resolution/kb.py" "$src/resolution/resolution.py" "$src/resolution/hand-proofs.pdf" "$out/resolution/"
cp "$src/prolog/rules.pl" "$out/prolog/"
cp "$src"/asp/{params,stay,default,quality}.lp "$out/asp/"
cp "$src/notebook/notebook.md" "$src/notebook/notebook.pdf" "$out/notebook/"
# Reader-only blocks (they restate the task or teach a language) are removed from the
# copies: lines between "% [reader]" and "% [/reader]" (.pl, .lp), "[reader]" and
# "[/reader]" (docstring in .py), "<!-- reader -->" and "<!-- /reader -->" (.md),
# markers included.
strip_reader() {
  sed -i -E '/^(% )?\[reader\]$|^<!-- reader -->$/,/^(% )?\[\/reader\]$|^<!-- \/reader -->$/d' "$1"
}
for f in "$out/fol/axioms.md" "$out/resolution/resolution.py" "$out/prolog/rules.pl" "$out"/asp/*.lp; do
  strip_reader "$f"
done
find "$out" -type f | sed "s|$here/||" | sort
