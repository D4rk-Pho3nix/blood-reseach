# Follow-up checks of the storage-route finding (26 Dec 2026)

Hashed before any number below was computed. Prompted by a reviewer. **All of it is exploratory**: the results it follows up are known. Known beforehand: the published numbers, `multi-model.json`, and the level of the internal-control microRNAs (mean of miR-149-3p, miR-2861, miR-4463: 10.8 in GSE211692, 10.9 without spread in GSE201359 and GSE73002, 10.96 with spread 0.16 in GSE59856).

## A. The 2016 breast cancer model, possible counter-evidence
The paper trained on 74 cancers at -80 C, tested on 1,206 at -20 C, and judged the storage effect minimal. We apply the printed formula and cut-off of 0 and count people called cancer in:
1. breast cancers of GSE73002 at -80 C (74, training) and at -20 C (1,206, test);
2. people without breast cancer in GSE73002: benign breast disease at -20 C (54), prostate disease at -80 C (93), healthy people by training and test part;
3. GSE59856: other cancers, benign, healthy, all at -80 C.

Reading fixed now:
- both cancer rates wholly above 50%: "detects breast cancer in both storage routes", stated in the abstract or main results as counter-evidence;
- benign at -20 C wholly above 50% and prostate disease at -80 C wholly below 50%: "its false alarms follow the storage route";
- both can be true.

## B. Same normalisation for the -80 C data
For GSE59856 and GSE201359, add one constant per sample so that the mean of the three internal controls equals 10.8, the level of the models' own data. Formula and cut-off stay unchanged. Report cancers found and cancer-free called cancer for oesophagus, liver, stomach, bladder. miRBiT cannot change, because a constant cancels in its comparisons.
Reading: if sensitivity stays wholly below 50%, this normalisation step does not explain the failure. If it rises above, the earlier result is described as a normalisation failure for that model.

## C. Threshold or ranking
For the same four models, inside the -80 C data: sensitivity at the cut-off that keeps at least 95% of cancer-free people negative, with a 95% bootstrap interval (2,000 draws, seed 0, cut-off set anew in each draw). The cut-off uses the test labels, so this is a ceiling and not a performance claim.
Label: AUC interval wholly above 0.5 = "ranking kept, threshold does not transfer"; otherwise "ranking not kept".

## D. Training overlap
GEO does not mark which samples each paper used for training, except in GSE73002. So:
1. the paper's own validation sensitivity is quoted next to ours for the -20 C side;
2. cancers of GSE211692 whose chip is not in the model's own dataset are counted separately. If fewer than 20 remain, only the count is given.
The -80 C samples cannot be training samples of the four models, because their papers use only their own datasets.
