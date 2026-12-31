# Four further published rules with a printed cut-off (29 Dec 2026)

Exploratory. Prompted by a ninth critical reading, which pointed to rules 1 to 3 and came with rough counts, so for these three the direction of the results was known before this file was hashed. Rule 4 was found afterwards by searching every published model of the literature table for a printed rule. No count for rule 4 had been seen.

## Rules, as printed
1. Prostate index (source of GSE112264, model of two microRNAs chosen by its authors): 0.657037 miR-17-3p + 0.384996 miR-1185-2-3p - 6.34099. Cancer at 0 or more. Printed 0.91 / 0.97 (training) and 0.90 / 0.90 (validation).
2. Five pairs, glioma: 125a-3p over 1914-5p, 125a-3p over 3162-3p, 887-3p over 1225-3p, 1203 over 1470, 1203 over 7108-3p in cancer-free samples. Majority vote: cancer if more than half are reversed. The source also writes "non-cancer if more than three" keep their order; this stricter reading (cancer if three or fewer keep it) is reported next to it. Printed 1.00 / 1.00 in GSE139031 and 95.9% of cancer-free samples in GSE106817.
3. Thirteen pairs, ovary: table 2 of the source, majority vote. Printed 0.975 / 1.000 in GSE113486.
4. One microRNA, stomach: miR-1343-3p above 8.2. Printed 1.00 / 1.00 in GSE113486.

Not audited, with the reason: seven pairs for breast cancer, 17 pairs for ovarian and 32 pairs for glioma were built to separate one cancer from other cancers and not from cancer-free people. The other models of the table print no weights or cut-off, or need all samples for batch correction. The six other versions of rule 1 were not chosen by their authors.

## Entry condition
Sensitivity and specificity on the printed dataset within 0.05, as for the other indices. For rule 1 the whole dataset is compared with the validation half. For rule 2 the condition is GSE139031. A rule that fails is listed as failed and not audited.

## Tests
Samples with a blank value in a microRNA of the rule are left out and counted.
A. Calls in GSE211692 by cancer type, benign patients by type and outside controls. For own cancers also without the samples of the dataset that built the rule.
B. Calls in GSE59856 by diagnosis and in GSE201359 by group.
C. GSE73002: breast cancers of both routes, all months, September 2014, May 2015 and 8 May 2015.
D. The 93 samples of GSE73002 labelled prostate disease. The source lists 51 prostate cancers and 42 benign patients of a third hospital, stored at -80 C; the public label does not tell them apart. All indices and miRBiT. If no sample is called, 0 of 51 cancers are found. If some are called, only bounds can be given.
E. Equal calls on chips deposited under both array releases. Limit 95%, as before.

## Reading
A rule that finds more than half of the cancers in the -20 C route and has an upper limit under one half for the same type in the -80 C route misses cancers of the other route. If a rule finds them in both, it is reported as an exception with the same weight. Scan period and array release coincide with route in D and stay open explanations.
