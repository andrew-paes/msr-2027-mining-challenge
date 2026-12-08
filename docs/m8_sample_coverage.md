# Historical M8 sample coverage

Supporting table derived from the preserved selection and results; this is not a new human audit.

| Star band | Selected repositories | With results | Without results | Classified references |
|---|---:|---:|---:|---:|
| 0-9 | 50 | 44 | 6 | 247 |
| 10-99 | 45 | 41 | 4 | 486 |
| 100+ | 57 | 52 | 5 | 565 |
| Total | 152 | 137 | 15 | 1298 |

Sources: `data/classification_sample.csv` and `data/classification_results.csv`, under the root `C:\Users\andre\source\repos\msr-2027\msr-2027-mining-challenge`.

Reproduction: `python -B m8_sample_coverage.py` at the root above. Numerical output: `data/m8_sample_coverage.csv`. No cloning or reclassification.

“Without results” means absent from the classifications CSV; it does not establish deletion, privacy or any other specific cause. Even in the 100+ band, selecting the entire frame did not yield complete observed coverage. References are not distinct files or tasks.

Editorial use: supporting table; inclusion in the body depends on space. The two figures and the global category table remain the main selection. M8 proportions are observed and unweighted, not estimates for the entire population.
