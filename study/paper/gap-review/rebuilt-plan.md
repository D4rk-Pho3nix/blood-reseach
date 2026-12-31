# The rebuilt model by route, and the value distribution for two models (29 Dec 2026)

Exploratory. Prompted by an eleventh critical reading, which came with counts for part 1 and part 2, so the direction of both was known before this file was hashed.

## 1. The rebuilt four-microRNA model by cancer type
The model was rebuilt from its description and passed the entry condition in the lung dataset GSE137140. Its authors report 12 further cancer types as detected or partly detected and breast cancer as not detected. Until now it had been run on cancers only for breast cancer and in GSE201359. No weight or cut-off changes; the saved model is used.
A. Calls in GSE211692 by cancer type, all cancers, all without breast cancer; the same without the chips of GSE137140. Benign patients and outside controls.
B. Calls in GSE59856 by diagnosis, in GSE201359 by group, in the breast cancers and the 93 prostate samples of GSE73002. Samples with a blank value are left out and counted. The locked test on GSE201359 handled blanks differently and stays the main result there.
C. Calls by scan month as for the other models, without the chips of GSE137140. Benign patients by month and type.
D. Equal calls under both array releases.

## 2. Value distribution
The mapping of the first normalisation check, in both directions, for the model for 13 cancer types and the rebuilt model. Rules on pairs of microRNAs need no such test: the mapping keeps the order inside a sample.

## Reading
Part 1: upper 95% limit under one half in the cancers of GSE59856 without breast cancer (it holds none) and lower limit above one half in the same types of GSE211692: the model misses cancers of the other route. Groups that differ by more than 50 points between months leave scan period open for it.
Part 2: the reading of the first check applies. If the lower limit of the reverse direction is above one half, the value distribution explains the missed cancers, and the statement on the model for 13 cancer types is withdrawn from the abstract.
