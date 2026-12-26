# Second deviation, GSE73002 only (26 Dec 2026)

Written after the copy check failed and before any model call on GSE73002 was computed.

- Under the plan the primary test has NO result: median copy correlation is 0.837 (GSE211692) and 0.845 (GSE106817), below the limit of 0.9 fixed in advance. This stays the official outcome.
- The limit was meant to catch swapped values, as in GSE124158 (0.02). 0.84 is far from that, but was not foreseen.
- An analysis outside the plan is run and labelled exploratory. It counts as interpretable only if both hold:
  1. Identity: for at least 95% of the shared chips, the best-correlated copy among all shared chips is the same chip (GSE211692).
  2. Same calls: miRBiT gives the same call on both copies for at least 95% of the shared chips (GSE211692).
- If either fails, no rate from GSE73002 is reported.
- Groups, limits and wording stay as in the plan. The word "supported" is not used for this analysis.
