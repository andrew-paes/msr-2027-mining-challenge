# %% [0] M9 - Bilateral contextual review, diagnostic rather than approval
#   Data:        Frozen round-1 labels + original specs.jsonl
#   Selection:   All negatives + 20 random positives with category coverage
#   Context:     +/-3 original lines; Markdown ancestor headings; seed 42
#   Limitation:  No corrected precision or phase-two estimator is computed
# =====================================================================
"""Export CSV, Portuguese reading copy, and manifest without editing round 1."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import random
import re

import pandas as pd

from extract_accessibility import SPECS_JSONL
from m9_analysis import CATEGORIES, DATA, HERE, KEY, SEED, file_sha, read_labeled

REVIEW_FIELDS = (
    "revised_label", "revised_categories", "review_justification", "reviewer",
    "line_vs_block_decision", "review_date", "review_codebook_version",
)


def load_groups(path):
    """Use the evaluator's versioned table, not a duplicate manually copied map."""
    text = Path(path).read_text(encoding="utf-8")
    groups = {}
    for group, sha, number in re.findall(
            r"^\| ([ABCD]) \| ([0-9a-f]{16}) \| (\d+) \|", text, re.MULTILINE):
        key = (sha, int(number))
        if key in groups:
            raise ValueError(f"Duplicate review group: {key}")
        groups[key] = group
    if not groups:
        raise ValueError("No evaluator groups found in review document.")
    return groups


def select_items(frame, groups, n_positive=20, seed=SEED):
    """Category-coverage draw then random fill; individual positive pi unknown.

    Each coverage step is random among unselected candidates. A category already
    represented by a selected multi-category line needs no additional draw.
    The selection fraction is NOT the individual inclusion probability.
    """
    if n_positive < 1:
        raise ValueError("Positive target must be at least one.")
    frame = frame.copy()
    frame["line_number"] = frame.line_number.astype(int)
    if frame.duplicated(KEY).any() or not frame.label.isin([0, 1]).all():
        raise ValueError("Unique keys and complete binary original labels required.")
    frame = frame.sort_values(KEY).reset_index(drop=True)
    negatives = frame[frame.label.eq(0)].copy()
    negative_keys = set(zip(negatives.file_url_sha16, negatives.line_number))
    if set(groups) != negative_keys:
        raise ValueError("Evaluator groups must match exactly the negative keys.")
    positives = frame[frame.label.eq(1)].copy()
    if positives.empty:
        raise ValueError("No positive candidates.")
    cats = positives.matched_categories.map(lambda v: set(v.split(";")))
    if any(not value or not value <= set(CATEGORIES) for value in cats):
        raise ValueError("Unknown or missing detected categories.")
    rng = random.Random(seed)
    chosen, reasons, covered = [], {}, set()
    for category in CATEGORIES:
        if category in covered:
            continue
        pool = [i for i in positives.index if i not in reasons and category in cats[i]]
        if pool:
            index = rng.choice(pool)
            chosen.append(index)
            reasons[index] = "category_coverage:" + category
            covered.update(cats[index])
    target = min(len(positives), max(n_positive, len(chosen)))
    pool = [i for i in positives.index if i not in reasons]
    for index in rng.sample(pool, target - len(chosen)):
        chosen.append(index)
        reasons[index] = "random_fill"
    selected = positives.loc[chosen].copy()
    selected["selection_reason"] = [reasons[i] for i in selected.index]
    selected["review_inclusion_probability"] = ""
    selected["inclusion_probability_status"] = "not_computed_category_coverage"
    selected["review_selection_fraction"] = len(selected) / len(positives)
    negatives["selection_reason"] = "all_negatives"
    negatives["review_inclusion_probability"] = "1.0"
    negatives["inclusion_probability_status"] = "exact_within_round1_negatives"
    negatives["review_selection_fraction"] = 1.0
    combined = pd.concat([negatives, selected], ignore_index=True)
    combined["review_group"] = [groups.get((r.file_url_sha16, r.line_number), "")
                                 for r in combined.itertuples()]
    return combined.sort_values(["label"] + KEY).reset_index(drop=True)


