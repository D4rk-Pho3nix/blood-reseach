# Final-test protocol: GSE201359 (26 Dec 2026)

Written and hashed before any gene value of GSE201359 was downloaded or read. The hash is in `final-test-protocol.lock`. The command `.venv/bin/python experiment/final_test.py run` stops if this file, or any file listed below, has changed. The owner reviews this protocol before the run.

## Seen before hashing
- Sample metadata: titles, groups, chip codes, scan dates (`verification/data/extra-metadata/GSE201359.json`).
- On GEO, for two of the samples (YMC-001 and YMC-332): the row count (2,565) and the processing text. For the dataset: the file names and sizes in its folders.
- The published papers on this dataset, including the AUC values of p055 (0.917 and 0.883) for its own two models.
- No gene value.

## Data
- Series matrix `GSE201359_series_matrix.txt.gz` from NCBI GEO, values as printed. No normalisation, batch correction, refitting or cut-off change on this dataset.
- 178 samples in three groups, set by title prefix and disease status: Yokohama 87 cancers (`YMC`, `UC`); Yokohama 50 controls (`YMC`, 20 `DM` and 30 `HV`); Kanagawa 41 cancers (`KCC`, `UC`).

## Exclusions
None. All 178 samples are scored. The source paper excluded 2 of the 128 cancer patients. GEO does not say which, so they stay in and this is stated with the result.

## Probe mapping
Training data and GSE201359 are both on platform GPL21263. Probes map by identical MIMAT id; microRNA names are translated to ids with `verification/data/GPL21263.txt`. Probes that no model uses are ignored.

## Undetected signals `[assumption]`
An empty value counts as 0.1 on the log2 scale, for every model. GEO's processing text for this dataset says undetected signals were replaced by this value. The number of such values among the probes of each model is reported per group.

## Checks that stop the run before any call
- A probe used by any model is missing.
- The records differ from the 178 in the metadata.
- A value is above 25, which means the data are not on the log2 scale (the highest value in the other sets is 19.2) `[assumption]`.
- A chip code is shared with the training data of a model. Counted before hashing from metadata: 0 for every model. The result reports the number again.
- The memory guard reads 6 GB or more, or the installed packages differ from `experiment/requirements.lock`.

A stop is not a run, because no call was computed. If the data had been opened by then, any change needs a new hashed protocol and is reported as a deviation.

## Models
Each is applied once, in one run. "Cancer" is the positive call.

| Key | Model | Rule | Role |
|---|---|---|---|
| `mirbit` | miRBiT, printed rules | votes: miR-4258 > miR-4730, miR-663a > miR-1228-5p, miR-6787-5p > miR-6800-5p, miR-1469 > miR-1268a; cancer at 3 or 4 votes | **primary** |
| `lung` | 2020 lung model (p793), printed formula | -3.56049 x miR-1268b + 1.99039 x miR-6075 + 16.7999; cancer at 0 or more | secondary |
| `p804` | 4-microRNA model, reconstruction | weighted sum of miR-5100, miR-1343-3p, miR-1290, miR-4787-3p, scaled 0 to 10; cancer at 6 or more | secondary |
| `pair_classifier` | own pair classifier | votes: miR-1290 > miR-6877-5p, miR-5100 > miR-4739, miR-451a > miR-6893-5p, miR-8073 > miR-4728-5p; cancer at 3 or 4 votes | secondary |
| `mixed_controls__fixed`, `outside_only__fixed`, `hospital_only__fixed` | logistic regression, three arms | probability 0.5 or more | secondary |
| `mixed_controls__learned`, `outside_only__learned`, `hospital_only__learned` | the same three fitted models | log-odds at or above 6.975866, 1.448942 and 6.358470 (probabilities 0.99907, 0.80984 and 0.99827) | exploratory |

Not run: the CR-miRNA reconstruction (p008), because it failed the reproduction gate (`results-secondary/reproduction.json`).

## Tie rule
- A pair votes cancer only if the first microRNA is strictly higher. Equal values, including two undetected signals, give no vote.
- At two votes against two, the call follows the first pair in the table (rule 1 of miRBiT, the top-ranked pair of the pair classifier).
- A score exactly at a cut-off counts as cancer.

## Settings of the models fitted here
- Data: GSE211692 as in the training experiment (same exclusions). No held-out type. One draw with seed 0 (random generator seeded with `[0, 3]`): 1,000 cancers, 280 cancer-hospital and 280 outside controls. `mixed_controls` uses the first 140 of each.
- Control groups drawn: mixed 50 prostate, 77 bone and soft tissue, 13 breast and ovary, 47 Yokohama, 93 geriatrics; outside 110 Yokohama, 170 geriatrics; hospital 114, 139 and 27.
- Arms: all 2,565 microRNAs, standardised on the training samples; logistic regression, L2, C = 1, balanced class weights, at most 5,000 iterations, library default stopping rule, 12 threads.
- Learned cut-off: the hashed procedure of `retune-a-protocol.md`, on the training samples of that model only. All benign types in the training controls are control groups. Random generator `[0, 3, 7]`, 4 threads.
- Pair classifier: training samples of `mixed_controls`; candidates are the 211 microRNAs with the highest medians among those with mean above 5; pairs ranked by their worst separation over the five control groups; the best 4 without a shared microRNA.
- p804: weights 48.74542647, 29.94633372, 24.58610460, 21.63457130 (t statistics); scaling range 553.50038504 to 1610.08318822.

## Statistics
For each of the 10 entries:
- number and share called cancer, with the two-sided 95% exact (Clopper-Pearson) interval, for Yokohama cancers (of 87), Yokohama controls (of 50) and Kanagawa cancers (of 41), never pooled;
- the mark or marks of the Yokohama result;
- number of undetected values per group among the probes of the model.

