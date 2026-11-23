# Notebook (one page)

Pair: Mohamed Hamlil, Helena Dardha    Instance: small (medium where stated)   Tools: SWI-Prolog 9.0.4, clingo 5.8.2, Python 3.12

## Numerical answers

| Q | Answer |
|-|------------------------------------------------------------|
| 1.1 | On the raw facts: (a) F (`aiguille_croche`→`hauteluce`→`savoie`, no direct fact; 26 such pairs), (b) F, (c) T, (d) F, (E1) F, (E2) F, (E3) T, (E4) T |
| 1.2 | (b) false: `neighbour(combloux,sallanches)`, no `neighbour(sallanches,combloux)`. Also (d): `plateau_des_saix`, `signal_de_bisanne` in no commune; (E1): `les_houches`; (E2): `massif_du_faucigny` (max 1 639 m), `massif_du_giffre` (2 000 m) |
| 2.1 | (E2): ¬Massif(m)∨Summit(f(m)); ¬Massif(m)∨InMassif(f(m),m); ¬Massif(m)∨High(f(m)). (c): ¬Commune(c)∨¬Department(d₁)∨¬Department(d₂)∨¬LocatedIn(c,d₁)∨¬LocatedIn(c,d₂)∨d₁=d₂ |
| 2.2 | (i) mgu {x↦h(a), z↦a}; (ii) fails: y = g(y), occurs check |
| 2.3 | resolvents generated, cap 100 000 (`cap` = stopped at the cap): |
| | n=10: provable naive cap / sos 25 199 / unit **354**; refute naive cap / sos 377 / unit **248**; unprovable naive cap / sos cap / unit **842 (saturated)** |
| | n=12: provable cap / 56 005 / **470**; refute cap / 589 / **346**; unprovable cap / cap / **1 298 (sat.)** |
| | n=14: provable cap / cap / **602**; refute cap / 849 / **460**; unprovable cap / cap / **1 818 (sat.)** |
| 2.4 | Unit wins on every goal: the KB is Horn (each clause ≤ 1 positive literal), where unit resolution is refutation-complete, and a unit resolvent is shorter than its parent. SOS is good on refute (the goal clashes with a fact at once), poor on long chains. Naive drowns in transitivity×transitivity. Unprovable goal: no empty clause; only unit saturates (842 resolvents), which, being complete here, *proves* non-entailment; the others stop at the cap and prove nothing |
| 2.5 | clauses = F + n(n−1)(n−2) + U: 736, 1 338, 2 204 for n = 10, 12, 14, cubic. Whole small (28 entities): 19 696. Medium (501): ≈ 1.25·10⁸. Propositionalisation grounds every triple: hopeless; reason in first order (Prolog) or ground only what is needed (ASP) |
| 3.1 | haute_savoie: [aiguille_croche, arete_de_tricot, montagne_d_anterne, tete_de_la_cicle]; savoie: [aiguille_croche, chard_du_beurre, montagne_d_outray, tete_de_la_cicle]. high_resorts 1500: [flaine, les_saisies]; 2000: [] |
| 3.2 | findall 16, setof 8, count 16: findall/count keep one answer per proof (several resort neighbours; Passy has two resorts), setof sorts and deduplicates. setof with no solution *fails* (findall gives [], count 0). highest_summit(megeve) = aiguille_croche, 2 487 (two altitudes: max takes 2 487), via aggregate_all(max(A,S)); a commune with no known altitude: the predicate fails |
| 3.3 | communes_within(megeve, N): 7, 11, 11 for N = 1, 2, 3 (all 11 others). reachable_naive: answers come, but the search never ends (cycle a→b→a), findall loops. Tabled reachable: 12 answers, terminates. reaches/3: N bounds the depth |
| 3.4 | not_snowy: 3 (domaine_de_praz_sur_arly, plaine_joux, saint_nicolas_de_veroce); without altitude: 2. Add altitude(saint_nicolas_de_veroce,1700): not_snowy drops to 2. NAF is non-monotonic and closed-world: unknown is read as false |
| 3.5 | two_altitudes: aiguille_croche; asymmetric: combloux→sallanches; no department: les_houches; summit_without_massif: none on small (4 on medium). Debatable: "no in_massif fact" ≠ "in no massif" (closed world on incomplete data) |
| 3.6 | see 1.1 |
| 4.1 | k=2: optimum 5 773, 1 stay {les_saisies, saint_nicolas_de_veroce}; k=3: 7 773, 2 stays (+plaine_joux or +flaine, same commune Passy). Without projection, answer sets differ in hidden `step/2` (a resort in a commune with summits of two massifs): medium k=3 gives 185 optimal answer sets for 5 stays. **`#project` acts only with `--project`** in clingo 5.8 |
| 4.2 | −5 773 / −7 773: clingo minimises; #maximize is minimising the opposite sum |
| 4.3 | medium k=3, distinct communes dropped: 15 optimal stays instead of 5, same optimum 22 583 |
| 4.4 | medium k=3: 0.03 s, 5 optimal stays (optimum 22 583), 4 337 atoms, 4 852 rules. Resolution needed 10⁴–10⁵ resolvents for one goal on 14 entities |
| 4.5 | brave: flaine, les_saisies, domaine_de_praz_sur_arly, saint_nicolas_de_veroce; cautious: flaine, les_saisies. + exception(flaine): flaine leaves both. Default negation: a new fact retracts a conclusion; brave = possible, cautious = certain |
| 4.6 | ASP = Prolog on both instances: small 1+1+1 (two altitudes, no department, asymmetric), 0 summit without massif; medium 7 two_altitudes, 4 summit_without_massif. ASP gives the set at once (one model), Prolog one proof at a time |

## Comparison

| | Propositional resolution | Prolog | ASP |
|------|------------|------------|------------|
| Expressiveness | no variables: every instance grounded | Horn clauses + NAF, terms, aggregates | rules + default negation, choice, constraints, optimisation |
| Missing information | must be absent: not provable, not false | closed world: unknown = false | closed world, but choice rules can say "possible" |
| Termination | yes (finite atoms), size explodes | depth-first SLD loops on cycles; tabling fixes it | always (finite grounding); grounding can blow up |
| Explainability | the refutation is a proof trace | the SLD tree / tracer | an answer set, no proof |

## First-order axioms

(a) ∀xyz (L(x,y)∧L(y,z)→L(x,z))  (b) ∀xy (N(x,y)→N(y,x))  (c) ∀c d₁ d₂ (Com(c)∧Dep(d₁)∧Dep(d₂)∧L(c,d₁)∧L(c,d₂)→d₁=d₂)  (d) ∀s (Sum(s)→∃c (Com(c)∧L(s,c)))
(E1) ∀c (Com(c)→∃d (Dep(d)∧L(c,d)))  (E2) ∀m (Mas(m)→∃s (Sum(s)∧InM(s,m)∧High(s)))
(E3) ∃c c′ (Com(c)∧¬∃r (Res(r)∧L(r,c))∧N(c,c′)∧Com(c′)∧∃r′ (Res(r′)∧L(r′,c′)))  (E4) ¬∃r c (Res(r)∧Com(c)∧L(r,c)∧¬∃d (Dep(d)∧L(c,d)))
{T, I, S} has only infinite models (an infinite L-chain; finite ⇒ repeat ⇒ L(x,x)); model (ℕ, <). Instance: (S) false, the region lies in nothing.


