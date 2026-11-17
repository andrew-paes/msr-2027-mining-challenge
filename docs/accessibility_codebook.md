# Accessibility vocabulary validation codebook

Version 1.0, fixed before human labeling, 2026-11-14.

Historical round-1 codebook, preserved rather than revised to fit labels. The first committed record followed labeling; this is not proof of preregistration. Round-1 weighted precision was 54% (decision: rethink); this codebook does not certify detector approval. The v2 definition remains draft, and task-level association is blocked pending the gates in `m9_analysis_plan.md`.

## Purpose and scope

Validate the precision and conditional recall of the **existing, frozen** eight-category vocabulary in `extract_accessibility.py`. This is a spec-line validation, not a WCAG conformance audit, an implementation assessment, or the task-level traceability analysis. Default scope is OpenSpec; `--tool all` creates a separate supplementary calibration, not an extension of the traceability population.

The categories are a curated operationalization conceptually aligned with WCAG 2.2, not an official WCAG taxonomy. Alignment supports content validity; precision and coverage require independent human validation. The empirical papers below motivate attention to accessibility, development practice, and checker limitations; none validates these regexes or the numeric decision thresholds.

## Unit of coding and fields

One nonempty spec line, uniquely identified by `(file_url_sha16, line_number)`, retaining the source text. A line containing several requirements is positive if at least one substantive accessibility requirement is present. Do not split, duplicate, or renumber sampled lines.

- `label`: `1` for a substantive accessibility requirement, constraint, acceptance criterion, accessibility test/fix, or description of required product behavior; otherwise `0`.
- `comment`: explain ambiguity or the reason for a negative label. Add a WCAG criterion when useful.
- `human_categories`: for every `label=1`, one or more category names below, separated by `;`; empty for `label=0`. Assign by meaning, not by the detector's `matched_categories`.
- `label_2`, `comment_2`: optional independent second-coder judgment. Do not copy the first coder's answers.

Human coders may inspect the source line in its immediate document context to resolve meaning, recording the context used in `comment`. Context cannot turn an unrelated line into a requirement. Do not edit machine fields, sample weights, or identifiers. Preserve UTF-8 and quote multiline/comma-containing CSV cells correctly.

## Core definition

Code `1` when the line specifies, tests, or remedies software behavior enabling people with disabilities to perceive, operate, understand, or reliably interact with the product through compatible user agents and assistive technology. WCAG 2.2 supplies four anchors [W3C]:

- **Perceivable:** information and UI presentation can be perceived, including alternatives to visual or auditory presentation.
- **Operable:** controls and navigation can be used through supported input methods, without avoidable physical barriers.
- **Understandable:** information and interaction can be understood, including assistance with input and errors.
- **Robust:** structure and behavior can be interpreted reliably by user agents and assistive technologies.

Disability need not be named if the required behavior clearly corresponds to an accessibility criterion. Conversely, an isolated keyword is insufficient. WCAG targets web content; applying its concepts to other software is a conceptual coding aid, not a claim of formal non-web conformance.

## Per-category criteria

All examples below are **illustrative examples written for this codebook**, not quotations or labeled corpus observations. Categories overlap. Assign all substantively supported categories, but do not add `general` automatically to every positive.

### compliance

- Definition: explicit product accessibility conformance obligations or conformance testing.
- WCAG reference: all four principles and WCAG 2.2 conformance requirements. Section 508, EN 301 549, and the Americans with Disabilities Act are normative/legal references, **not interchangeable with WCAG**; do not infer legal compliance from a keyword.
- Include (`1`): an applicable accessibility standard is required, assessed, or used as acceptance criteria.
- Exclude (`0`): citations, filenames, laws unrelated to accessibility, programming-language or token names.
- Positive: “Meet WCAG 2.2 AA for the checkout.”; “Audit the settings dialog against Section 508.”; “Resolve accessibility defects identified by the EN 301 549 assessment.”
- Negative: “Store the standards bibliography in wcag.md.”; “Compile the parser with Ada.”; “Display the ADA token price.”

### assistive_technology

