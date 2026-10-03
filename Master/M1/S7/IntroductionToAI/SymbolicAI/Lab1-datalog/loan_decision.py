#!/usr/bin/env python3
"""Questions 3-4: the loan rule base, completed from test-pyDatalog.py.

A copy of the staff's starter (kept unchanged beside this file), extended with
the second applicant p2 and rules R4-R45 of handout/Datalog-Rules.pdf.
Run from this folder:  python loan_decision.py
Prints the decision for every applicant.

Three slips in the rule sheet are corrected here: p2's fact is spelled
nbDepedentChildren there (it is nbDependentChildren, as for p1), R20 lacks
its closing parenthesis, and R23's head reads inancialSituation (it is
financialSituation, like R21-R24).
"""
from pyDatalog import pyDatalog


# Initial (binary) predicates (on which facts are built)
pyDatalog.create_terms('age, nbDependentChildren, yearlyIncome, currentAccount, savingsAccount, debtLevel, healthStatus, workStatus, loanPurpose, loanAmount, loanDuration, personalContribution, loanFile')

# Variables for the queries
pyDatalog.create_terms('X, Y, Z')


# Facts for applicant p1 (from the starter)
+age('p1', 35)
+nbDependentChildren('p1', 2)
+yearlyIncome('p1', 60000)
+currentAccount('p1', 10000)
+savingsAccount('p1', 30000)
+debtLevel('p1', 'low')
+healthStatus('p1', 'good')
+workStatus('p1', 'cdi')
+loanPurpose('p1', 'propertypurchase')
+loanAmount('p1', 400000)
+loanDuration('p1', 120)
+personalContribution('p1', 100000)
+loanFile('p1', 'complete')

# Facts for applicant p2 (from the rule sheet)
+age('p2', 30)
+nbDependentChildren('p2', 0)
+yearlyIncome('p2', 40000)
+currentAccount('p2', 10000)
+savingsAccount('p2', 5000)
+debtLevel('p2', 'low')
+healthStatus('p2', 'good')
+workStatus('p2', 'cdd')
+loanPurpose('p2', 'propertypurchase')
+loanAmount('p2', 200000)
+loanDuration('p2', 120)
+personalContribution('p2', 10000)
+loanFile('p2', 'correct')


# Abstraction rules
pyDatalog.create_terms('ageRange, incomeRange, durationRange, contributionRange, amountRange, hasRegularSalary, hasSalary, savings')

# R1-R3: age band, under 30 / 30 to 49 / 50 and over.
ageRange(X, 'young')  <= age(X, Y) & (Y < 30)
ageRange(X, 'medium') <= age(X, Y) & (Y >= 30) & (Y < 50)
ageRange(X, 'senior') <= age(X, Y) & (Y >= 50)

# R4-R6: income band, above 60 000 / 30 001 to 60 000 / 30 000 or less.
incomeRange(X, 'high')   <= yearlyIncome(X, Y) & (Y > 60000)
incomeRange(X, 'medium') <= yearlyIncome(X, Y) & (Y > 30000) & (Y <= 60000)
incomeRange(X, 'low')    <= yearlyIncome(X, Y) & (Y <= 30000)

# R7-R9: loan length in months, up to 36 / 37 to 60 / over 60.
durationRange(X, 'short')  <= loanDuration(X, Y) & (Y <= 36)
durationRange(X, 'medium') <= loanDuration(X, Y) & (Y > 36) & (Y <= 60)
durationRange(X, 'long')   <= loanDuration(X, Y) & (Y > 60)

# R10-R12: personal contribution, under 10 000 / 10 000 to 39 999 / 40 000 and over.
contributionRange(X, 'weak')   <= personalContribution(X, Y) & (Y < 10000)
contributionRange(X, 'medium') <= personalContribution(X, Y) & (Y >= 10000) & (Y < 40000)
contributionRange(X, 'high')   <= personalContribution(X, Y) & (Y >= 40000)

# R13-R15: amount borrowed, under 20 000 / 20 000 to 99 999 / 100 000 and over.
amountRange(X, 'low')    <= loanAmount(X, Y) & (Y < 20000)
amountRange(X, 'medium') <= loanAmount(X, Y) & (Y >= 20000) & (Y < 100000)
amountRange(X, 'high')   <= loanAmount(X, Y) & (Y >= 100000)

# R16: a permanent contract (cdi) means a regular salary.
hasRegularSalary(X) <= workStatus(X, 'cdi')
# R17: a fixed-term contract (cdd) still means a salary.
hasSalary(X) <= workStatus(X, 'cdd')
# R18: a regular salary is in particular a salary.
hasSalary(X) <= hasRegularSalary(X)

