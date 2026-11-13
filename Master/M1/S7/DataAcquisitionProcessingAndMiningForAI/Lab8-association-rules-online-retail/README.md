# Lab8: association rules on Online Retail

The second mining step, and the course's last lab, take-home only. The sales of a UK online shop are turned from a
long table of line items into a basket table, one row per invoice; Apriori from `mlxtend` finds the frequent
itemsets and the rules; halving the support threshold shows what it costs; and the rules are read for the ones that
describe how the shop records its sales rather than what customers buy. Then Apriori is written by hand.

## State

Not started: `handout/` holds the staff's notebook as it came in the week 8 bundle. Exercises 1, 2, 3, 4 and 7 are
required; 0 and 5 are solved; 6 and 8 are optional. The notebook's last section asks the project to report its top
rules by lift with their support, and is answered in the project, not here.

## Layout

- `handout/` holds the subject notebook with its blanks and, in `data/raw/`, the dataset.

## What the handout provides

`handout/lab8.ipynb` and `handout/data/raw/online_retail.xlsx`, both byte for byte from the week 8 bundle. The file
is UCI Online Retail: 541 909 line items of a UK online shop, December 2010 to December 2011, in 8 columns
(`InvoiceNo`, `StockCode`, `Description`, `Quantity`, `InvoiceDate`, `UnitPrice`, `CustomerID`, `Country`). The
notebook reads it from `../../data/raw`, the bundle's layout; Exercise 0 saves a Parquet copy beside it on the first
run.
