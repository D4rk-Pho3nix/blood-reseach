# G-AUDIT style analysis (26 Dec 2026)

Hashed before any utility or detectability value was computed. Method: p105 (npj Digital Medicine 2026, 10.1038/s41746-026-02807-y). Purpose: does an existing general tool flag the storage route, and what does it not tell? Not blind: a source difference is already known from the earlier audit.

## Choices the paper does not print, made here
- Estimator: adjusted mutual information, arithmetic average (scikit-learn), for utility and for detectability.
- Surrogate: the primary logistic regression of this project, unchanged.
- Five folds, chip slides never split across folds, seed 0.
- Intervals: basic 95% bootstrap over samples, 500 draws, seed 0, models not refitted.

Because of these choices the text says "G-AUDIT style", not "G-AUDIT".

## Part A: GSE211692, the 15,028 samples of the main experiment
Label Y: cancer or not. Disease acts on the blood, so detectability is measured inside each label (the paper's Y to X case).

| Attribute | Values |
|---|---|
| storage route | cancer hospital or outside. Source and storage are the same variable here |
| sex | male, female |
| age | five-year bands as in the paper; bands with fewer than 25 samples inside a label are left out of that label |

Storage route has one value among cancers, so its detectability exists only among cancer-free people. Samples without an age are left out for age.

Reported: utility; detectability per label; balanced accuracy of the surrogate per label; rank by utility and by detectability among cancer-free people. Expectation: storage route ranks first on both. If it does not, that is reported as such.

## Part B: GSE73002, breast cancers only, storage -20 C or -80 C
Detectability only, in all breast cancers and in May 2015. MicroRNAs with a blank in any used sample are left out. If the smaller group in a comparison spans fewer than five slides, the number of folds is lowered to its number of slides, and this is stated. Utility is not computed, because the samples with known storage are not the whole dataset.

## Limits stated in advance
No threshold exists for either number; only ranks count. Detectability of the route among cancer-free people also contains benign disease, hospital and age differences.
