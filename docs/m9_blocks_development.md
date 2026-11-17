# M9 v2: development segmentation inspection

Parser: `2.0-draft.1`. Status: **draft, not frozen**. This is a structural smoke test on development specs, not independent validation, accessibility classification, or a new sample.

| Check | Observed result |
|---|---:|
| Existing diagnostic lines mapped | 42 |
| Source specs | 41 |
| Physical source lines partitioned | 8,657 |
| Primary records | 2,766 |
| Unsupported fallback records | 56 |
| Blank-gap table extensions diagnosed | 32 |

The primary partition includes structural records such as whitespace, headings, table headers and code. Full accounting is not equivalent to a fully supported/approved sampling frame. Diagnostics inside already owned requirement/scenario sections are not recursively enumerated.

## Obsidian boundary regression

Spec `79ab37216defd053`, path `openspec/archive/cleanup-organize-docs/.checkpoints/checkpoint-20251024-054228-step12/spec.md`:

| Source lines | Primary interpretation | Relationship to L449 |
|---|---|---|
| 439-441 | Table header, blank gap, delimiter | Auxiliary table context only |
| 442-448 | Individual data-row blocks | Separate primary blocks |
| **449** | **Individual `table_row` block [449,449]** | **Body of the target block** |
| 450 | Blank structural record | Not part of L449 |
| 451 | Bold-label paragraph: Accessibility Requirements | Not part of L449; not an ATX/Setext heading |
| 452 onward | List items | Not part of L449 |

The first development run rejected L449 as unsupported because the header and delimiter are separated by a blank line. The generic parser was extended to accept and diagnose that form, with a synthetic regression fixture. This is disclosed development tuning, not a successful blind test. A boundary table is used instead of an accuracy chart because no classifier or performance estimate is being evaluated.

Full source spans/context and diagnostics: `data/m9_blocks_development.jsonl`. Hashes, parser/script provenance, counts and mappings of all selected lines: `data/m9_blocks_development.json`. Execution instructions are in `reproduction-steps.md`; interpretation and remaining gates are in `reasoning.md`.