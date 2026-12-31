# Scan period in samples that did not build a model, and two smaller checks (29 Dec 2026)

Exploratory. Prompted by a second critical reading, which came with rough counts, so the direction of most results was known before this file was hashed. It corrects part C of `rivals-plan.md`: that part used the own cancers of each index, which are mostly the samples that built it, so stable calls were to be expected.

## A. Calls by scan month without the samples that built the index
GSE211692, every index and miRBiT, every cancer type, benign patients and outside controls. Chips of the own series of an index are removed. miRBiT was trained on the whole series, so nothing can be removed for it, and this is stated. Months with at least 20 samples of a group. For each group with two or more such months: lowest and highest share.
Reading: a difference of more than 50 points between two months of one group and one route shows that scan period or batch alone can change the calls of an index almost completely. Scan period then stays a rival explanation for its missed cancers. If no group of an index differs by more than 20 points, its calls are stable against scan period.

## B. Own cancer against others in the same month
Scan months shared by the own cancers and the benign patients. AUC of the own cancers against all other cancers of the same month, and against outside controls of the same month, at least 20 samples in each group.
Reading: AUC near 0.5 in most months: no evidence that the index is specific for its cancer. Lower limit above 0.6 in most months: some specific signal.

## C. A comparison close in time without training samples (GSE73002)
Breast cancers of both routes scanned in September 2014, their days, slides and overlap with GSE211692. Calls of miRBiT.
Reading: calls split by route as in May 2015: overlap with training does not explain the split.

## D. Breast index under its own array release
GSE73002: breast cancers of the -20 C route against benign breast disease of the same route, AUC.
Reading: upper limit below 0.8: the weak ranking is not caused by the release.

## E. All indices inside one hospital
Every index on the breast cancers of both routes of GSE73002, all and May 2015: calls and AUC of route. Breast cancer is a foreign type for all but one.
Reading: descriptive.

## F. Own types against other types in the reverse test
Pancreatic and biliary cancer against the four other types present in both datasets, AUC by route. No control group is needed.
Reading: intervals that do not overlap: the ranking is lost whatever the control group is.
