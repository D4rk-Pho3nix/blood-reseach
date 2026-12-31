# Ranking by slide series for two later models (29 Dec 2026)

Exploratory. Prompted by a thirteenth critical reading, which came with counts for the first model, so those were known before this file was hashed. The counts of the second model by slide series were not known.

The planned AUC values in GSE59856 of the model for 13 cancer types and of the four oesophageal pairs mix two series of chip slides. The split of the first slide series check is applied to both models without change: early part (series SH3X) and late part.
1. Model for 13 cancer types: cancers of the early part against the volunteers, cancers of the late part against the volunteers, cancers of the late part against the benign patients. All volunteers are early and all benign patients are late.
2. Four pairs: the oesophageal cancers, all late, against the volunteers, against the benign patients and against the other cancers of the late part.

Bootstrap intervals as before. Only a comparison inside one part can be read as ranking of cancer. The planned values are printed next to the split values.
