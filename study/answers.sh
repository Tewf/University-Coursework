#!/usr/bin/env bash
# answers.sh: reruns every number the notebook quotes, on both instances.
# Study aid, outside the hand-in tree; needs swipl, python3 and clingo (m1ai has clingo).
# Usage: study/answers.sh            from the Project folder
set -u
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../solution/alpes-advisor" || exit 1
CLINGO=${CLINGO:-clingo}
command -v "$CLINGO" >/dev/null || CLINGO="python3 -m clingo"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
asp() { $CLINGO "$@" 2>&1 | grep -E '^(stay|snowy|inconsistency)|^Optimization :|Optimal|Models|^Time'; }
last() { $CLINGO "$@" 2>&1 | grep -A1 '^Answer' | tail -1; }

echo "== Parts 1 and 3, Prolog on small"
swipl data/small/facts.pl prolog/rules.pl "$here/answers.pl"

echo "== Q3.4: one more altitude fact, for a resort whose altitude was unknown"
{ cat data/small/facts.pl; echo "altitude(saint_nicolas_de_veroce, 1700)."; } > "$tmp/facts_plus.pl"
# swipl reads options only before the first file: later ones go to the program as argv.
swipl -q -g 'findall(R, not_snowy(R), L), format("not_snowy after the fact: ~w~n", [L])' -t halt \
  "$tmp/facts_plus.pl" prolog/rules.pl </dev/null

echo "== Part 2, resolution (n = 10, 12, 14)"
cd "$tmp" && for n in 10 12 14; do
  python3 "$OLDPWD/resolution/kb.py" "$OLDPWD/data/small/facts.pl" "$n"
  for g in "prove LocatedIn(aiguille_croche,auvergne_rhone_alpes)" "refute LocatedIn(megeve,savoie)" \
           "prove LocatedIn(les_houches,haute_savoie)"; do
    for s in naive sos unit; do printf '  n=%s %-55s ' "$n" "$g"
      python3 "$OLDPWD/resolution/resolution.py" "extract_$n.txt" $g "$s"; done; done; done
cd "$OLDPWD"

echo "== Part 4, ASP (--project makes #project take effect)"
for inst in small medium; do for k in 2 3; do echo "-- $inst, k=$k"
  asp data/$inst/facts.lp asp/params.lp asp/stay.lp 0 --opt-mode=optN -c k=$k --project | grep -v '^stay'
done; done
echo "-- medium, k=3, without #project/--project (answer sets, not stays)"
asp data/medium/facts.lp asp/params.lp asp/stay.lp 0 --opt-mode=optN -c k=3 | grep -v '^stay'
grep -v 'R1 != R2, resort_commune' asp/stay.lp > "$tmp/stay_nocommune.lp"
echo "-- medium, k=3, without distinct communes"
asp data/medium/facts.lp asp/params.lp "$tmp/stay_nocommune.lp" 0 --opt-mode=optN -c k=3 --project | grep -v '^stay'
echo "-- default rule on small: brave, then cautious; then with exception(flaine)"
last data/small/facts.lp asp/params.lp asp/default.lp 0 --enum-mode=brave
last data/small/facts.lp asp/params.lp asp/default.lp 0 --enum-mode=cautious
echo "exception(flaine)." > "$tmp/exception.lp"
last data/small/facts.lp asp/params.lp asp/default.lp "$tmp/exception.lp" 0 --enum-mode=brave
last data/small/facts.lp asp/params.lp asp/default.lp "$tmp/exception.lp" 0 --enum-mode=cautious
echo "-- quality on small, then counts on medium"
last data/small/facts.lp asp/quality.lp | tr ' ' '\n'
last data/medium/facts.lp asp/quality.lp | tr ' ' '\n' | sed 's/inconsistency(\([a-z_]*\),.*/\1/' | sort | uniq -c