def extract_context(content, line_number, window=3):
    """ATX and Setext heading ancestry; ignore headings inside fenced code.

    This lightweight parser is not a full CommonMark parser. Indented code,
    blockquotes, and list-nested headings are deliberately not interpreted as
    section headings. Heading titles are context only, never new labels.
    """
    lines = content.splitlines()
    if window < 0 or not 1 <= line_number <= len(lines):
        raise ValueError("Invalid context window or line number.")
    stack = []
    fence_char, fence_length = None, 0
    previous = None
    sampled_heading = ""
    for number, raw in enumerate(lines[:line_number], 1):
        # Up to three spaces are allowed for headings/fences, not arbitrary tabs.
        text = raw[0:] if not raw.startswith("\t") else ""
        fence = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", text)
        if fence_char:
            if (fence and fence.group(1)[0] == fence_char
                    and len(fence.group(1)) >= fence_length and not fence.group(2).strip()):
                fence_char = None
            previous = None
            continue
        if fence:
            fence_char, fence_length = fence.group(1)[0], len(fence.group(1))
            previous = None
            continue
        match = re.match(r"^ {0,3}(#{1,6})(?:[ \t]+|$)(.*)$", text)
        setext = re.match(r"^ {0,3}(=+|-+)[ \t]*$", text)
        heading = None
        if match:
            title = re.sub(r"[ \t]+#+[ \t]*$", "", match.group(2)).strip()
            heading = (len(match.group(1)), title, number)
        elif setext and previous:
            heading = (1 if setext.group(1)[0] == "=" else 2,
                       previous[1].strip(), previous[0])
        # Setext title on the sampled line is resolved with one-line lookahead.
        elif number == line_number and number < len(lines) and raw.strip():
            underline = re.match(r"^ {0,3}(=+|-+)[ \t]*$", lines[number])
            if underline and not re.match(r"^(?: {4}|\t|\s*[-*>])", raw):
                heading = (1 if underline.group(1)[0] == "=" else 2, raw.strip(), number)
        if heading:
            level, title, origin = heading
            while stack and stack[-1][0] >= level:
                stack.pop()
            if number == line_number:
                sampled_heading = "#" * level + " " + title
            else:
                stack.append((level, title, origin))
            previous = None
        else:
            previous = ((number, raw) if raw.strip() and not re.match(
                r"^(?: {4}|\t|\s*[-*>])", raw) else None)
    lo, hi = max(1, line_number - window), min(len(lines), line_number + window)
    return {
        "context_text": "\n".join(f"{n}: {lines[n-1]}" for n in range(lo, hi + 1)),
        "context_start_line": lo, "context_end_line": hi,
        "parent_heading": ("#" * stack[-1][0] + " " + stack[-1][1]) if stack else "",
        "heading_path": " > ".join("#" * level + " " + title for level, title, _ in stack),
        "parent_heading_line": stack[-1][2] if stack else "",
        "sampled_heading": sampled_heading,
    }


def load_sources(jsonl, selected):
    """Scan the complete input, hashing it and rejecting duplicate needed specs."""
    needed = set(selected.file_url_sha16)
    records = {}
    digest = hashlib.sha256()
    with Path(jsonl).open("rb") as stream:
        for raw in stream:
            digest.update(raw)
            rec = json.loads(raw)
            key = rec.get("file_url_sha16")
            if key in needed:
                if key in records:
                    raise ValueError(f"Duplicate selected spec in JSONL: {key}")
                if not isinstance(rec.get("content"), str):
                    raise ValueError(f"Missing content: {key}")
                records[key] = rec
    if set(records) != needed:
        raise ValueError(f"Specs not found: {sorted(needed - set(records))}")
    return records, digest.hexdigest()


def make_rows(selected, sources, window):
    rows = []
    for row in selected.itertuples():
        rec = sources[row.file_url_sha16]
        for field in ("repo_name", "file_path", "spec_tool"):
            if rec.get(field) != getattr(row, field):
                raise ValueError(f"Source metadata mismatch: {row.file_url_sha16} {field}")
        content = rec["content"]
        ctx = extract_context(content, row.line_number, window)
        if content.splitlines()[row.line_number - 1].strip() != row.requirement_text:
            raise ValueError(f"Source line mismatch: {row.file_url_sha16}:{row.line_number}")
        item = {field: getattr(row, field) for field in (
            "file_url_sha16", "line_number", "repo_name", "file_path", "spec_tool",
            "requirement_text", "matched_categories", "review_group", "selection_reason",
            "review_inclusion_probability", "inclusion_probability_status", "review_selection_fraction")}
        item.update(ctx)
        item.update(original_label=row.label, original_categories=row.human_categories,
                    original_comment=row.comment,
                    source_content_sha256=hashlib.sha256(content.encode("utf-8")).hexdigest())
        item.update({field: "" for field in REVIEW_FIELDS})
        rows.append(item)
    return pd.DataFrame(rows)


def fenced(text):
    """Choose a fence longer than any backtick run in source material."""
    length = max([2] + [len(v) for v in re.findall(r"`+", str(text))]) + 1
    marker = "`" * length
    return f"{marker}text\n{text}\n{marker}\n"


