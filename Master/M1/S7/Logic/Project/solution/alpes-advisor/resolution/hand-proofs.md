# Part 2: Resolution by hand

Alpes Advisor · Mohamed Hamlil, Helena Dardha

## 1. Clausal forms (Q2.1)

**(E2)** ∀m ( Massif(m) → ∃s ( Summit(s) ∧ InMassif(s,m) ∧ High(s) ) )

1. Remove →: ∀m ( ¬Massif(m) ∨ ∃s ( Summit(s) ∧ InMassif(s,m) ∧ High(s) ) )
2. Skolemise: ∃s lies under ∀m, so s becomes a function of m, written f(m)
   ( f is a new function symbol: "a high summit chosen for massif m" ).
3. Distribute ∨ over ∧, drop ∀. Three clauses:
   - C1: ¬Massif(m) ∨ Summit(f(m))
   - C2: ¬Massif(m) ∨ InMassif(f(m), m)
   - C3: ¬Massif(m) ∨ High(f(m))

**(c)** ∀c ∀d₁ ∀d₂ ( Commune(c) ∧ Department(d₁) ∧ Department(d₂) ∧ LocatedIn(c,d₁) ∧ LocatedIn(c,d₂) → d₁ = d₂ )

No existential, so no Skolem function. ¬(A ∧ B) ≡ ¬A ∨ ¬B gives one clause:
- C4: ¬Commune(c) ∨ ¬Department(d₁) ∨ ¬Department(d₂) ∨ ¬LocatedIn(c,d₁) ∨ ¬LocatedIn(c,d₂) ∨ d₁ = d₂

`kb.py` instantiates it on distinct department constants, where d₁ = d₂ is false, so the
propositional version drops the equality and the type literals:
¬LocatedIn(c,d₁) ∨ ¬LocatedIn(c,d₂).

## 2. Unifications (Q2.2)

`s vs. t` reads "can s and t be made equal by one substitution?"

**(i)** Neighbour(x, g(a)) vs. Neighbour(h(z), g(z))
- argument 1: x = h(z), so σ = {x ↦ h(z)}
- argument 2: g(a) = g(z), so a = z, so σ = {x ↦ h(a), z ↦ a}
- **unifiable**, mgu {x ↦ h(a), z ↦ a}; both become Neighbour(h(a), g(a)).

**(ii)** LocatedIn(f(x), y) vs. LocatedIn(f(a), g(y))
- argument 1: f(x) = f(a), so σ = {x ↦ a}
- argument 2: y = g(y): y occurs in g(y), the **occurs check** fails
  ( no finite term t satisfies t = g(t) ).
- **not unifiable.**

## 3. A refutation by hand

Goal: the summit `aiguille_croche` lies in the region `auvergne_rhone_alpes`.
Abbreviations: ac = aiguille_croche, mg = megeve, hs = haute_savoie, ara = auvergne_rhone_alpes,
L = LocatedIn.

Useful clauses only:

| # | Clause | Origin |
|---|---|---|
| 1 | L(ac, mg) | fact |
| 2 | L(mg, hs) | fact |
| 3 | L(hs, ara) | fact |
| 4 | ¬L(x,y) ∨ ¬L(y,z) ∨ L(x,z) | transitivity (a) |
| 5 | ¬L(ac, ara) | negated goal |

| Step | Resolve | Unifier | Resolvent |
|---|---|---|---|
| 6 | 5 with 4 | {x ↦ ac, z ↦ ara} | ¬L(ac,y) ∨ ¬L(y,ara) |
| 7 | 6 with 1 | {y ↦ mg} | ¬L(mg, ara) |
| 8 | 7 with 4 (renamed x′,y′,z′) | {x′ ↦ mg, z′ ↦ ara} | ¬L(mg,y′) ∨ ¬L(y′,ara) |
| 9 | 8 with 2 | {y′ ↦ hs} | ¬L(hs, ara) |
| 10 | 9 with 3 | {} | □ (empty clause) |

The empty clause means {1, …, 5} is unsatisfiable, so {1, …, 4} ⊨ L(ac, ara).
Every step used the negated goal or one of its descendants: this proof is in the
set-of-support style, which is why `sos` finds it.
