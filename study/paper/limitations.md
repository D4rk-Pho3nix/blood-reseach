# Limitations (kept up to date while building)

1. Hospital, storage temperature, disease mix, age, sex and processing batch cannot be separated in this data. "Source" means all of them.
2. Cancer-hospital controls had benign or suspected disease. Unseen-type testing reduces this problem, it does not remove it.
3. In GSE137140 no slide holds two groups. After-surgery samples ran on their own slides.
4. Linking identifies the same physical sample, not the same patient. Two samples from one patient can remain.
5. Hospital is known only for linked samples; 1,136 cancer-free samples in GSE211692 have no stated source and left out.
6. The breast and ovary group has 59 samples, so its result is the least certain.
7. One platform (Toray 3D-Gene) and one country.
8. GSE201359 has 50 controls from one hospital, was scanned in different periods for cancers and controls, holds two unidentifiable excluded patients, and was already used by another paper (p055).
9. Pilot counts on opened datasets were seen before the plan was locked.
10. Supplements of the audited papers were not read. Two published models are reconstructions.
11. No clinician or statistician reviewed the work.
12. In the training experiment the held-out controls are the same in every seed, so the seed test is optimistic; the sample-level interval is the fairer guide.
13. miRBiT was trained on GSE211692, which holds every held-out sample, so direct comparisons with it favour miRBiT.
14. The 416 training samples of the 2020 lung model are not marked in GEO, so its overlap can only be given as a range.
15. The plan counted 2 cancers in GSE211692 that another dataset calls cancer-free. Reading the labels of GSE106817 and GSE73002 as well gives 10, all breast cancer in GSE211692. The training experiment keeps the locked 9,919 cancers (only the 2 are removed); all 10 are marked as conflicts in `results/sample-map.csv`.
16. The 0.97 similarity threshold holds between datasets with chip codes, but not inside GSE120584 and GSE150693, which have no codes: their profiles are so alike that many different samples pass 0.97 (counts in `results-secondary/linking.json`). Rows marked `expression` in the sample map are therefore not reliable as sample identity. No sample of these two sets is used in the audit or the training experiment.
17. Expression linking compared the sets without codes only with the datasets whose gene values were downloaded (GSE211692 and the development sets), not with every GEO set in the sample map.
18. The CR-miRNA reconstruction (p008) failed the reproduction gate: sensitivity 0.981 against 0.945 published, specificity 0.955 against 0.995 published (a miss of 0.040, limit 0.03). It was fitted once, not adjusted, and is not audited. Its LASSO step did not fully converge at the smallest penalties, and its choices are the ones listed in `results-secondary/reproduction.json`, so the miss says nothing about the published model itself.
19. The GEO values of GSE124158 do not match other copies of the same chips (median correlation 0.02 with GSE211692; every other set with shared chips has a median of 1.00, see `results-secondary/copy-agreement.json`). Its probe names or values may be misassigned. It is left out of the audit, which drops 51 samples of unknown hospital. It is part of the CR-miRNA reconstruction, as in the paper.
20. The main fits stop at the library's default rule, before full convergence, and their last digits depend on the number of processor threads. A strict repeat gives a difference between `mixed_controls` and `outside_only` of 0.088, 0.012 and 0.009 instead of 0.105, 0.012 and 0.009 (`results-secondary/solver-check.json`).
21. That all cancers come from the cancer hospital is taken from the papers; GEO does not print a hospital for them. The partial confounder test could therefore not run.
22. After removing its training samples, miRBiT has 28 cancer-hospital controls left in the audit, so that repeated rate has a wide interval (0.877 to 1.000).
23. In the audit, outside controls are Yokohama and geriatrics samples together, and samples of unknown hospital are in no source difference.
24. The passing result of the training experiment comes from a redesign (learned cut-off) made after attempt 1 failed on the same test samples. It is exploratory and not independently confirmed.
25. With the learned cut-off the mixed model misses 37% to 45% of cancers, and its probabilities are not calibrated.
26. The unseen benign types come from the same hospital as the other cancer-hospital controls, so the test shows transfer to a new disease, not to a new hospital.
27. The GSE201359 matrix file on GEO is small for its size (about 0.9 bytes per value, against 1.7 to 5.6 in the other sets with 2,565 microRNAs). Undetected signals may be stored differently there. In the five opened sets checked, 24% to 34% of values are below 0. The models that use all microRNAs may therefore change for a technical reason. This was seen from file sizes only and not checked before the final test. An empty value counts as 0.1, as GEO's processing text says.
28. The three final models are single fits on one random draw (seed 0), and the learned cut-off of `mixed_controls` uses the worst of five control groups, one with only 13 samples. Its value could differ in another draw.
29. The final test reports 10 entries without correction for multiple models. Only miRBiT is the primary result.
30. In the final test 60.6% of the values are blank, against about 0% in the development sets. Models that use all microRNAs, including Retune A, cannot be judged fairly there. miRBiT uses 8 microRNAs without a blank value.
31. Retune A did not transfer to GSE201359: 0 of 128 cancers found, ranking no better than chance.
32. The explanation of the final test (blank values, single rules, bladder cancer comparison) is post hoc.
33. The storage comparison in GSE73002 failed the planned copy-agreement limit (0.84 against 0.9) and is exploratory. Its groups are not randomised and differ in collection purpose as well as storage temperature.
34. (Tested later, see 48.) GSE59856 was quantile normalised, unlike the models' own data, so for the oesophagus, liver and stomach models normalisation and storage route are not fully separable. GSE201359 (bladder) has the same internal-control normalisation.
35. Storage duration, freeze-thaw cycles and processing delay are not published per sample.
36. Adjusted mutual information intervals by bootstrap fail for attributes with many categories; age intervals are not reported.
37. The one-week refrigerator step is printed in two of the source papers (liver, ovary); whether it holds for every biobank sample is not known.
38. Stage, age and sex were not matched between the -20 C and -80 C cancers. GEO holds age and sex per patient for GSE211692 and GSE59856 (no age for its liver cancers), none for GSE201359.
39. No overlap-free -20 C sensitivity can be computed: nearly all -20 C cancers in GSE211692 are in the models' own datasets.
40. One of the two models trained on -80 C cancers (breast 2016) finds cancer on both routes, so the failure is not universal. The other (pancreas and biliary tract 2015) misses most cancers of the -20 C route.
41. GSE201359 holds urothelial cancers; 14 of the 126 patients in its publication had upper-tract disease without bladder cancer.
42. 174 of the 175 cancers of the -20 C route scanned in May 2015 are in the training collection of miRBiT, so the comparison within one month uses training samples on that side.
43. The lung paper states -20 C for the Yokohama controls, five other papers state -80 C for the same clinic. The paper follows the five.
44. On the only shared scan day the breast index of 2016 found 41 of 50 cancers of the -20 C route and 3 of 7 of the -80 C route.
45. In GSE59856 and GSE201359 no chip slide holds cancers and controls together, so AUC values there may reflect batch.
46. 139 liver disease patients stored at -80 C are often called cancer (miRBiT 101, breast 118). Route is not the only influence. GSE119159 lists the same chips as exosomes.
47. The -80 C route is not one protocol: up to a day before serum separation in GSE59856, at once in GSE201359. Haemolysis is not reported.
48. The normalisation control copies only the last step of quantile normalisation and raised false alarms of the oesophagus index in benign patients (49 to 155 of 568).
49. Plans have no external time stamp and the study was not registered.
50. GEO holds no storage field. Temperatures are stated by the source papers for groups and were assigned through the group labels in GEO (for GSE73002: `TR_B` 74 samples at -80 C, `TS_B` 1,206 at -20 C). No single sample was confirmed. The GEO summary of GSE73002 describes all 1,280 breast samples as biobank samples, the paper separates the 74.
51. Only an experiment that divides serum of the same people over both routes can show the cause.
52. The reverse test uses one index. It was prompted by an external reader and its rough results were known before the plan was hashed. Among the 13 printed formulas the share of -20 C pancreatic cancers found runs from 14.3% to 54.9%.
53. The haemolysis marker (miR-451a minus miR-23a-3p) has published limits only for PCR. Between the 5th and 95th percentiles of both routes only 4 samples of the -80 C route remain.