def render_markdown(frame):
    counts = frame.original_label.value_counts()
    parts = ["# M9: pacote bilateral de revisão contextual\n\n",
             f"Negativos originais: {counts.get(0, 0)}; positivos originais: {counts.get(1, 0)}.\n\n",
             "Pacote diagnóstico, não aprovação nem precisão corrigida. Os grupos e julgamentos "
             "originais são exibidos: esta não é uma avaliação cega independente. "
             "Registrar a revisão no CSV, sem modificar a rodada 1. "
             "O contexto não define automaticamente uma nova unidade de bloco.\n\n"]
    for number, row in enumerate(frame.itertuples(), 1):
        parts += [f"## Item {number}: {row.file_url_sha16}, linha {row.line_number}\n\n",
                  fenced(f"Repository: {row.repo_name}\nPath: {row.file_path}\n"
                         f"Heading path: {row.heading_path or '-'}\n"
                         f"Sampled heading: {row.sampled_heading or '-'}\n"
                         f"Group: {row.review_group or '-'}\nOriginal label: {row.original_label}\n"
                         f"Original categories: {row.original_categories}\n"
                         f"Original comment: {row.original_comment}"),
                  "\n**Linha amostrada:**\n\n", fenced(row.requirement_text),
                  "\n**Contexto numerado:**\n\n", fenced(row.context_text),
                  "\n**Revisão humana:** julgamento ___; categorias ___; justificativa ___; "
                  "avaliador ___; linha versus bloco ___; data ___; versão do codebook ___.\n\n"]
    return "".join(parts)


def build(source, jsonl, groups_path, output_prefix, n_positive=20, window=3):
    paths = {ext: Path(str(output_prefix) + "." + ext) for ext in ("csv", "md", "json")}
    if any(path.exists() for path in paths.values()):
        raise FileExistsError("Refusing to overwrite an existing review package component.")
    frame, _ = read_labeled(source)
    groups = load_groups(groups_path)
    selected = select_items(frame, groups, n_positive)
    sources, jsonl_sha = load_sources(jsonl, selected)
    out = make_rows(selected, sources, window)
    csv = out.to_csv(index=False, lineterminator="\n")
    md = render_markdown(out)
    manifest = {
        "purpose": "Bilateral diagnostic; NOT approval or corrected precision",
        "seed": SEED, "window": window, "requested_positive_n": n_positive,
        "negative_candidates_n": int(frame.label.eq(0).sum()),
        "positive_candidates_n": int(frame.label.eq(1).sum()),
        "negative_selected_n": int(out.original_label.eq(0).sum()),
        "positive_selected_n": int(out.original_label.eq(1).sum()),
        "positive_category_coverage": dict(Counter(c for v in out.loc[
            out.original_label.eq(1), "matched_categories"] for c in v.split(";"))),
        "selection": "All negatives; positives sorted by key, random category coverage then random fill",
        "category_order": list(CATEGORIES),
        "inclusion_probability_status": "Negative pi=1 within round-1 negatives; positive pi not computed",
        "selection_fraction_is_not_individual_probability": True,
        "source_csv": str(Path(source).resolve()), "source_csv_sha256": file_sha(source),
        "source_manifest_sha256": file_sha(Path(source).with_suffix(".json")),
        "groups_source": str(Path(groups_path).resolve()), "groups_source_sha256": file_sha(groups_path),
        "jsonl_source": str(Path(jsonl).resolve()), "jsonl_sha256": jsonl_sha,
        "script_sha256": file_sha(Path(__file__)), "human_fields": list(REVIEW_FIELDS),
        "selected_keys": out[KEY + ["original_label", "selection_reason"]].to_dict("records"),
        "csv_sha256": hashlib.sha256(csv.encode("utf-8")).hexdigest(),
        "markdown_sha256": hashlib.sha256(md.encode("utf-8")).hexdigest(),
        "context_parser": "ATX/Setext ancestors; fenced-code exclusion; not full CommonMark",
        "limitations": ["Displayed original labels can anchor review; not blinded reliability",
                        "No automatic block classification or revised labels",
                        "No phase-two estimator; no global recall inference"],
    }
    for path in paths.values():
        path.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive creation protects even against a file appearing after preflight.
    for ext, text in (("csv", csv), ("md", md), ("json", json.dumps(
            manifest, indent=2, ensure_ascii=False) + "\n")):
        with paths[ext].open("x", encoding="utf-8", newline="") as stream:
            stream.write(text)
    print(f"Diagnostic package: {manifest['negative_selected_n']} negatives + "
          f"{manifest['positive_selected_n']} positives; {len(sources)} specs; window +/-{window}")
    print("Positive category coverage:", manifest["positive_category_coverage"])
    for path in paths.values():
        print(path.resolve())
    return out, manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DATA / "m9_vocab_sample.csv")
    parser.add_argument("--jsonl", type=Path, default=Path(SPECS_JSONL))
    parser.add_argument("--groups", type=Path, default=HERE / "docs" / "m9_round1_review.md")
    parser.add_argument("--output-prefix", type=Path, default=DATA / "m9_review_context")
    parser.add_argument("--positive-size", type=int, default=20)
    parser.add_argument("--window", type=int, default=3)
    args = parser.parse_args()
    if args.window < 0:
        parser.error("Window must be nonnegative.")
    build(args.source, args.jsonl, args.groups, args.output_prefix,
          args.positive_size, args.window)


if __name__ == "__main__":
    main()