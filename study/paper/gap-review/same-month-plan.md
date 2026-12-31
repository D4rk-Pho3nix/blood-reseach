# Route and scan month compared directly in GSE211692 (29 Dec 2026)

Exploratory. Prompted by a fourth critical reading that came with rough counts, so the direction of the results was known before this file was hashed.

## A. Cancer-free on both sides
Benign patients of the cancer hospital (-20 C route) against outside controls (-80 C route), scanned in the same month, at least 20 samples on each side. Every index and miRBiT: calls and AUC of route with bootstrap interval.
## B. Other cancers against outside controls
Cancers other than the own type of the index (-20 C route) against outside controls (-80 C route) of the same month, same rules.
Both parts are repeated without the chips of the series that built the index. For miRBiT nothing can be removed.

Reading, for each index: route is followed within months if the AUC is above 0.8 in every month of A and of B. If the share of outside controls called cancer differs by more than 20 points between months, the month moves the calls inside the -80 C route as well. Part A mixes route with benign disease and part B mixes route with cancer, so neither isolates storage. No slide holds both groups.

## C. Markers of a published bladder model
Direction of miR-5100, miR-1343-3p and miR-6087, the three microRNAs of a published model tested in GSE201359: AUC of bladder cancer against all other samples in GSE211692, and of urothelial cancer against controls in GSE201359. The model itself is not rebuilt.
Reading: a marker that changes sides of 0.5 does not keep its direction between the datasets.
