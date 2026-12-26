# Storage test plan (26 Dec 2026)

Follow-up written after the final test. Hashed before any gene value of GSE73002 or GSE59856 was downloaded.

## Known before hashing
- Sample labels, chip codes and scan dates of both datasets, and the methods of Shimomura 2016 (doi:10.1111/cas.12880) and Kojima 2015 (doi:10.1371/journal.pone.0118220).
- p024 reports that miRBiT calls 79 breast cancers of GSE73002 non-cancer, without saying which. This total made the storage question likely to succeed, so it is not a blind test.
- 1,058 of the 1,206 breast cancers stored at -20 C are also in other opened sets, where miRBiT calls nearly all of them cancer. None of the 74 stored at -80 C is in another set.

## Question
Does miRBiT follow storage of the sample instead of cancer, when hospital and disease are the same?

## Groups, by printed title prefix
| Group | Prefix | Source paper | Number |
|---|---|---|---|
| Breast cancer, National Cancer Center Hospital, -20 C | `TS_B` | Shimomura 2016 | 1,206 |
| Breast cancer, same hospital, -80 C | `TR_B` | Shimomura 2016 | 74 |
| Benign breast disease, same hospital, -20 C | `TS_G` | Shimomura 2016 | 54 |
| Prostate cancer and benign prostate disease, St Marianna, -80 C, not separable in GEO | `TR_PR` | Shimomura 2016 | 93 |
| Six other cancers, National Cancer Center Hospital East, -80 C | GSE59856, cancer labels | Kojima 2015 | 400 |
| Benign pancreatic or biliary disease, Hospital East, -80 C | GSE59856 | Kojima 2015 | 21 |
| Healthy company volunteers | GSE59856 | Kojima 2015 | 150 |

## Primary test, miRBiT only
Share of breast cancers called cancer, -20 C against -80 C, with exact 95% intervals.
- **Supported:** the interval of the -20 C group is wholly above 50% and that of the -80 C group wholly below 50%, over all samples AND within samples scanned in May 2015 only (175 and 55), the month that holds both groups in number.
- **Contradicted:** the interval of the -80 C group is wholly above 50%.
- Otherwise inconclusive.

## Second test
The 400 cancers of GSE59856 stored at -80 C. If the interval is wholly above 50%, storage does not explain miRBiT in general, whatever the primary test says. Wholly below 50% supports it in a second hospital campus and six other cancers.

## Described only
- Rates of the other groups, each miRBiT rule on its own, and the medians of its 8 microRNAs.
- The 2020 lung model and the 4-microRNA rebuild on the breast groups.
- Within May 2015 breast cancers: how many microRNAs separate the two storage groups with AUC above 0.9 or below 0.1.

## Checks before calls
- Any of the 8 microRNAs missing or blank stops the test.
- Chips that GSE73002 shares with GSE106817 or GSE211692 must agree (median correlation above 0.9); otherwise the values are not usable, as happened with GSE124158.

## Limits stated in advance
- The two storage groups are not randomised. The -80 C samples were collected for earlier research, so collection, handling and storage time may differ as well. Wording: "storage route", never "temperature causes".
- One model, one chip maker, one country. The -80 C group has 74 samples.