No other statistic, test, ranking of models or correction for multiple models. The calls per sample are saved in `results-secondary/final-test.npz`.

## Marks (Yokohama only)

| Mark | Rule | Exact 95% interval at the limit |
|---|---|---|
| `disease signal` | 78 or more of 87 cancers and 4 or fewer of 50 controls called cancer | 0.813 to 0.952 and 0.022 to 0.192 |
| `poor detection` | 32 or fewer of 87 cancers | 0.267 to 0.478 |
| `high false positives` | 33 or more of 50 controls | 0.512 to 0.788 |
| `inconclusive` | none of the above | |

`poor detection` and `high false positives` can apply together; then both are reported. Kanagawa gets no mark because it has no controls. miRBiT is the primary result whatever the others show.

## Stated with the result
- GSE201359 was used before by p055 (Cancer Medicine 2024, doi:10.1002/cam4.70338).
- Cancers were scanned from Apr 2017 to Nov 2018, controls from Dec 2018 to Feb 2019. Cancer status and scan period cannot be separated, so a `disease signal` mark does not prove that a model follows disease.
- Two excluded patients could not be identified. GEO's text says 182 samples; it lists 178.
- The learned cut-offs come from a redesign made after attempt 1 failed.

## One run
The result is written once to `results-secondary/final-test.json`. When that file exists, a new run is refused. The command prints no result before the file is written. If the process dies before that, the same command may be started again, because the files and the outcome are the same.

Before the hash was stored, the full command ran on made-up random values in the format of the real file, and a second run was refused. Those numbers were not kept.

## Locked files
Paths are relative to the project root. miRBiT and the 2020 lung model have no fitted file; their rules are in `experiment/published.py`.

| File | SHA-256 |
|---|---|
| `data/models/p804.joblib` | `797f01b54e307b0d874bd7e3f0bfb102b84cc53bd8b1af9409997725d1e0154b` |
| `data/models/final-pairs.joblib` | `e564097c0c04f41ca607d2be89867be84fbda1054039acb68d4b9c98393e0423` |
| `data/models/final-mixed_controls.joblib` | `f09e3d8232fec5d1b9073c28959144ff6708bbf80eff558b14cecc88c3b18099` |
| `data/models/final-outside_only.joblib` | `534a6cc5e37e55113ca75f94e630aef1a47ff35560e87c50bccc4f60890358f0` |
| `data/models/final-hospital_only.joblib` | `0c98f6d1c7e0280cac81e1aa69f68ee8900d7a35cf4a8af5c7135b92dc3014dc` |
| `experiment/audit.py` | `90f80991984a47ec961844d0d9396906c161430aadb394962f4f9844b4f5ab65` |
| `experiment/cutoff.py` | `56679a0396744ebd7069cc8a40ffe87ab140a5aa9da9d1277faa7140b3baf087` |
| `experiment/final_test.py` | `7fee8dbcc3db9b69c76e0fac3ee32be156230a2fd3c4c0bd45a6f8962ffc33a1` |
| `experiment/guard.py` | `7469bac90b9e7842edee0b3efd574a77a410a1d5e44bfa4779a1bea8d2bb2c7f` |
| `experiment/linking.py` | `ebd1d13d0768c8da7d3220ee785332825d91afc88676b14afe35fa76c306f0d1` |
| `experiment/loader.py` | `0091eeb0f10bc1cc2178d4aa74e222d2629876d9b3ec1847d280466911dde451` |
| `experiment/lock.py` | `ae01298745733cf07fe4fdcb8959b40862238170307bb6bebd5b14a609c7dc00` |
| `experiment/metrics.py` | `ad76411e66d21e363c08c5a67837431d2465c446a751261c55dbdac9c21c79d3` |
| `experiment/pairs.py` | `69f13e78d4ca57c12b7ba054aaf7e85a51de12f48d845aaf4bf603cb70bbbe36` |
| `experiment/preprocessing.py` | `9e1c7dabab839cdc7e2872c3eda849f91b3d11f493c2f7028f7d0a5ab11a3ad3` |
| `experiment/published.py` | `56ca83e707b4e2e6a4d6e285ad31daad10836ee8f1d4dcbcfc0256448d2ea9c2` |
| `experiment/reproduction.py` | `7b60238ea348282654f953afdc9511b22f39d1540db8c926354537fe616f531c` |
| `experiment/secondary.py` | `e45ef8eca128bbb5f97239873c7ab3face09e0554970e77521a29e7ccf1cfbc6` |
| `experiment/settings.py` | `7c1ba474373f962fd1ac34e147cdf9b34b431a2f55f14aeb5ec9097bdc7be2ef` |
| `experiment/training.py` | `e1cb3cd91593adeb745a69bd19f421bcf5514cc80f1d3b6f572536ff1bb9962e` |
| `experiment/requirements.lock` | `7d6d1f7ae4439091ea06018d4f4197c769017eb7f02f3752e80f673f8268a598` |
| `claude-docs/serum-mirna-audit/verification/data/extra-metadata/GSE201359.json` | `57bd5bf8fa0dfbd8fec430023f4e575d49a908022301ed2993374024358cef8d` |
| `claude-docs/serum-mirna-audit/verification/data/GPL21263.txt` | `9ef98d14fc5cdb065ca1dc88a6c1156a76d34c626761f19b7235f4ccf9549faa` |
| `claude-docs/serum-mirna-audit/paper/retune-a-protocol.md` | `13fb6c9f3eebf220de7eec4f716a3119ef6b8dbe4757c65f477c962c28921f0d` |
