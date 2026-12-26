# Storage test (26 Dec 2026)

Plan `storage-test-plan.md` and two deviations, each hashed before the calls it concerns. Results: `results-secondary/storage-kojima.json`, `storage-shimomura.json`.

## Planned test 2, GSE59856: passed the plan
National Cancer Center Hospital East, stored at -80 C. miRBiT calls **16 of 398 cancers cancer** (4.0%, 95% interval 2.3 to 6.4%), 0 of 21 benign, 0 of 150 healthy. Two cancers left out for a blank value; counted as called they give 18 of 400 (4.5%).

## Planned test 1, GSE73002: no official result
Median copy correlation 0.837 and 0.845, below the limit of 0.9 fixed in advance. The plan therefore gives no result.

## Exploratory analysis of GSE73002, outside the plan
Usability check locked before the calls: 97.1% of 1,377 shared chips match themselves best (limit 95%), and miRBiT gives the same call on both copies for 99.85% (limit 95%).

| Group, stated storage | miRBiT calls cancer | 95% interval |
|---|---|---|
| Breast cancer, National Cancer Center Hospital, -20 C | 1,200 of 1,205 | 99.0 to 99.9% |
| Breast cancer, same hospital, -80 C | **0 of 74** | 0 to 4.9% |
| Same comparison, scanned in May 2015 only, -20 C | 175 of 175 | 97.9 to 100% |
| Same comparison, scanned in May 2015 only, -80 C | **0 of 55** | 0 to 6.5% |
| Benign breast disease, same hospital, -20 C | 54 of 54 | 93.4 to 100% |
| Prostate cancer or benign prostate disease, St Marianna, -80 C | 0 of 93 | 0 to 3.9% |

Among May 2015 breast cancers, 1,834 of 2,415 microRNAs separate the two storage groups almost completely (AUC above 0.9 or below 0.1).

## Reading
Hospital, disease and scan month are the same in the May 2015 comparison, and the calls still split completely by storage group. Correction: "same month" is weaker than it sounds. 48 of the 55 samples stored at -80 C were scanned on 1 May, a day without -20 C cancers. On the only shared day, 8 May 2015, the calls are 50 of 50 (-20 C) against 0 of 7 (-80 C). No chip slide holds both groups. miRBiT follows the storage route of the sample on these data. This replaces the earlier wording that hospital and storage cannot be separated for miRBiT.

## Added checks (`../verification/storage_checks.txt`)
- The 79 missed breast cancers printed in p024 are explained in full: all 74 stored at -80 C and 5 of those stored at -20 C.
- GSE59856 and GSE73002 share no GEO record. GEO says the 412 cancer and benign samples and 150 controls used in that study are deposited under GSE59856 only, and GSE73002 holds breast cancer as its only cancer. Slide codes confirm it: of 148 slides in GSE59856 two also occur in GSE73002, with healthy volunteers in the first and prostate samples in the second. None of the 398 cancers was therefore part of miRBiT's published test.
- 2,350 of 2,415 microRNAs differ between the storage groups in May 2015 after false-discovery-rate correction (adjusted p below 0.05).
- Seven of the eight miRBiT microRNAs separate the storage groups almost completely (AUC 0.00 to 0.02, or 0.97 to 1.00); the exception is miR-4258 (0.74).

## Limits
- Not randomised. The -80 C breast samples were collected for earlier research, so collection, handling, storage time and freeze-thaw may differ. "Storage route", not "temperature causes".
- The GSE73002 part is exploratory and failed the planned quality limit.
- p024 had printed the total of 79 missed cancers in GSE73002, so this was not blind.
- 546 of the 1,206 cancers stored at -20 C and 41 of the 54 benign samples were in the miRBiT training data; none of the -80 C cancers was. Without them (`storage-shimomura-untrained.json`, post hoc): 656 of 660 at -20 C, 1 of 1 in May 2015, benign 13 of 13. Training overlap does not explain the split.
- Novelty: two extended web searches found no earlier report for this project's data. General work on storage effects in serum microRNA exists and must be cited. A full search is still due.
- One model. The lung models call few breast cancers in either group and say little here.
