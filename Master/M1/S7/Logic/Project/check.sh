#!/usr/bin/env bash
# check.sh: does the hand-in run, and is it all there?
#
# A tenth of the grade is "the project runs and follows the required
# structure", so this runs the statement's own commands on every part and
# lists what is still missing. It works on a copy of solution/alpes-advisor/
# in .check/, so nothing it runs (kb.py writes its extract into the folder
# it is run from) lands in the hand-in tree.
#
# Usage:  ./check.sh            from this folder, with python3, swipl, clingo
#         PYTHON=python ./check.sh   to name another interpreter
# Exit:   0 when every check passes, 1 otherwise; each line says which.
#
# Needs Python 3.10+, SWI-Prolog 9+ and clingo 5.5+ (the statement's
# Setup). Without a clingo command, it uses `python -m clingo`, as the
# statement says to.

set -u
here=$(cd "$(dirname "$0")" && pwd)
src=$here/solution/alpes-advisor
work=$here/.check
PYTHON=${PYTHON:-python3}
failures=0

pass() { printf '  ok    %s\n' "$1"; }
fail() { printf '  FAIL  %s\n' "$1"; failures=$((failures + 1)); }
# Prints a command's error output under its line, indented, so a failure
# says why without a second run.
show() { [ -s "$1" ] && sed "s/^/          /" "$1" | tail -4; }

if command -v clingo >/dev/null 2>&1; then clingo=(clingo)
else clingo=("$PYTHON" -m clingo); fi

rm -rf "$work" && cp -r "$src" "$work" && cd "$work" || exit 1
err=$work/.stderr

echo "Tools"
"$PYTHON" -c 'import sys; assert sys.version_info >= (3, 10)' 2>/dev/null \
    && pass "$("$PYTHON" --version 2>&1)" || fail "Python 3.10+ ($PYTHON)"
swipl --version >/dev/null 2>&1 \
    && pass "$(swipl --version)" || fail "SWI-Prolog 9+ (swipl)"
"${clingo[@]}" --version >/dev/null 2>&1 \
    && pass "$("${clingo[@]}" --version | head -1)" || fail "clingo 5.5+"

# The tree the statement requires; the extension is added to one of these.
echo "Structure"
for f in fol/axioms.md resolution/kb.py resolution/resolution.py \
         prolog/rules.pl asp/params.lp asp/stay.lp asp/default.lp \
         asp/quality.lp notebook/notebook.md \
         data/small/facts.pl data/small/facts.lp \
         data/medium/facts.pl data/medium/facts.lp; do
    [ -f "$f" ] && pass "$f" || fail "$f is missing"
done

# Loads the rules over each instance. A load error or warning fails the
# check: a warning (a singleton, a clause not together) is usually a bug.
echo "Prolog, Part 3"
for size in small medium; do
    if swipl --on-error=status --on-warning=status -g halt \
            "data/$size/facts.pl" prolog/rules.pl 2>"$err"; then
        pass "rules.pl loads over data/$size"
    else
        fail "rules.pl over data/$size"; show "$err"
    fi
done

# Grounds and solves each ASP part over each instance. clingo's exit code is
# a bit field: 10 satisfiable, 20 unsatisfiable, 30 with the search finished,
# 0 unknown; anything else (65 is an error) means the program did not run.
echo "ASP, Part 4"
for size in small medium; do
    for part in "asp/params.lp asp/stay.lp" "asp/params.lp asp/default.lp" \
                "asp/quality.lp"; do
        # shellcheck disable=SC2086  # $part is a list of files on purpose
        "${clingo[@]}" "data/$size/facts.lp" $part 1 >/dev/null 2>"$err"
        case $? in
            0|10|20|30) pass "${part//asp\//} over data/$size" ;;
            *) fail "${part//asp\//} over data/$size"; show "$err" ;;
        esac
    done
done

# Builds the 10-entity extract and asks the prover one question per
# strategy. Until Part 2 is written the skeleton raises NotImplementedError.
echo "Resolution, Part 2"
if "$PYTHON" resolution/kb.py data/small/facts.pl 10 >/dev/null 2>"$err"; then
    pass "kb.py writes extract_10.txt"
    goal=$(grep -v '^#' extract_10.txt | grep -m1 -oE '^LocatedIn\([^ ]+\)')
    for strategy in naive sos unit; do
        if "$PYTHON" resolution/resolution.py extract_10.txt prove "$goal" \
                "$strategy" >/dev/null 2>"$err"; then
            pass "prove $goal, $strategy"
        else
            fail "prove $goal, $strategy"; show "$err"
        fi
    done
else
    fail "kb.py"; show "$err"
fi

# The deliverables that are not code: the statement's last section.
echo "Deliverables"
[ -f notebook/notebook.pdf ] && pass "notebook/notebook.pdf" \
    || fail "notebook/notebook.pdf, the one-page export of notebook.md"
compgen -G 'resolution/*.pdf' >/dev/null || compgen -G 'resolution/*.jpg' \
    >/dev/null || compgen -G 'resolution/*.png' >/dev/null \
    && pass "the hand proofs in resolution/" \
    || fail "the hand proofs of Part 2, a scan or PDF in resolution/"

echo
if [ "$failures" -eq 0 ]; then echo "All checks pass."
else echo "$failures check(s) fail."; fi
[ "$failures" -eq 0 ]
