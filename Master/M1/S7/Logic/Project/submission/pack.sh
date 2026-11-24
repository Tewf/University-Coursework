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
find "$out" -type f | sed "s|$here/||" | sort
