# Test of the audit procedure with planted answers (27 Dec 2026)

Written after all main results were known and prompted by a reader's question: how do we know that the audit itself is correct? Not known when this file was hashed: every number below. The test runs the functions of the audit (`multimodel.index`, `multimodel.rate`, `multimodel.marks`, `published.mirbit`), not copies of them.

Models: the oesophagus, liver, stomach and bladder indices, formulas and cut-offs unchanged. Source of samples: cancers of the own type in GSE211692 (-20 C route). Cancer-free group: outside controls of GSE211692. Group sizes follow the real test: 49, 52, 50 and 120. 1,000 draws, seed 0.

## A. No difference planted
Cancers of one route are divided at random into a fake route of the real size and the rest.
Pass, for each index: the mark "misses cancers" in at most 5% of draws, and a two-sided Fisher test between the two parts below 0.05 in at most 7% of draws.

## B. Known shift planted
Each microRNA of a formula is moved against the sign of its weight by 0, 0.25, 0.5, 1 and 2 log2 units in all cancers. The expected number of found cancers is computed apart from the audit code, sample by sample.
Pass: the count of the audit equals the expected count for every index and shift, and shift 0 gives the unplanted count.

## C. Known sensitivity planted, at the real group size
Cancers found by the formula are drawn; each is replaced by a copy that the formula must miss, with a chance that gives a true sensitivity of 5%, 20%, 50% or 90%.
Pass, for each index: the mark in at least 95% of draws at 5% and 20%, and in at most 5% of draws at 50% and 90%.

## D. Transplant between datasets
1. The values of cancers of the -20 C route are written into the rows of the cancers of the -80 C dataset (GSE59856, bladder GSE201359) and the audit of that dataset is run. Pass: it finds as many cancers as the same samples give in their own dataset, and the calls for cancer-free people do not change.
2. The values of the -80 C cancers are written into rows of GSE211692. Pass: the count equals that of the real audit.
This tests the reading of columns and labels. It cannot show an error inside the deposited files.

## E. miRBiT
1. A constant between -2 and 2, different for each sample, is added to all its microRNAs. Pass: no call changes.
2. The first member of every pair is lowered below the second. Pass: no sample is called cancer.

## Reading
All parts pass: "the audit gives the planted answer". Any failure is reported with the part and the index, and the audit code is examined before any other use. The test says nothing about the cause of the real failures.
