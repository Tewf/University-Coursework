#!/usr/bin/env python3
"""Question 5: the loan rule base again, each rule carrying its own name.

Every derived predicate gets one more argument E, the explanation. A rule whose
body only reads input facts sets E to its name ('R5'); a rule that calls other
derived predicates sets E to (name, what they returned), in body order, with
'~' standing for each negated condition, which by nature has no trail of its
own. The facts are the ones of loan_decision.py, imported rather than copied;
the predicates below have one more argument than the ones there, so pyDatalog
keeps them apart.
Run from this folder:  python loan_decision_explained.py
"""
from pyDatalog import pyDatalog

import loan_decision  # noqa: F401  (asserts p1's and p2's facts)

pyDatalog.create_terms('age, nbDependentChildren, yearlyIncome, currentAccount, savingsAccount, debtLevel, healthStatus, workStatus, loanPurpose, loanAmount, loanDuration, personalContribution, loanFile')
# N1-N3 stand for the free trail inside a negated condition, never read back.
pyDatalog.create_terms('X, Y, Z, E, E1, E2, E3, N1, N2, N3')


# Abstraction rules: their bodies read facts only, so E is the rule's name.
pyDatalog.create_terms('ageRange, incomeRange, durationRange, contributionRange, amountRange, hasRegularSalary, hasSalary, savings')

# R1-R3: age band.
ageRange(X, 'young', 'R1')  <= age(X, Y) & (Y < 30)
ageRange(X, 'medium', 'R2') <= age(X, Y) & (Y >= 30) & (Y < 50)
ageRange(X, 'senior', 'R3') <= age(X, Y) & (Y >= 50)

# R4-R6: income band.
incomeRange(X, 'high', 'R4')   <= yearlyIncome(X, Y) & (Y > 60000)
incomeRange(X, 'medium', 'R5') <= yearlyIncome(X, Y) & (Y > 30000) & (Y <= 60000)
incomeRange(X, 'low', 'R6')    <= yearlyIncome(X, Y) & (Y <= 30000)

# R7-R9: loan length band.
durationRange(X, 'short', 'R7')  <= loanDuration(X, Y) & (Y <= 36)
durationRange(X, 'medium', 'R8') <= loanDuration(X, Y) & (Y > 36) & (Y <= 60)
durationRange(X, 'long', 'R9')   <= loanDuration(X, Y) & (Y > 60)

# R10-R12: personal contribution band.
contributionRange(X, 'weak', 'R10')   <= personalContribution(X, Y) & (Y < 10000)
contributionRange(X, 'medium', 'R11') <= personalContribution(X, Y) & (Y >= 10000) & (Y < 40000)
contributionRange(X, 'high', 'R12')   <= personalContribution(X, Y) & (Y >= 40000)

# R13-R15: amount band.
amountRange(X, 'low', 'R13')    <= loanAmount(X, Y) & (Y < 20000)
amountRange(X, 'medium', 'R14') <= loanAmount(X, Y) & (Y >= 20000) & (Y < 100000)
amountRange(X, 'high', 'R15')   <= loanAmount(X, Y) & (Y >= 100000)

# R16: a permanent contract means a regular salary.
hasRegularSalary(X, 'R16') <= workStatus(X, 'cdi')
# R17: a fixed-term contract means a salary.
hasSalary(X, 'R17') <= workStatus(X, 'cdd')
# R18: a regular salary is a salary; keeps R16's trail.
hasSalary(X, E) <= hasRegularSalary(X, E1) & (E == ('R18', E1))

# R19: savings below twice the current account are bad.
savings(X, 'bad', 'R19')  <= currentAccount(X, Y) & savingsAccount(X, Z) & (Z / Y < 2)
# R20: savings of at least twice the current account are good.
savings(X, 'good', 'R20') <= currentAccount(X, Y) & savingsAccount(X, Z) & (Z / Y >= 2)


# Rules defining new predicates: E nests the trails of the rules they call.
pyDatalog.create_terms('financialSituation, risk, loanQuality, situation')

# R21: any salary and a high income.
financialSituation(X, 'good', E) <= hasSalary(X, E1) & incomeRange(X, 'high', E2) & (E == ('R21', (E1, E2)))
# R22: a regular salary and a medium income.
financialSituation(X, 'good', E) <= hasRegularSalary(X, E1) & incomeRange(X, 'medium', E2) & (E == ('R22', (E1, E2)))
# R23: a high contribution towards a low amount.
financialSituation(X, 'good', E) <= contributionRange(X, 'high', E1) & amountRange(X, 'low', E2) & (E == ('R23', (E1, E2)))
# R24: a medium contribution and good savings.
financialSituation(X, 'good', E) <= contributionRange(X, 'medium', E1) & savings(X, 'good', E2) & (E == ('R24', (E1, E2)))

