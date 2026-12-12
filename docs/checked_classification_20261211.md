# Checked historical classification — 11 December 2026

This is an operational correction and new history recovery, not independent
human validation. The seven-case pilot remains instrument development.

## Preserved inputs and evidence

The original frame, sample, taxonomy and `data/classification_results.csv` are
unchanged. SHA-256 digests are in
`data/classification_checked_20261211/summary.json`. That directory contains:

- `reference_status.csv`: every attempted reference, including operational errors;
- `classification_results.csv`: successful assignments only;
- `evidence.jsonl`: Git args, return codes, stdout/stderr, recovered refs and decisions;
- `comparison.csv`: occurrence-aware comparison against historical assignments;
- `summary.json`: counts, coverage, input hashes and executed-script hashes.

The script hashes identify the executed version. After execution, a serialization-only
fix replaced nonstandard JSON NaN values with null; later CLI overwrite protection
does not change classification rules. The evidence retains commit identifiers in
addition/deletion/follow query outputs, not just category labels.

## Results

The preserved sample contains 152 repositories and 1,465 eligible references.
The checked recovery classified 1,346 references from 142 repositories. There
were 119 operational errors: 25 references in six repository-recovery failures
and 94 references in four repositories with unavailable anchor objects.
Errors have a blank category and are excluded from category proportions.
These 119 errors are unrelated to RQ1's 119 undocumented status-2 records.

| Category key | References | Percent |
|---|---:|---:|
| never (display: no addition detected) | 726 | 53.9 |
| deleted_before_anchor | 428 | 31.8 |
| created_later | 123 | 9.1 |
| renamed | 59 | 4.4 |
| other | 10 | 0.7 |

| Recorded stars | Selected repos | Successful repos | Successful refs | Error refs |
|---|---:|---:|---:|---:|
| 0–9 | 50 | 44 | 253 | 12 |
| 10–99 | 45 | 42 | 484 | 24 |
| 100+ | 57 | 56 | 609 | 83 |

All 1,193 historical references that still received a category kept their category.
Of the 1,298 historical assignments, 105 now had errors (72 never, 4 deleted,
29 other). Another 153 references previously without results received categories;
14 newly attempted references had errors. Recovery occurred on 11 December 2026,
using existing caches without fetch and new bare clones in a separate cache.
Histories are mutable; this comparison does not isolate the causal effect of
checking exit statuses. An unavailable anchor in a recovered clone does not prove
its deletion from the remote repository.

## Rules and reproduction

Rule precedence, rename detection, timestamp comparisons and basename override
are unchanged. `created_later` still uses the final returned addition record,
not an explicit minimum timestamp or ancestry check. Failed queries raise an
exception and cannot be interpreted as empty successful queries. A failed
alternative-path query also leaves the reference without a category.

From the repository root, choose a **new** output directory:

```powershell
python -B -m unittest test_clone_classify test_export_paper_figures -v
python -B rerun_classification.py --output-dir data/classification_checked_NEW --workers 6 --clone-timeout 180
python -B export_paper_figures.py
```

The rerun refuses existing output directories and never redraws the sample.
New histories need network access and may produce different outcomes. Full Git
stdout can be large; preserve evidence for auditing. `clone_classify.py` also
requires a new `--output` path for its legacy classification entry point;
use the rerun entry point for complete evidence and comparison artifacts.

## Paper decisions

No new human evaluation or anchor-selection investigation was opened. RQ1
identifies a repository state by supplied SHA; alignment with task completion
remains unknown. Missing targets and procedure categories do not demonstrate
missing functionality. Reference proportions are unweighted descriptions, not
population estimates. The paper figures use the checked run; existing dashboard
charts continue to show the preserved historical run.