# R19: savings are bad when the savings account holds less than twice the current account.
savings(X, 'bad')  <= currentAccount(X, Y) & savingsAccount(X, Z) & (Z / Y < 2)
# R20: savings are good when it holds at least twice the current account.
savings(X, 'good') <= currentAccount(X, Y) & savingsAccount(X, Z) & (Z / Y >= 2)


# Rules defining new predicates
pyDatalog.create_terms('financialSituation, risk, loanQuality, situation')

# R21: any salary with a high income is a good financial situation.
financialSituation(X, 'good') <= hasSalary(X) & incomeRange(X, 'high')
# R22: a regular salary with a medium income is good too.
financialSituation(X, 'good') <= hasRegularSalary(X) & incomeRange(X, 'medium')
# R23: a high contribution towards a low amount is good.
financialSituation(X, 'good') <= contributionRange(X, 'high') & amountRange(X, 'low')
# R24: a medium contribution backed by good savings is good.
financialSituation(X, 'good') <= contributionRange(X, 'medium') & savings(X, 'good')

# R25: medium length, moderate debt and a regular salary is a weak risk.
risk(X, 'weak') <= durationRange(X, 'medium') & debtLevel(X, 'moderate') & hasRegularSalary(X)
# R26: medium length, high debt and a regular salary is a moderate risk.
risk(X, 'moderate') <= durationRange(X, 'medium') & debtLevel(X, 'high') & hasRegularSalary(X)
# R27: a moderate risk is a reasonable one.
risk(X, 'reasonable') <= risk(X, 'moderate')
# R28: a weak risk is a reasonable one.
risk(X, 'reasonable') <= risk(X, 'weak')

# R29: a consumer loan with a complete file is a good loan.
loanQuality(X, 'good') <= loanPurpose(X, 'consumption') & loanFile(X, 'complete')
# R30: a consumer loan with a correct file is a good loan.
loanQuality(X, 'good') <= loanPurpose(X, 'consumption') & loanFile(X, 'correct')
# R31: a property loan with a complete file is a good loan.
loanQuality(X, 'good') <= loanPurpose(X, 'propertypurchase') & loanFile(X, 'complete')
# R32: any other loan with a complete file is a middle loan.
loanQuality(X, 'middle') <= loanPurpose(X, 'other') & loanFile(X, 'complete')
# R33: a property loan with a merely correct file is a middle loan.
loanQuality(X, 'middle') <= loanPurpose(X, 'propertypurchase') & loanFile(X, 'correct')

# R34: young on a permanent contract is a favourable situation.
situation(X, 'favourable') <= ageRange(X, 'young') & workStatus(X, 'cdi')
# R35: middle-aged, permanent contract and in good health is favourable.
situation(X, 'favourable') <= ageRange(X, 'medium') & workStatus(X, 'cdi') & healthStatus(X, 'good')
# R36: senior, in good health and with no dependent child is favourable.
situation(X, 'favourable') <= ageRange(X, 'senior') & healthStatus(X, 'good') & nbDependentChildren(X, 0)


# Decision rules
pyDatalog.create_terms('decision')

# R37: good finances and a good loan: yes.
decision(X, 'yes') <= financialSituation(X, 'good') & loanQuality(X, 'good')
# R38: good finances, loan not good, but a reasonable risk: yes.
decision(X, 'yes') <= financialSituation(X, 'good') & ~loanQuality(X, 'good') & risk(X, 'reasonable')
# R39: good finances, loan not good, risk not reasonable, but a favourable situation: yes.
decision(X, 'yes') <= financialSituation(X, 'good') & ~loanQuality(X, 'good') & ~risk(X, 'reasonable') & situation(X, 'favourable')
# R40: weak risk, good savings and a good loan: yes.
decision(X, 'yes') <= risk(X, 'weak') & savings(X, 'good') & loanQuality(X, 'good')
# R41: weak risk, good savings and a middle loan: yes.
decision(X, 'yes') <= risk(X, 'weak') & savings(X, 'good') & loanQuality(X, 'middle')
# R42: weak risk and good savings, but the loan has no quality at all: no.
decision(X, 'no') <= risk(X, 'weak') & savings(X, 'good') & ~loanQuality(X, Y)
# R43: good finances but nothing else in favour: no.
decision(X, 'no') <= financialSituation(X, 'good') & ~loanQuality(X, 'good') & ~risk(X, 'reasonable') & ~situation(X, 'favourable')
# R44: bad savings, finances not good and a middle loan: no.
decision(X, 'no') <= savings(X, 'bad') & ~financialSituation(X, 'good') & loanQuality(X, 'middle')
# R45: bad savings, finances not good and a moderate risk: no.
decision(X, 'no') <= savings(X, 'bad') & ~financialSituation(X, 'good') & risk(X, 'moderate')


if __name__ == '__main__':
    # Question 3: what the starter printed, now for both applicants.
    print(ageRange(X, Y))
    print()
    # Question 4: the decision for each applicant.
    print(decision(X, Y))
