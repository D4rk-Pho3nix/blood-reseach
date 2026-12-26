# G-AUDIT style analysis: result (26 Dec 2026)

Plan `gaudit-plan.md`, hashed first. Results `results-secondary/gaudit.json`. Method after p105; estimator, surrogate and folds are our choices.

## GSE211692, 15,028 samples
| Attribute | Utility | Detectability, cancer-free | Detectability, cancers |
|---|---|---|---|
| storage route (= source) | **0.788** (0.775 to 0.801) | **0.995** (0.991 to 1.003) | not defined, one value |
| age, five-year bands | 0.039 | 0.139 | 0.010 |
| sex | 0.011 (0.008 to 0.014) | 0.126 (0.110 to 0.141) | 0.050 (0.043 to 0.058) |

Balanced accuracy for the route among cancer-free people: 0.9999. The route ranks first on both measures, as expected in the plan.

## GSE73002, breast cancers of one hospital
Storage at -20 C or -80 C is predicted without error, in all 1,280 samples and in the 230 of May 2015 (five folds, slides kept whole).

## Reading
- A general tool flags the storage route as the largest shortcut risk in the data set.
- It rates the data. It does not say whether a published model uses the shortcut, in which direction it fails, or how many patients are affected. The audit of eight published models answers that.

## Limits
- The planned basic bootstrap does not work for age: for cancers its interval (0.005 to 0.009) lies below the estimate (0.010). Resampling with repeats raises mutual information when there are many categories. Age intervals are therefore not reported in the paper. The interval above 1 for the route has the same cause.
- In GSE73002 no chip slide holds both storage groups, so a slide or scan-day effect would be detected just as well.
- Among cancer-free people the route also contains benign disease, hospital and age differences.
