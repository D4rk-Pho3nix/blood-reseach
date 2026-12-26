# Deviation from the storage test plan (26 Dec 2026)

Written after the plan's stop rule ended both tests and before any model call was computed. Seen so far: positions of blank values and nothing else.

- Reason: 4 of 4,113 samples in GSE73002 (3 healthy, 1 breast cancer stored at -20 C) and 2 of 571 in GSE59856 (pancreatic cancer) have one blank among the 8 microRNAs of miRBiT.
- Change: samples with a blank in a model's microRNAs are left out of that model's rates and their number is reported. All limits, groups and marks stay.
- Worst case reported too: the left-out -20 C cancer counted as not called, the two pancreatic cancers counted as called.
- Copy agreement uses the probes with a value in both copies.
- Quantile normalisation in GSE59856 keeps the order of microRNAs inside a sample, so the miRBiT rules are not affected by it.
