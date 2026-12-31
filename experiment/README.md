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
| Test with planted answers | `python experiment/planted.py` | `planted.json` |
| Rival explanations | `python experiment/rivals.py` | `rivals.json` |
| Scan periods | `python experiment/periods.py` | `periods.json` |
| Serum after surgery, second -80 C dataset | `python experiment/surgery.py` | `surgery.json` |
| Both routes in one scan month | `python experiment/same_month.py` | `same-month.json` |
| Slide series of GSE59856, sarcoma samples | `python experiment/slide_series.py` | `slide-series.json` |
| Calls by type of benign disease, rebuilt model | `python experiment/benign_types.py` | `benign-types.json` |
| Four further printed rules | `python experiment/further_rules.py` | `further-rules.json` |
| Twelve urothelial rules, four oesophageal pairs, scan months | `python experiment/later_rules.py` | `later-rules.json` |
| Model for 13 cancer types | `python experiment/thirteen_cancers.py` | `thirteen-cancers.json` |
| Remaining cells for the last two models | `python experiment/completion.py` | `completion.json` |
| Rebuilt four-microRNA model by route; value distribution | `python experiment/rebuilt.py` | `rebuilt-by-route.json`, `rebuilt-values.json` |
| Rebuilt model with 200 random draws | `python experiment/draws.py` | `draws.json` |
| Ranking of two later models by slide series | `python experiment/late_series.py` | `late-series.json` |
| Ranking of the multi-cancer models inside one storage route | `python experiment/inside_route.py` | `inside-route.json` |
| The same in one hospital, and without the datasets of the second model | `python experiment/inside_hospital.py` | `inside-hospital.json` |
| Counter-tests for the models added later | `python experiment/late_counter.py` | `late-counter.json` |
| Pancreatic and biliary index in liver disease patients | `python experiment/late_counter.py pancreatic` | `late-liver.json` |
| Haemolysis marker, age and sex for the remaining models | `python experiment/late_marker.py` | `late-marker.json` |
| Rebuilt model for seven cancer types | `python experiment/seven_cancers.py` | `seven-cancers.json` |
| MicroRNAs of two published models that transferred | `python experiment/published_transfers.py` | `published-transfers.json` |
| Counter-tests for the model for seven cancer types | `python experiment/seven_counter.py` | `seven-counter.json` |
| Pair comparisons of miRBiT in one hospital | `python experiment/pair_orders.py` | `pair-orders.json` |
| Model of twelve microRNAs, failed the entry condition | `python experiment/twelve_markers.py` | `twelve-markers.json` |
| Sample accounting, figure data | `python experiment/accounting.py`, `python experiment/figure_data.py` | `accounting.json`, `figure-data.json` |
| Tables of the paper | `python experiment/tables.py` | `P/tables.md` |
| Figures (needs `requirements-figures.txt`) | `python3 experiment/figures.py` | `P/figures/` |

## Seeds and threads
Training runs use seeds 0 to 19. Bootstraps, folds and the final models use seed 0. The main fits stop at the library's default rule, so the last digits depend on the thread count; the code fixes it.

## Locked plans
Each plan with a `.lock` next to it was hashed before its final run. For the exploratory plans rough results were known, see Table 2 of the paper. The code refuses to run if a plan and its lock differ. The final test refuses a second run.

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

The plans of `rivals.py`, `periods.py`, `surgery.py`, `same_month.py`, `slide_series.py`, `benign_types.py`, `further_rules.py`, `later_rules.py`, `thirteen_cancers.py`, `completion.py`, `rebuilt.py`, `draws.py`, `late_series.py`, `inside_route.py`, `inside_hospital.py`, `late_counter.py`, `late_marker.py`, `seven_cancers.py`, `published_transfers.py`, `seven_counter.py` and `twelve_markers.py` are in `P/gap-review`. The titles of `periods-plan.md` and `same-month-plan.md` give 29 December; both were hashed on 28 December and are left unchanged because they are locked. `rivals.py` was made faster after its first run, with an identical result file.
`planted.py`, `crossroute.py`, `rivals.py`, `periods.py`, `surgery.py`, `same_month.py`, `slide_series.py`, `benign_types.py`, `further_rules.py`, `later_rules.py`, `thirteen_cancers.py`, `completion.py`, `rebuilt.py`, `draws.py`, `late_series.py`, `inside_route.py`, `inside_hospital.py`, `late_counter.py`, `late_marker.py`, `seven_cancers.py`, `published_transfers.py`, `seven_counter.py` and `pair_orders.py` were run a second time in a copy of this folder on 28 and 29 December 2026. All twenty-five result files are identical byte by byte.

## Data availability
All expression data are public in NCBI GEO under the accessions in `data-sources.json`. No new samples were collected. The sample map holds GEO accessions and chip codes, no personal data.