- Definition: alternatives, names, announcements, and compatibility supporting assistive technology.
- WCAG references: 1.1.1 Non-text Content, 1.3.1 Info and Relationships, 4.1.2 Name, Role, Value, 4.1.3 Status Messages.
- Include: text alternatives, screen-reader output, ARIA behavior, or tests of assistive interoperability.
- Exclude: ordinary text processing, homonyms, or a tool named without a required behavior.
- Positive: “Give each informative image meaningful alt text.”; “Announce upload completion in TalkBack.”; “Expose the expanded state to screen readers.”
- Negative: “ARIA is the internal service codename.”; “Use JAWS as the test account username.”; “Copy the accessibility-tool bibliography.”

### interaction

- Definition: barrier-free navigation, focus, timing, input operation, and avoidance of harmful interaction.
- WCAG references: 2.1 Keyboard Accessible, 2.3.1 Three Flashes or Below Threshold, 2.3.3 Animation from Interactions, 2.4 Navigable, 2.5 Input Modalities.
- Include: keyboard access, skip links, focus behavior, pointer alternatives, reduced motion, flash restrictions, or accessible touch targets, including terms absent from the regexes.
- Exclude: developer keyboard shortcuts, unrelated “focus,” raw pointer manipulation.
- Positive: “Add a skip link to bypass repeated navigation.”; “Increase touch targets to 44 by 44 CSS pixels.”; “Provide button controls as an alternative to dragging.”
- Negative: “Focus this sprint on database migrations.”; “Free the pointer after allocation.”; “Document the editor's build shortcut.”
- Target-size note: 2.5.5 (AAA) specifies 44 by 44 CSS pixels; 2.5.8 (AA) specifies 24 by 24 CSS pixels, with exceptions. Do not equate these criteria.

### visual

- Definition: presentation that accommodates low vision, color-perception differences, text enlargement, or spacing needs.
- WCAG references: 1.4.1 Use of Color; 1.4.3/1.4.6 Contrast; 1.4.4 Resize Text; 1.4.10 Reflow; 1.4.11 Non-text Contrast; 1.4.12 Text Spacing.
- Include: adequate contrast, non-color indicators, reflow, scaling without loss, text-spacing adjustments.
- Exclude: branding aesthetics, image-processing contrast, or changing a font with no accessibility behavior established.
- Positive: “Preserve content when text is enlarged to 200%.”; “Reflow without horizontal scrolling at the required narrow viewport.”; “Do not use color alone to identify validation errors.”
- Negative: “Increase contrast in the photo-editing filter.”; “Use the brand's blue palette.”; “Rename the low_vision test fixture directory.”

### media

- Definition: alternatives that make audio/video content perceivable without relying exclusively on hearing or vision.
- WCAG references: 1.2.1 through 1.2.5, including Captions and Audio Description.
- Include: synchronized captions, appropriate audio descriptions, and equivalent media alternatives. A transcript can be positive by meaning despite its exclusion as a bare detector term.
- Exclude: image captions as layout labels, meeting/chat/AI transcripts, or ordinary media metadata.
- Positive: “Provide synchronized closed captions for prerecorded tutorials.”; “Describe essential visual actions in the tutorial audio track.”; “Provide an equivalent text transcript for the audio-only instructions.”
- Negative: “Export the AI chat transcript as JSON.”; “Render the chart caption below the figure.”; “Sort media files by duration.”

### semantic

- Definition: meaningful programmatic structure and relationships, rather than merely visual styling.
- WCAG references: 1.3.1 Info and Relationships; 2.4.6 Headings and Labels; 4.1.2 Name, Role, Value.
- Include: correct semantic roles, landmarks, heading hierarchy, or programmatically associated field labels.
- Exclude: authorization roles, configuration roles, or section headings with no product requirement.
- Positive: “Expose the search area as a search landmark.”; “Associate each form label programmatically with its input.”; “Use semantic headings to expose the page structure.”
- Negative: “Set role=admin in the permissions record.”; “Assign the reviewer role to the maintainer.”; “Rename the heading in the release notes.”

