#!/usr/bin/env python3
"""Propositional resolution prover, by refutation (Part 2).

Usage: python resolution/resolution.py extract_10.txt prove "LocatedIn(mont_charvin_q3321741,auvergne_rhone_alpes)" sos
       python resolution/resolution.py extract_10.txt refute "LocatedIn(manigod,savoie)" unit
Modes:      prove X  -> the clause -X is added (refutation)   |   refute X -> the clause X is added
Strategies: naive | sos | unit
A clause is a frozenset of integers (atom i > 0, negative literal = -i). The empty clause is frozenset().

HOW TO RUN (from alpes-advisor/)
  python resolution/kb.py data/small/facts.pl 10      # writes extract_10.txt (10 entities)
  python resolution/resolution.py extract_10.txt prove "LocatedIn(aiguille_croche,auvergne_rhone_alpes)" unit
  The three goals of the notebook (Q2.3):
    provable    prove  "LocatedIn(aiguille_croche,auvergne_rhone_alpes)"
    false       refute "LocatedIn(megeve,savoie)"   (megeve is in haute_savoie: uniqueness)
    unprovable  prove  "LocatedIn(les_houches,haute_savoie)"   (les_houches has no department)

[reader]
REFUTATION IN ONE LINE: to show KB |= G, add not-G and derive the empty clause.
  Resolution: from (A or l) and (B or not-l) derive (A or B). Empty clause = contradiction.
[/reader]

RESULTS (resolvents generated, cap 100 000; "cap" = stopped at the cap, proves nothing)
            provable              refute                unprovable
  n   clauses  naive  sos    unit    naive  sos  unit    naive  sos  unit
  10    736    cap  25 199   354     cap    377  248     cap    cap   842 (saturated)
  12  1 338    cap  56 005   470     cap    589  346     cap    cap  1 298 (saturated)
  14  2 204    cap    cap    602     cap    849  460     cap    cap  1 818 (saturated)
  clauses = facts + n(n-1)(n-2) transitivity + 5 uniqueness   (cubic in n)
  whole small, extrapolated with n = 28: 19 696 clauses (the notebook's figure);
  medium (501): about 1.25e8 -> hopeless.
  (kb.py run with 28 keeps only 22 entities: 9 276 clauses = 24 + 22*21*20 + 12.)
  Unit wins: the KB is Horn, where unit resolution is complete, and unit resolvents
  shrink. Unprovable goal: no empty clause; only unit SATURATES (nothing new to
  derive), which, being complete on Horn clauses, shows the goal does not follow.
"""
import sys, time


def load(path):
    """PROVIDED: reads the clause file. Returns (list of clauses, dict atom -> integer)."""
    atoms, kb = {}, []
    for line in open(path, encoding="utf-8"):
        if line.startswith("#"):
            continue
        c = set()
        for l in line.split("#")[0].split():
            i = atoms.setdefault(l.lstrip("-"), len(atoms) + 1)
            c.add(-i if l.startswith("-") else i)
        kb.append(frozenset(c))
    return kb, atoms


def resolve(c1, c2):
    """Return the list of resolvents of c1 and c2 (frozensets), without tautologies.

    One resolvent for each literal l of c1 whose opposite -l is in c2: (c1 - {l}) | (c2 - {-l}).
    A resolvent holding both a literal and its opposite is true in every model, so it is
    dropped. [] means the clauses do not clash; [frozenset()] means they contradict."""
    out = []
    for l in c1:
        if -l in c2:
            r = (c1 - {l}) | (c2 - {-l})
            if not any(-x in r for x in r) and r not in out:
                out.append(frozenset(r))
    return out


def prove(kb, goal, strategy, cap=100_000):
    """Refutation by the given-clause loop. goal = the clause(s) to refute (for "prove X",
    the clause -X). Returns (found: bool, number of resolvents generated: int).

    Each round takes the oldest unprocessed clause (the "given" clause, first in, first
    out, so the search is breadth-first and complete) and resolves it with every clause
    already processed, as the strategy allows:
      naive  every pair; start with kb and goal all unprocessed;
      sos    kb is processed from the start and never resolved with itself; only the set of
             support (the goal, then every resolvent) is given, so each step uses it;
      unit   a pair only when one of the two clauses has exactly one literal.
    A resolvent already seen is counted as generated but not kept, which makes the search
    finite: there are finitely many clauses over finitely many atoms. The search stops on
    the empty clause, on saturation (nothing left to give) or after cap resolvents."""
    if strategy not in ("naive", "sos", "unit"):
        raise ValueError(f"unknown strategy {strategy!r}: naive, sos or unit")
    goal = [frozenset(c) for c in goal]
    seen = set(kb) | set(goal)
    if strategy == "sos":
        processed, todo = list(dict.fromkeys(kb)), list(dict.fromkeys(goal))
    else:
        processed, todo = [], list(dict.fromkeys(list(kb) + goal))
    generated, head = 0, 0
    while head < len(todo):
        given = todo[head]
        head += 1
        for other in processed + [given]:
            if strategy == "unit" and len(given) != 1 and len(other) != 1:
                continue
            for r in resolve(given, other):
                generated += 1
                if not r:
                    return True, generated
                if r not in seen:
                    seen.add(r)
                    todo.append(r)
                if generated >= cap:
                    return False, generated
        processed.append(given)
    return False, generated


if __name__ == "__main__":
    file, mode, atom, strat = sys.argv[1:5]
    kb, atoms = load(file)
    if (atom not in atoms) :
        sys.exit(f"The goal {atom} is not an atom of the provided KB")
    i = atoms[atom]
    goal = [frozenset([-i if mode == "prove" else i])]
    t0 = time.time()
    found, gen = prove(kb, goal, strat)
    print(f"{strat}: {'empty clause' if found else 'no contradiction'} | resolvents generated: {gen} | {time.time()-t0:.2f}s")
