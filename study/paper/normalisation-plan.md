# Normalisation control and slide-level check (26 Dec 2026)

Post hoc and exploratory. Prompted by a simulated methods review. The reviewer had already run a rough version of part A1 and reported its result (sensitivity after mapping 98.1% oesophagus, 92.5% liver, 96.9% stomach). A2 and B were not known when this file was hashed.

## A. Does quantile normalisation explain the missed cancers in GSE59856?
GSE59856 was quantile normalised by its authors; the data of the models were not. For the oesophagus, liver and stomach indices, formulas and cut-offs unchanged, on the microRNAs present in both series:
1. Forward: each GSE211692 sample keeps the order of its microRNAs and receives the values of the mean sorted profile of GSE59856. Counted: cancers of the own type, cancer-free samples of the cancer hospital, outside controls.
2. Reverse: each GSE59856 sample keeps its order and receives the values of the mean sorted profile of the eligible GSE211692 samples. Counted: cancers of the own type, healthy volunteers.

Ties get average ranks and interpolated values. Samples with a blank among the shared microRNAs are left out of A.

Reading fixed now:
- forward sensitivity interval wholly above 50% and reverse sensitivity interval wholly below 50%: "the shape of the value distribution does not explain the missed cancers";
- reverse interval wholly above 50%: "normalisation explains the missed cancers for this index";
- anything else: "normalisation contributes or cannot be excluded".
The mapping copies the last step of quantile normalisation. It cannot copy other processing differences.

## B. Samples that share a chip slide
Exact intervals treat samples as independent. For the four indices on the -80 C data, and for miRBiT on the breast cancers of the -80 C route in GSE73002:
1. number of slides that hold cancers, and number of slides with at least one cancer called cancer, with an exact 95% interval;
2. AUC interval from 2,000 draws of whole slides (seed 0), for the four indices.