### motor_cognitive

- Definition: support for speech input, limited dexterity, comprehension, and error recovery.
- WCAG references: 2.5.3 Label in Name, 2.5.7 Dragging Movements, 3.1.5 Reading Level, 3.3.1 Error Identification, 3.3.2 Labels or Instructions. Use `interaction` as well when the required input behavior supports it.
- Include: voice-activation labels, alternatives to precise gestures, understandable instructions, and identifiable/correctable errors.
- Exclude: audio generation alone, ordinary business prose, internal exception logging.
- Positive: “Match the accessible name to the visible label for voice control.”; “Identify invalid fields in text and explain how to correct them.”; “Provide plain-language instructions suitable for users with cognitive disabilities.”
- Negative: “Generate a voice track for the advertisement.”; “Write the deployment memo in plain language.”; “Log the parser error code to stderr.”

### general

- Definition: substantive accessibility work not otherwise specified, or cross-cutting disability access requirements.
- WCAG reference: the four principles collectively; no unique success criterion follows from “a11y.”
- Include: an explicit accessibility quality goal, test, or remediation commitment.
- Exclude: incidental mentions, labels, team names, bibliographic headings, or availability/reachability.
- Positive: “Perform an accessibility review before release.”; “Fix the a11y regressions in the checkout.”; “Ensure disabled users can complete the onboarding flow.”
- Negative: “The API is accessible on port 8080.”; “Tag the issue with accessibility for triage.”; “Accessibility resources: bibliography.”

## Decision rules

1. **Meaning over words.** A match is a sampling mechanism, not ground truth. Missed skip links, reflow, dragging alternatives, flash restrictions, and error assistance can be positive.
2. **Substantive requirement over incidental mention.** A product constraint, test, or fix can be positive without `shall` or `must`. A bibliography or isolated heading is not sufficient. Descriptive prose counts when it states required product behavior; generic discussion does not.
3. **No verifiability gate.** The M6 flag (`shall`/`must` or a measurable threshold) is not used for human labeling or M9 exposure. A requirement may be genuine yet underspecified.
4. **Disambiguate.** “Accessible” may mean reachable; Ada may be a language and ADA a token; `role=` may describe authorization; captions/transcripts may have no accessibility purpose.
5. **Negation and exclusions.** “Accessibility is out of scope” alone is `0`; “Do not trap keyboard focus” is a substantive positive requirement. Record difficult cases.
6. **When unresolved, code `0` and explain why.** Do not infer disability support from a generic usability feature without supporting behavior/context. This conservative rule may itself reduce measured recall and must be acknowledged.
7. Freeze this version before labeling. Changes after disagreements require a new version and documented re-coding or an independent new sample, not silent post-hoc relabeling.

## Reliability

With two coders, code independently and compute unweighted observed agreement and Cohen's kappa **before adjudication**, separately for the precision and negative samples. The project criterion is kappa >= 0.7; it is not a universal validity guarantee. Kappa is undefined when expected agreement is one. Report sample sizes, disagreements, and the prevalence sensitivity of kappa. If below the criterion, resolve codebook ambiguity before treating the evaluation as reliable.

`label` stores the first coder's initial decisions during reliability assessment; `label_2` stores the second coder's. Archive this version before adjudication. A separately archived adjudicated copy may replace `label` for final accuracy estimation, but its agreement output is **not** the original reliability result. The executable reports no reliability when a second coder is absent and blocks partially completed second-coder columns.

## Sampling, estimates, and decision rule

