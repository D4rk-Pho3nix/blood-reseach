# Final test on GSE201359 (26 Dec 2026)

Run once under the hashed protocol (896054c2...). Result file: `results-secondary/final-test.json`. A second run was refused. No sample is shared with any model's training data.

| Model | Yokohama cancers called cancer (87) | Yokohama controls called cancer (50) | Kanagawa cancers called cancer (41) | Mark |
|---|---|---|---|---|
| **miRBiT (primary)** | **0** | 0 | **0** | poor detection |
| 2020 lung model | 6 | 0 | 0 | poor detection |
| 4-microRNA model, rebuild | 0 | 0 | 0 | poor detection |
| Pair classifier | 5 | 4 | 0 | poor detection |
| Mixed controls, 0.5 | 0 | 0 | 0 | poor detection |
| Mixed controls, learned cut-off (Retune A) | 0 | 0 | 0 | poor detection |
| Outside only, 0.5 | 1 | 3 | 1 | poor detection |
| Outside only, learned | 0 | 1 | 0 | poor detection |
| Hospital only, 0.5 | 63 | 34 | 20 | high false positives |
| Hospital only, learned | 1 | 0 | 0 | poor detection |

miRBiT 95% exact intervals: Yokohama cancers 0 to 4.2%, controls 0 to 7.1%, Kanagawa cancers 0 to 8.6%.

The two lung models were built for lung cancer; GSE201359 holds urothelial cancers. Their low rates are not evidence of a fault.

## Post hoc diagnosis (after the run, changes no result)
Script and output: `../verification/final_test_diagnosis.py`, `final_test_bladder.py`, `final_test_diagnosis.txt`.

1. **Blank values.** 60.6% of values in GSE201359 are blank, against about 0% in the seven development sets checked. The dataset was processed differently.
2. **Blanks do not explain miRBiT.** None of its 8 microRNAs has a blank value, and its rules only compare microRNAs within one sample.
3. **Blanks probably explain much of the failure of our logistic models.** They use all 2,565 microRNAs. Their failure here cannot be read as evidence about disease.
4. **Retune A does not transfer to this dataset.** Even its ranking is no better than chance (AUC 0.46 on Yokohama).
5. **Same cancer family, different place.** miRBiT calls 399 of 399 bladder cancers of GSE211692 cancer (its training data) and 0 of 128 urothelial cancers from two other hospitals.
6. The first two and the fourth miRBiT rules hold in 0 to 4% of outside cancer-free samples of GSE211692 and in 0 to 3% of the GSE201359 cancers, but in 97 to 100% of cancer-hospital cancers and cancer-hospital prostate controls.

## Reading
On these datasets miRBiT follows sample source in both directions: cancer-free people from the cancer hospital are called cancer (594 of 594) and people with urothelial cancer from two other hospitals are called cancer-free (128 of 128).

"Source" includes hospital, storage, processing and scan period. GSE201359 samples were stored at -80 C for at most 5 months and processed differently, so the cause inside "source" stays unknown.

## What the miRBiT paper (p024) already reported, and possible counter-evidence
- p024 itself reports that benign samples are called cancer (625 of 643 wrong calls in training; 37 of 37 benign breast samples in GSE110317). It reads this as pre-cancerous biology and merges benign with cancer. We must credit the observation. Our addition is the link to sample source and the missed cancers from other hospitals.
- p024 also reports 145 of 147 (GSE110651) and 71 of 71 (GSE134108) breast cancers called cancer. Checked later: both datasets come from the National Cancer Center Hospital, so they are not counter-evidence (`storage-test-report.md`). If they are not from the cancer hospital, "miRBiT misses cancers from other hospitals" does not hold in general.
- p024 reports 133 of 142 autoimmune liver disease samples (GSE140249) called non-cancer. If these come from other hospitals, that fits the source reading.
- GSE59856 later gave the same pattern at a second campus (`storage-test-report.md`).

## Stated with the result
- GSE201359 was used before by p055 (Cancer Medicine 2024, doi:10.1002/cam4.70338), which reports AUC 0.917 and 0.883 for its own models.
- Cancers and controls were scanned in separate periods.
- Two excluded patients could not be identified; GEO's text says 182 samples and lists 178.
