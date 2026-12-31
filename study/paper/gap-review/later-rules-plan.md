# Two more printed rule sets and scan months of the later rules (29 Dec 2026)

Exploratory. Prompted by a tenth critical reading, which came with counts for all rules below. The direction of every result was therefore known before this file was hashed. Not known: the calls of the 12 rules in GSE59856 and in the breast cancers of GSE73002.

## Rules, as printed
1. Twelve rules of one microRNA for urothelial cancer, from the source of GSE201359 (its table 2, cut-offs chosen in the training half). They are the only printed rules besides the pancreatic and biliary index that were built on cancers stored at -80 C. The source prints no direction. It follows from the group means in its table 3: cancer if the value is at or below the cut-off for miR-1273g-3p 7.48, 6778-5p 7.93, 619-5p 6.89, 4732-5p 5.63, 4433a-3p 7.23, 7641 7.05, 4454 9.53, 1260a 6.26; at or above it for miR-1343-5p 10.21, 6087 11.65, 8071 6.75, 6768-5p 8.93.
2. Four pairs, oesophagus: 3.903316 (6781-5p, 6789-5p) + 3.613282 (6893-5p, 1290) + 3.138672 (6784-5p, 5100) + 2.603476 (125a-3p, 221-3p) - 8.312100. The source gives a pair 1 if the first microRNA is larger. It prints a probability and no cut-off value; we use 0.5, which is 0 on this scale. With the direction as printed the index calls no cancer, so it cannot be the direction used. The reversed direction (1 if the first is not larger) is used, and both are reported.

## Entry condition
Within 0.05 of the printed sensitivity and specificity, as before. The public data do not mark the halves, so whole datasets are used.
- Rule set 1: compared with the validation half where its values are printed (miR-1273g-3p 0.81 / 0.96, miR-1343-5p 0.83 / 0.68, miR-6087 0.59 / 0.84), as for the prostate index, otherwise with the training half. The comparison with the training half is reported for all 12. Failed rules are listed as failed, with their counts, and carry no conclusion.
- Rule 2: printed recall 0.9659 in GSE106817 and 0.9200 in GSE112264. The cancer-free samples of those comparisons are not needed for the condition; specificity is reported.

## Tests
A. Rule set 1: own data; in GSE211692 bladder cancers, all cancers, benign patients and outside controls; AUC of the bladder cancers against the last two groups; GSE59856 by diagnosis; breast cancers of both routes in GSE73002.
B. Rule 2: the same groups, oesophageal cancers of GSE211692 and GSE59856, AUC in GSE59856 against volunteers and benign patients, equal calls on chips under both releases.
C. Calls by scan month in GSE211692 for the prostate index, the two pair rules, the one-microRNA rule for stomach and rule 2: same procedure, minimum of 20 samples and removal of building samples as for the first indices.

## Reading
A rule of set 1 with an upper limit under one half for bladder cancers misses cancers of the other route. This alone does not point to the route: if the rule also calls most outside controls cancer, which share the -80 C route of its own data, it fails outside its own dataset in general. Then the result is reported as failed transfer and not as further evidence for the route. Groups that differ by more than 50 points between months mean that scan period stays open for that rule.