- Precision frame: unique detected lines, no `verifiable` filter. Disjoint strata combine tool and the entire category set. At least three sampled lines cover each category when at least three exist; a category with fewer lines is fully represented. Category reports overlap and must not be summed.
- Each stratum has a simple random sample without replacement. Population/sample counts and inverse inclusion weights are stored. Overall precision uses those weights, not the pooled raw success rate.
- Negative frame: all nonempty undetected lines **only in specs with at least one detected line**. Prose, headings, tables, and code lines remain eligible so false-negative prevalence has a defined denominator. Reservoir sampling by tool avoids loading the corpus into memory.
- Let `TP_hat = sum_h N_positive,h * p_hat,h` and `FN_hat = sum_j N_negative,j * q_hat,j`. Conditional recall is `TP_hat / (TP_hat + FN_hat)`. `q_hat` alone is **not** recall. Human categories define category-specific recall; detected categories define category precision.
- Within-stratum proportions receive Wilson 95% intervals. Weighted aggregates and recall use monotone propagation of Bonferroni-adjusted stratum Wilson limits, not Wilson applied to synthetic population counts. Overall recall and each category recall have their own approximate 95% envelopes; these are not simultaneous across all eight category reports. No spec/repository cluster adjustment or finite-population correction is made; full-enumeration strata are exact for the frozen frame. Sparse category intervals may be very wide. Zero observed misses does not establish perfect recall.
- Fixed decision on **unrounded weighted overall precision**: >=80% proceed; >=60% and <80% tighten the worst categories and redraw; <60% rethink. These percentages use estimated true positives divided by the detected-line population. Interval width and category diagnostics accompany, but do not retroactively change, the rule.
- There is no predeclared recall approval threshold. Report conditional recall and residual limitations; precision approval does not establish sufficient coverage or authorize task-level outcome analysis.

## Required limitations

This audit excludes every spec with zero vocabulary detections, including wholly missed accessibility specs. It estimates **conditional**, not global, recall. It does not estimate false-negative repository exposure or establish whether misclassification attenuates, exaggerates, or reverses the exploratory association with `never`. The observed bridge cannot be described as conservative on this evidence alone. Spec-line validation does not replace subsequent task-line validation.

The implementation evaluates the **actual frozen extractor**, including its fast prefilter as well as `ACCESSIBILITY_PATTERNS`. A regex can theoretically match spacing that the prefilter does not admit. That discrepancy is part of detector coverage, not permission to modify the extractor during validation. Input hashes and a machine-field digest accompany each sample; changed source content or inconsistent CSV/JSONL detections block generation.

## Sources and provenance

Primary sources consulted in their publisher/author versions (no numeric performance claim is transferred to this vocabulary):

- [W3C] *Web Content Accessibility Guidelines (WCAG) 2.2*, W3C Recommendation, dated 12 December 2024. Canonical definition and success criteria. Source identifier: `https://www.w3.org/TR/2024/REC-WCAG22-20241212/`.
- Alshayban, A.; Ahmed, I.; Malek, S. (2020). *Accessibility Issues in Android Apps: State of Affairs, Sentiments, and Ways Forward*. ICSE. DOI `10.1145/3377811.3380392`. Context: accessibility issues, developer awareness, and analysis limitations.
- Bi, T.; Xia, X.; Lo, D.; Grundy, J.; Zimmermann, T.; Ford, D. (2022). *Accessibility in Software Practice: A Practitioner's Perspective*. TOSEM. DOI `10.1145/3503508`. Context: accessibility across development stages, requirements and practitioner challenges. This replaces the incorrectly attributed duplicate PDF, not an ICSE 2018 web-violation study.
- Chen, S.; Chen, C.; Fan, L.; Fan, M.; Zhan, X.; Liu, Y. (2022). *Accessible or Not? An Empirical Investigation of Android App Accessibility*. arXiv `2203.06422`. Context: issue-level assessment and limitations of exploration coverage.
- Zhong, M.; Chen, R.; Chen, X.; Fogarty, J.; Wobbrock, J. O. (2025). *ScreenAudit: Detecting Screen Reader Accessibility Errors in Mobile Apps Using Large Language Models*. CHI/arXiv `2504.02110`. Context: screen-reader errors outside traditional checker coverage.

Local PDFs are held under `C:\Users\andre\Downloads\MSR 2027\Artigos\Accessibility`. Their presence and the replacement file were verified. No PDF text extraction library was installed; bibliographic identity and source content were checked against primary online versions. The two other local papers on agile requirements and the NFR framework are not used as evidence here because their contents were not reviewed.