# R25: medium length, moderate debt (a fact) and a regular salary: weak risk.
risk(X, 'weak', E) <= durationRange(X, 'medium', E1) & debtLevel(X, 'moderate') & hasRegularSalary(X, E2) & (E == ('R25', (E1, E2)))
# R26: medium length, high debt (a fact) and a regular salary: moderate risk.
risk(X, 'moderate', E) <= durationRange(X, 'medium', E1) & debtLevel(X, 'high') & hasRegularSalary(X, E2) & (E == ('R26', (E1, E2)))
# R27: a moderate risk is reasonable.
risk(X, 'reasonable', E) <= risk(X, 'moderate', E1) & (E == ('R27', E1))
# R28: a weak risk is reasonable.
risk(X, 'reasonable', E) <= risk(X, 'weak', E1) & (E == ('R28', E1))

# R29-R33: loan quality from purpose and file, both facts.
loanQuality(X, 'good', 'R29')   <= loanPurpose(X, 'consumption') & loanFile(X, 'complete')
loanQuality(X, 'good', 'R30')   <= loanPurpose(X, 'consumption') & loanFile(X, 'correct')
loanQuality(X, 'good', 'R31')   <= loanPurpose(X, 'propertypurchase') & loanFile(X, 'complete')
loanQuality(X, 'middle', 'R32') <= loanPurpose(X, 'other') & loanFile(X, 'complete')
loanQuality(X, 'middle', 'R33') <= loanPurpose(X, 'propertypurchase') & loanFile(X, 'correct')

# R34: young on a permanent contract.
situation(X, 'favourable', E) <= ageRange(X, 'young', E1) & workStatus(X, 'cdi') & (E == ('R34', E1))
# R35: middle-aged, permanent contract, good health.
situation(X, 'favourable', E) <= ageRange(X, 'medium', E1) & workStatus(X, 'cdi') & healthStatus(X, 'good') & (E == ('R35', E1))
# R36: senior, good health, no dependent child.
situation(X, 'favourable', E) <= ageRange(X, 'senior', E1) & healthStatus(X, 'good') & nbDependentChildren(X, 0) & (E == ('R36', E1))


# Decision rules: a negated condition shows as '~' in the trail.
pyDatalog.create_terms('decision')

# R37: good finances and a good loan: yes.
decision(X, 'yes', E) <= financialSituation(X, 'good', E1) & loanQuality(X, 'good', E2) & (E == ('R37', (E1, E2)))
# R38: good finances, loan not good, reasonable risk: yes.
decision(X, 'yes', E) <= financialSituation(X, 'good', E1) & ~loanQuality(X, 'good', N1) & risk(X, 'reasonable', E3) & (E == ('R38', (E1, '~', E3)))
# R39: good finances, loan not good, risk not reasonable, favourable situation: yes.
decision(X, 'yes', E) <= financialSituation(X, 'good', E1) & ~loanQuality(X, 'good', N1) & ~risk(X, 'reasonable', N2) & situation(X, 'favourable', E3) & (E == ('R39', (E1, '~', '~', E3)))
# R40: weak risk, good savings, good loan: yes.
decision(X, 'yes', E) <= risk(X, 'weak', E1) & savings(X, 'good', E2) & loanQuality(X, 'good', E3) & (E == ('R40', (E1, E2, E3)))
# R41: weak risk, good savings, middle loan: yes.
decision(X, 'yes', E) <= risk(X, 'weak', E1) & savings(X, 'good', E2) & loanQuality(X, 'middle', E3) & (E == ('R41', (E1, E2, E3)))
# R42: weak risk, good savings, no loan quality at all: no.
decision(X, 'no', E) <= risk(X, 'weak', E1) & savings(X, 'good', E2) & ~loanQuality(X, Y, N1) & (E == ('R42', (E1, E2, '~')))
# R43: good finances and nothing else in favour: no.
decision(X, 'no', E) <= financialSituation(X, 'good', E1) & ~loanQuality(X, 'good', N1) & ~risk(X, 'reasonable', N2) & ~situation(X, 'favourable', N3) & (E == ('R43', (E1, '~', '~', '~')))
# R44: bad savings, finances not good, middle loan: no.
decision(X, 'no', E) <= savings(X, 'bad', E1) & ~financialSituation(X, 'good', N1) & loanQuality(X, 'middle', E3) & (E == ('R44', (E1, '~', E3)))
# R45: bad savings, finances not good, moderate risk: no.
decision(X, 'no', E) <= savings(X, 'bad', E1) & ~financialSituation(X, 'good', N1) & risk(X, 'moderate', E3) & (E == ('R45', (E1, '~', E3)))


if __name__ == '__main__':
    print(decision(X, Y, E))
