# Part 1: first-order logic

Signature: the entities as constants; `Commune`, `Department`, `Region`, `Summit`,
`Resort`, `Massif`, `High` unary; `LocatedIn`, `InMassif`, `Neighbour` binary.
`High(s)` holds when s rises above 2 400 m.

## 1. Axioms

- (a) Transitivity of LocatedIn:
  ∀x ∀y ∀z ( LocatedIn(x,y) ∧ LocatedIn(y,z) → LocatedIn(x,z) )
- (b) Symmetry of Neighbour:
  ∀x ∀y ( Neighbour(x,y) → Neighbour(y,x) )
- (c) No commune sits in two departments:
  ∀c ∀d₁ ∀d₂ ( Commune(c) ∧ Department(d₁) ∧ Department(d₂) ∧ LocatedIn(c,d₁) ∧ LocatedIn(c,d₂) → d₁ = d₂ )
- (d) No summit is outside every commune:
  ∀s ( Summit(s) → ∃c ( Commune(c) ∧ LocatedIn(s,c) ) )

<!-- reader -->
"At most one" needs equality, (c); "at least one" needs an existential, (d). Together
they would say "exactly one".
<!-- /reader -->

## 2. Formalisations

- (E1) Each commune has its department:
  ∀c ( Commune(c) → ∃d ( Department(d) ∧ LocatedIn(c,d) ) )
- (E2) Each massif holds a summit above 2 400 m:
  ∀m ( Massif(m) → ∃s ( Summit(s) ∧ InMassif(s,m) ∧ High(s) ) )
- (E3) Some commune with no resort borders a commune that has one:
  ∃c ∃c′ ( Commune(c) ∧ ¬∃r ( Resort(r) ∧ LocatedIn(r,c) ) ∧ Neighbour(c,c′)
           ∧ Commune(c′) ∧ ∃r′ ( Resort(r′) ∧ LocatedIn(r′,c′) ) )
- (E4) A resort never sits in a department-less commune:
  ¬∃r ∃c ( Resort(r) ∧ Commune(c) ∧ LocatedIn(r,c) ∧ ¬∃d ( Department(d) ∧ LocatedIn(c,d) ) )
  equivalently ∀r ∀c ( Resort(r) ∧ Commune(c) ∧ LocatedIn(r,c) → ∃d ( Department(d) ∧ LocatedIn(c,d) ) )

<!-- reader -->
Pattern to remember: ∀ goes with →, ∃ goes with ∧. "∀x (Massif(x) ∧ …)" would claim
that everything is a massif.
<!-- /reader -->

## 3. Models of {transitivity, I, S}

(I) ∀x ¬LocatedIn(x,x)    (S) ∀x ∃y LocatedIn(x,y)

**Every model is infinite.** Take a model with domain D and any x₀ ∈ D. By (S) there is
x₁ with LocatedIn(x₀,x₁), then x₂ with LocatedIn(x₁,x₂), and so on: a sequence x₀, x₁, x₂, …
By transitivity, LocatedIn(xᵢ,xⱼ) holds for every i < j. If D were finite, two terms
would be equal, xᵢ = xⱼ with i < j (pigeonhole), so LocatedIn(xᵢ,xᵢ), which (I) forbids.
So the xᵢ are pairwise distinct and D is infinite.

**An infinite model.** D = ℕ, LocatedIn(x,y) iff x < y. Transitive (x<y, y<z ⇒ x<z),
irreflexive (never n<n), serial (n < n+1).

**Does the instance satisfy (S)?** No. Read as an interpretation, the instance is finite
and the region `auvergne_rhone_alpes` lies in nothing: no fact `located_in(auvergne_rhone_alpes, _)`.
It had to fail: the hierarchy has no cycle, so (I) holds, and with transitivity (on the
closure `inside/2`) a finite model cannot satisfy (S), by the argument above. The top of
a finite hierarchy is always a counterexample to (S).

## Q1.1 and Q1.2 on the small instance

The interpretation: LocatedIn = the `located_in/2` facts as given (not their closure),
Neighbour = the `neighbour/2` facts, High(s) = a known altitude of s above 2 400 m.
Checked with Prolog over `data/small/facts.pl` and `prolog/rules.pl` (start with
`swipl data/small/facts.pl prolog/rules.pl`). Each query looks for a counterexample, so
(a)-(d), (E1), (E2) and (E4) are true when it has no answer; (E3) is existential, true when
its query has an answer:

| Formula | Query | On small |
|---|---|---|
| (a) | `located_in(X,Y), located_in(Y,Z), \+ located_in(X,Z).` | 26 answers: false |
| (b) | `asymmetric_neighbour(A,B).` | 1 answer: false |
| (c) | `commune(C), located_in(C,D1), department(D1), located_in(C,D2), department(D2), D1 \== D2.` | none: true |
| (d) | `summit(S), \+ (located_in(S,C), commune(C)).` | 2 answers: false |
| (E1) | `commune_without_department(C).` | 1 answer: false |
| (E2) | `massif(M), \+ (in_massif(S,M), altitude(S,A), A > 2400).` | 2 answers: false |
| (E3) | `commune_without_resort_near_resort(C).` | answers: true |
| (E4) | `resort(R), located_in(R,C), commune_without_department(C).` | none: true |

| Formula | On small | Witness |
|---|---|---|
| (a) transitivity | false | `located_in(aiguille_croche, hauteluce)`, `located_in(hauteluce, savoie)`, but no `located_in(aiguille_croche, savoie)`; true of the closure `inside/2` |
| (b) symmetry | false | `neighbour(combloux, sallanches)` without `neighbour(sallanches, combloux)` |
| (c) at most one department | true | no commune has two department facts |
| (d) a commune per summit | false | `plateau_des_saix` and `signal_de_bisanne` have no `located_in` fact |
| (E1) | false | `les_houches` lies in no department |
| (E2) | false | `massif_du_faucigny` holds only `plateau_des_saix` (1 639 m); `massif_du_giffre` only `montagne_d_anterne` (2 000 m) |
| (E3) | true | `megeve` has no resort and lists `saint_gervais_les_bains`, which has `saint_nicolas_de_veroce` |
| (E4) | true | the communes with a resort (Hauteluce, Passy, Praz-sur-Arly, Saint-Gervais) all lie in a department |

Q1.2: (E1) is false, refuted by `commune(les_houches)` together with the absence of any
`located_in(les_houches, D)` with `department(D)`. A refutation of a universal needs one
counterexample; here the counterexample is a fact plus a missing fact, which is only a
refutation under the closed-world reading of the data.

