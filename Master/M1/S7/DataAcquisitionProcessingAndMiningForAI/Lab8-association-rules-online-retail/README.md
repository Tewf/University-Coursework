# Lab8: association rules on Online Retail

The second mining step, and the course's last lab, take-home only. The sales of a UK online shop are turned from a
long table of line items into a basket table, one row per invoice; Apriori from `mlxtend` finds the frequent
itemsets and the rules; halving the support threshold shows what it costs; and the rules are read for the ones that
describe how the shop records its sales rather than what customers buy. Then Apriori is written by hand.

## State

Done: the required Exercises 1, 2, 3, 4 and 7 and the optional 6 and 8, in the hand-in `solution/lab8.ipynb`, run
top to bottom in the `m1ai` kernel (mlxtend 0.23.4). France gives 392 invoices × 1 564 items and 195 frequent
itemsets at 5 %; the UK, 18 194 × 4 058 (75 MB), 392 itemsets at 2 % and 2 130 at 1 %, where Apriori took 9.1 s and
FP-Growth 30.9 s for identical results. The most confident UK rules all end in DOTCOM POSTAGE, the shipping line of
web orders: an artefact of how the shop records sales. The scratch Apriori matches the lecture's five baskets (nine
itemsets, one of two $C_3$ candidates pruned) and `mlxtend` on France; the scratch rules match `association_rules`.
Its explained book, `solution-explained/`, has seven chapters and the vault recap. Exercises 0 and 5 came solved. The notebook's last section asks the project to report its top
rules by lift with their support, and is answered in the project, not here.

## Layout

- `handout/` holds the subject notebook with its blanks and, in `data/raw/`, the dataset.
- `solution-explained/` is the book: `quarto render` there, in `m1ai` (kernel `datacq`); the result in `_book/`.
- `solution/lab8.ipynb` is the hand-in; `solution/data/raw/` links the handout's dataset, and the Parquet copy
  Exercise 0 writes there is ignored.

## What the handout provides

`handout/lab8.ipynb` and `handout/data/raw/online_retail.xlsx`, both byte for byte from the week 8 bundle. The file
is UCI Online Retail: 541 909 line items of a UK online shop, December 2010 to December 2011, in 8 columns
(`InvoiceNo`, `StockCode`, `Description`, `Quantity`, `InvoiceDate`, `UnitPrice`, `CustomerID`, `Country`). The
notebook reads it from `../../data/raw`, the bundle's layout; Exercise 0 saves a Parquet copy beside it on the first
run.
