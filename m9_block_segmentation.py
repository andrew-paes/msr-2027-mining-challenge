"""M9 v2 development-only Markdown segmentation; no accessibility classifier.

Preserve physical lines and UTF-8 text exactly (including CRLF). This is a
versioned Markdown subset, not CommonMark. See docs/m9_v2_definition.md.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re


PARSER_VERSION = "2.0-draft.1"
HERE = Path(__file__).resolve().parent
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
ATX = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+|$)(.*)$")
SETEXT = re.compile(r"^ {0,3}(=+|-+)[ \t]*$")
ITEM = re.compile(r"^( *)(?:[-+*]|\d+[.)])[ \t]+(.*)$")
REQUIREMENT = re.compile(r"^(?:Requirement|Requisito)(?=$|\s|:)", re.I)
SCENARIO = re.compile(r"^(?:Scenario|Cenário|Cenario)(?=$|\s|:)", re.I)
STRUCTURAL = {"blank", "heading", "table_header", "code", "unsupported", "separator"}


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def physical_lines(content):
    """LF-delimited physical lines; trailing LF terminates, not adds a line."""
    if not isinstance(content, str):
        raise ValueError("Source content must be text")
    # Only LF/CRLF delimit source lines; Unicode separators remain source text.
    lines = content.split("\n")
    return [line + "\n" for line in lines[:-1]] + ([lines[-1]] if lines[-1] else [])


def _lex(content):
    lines = physical_lines(content)
    text = [line.rstrip("\r\n") for line in lines]
    code, diagnostics = {}, []
    start = None
    for i, line in enumerate(text):
        match = FENCE.match(line)
        if start is not None:
            if (match and match[1][0] == char and len(match[1]) >= length
                    and not match[2].strip()):
                for j in range(start, i + 1):
                    code[j] = (start, i)
                start = None
        elif match:
            if match[1][0] == "`" and "`" in match[2]:
                diagnostics.append({"line": i + 1, "reason": "invalid_backtick_fence"})
            else:
                start, char, length = i, match[1][0], len(match[1])
    if start is not None:
        for j in range(start, len(lines)):
            code[j] = (start, len(lines) - 1)
        diagnostics.append({"line": start + 1, "reason": "unclosed_fence"})
    headings = []
    i = 0
    while i < len(lines):
        if i in code:
            i = code[i][1] + 1
            continue
        match = ATX.match(text[i])
        end = i
        if match:
            level = len(match[1])
            title = re.sub(r"[ \t]+#+[ \t]*$", "", match[2]).strip()
        elif (text[i].strip() and not re.match(r"^(?: {4}|\t|\s*[-*>])", text[i])
              and i + 1 < len(lines) and i + 1 not in code
              and (underline := SETEXT.match(text[i + 1]))):
            level = 1 if underline[1][0] == "=" else 2
            title, end = text[i].strip(), i + 1
        else:
            i += 1
            continue
        ancestors = []
        for h in reversed(headings):
            if h["level"] < level and (not ancestors or h["level"] < ancestors[0]["level"]):
                ancestors.insert(0, h)
        headings.append({"start_line": i + 1, "end_line": end + 1,
                         "level": level, "title": title,
                         "ancestors": [{k: h[k] for k in ("start_line", "end_line", "title", "level")}
                                       for h in ancestors]})
        i = end + 1
    return lines, text, code, headings, diagnostics


def parse_headings(content):
    """ATX/Setext hierarchy outside top-level fenced code, with line ranges."""
    return _lex(content)[3]


def _cells(line):
    """Pipe table subset: escapes supported; inline-code pipes are unsupported."""
    if "|" not in line or "`" in line:
        return []
    cells = re.split(r"(?<!\\)\|", line.strip())
    if not cells[0].strip():
        cells = cells[1:]
    if cells and not cells[-1].strip():
        cells = cells[:-1]
    return [cell.strip() for cell in cells] if len(cells) >= 2 else []


def _identifier(identity, source_hash, start, end, body_hash):
    payload = [identity, source_hash, start, end, body_hash, PARSER_VERSION]
    return sha(json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":")))


def _table_separator(text, start):
    header = _cells(text[start])
    if not header:
        return None
    j = start + 1
    while j < len(text) and not text[j].strip():
        j += 1
    if j < len(text):
        cells = _cells(text[j])
        if len(cells) == len(header) and all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
            return j
    return None


def build_blocks(content, source_identity):
    """Return a total primary partition plus separately referenced context.

    source_identity must contain file_url_sha16; repo_name, file_path and
    spec_tool are retained when supplied. No accessibility labels are emitted.
    """
    if not isinstance(source_identity, dict) or not source_identity.get("file_url_sha16"):
        raise ValueError("A spec identity with file_url_sha16 is required")
    identity = {k: source_identity.get(k, "") for k in
                ("file_url_sha16", "repo_name", "file_path", "spec_tool")}
    lines, text, code, headings, diagnostics = _lex(content)
    source_hash = sha(content)
    hmap = {h["start_line"] - 1: h for h in headings}
    heading_lines = {n - 1 for h in headings for n in range(h["start_line"], h["end_line"] + 1)}
    blocks = []

    def emit(start, end, kind, extra_context=()):
        context = []
        # Nearest preceding heading's active ancestry, filtered to outside body.
        preceding = [h for h in headings if h["start_line"] <= start + 1]
        if preceding:
            h = preceding[-1]
            for ancestor in h["ancestors"] + [h]:
                if ancestor["end_line"] < start + 1:
                    context.append({"kind": "ancestor_heading", "start_line": ancestor["start_line"],
                                    "end_line": ancestor["end_line"]})
        context += list(extra_context)
        for ctx in context:
            ctx["body"] = "".join(lines[ctx["start_line"] - 1:ctx["end_line"]])
        body = "".join(lines[start:end + 1])
        digest = sha(body)
        blocks.append({**identity, "parser_version": PARSER_VERSION,
                       "source_content_sha256": source_hash,
                       "block_id": _identifier(identity, source_hash, start + 1, end + 1, digest),
                       "start_line": start + 1, "end_line": end + 1,
                       "block_type": kind, "record_class": "structural" if kind in STRUCTURAL else "content",
                       "body": body, "body_sha256": digest, "context": context})

    i = 0
    while i < len(lines):
        if i in code:
            end = code[i][1]
            emit(i, end, "code")
        elif i in hmap:
            h = hmap[i]
            kind = "requirement" if REQUIREMENT.match(h["title"]) else (
                "scenario" if SCENARIO.match(h["title"]) else "heading")
            end = h["end_line"] - 1
            if kind != "heading":
                stop = next((other["start_line"] - 1 for other in headings
                             if other["start_line"] > h["start_line"] and
                             (other["level"] <= h["level"] or
                              (kind == "scenario" and SCENARIO.match(other["title"])))), len(lines))
                # Heading-only sections do not become requirement content.
                if any(text[j].strip() and j not in heading_lines for j in range(end + 1, stop)):
                    end = stop - 1
                else:
                    kind = "heading"
            emit(i, end, kind)
        elif not text[i].strip():
            end = i
            while end + 1 < len(lines) and not text[end + 1].strip():
                end += 1
            emit(i, end, "blank")
        elif ITEM.match(text[i]):
            item = ITEM.match(text[i])
            indent = len(item[1])
            end = i
            j = i + 1
            while j < len(lines):
                if j in hmap:
                    break
                nxt = ITEM.match(text[j])
                if nxt and len(nxt[1]) <= indent:
                    break
                if j in code:
                    # Unindented fences are separate structures, not lazy list continuation.
                    break
                if not text[j].strip():
                    look = j
                    while look < len(lines) and not text[look].strip():
                        look += 1
                    if look == len(lines) or len(text[look]) - len(text[look].lstrip(" ")) <= indent:
                        break
                elif len(text[j]) - len(text[j].lstrip(" ")) <= indent:
                    if text[j].lstrip().startswith(("|", ">")):
                        break
                end = j
                j += 1
            emit(i, end, "task" if re.match(r"\[[ xX]\](?:\s|$)", item[2]) else "list_item")
        elif (separator_line := _table_separator(text, i)) is not None:
            header = _cells(text[i])
            emit(i, separator_line, "table_header")
            if separator_line > i + 1:
                diagnostics.append({"line": i + 1, "reason": "table_header_blank_gap_extension"})
            j = separator_line + 1
            while j < len(lines) and j not in code and j not in hmap and _cells(text[j]):
                if len(_cells(text[j])) != len(header):
                    diagnostics.append({"line": j + 1, "reason": "table_column_count_mismatch"})
                emit(j, j, "table_row", [{"kind": "table_header", "start_line": i + 1, "end_line": separator_line + 1}])
                j += 1
            end = j - 1
        elif re.fullmatch(r" {0,3}(?:-{3,}|\*{3,}|_{3,})\s*", text[i]):
            end = i
            emit(i, end, "separator")
        elif text[i].startswith(("    ", "\t", ">")) or "|" in text[i]:
            end = i
            diagnostics.append({"line": i + 1, "reason": "unsupported_indented_code_quote_or_pipe_structure"})
            emit(i, end, "unsupported")
        else:
            end = i
            while end + 1 < len(lines):
                j = end + 1
                if (not text[j].strip() or j in hmap or j in code or ITEM.match(text[j])
                        or text[j].startswith(("    ", "\t", ">")) or "|" in text[j]
                        or re.fullmatch(r" {0,3}(?:-{3,}|\*{3,}|_{3,})\s*", text[j])):
                    break
                end = j
            emit(i, end, "paragraph")
        i = end + 1
    return {"parser_version": PARSER_VERSION, "source_identity": identity,
            "source_content_sha256": source_hash, "line_count": len(lines),
            "blocks": blocks, "diagnostics": diagnostics}


def validate_segmentation(content, result):
    """Raise ValueError on gaps, overlaps, corruption, or noncanonical context."""
    lines = physical_lines(content)
    expected_start, seen = 1, set()
    if result["source_content_sha256"] != sha(content) or result["line_count"] != len(lines):
        raise ValueError("Source hash or line count mismatch")
    if result["parser_version"] != PARSER_VERSION:
        raise ValueError("Parser version mismatch")
    for block in result["blocks"]:
        start, end = block["start_line"], block["end_line"]
        if start != expected_start or not start <= end <= len(lines):
            raise ValueError(f"Gap, overlap or invalid interval: {start}:{end}")
        body = "".join(lines[start - 1:end])
        if block["body"] != body or block["body_sha256"] != sha(body):
            raise ValueError(f"Body/hash mismatch: {start}:{end}")
        bid = _identifier(result["source_identity"], sha(content), start, end, sha(body))
        if bid != block["block_id"] or bid in seen:
            raise ValueError(f"Invalid or duplicate block ID: {start}:{end}")
        seen.add(bid)
        expected_start = end + 1
    if expected_start != len(lines) + 1:
        raise ValueError("Incomplete coverage")
    if result != build_blocks(content, result["source_identity"]):
        raise ValueError("Noncanonical structure, metadata, diagnostics or auxiliary context")
    return True


def development_run(selection, source, output_prefix, validate=False):
    """Only specs selected by the existing diagnostic CSV; refuse overwrite."""
    import pandas as pd
    from m9_review_context import load_sources

    paths = [Path(str(output_prefix) + suffix) for suffix in (".jsonl", ".json")]
    if any(path.exists() for path in paths):
        raise FileExistsError("Refusing to overwrite development artifacts")
    selected = pd.read_csv(selection, dtype=str, keep_default_na=False)
    sources, source_sha = load_sources(source, selected)
    results, mapped = [], []
    counts = Counter()
    for key in sorted(sources):
        rec = sources[key]
        rows = selected[selected.file_url_sha16.eq(key)]
        digest = sha(rec["content"])
        if set(rows.source_content_sha256) != {digest}:
            raise ValueError(f"Development source hash mismatch: {key}")
        for field in ("repo_name", "file_path", "spec_tool"):
            if set(rows[field]) != {rec.get(field)}:
                raise ValueError(f"Source metadata mismatch: {key}:{field}")
        result = build_blocks(rec["content"], rec)
        if validate:
            validate_segmentation(rec["content"], result)
        for row in rows.itertuples():
            line = int(row.line_number)
            if not 1 <= line <= result["line_count"] or rec["content"].splitlines()[line - 1].strip() != row.requirement_text:
                raise ValueError(f"Development line mismatch: {key}:{line}")
            block = next(b for b in result["blocks"] if b["start_line"] <= line <= b["end_line"])
            mapped.append({"file_url_sha16": key, "line_number": line,
                           **{k: block[k] for k in ("block_id", "block_type", "start_line", "end_line")}})
            if key == "79ab37216defd053" and line == 449:
                if block["block_type"] != "table_row" or block["start_line"] != 449 or block["end_line"] != 449:
                    raise ValueError("Obsidian L449 incorrectly absorbed neighboring content")
        counts.update(b["block_type"] for b in result["blocks"])
        results.append(result)
    manifest = {"purpose": "Development structural smoke test; not independent validation or accuracy",
                "parser_version": PARSER_VERSION, "definition_status": "draft, not frozen",
                "validated": validate, "specs": len(results), "selected_lines": len(mapped),
                "total_lines": sum(r["line_count"] for r in results), "record_counts": dict(counts),
                "diagnostic_count": sum(len(r["diagnostics"]) for r in results),
                "selection_path": str(Path(selection).resolve()),
                "selection_sha256": sha(Path(selection).read_bytes().decode("utf-8")),
                "source_path": str(Path(source).resolve()), "source_file_sha256": source_sha,
                "script_sha256": sha(Path(__file__).read_bytes().decode("utf-8")),
                "selected_line_mapping": mapped}
    payload = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in results)
    manifest["output_jsonl_sha256"] = sha(payload)
    for path in paths:
        path.parent.mkdir(parents=True, exist_ok=True)
    with paths[0].open("x", encoding="utf-8", newline="") as stream:
        stream.write(payload)
    with paths[1].open("x", encoding="utf-8", newline="") as stream:
        stream.write(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    return manifest


def main():
    from extract_accessibility import SPECS_JSONL
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selection", type=Path, default=HERE / "data/m9_review_context.csv")
    parser.add_argument("--source", type=Path, default=SPECS_JSONL)
    parser.add_argument("--output-prefix", type=Path, default=HERE / "data/m9_blocks_development")
    parser.add_argument("--validate", action="store_true")
    args = parser.parse_args()
    try:
        result = development_run(args.selection, args.source, args.output_prefix, args.validate)
    except (ValueError, OSError, KeyError, StopIteration) as exc:
        parser.exit(1, f"Segmentation failed: {exc}\n")
    print(json.dumps({k: v for k, v in result.items() if k != "selected_line_mapping"}, indent=2))


if __name__ == "__main__":
    main()