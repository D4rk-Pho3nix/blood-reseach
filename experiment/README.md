# Reproduction guide

Python 3.12.16, packages in `requirements.lock`. Linux, 12 threads, 7 GB of memory, no GPU. Run everything from the project root.

```
python3.12 -m venv --without-pip .venv
grep -v '^#' experiment/requirements.lock > requirements.txt
python3.12 -m pip --python .venv/bin/python install -r requirements.txt
.venv/bin/python experiment/lock.py --check
.venv/bin/python -m pytest experiment/tests -q
```

`P` below means `study/paper`.

## Sample lists of miRBiT
`reproduction.py` and `audit.py` need the sample lists published by the miRBiT authors (Zenodo, https://doi.org/10.5281/zenodo.14906312, GPL-3.0-or-later). They are not copied here.

```
curl -L -o /tmp/mirbit.zip https://zenodo.org/api/records/14906312/files/pancancermirnadata.zip/content
echo "374da1e8e802617b3086102a844579b7e524ae05e5ea333f85849ff1e72a382c  /tmp/mirbit.zip" | sha256sum -c
unzip -j /tmp/mirbit.zip 'data/test/*.csv' data/train/meta_train_full.csv -d study/verification/data/mirbit-lists
```

## Commands in order
| Step | Command | Output |
|---|---|---|
| Data (about 1 GB from NCBI GEO, checksums in `data-sources.json`) | `python experiment/loader.py` | `data/` |
| Sample map | `python experiment/linking.py` | `P/results/sample-map.csv` |
| Published models rebuilt | `python experiment/reproduction.py` | `P/results-secondary/reproduction.json` |
| Source audit | `python experiment/audit.py` | `audit.json` |
| Training experiment, attempt 1 | `python experiment/training.py run`, then `bootstrap` | `P/units/`, `bootstrap.json` |
| Attempt 2, learned cut-off | `python experiment/cutoff.py mixed_controls outside_only hospital_only`, then `intervals` | `P/units/`, `retune-a-intervals.json` |
| Result tables | `python experiment/results.py cutoff` | `P/results/*.json` |
| Secondary models | `python experiment/secondary.py <name>` | `<name>.json` |
| Pair classifier | `python experiment/pairs.py` | `pair-classifier.json` |
| Checks | `solver_check.py`, `copies.py`, `threshold.py`, `ceiling.py`, `repeat.py` | `solver-check.json`, `copy-agreement.json`, `linking.json`, `cutoff-ceiling.json` |
| Final test, once | `python experiment/final_test.py run` | `final-test.json` |
| Storage test | `python experiment/storage.py kojima shimomura` | `storage-*.json` |
| Seven more models | `python experiment/multimodel.py` | `multi-model.json` |
| G-AUDIT style analysis | `python experiment/gaudit.py` | `gaudit.json` |
| Follow-up checks | `python experiment/robustness.py` | `robustness.json` |
| Normalisation control, slides | `python experiment/normalisation.py` | `normalisation.json` |
| Counter-evidence | `python experiment/counter.py` | `counter.json` |
| Reverse test, haemolysis marker, age and sex, gaps | `python experiment/crossroute.py` | `crossroute.json` |
| Sample accounting, figure data | `python experiment/accounting.py`, `python experiment/figure_data.py` | `accounting.json`, `figure-data.json` |
| Tables of the paper | `python experiment/tables.py` | `P/tables.md` |
| Figures (needs `requirements-figures.txt`) | `python3 experiment/figures.py` | `P/figures/` |

## Seeds and threads
Training runs use seeds 0 to 19. Bootstraps, folds and the final models use seed 0. The main fits stop at the library's default rule, so the last digits depend on the thread count; the code fixes it.

## Locked plans
Each file in `P` with a `.lock` next to it was hashed before the results it describes. The code refuses to run if a plan and its lock differ. The final test refuses a second run.

## Checked on 26 Dec 2026
Package lock matches. 16 of 16 data files match their checksums. 163 tests pass.
Rebuilt in an empty folder with a fresh Python and fresh downloads, on the same computer: 360 training runs, result tables, bootstraps, source audit, storage test, multi-model audit, follow-up checks and G-AUDIT style analysis. Every number is identical.
The secondary models, the pair classifier, the solver, copy and ceiling checks and all rebuilt published models (including the failed one) were run again as well. Every number is identical.
Final test: `loader.py` and `secondary.py` were extended after the protocol was hashed. Their frozen versions are in `experiment/frozen` and have the locked hashes. The folder `study` had another name then, the one in the file table of `P/final-test-protocol.md`. To repeat the test, work in a copy of this folder:
1. Rename `study` to the folder named in that table, and set `AUDIT` in `experiment/settings.py` to it. The hash of `settings.py` then matches the table.
2. Put the two frozen files over the current ones and delete `P/results-secondary/final-test.json`.
3. Run it: `final_test.py run` writes a file identical to the locked one byte by byte, and refuses a second run.
`normalisation.py`, `counter.py`, `accounting.py`, `figure_data.py`, `tables.py`, the miRBiT reproduction and the source audit were also run in a fresh clone of the code repository, with no change in any result file.
Not checked: another computer.

## Added on 28 Dec 2026
`crossroute.py` follows `P/crossroute-plan.md`. Its results were known in a rough form before the plan was hashed. Two things were changed after the first run: samples with a blank miRBiT input are left out of the haemolysis comparison, as everywhere else (1,197 in place of 1,198 samples), and the calls in cancer-free people were counted for all 13 formulas and not only for the main one.

## Data availability
All expression data are public in NCBI GEO under the accessions in `data-sources.json`. No new samples were collected. The sample map holds GEO accessions and chip codes, no personal data.
