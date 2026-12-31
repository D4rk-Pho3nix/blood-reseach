# Storage-route audit of published serum microRNA cancer classifiers

Code, hashed analysis plans and result files. The study applies published serum microRNA cancer classifiers, with formulas and cut-offs unchanged, to samples stored by two different routes (-20 °C and -80 °C). It uses only public data from NCBI GEO.

This is research code. It is not a diagnostic tool.

## Main results
| Model | Cancers found, -20 °C route | Cancers found, -80 °C route |
|---|---|---|
| Oesophagus index | 553 of 566 | 1 of 49 |
| Liver index | 335 of 348 | 1 of 52 |
| Stomach index | 1,403 of 1,418 | 0 of 50 |
| Bladder index | 377 of 399 | 1 of 120 |
| Prostate index (exploratory) | 936 of 1,027 | 0 of 51 |
| Oesophagus, four pairs (exploratory) | 552 of 566 | 0 of 50 |
| Model for 13 cancer types, cancers outside its datasets (plan hashed before any count) | 6,433 of 6,538 | 3 of 400 |
| Rebuilt four-microRNA model, all types but breast (exploratory) | 6,244 of 7,695 | 0 of 398 |
| Rebuilt model for seven cancer types, all types but breast (plan hashed before any count) | 6,664 of 7,847 | 0 of 397 |
| Pancreatic and biliary index, pancreatic cancer (exploratory) | 173 of 851 | 89 of 100 (its own data) |
| miRBiT, breast cancer in one hospital, samples unseen in training (exploratory) | 656 of 660 | 0 of 74 |
| Breast index of 2016, same hospital (exploratory) | 1,169 of 1,205 | 64 of 74 (its training cancers) |

Read these with their limits:
- The -20 °C groups contain samples used to build the models, except for the breast index, the pancreatic and biliary index, miRBiT, the model for 13 cancer types and the two rebuilt models.
- Storage route coincides with cohort in the first ten rows. Scan period stays open for the single-cancer and rebuilt formulas. The data do not show that temperature is the cause.
- miRBiT also called 101 of 139 liver disease patients stored at -80 °C cancer, so route is not the only influence.
- The training experiment failed its locked success rule at the first attempt. A redesigned version passed, is exploratory and did not transfer to an external dataset.

All limits: `study/paper/limitations.md`.

## Check without downloading data
Python 3.12.16.

```
python3.12 -m venv --without-pip .venv
grep -v '^#' experiment/requirements.lock > requirements.txt
python3.12 -m pip --python .venv/bin/python install -r requirements.txt
.venv/bin/python experiment/lock.py --check
.venv/bin/python -m pytest experiment/tests -q
.venv/bin/python experiment/tables.py
```

The last command writes `tables.md` again from the result files. `git diff` should show no change.

## Repeat the study
`experiment/README.md` lists every command in order. It downloads about 1 GB from GEO.

## Folders
`P` is `study/paper`. Downloaded data (`data/`), Python (`.venv/`) and R (`.r/`) also stay inside this folder and are not in the repository.

| Path | Content |
|---|---|
| `experiment/` | code and tests; `experiment/frozen/` holds the two files as they were when the external test was locked |
| `P/*-plan.md`, `P/*-protocol.md`, `P/success.json` with `.lock` files | plans and their SHA-256 hashes |
| `P/results/`, `P/results-secondary/`, `P/units/` | results, one file for each training run |
| `P/results/sample-map.csv` | Records of 21 GEO series linked by chip code; GSE201359 is not included. Column `link`: `chip`, `none` (no second record found), `not linkable`, or `expression` (107 rows linked by similar values, not reliable as sample identity). The status "cancer-free" of the 93 GSE73002 records labelled "prostate disease" is not reliable: 51 of them are prostate cancers |
| `P/figures/`, `P/tables.md` | figures and tables made from the results |
| `P/*-report.md`, `P/attempt-1.md`, `P/attempt-2.md` | working reports, written at the time; later corrections are in the paper |
| `study/verification/` | one-off checks with their output, and GEO sample records |
| `data/models/` | fitted models |

Some scripts in `verification/` read the sample lists of the miRBiT authors or texts of published papers. These files are not ours and are not included; the saved output of the scripts is. The lists can be downloaded, see `experiment/README.md`.

The plans were hashed on the computer of the authors. They have no external time stamp, and the study was not registered.

Predictions of single training runs (`P/units/*.npz`, about 80 MB) are not included. `training.py` and `secondary.py` write them again.

## Licence
Code: MIT, see `LICENSE`. The expression data belong to their depositors and are not included; the GEO sample records are copies of public metadata.
