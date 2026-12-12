# Paper figure exports

Run from the repository root:

```powershell
python export_paper_figures.py
python -m unittest test_export_paper_figures test_chart_paper_gap
```

The exporter reads the original SpecMine parquet configured through `db.py`
(`SPECMINE_DATA`) and `data/classification_checked_20261211/classification_results.csv`.
The historical `data/classification_results.csv` remains unchanged. Use `--results PATH`
to export another explicitly selected run. It reuses the census
aggregation from `chart_paper_gap.py`, the category palette from `chart_style.py`
and the popularity order/label threshold from `chart_by_bucket.py`.
It does not modify research inputs, classifiers, dashboard PNGs, or the manuscript.
Use `--output-dir PATH` to change the export destination.

## Outputs

`data/paper/` contains three PDF/PNG pairs (`chart_paper_gap`, `chart_outcomes`,
`chart_by_bucket`), three corresponding CSV tables, `rq1_repository_summary.csv`, and `figures.json` with
suggested captions and full descriptions derived from the plotted data.
The global outcomes figure is intended to replace, not duplicate, the manuscript's
global category table. Inclusion and float placement remain manuscript decisions.

## Publication style and accessibility

- Native width is 3.5 inches; verify against the final LaTeX column width.
  Text is at least 8 pt at that width; shrinking the figure also shrinks text.
- Target width:height is 2:1; 2:1.25 is the compact strata layout.
  If readability requires more height, the absolute maximum is 2:1.5
  (height/width <= 0.75), or 2.625 inches at 3.5 inches wide.
  Current heights are reduced by 16% from that layout, with fonts unchanged:
  1.47 inches (gap and global categories) and 1.8375 inches (strata), at
  3.5 inches wide. The exception does not enlarge the current figures.
  Exporter and tests enforce the absolute maximum.
  It includes the category key but not the separate LaTeX caption. The category key uses three
  columns beneath the stacked bars. The displayed label is `no addition detected`;
  its replication-data key remains `never`. The extra legend clearance does not
  increase figure height or reduce the native font size.
- PDF is vector output with TrueType font embedding requested through Matplotlib.
  PNG previews are 600 dpi, with the same layout and embedded Description metadata.
- No internal title, subtitle, or methodological footnote: use the suggested
  LaTeX captions and the method section instead. Axes, values, and the stacked
  chart's category key remain part of the figure.
- Shared category colors retain their meaning across figures. All historical
  categories have distinct hatches as a second encoding. The horizontal charts
  also identify every bar directly. Dark outlines and opaque white label
  backgrounds protect readability of the stacked chart's value labels.
- Counts and full percentages, including small unlabeled segments, are available
  in CSVs and the descriptions. Counts are references, not tasks or repositories;
  history proportions are unweighted procedure outputs, not validated causes.
- Automated checks cover font size, text containment, category encodings,
  selected contrast thresholds, counts, output dimensions, and PNG descriptions.
  They do not establish accessibility conformance or detect every overlap.

The PDF files are **not tagged accessible figures**. PNG Description and PDF
Subject metadata do not install alternative text in a compiled manuscript.
The final document must separately associate appropriate descriptions with the
figures using its supported accessibility workflow. A caption alone is not a
replacement for the complete data description. Keep the CSVs available in the
replication package, and verify reading order and text alternatives in the final
PDF. Do not claim PDF/UA or WCAG conformance from this exporter or its tests.

Before submission, visually inspect each figure in color and grayscale at native
column width, especially the small stacked segments and hatch key. Check actual
font embedding, final captions, clipping, float placement, four-page pagination,
and screen-reader access after the manuscript can be compiled. These manual and
document-level checks are not replaced by a successful export.