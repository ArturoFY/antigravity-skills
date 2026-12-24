#!/usr/bin/env python3
"""Pre-Turnitin local textual similarity checker (word n-gram shingling + exact spans).

Zero mandatory external dependencies (Python 3 stdlib). Supports .txt, .md, .tex,
.docx natively, and .pdf via pypdf/pypdf2 or pdftotext if installed on the machine.

Examples:
    python3 check_similarity.py --draft tesis.docx --sources ./papers/ --exclude-refs
    python3 check_similarity.py --draft cap2.md --sources fuente1.txt fuente2.docx --json
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from pathlib import Path
from typing import Any

SUPPORTED_EXTS = {".txt", ".md", ".markdown", ".tex", ".docx", ".pdf"}

REF_HEADING_RE = re.compile(
    r"^\s*(?:#{1,6}\s*|(?:[IVX]+\.|\d+\.)\s*)?"
    r"(?:referencias(?:\s+bibliogr[aá]ficas)?|bibliograf[ií]a|references|anexos?)\s*:?\s*$",
    re.IGNORECASE,
)


def read_text_file(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".docx":
        with zipfile.ZipFile(path) as zf:
            xml_bytes = zf.read("word/document.xml")
        root = ET.fromstring(xml_bytes)
        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        paras = []
        for p in root.findall(".//w:p", ns):
            text = "".join(t.text for t in p.findall(".//w:t", ns) if t.text).strip()
            if text:
                paras.append(text)
        return "\n\n".join(paras)

    if ext == ".pdf":
        # Try pypdf / PyPDF2 first, then pdftotext CLI
        for mod_name in ("pypdf", "PyPDF2"):
            try:
                mod = __import__(mod_name)
                reader = mod.PdfReader(str(path))
                return "\n\n".join((page.extract_text() or "") for page in reader.pages)
            except Exception:
                pass
        if shutil.which("pdftotext"):
            res = subprocess.run(
                ["pdftotext", str(path), "-"],
                capture_output=True,
                text=True,
                check=False,
            )
            if res.returncode == 0:
                return res.stdout
        print(
            f"[warn] Skipping PDF (install pypdf or poppler-utils/pdftotext): {path}",
            file=sys.stderr,
        )
        return ""

    return path.read_text(encoding="utf-8", errors="replace")


def strip_references_section(text: str) -> str:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if REF_HEADING_RE.match(line.strip()):
            return "\n".join(lines[:idx])
    return text


def strip_quotes(text: str) -> str:
    # Remove inline quoted passages ("...", “...”, «...»)
    text = re.sub(r'"[^"\n]{8,}"', " ", text)
    text = re.sub(r"“[^”\n]{8,}”", " ", text)
    text = re.sub(r"«[^»\n]{8,}»", " ", text)
    return text


def normalize_token(word: str) -> str:
    nfkd = unicodedata.normalize("NFKD", word.lower())
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


def tokenize_with_originals(text: str) -> tuple[list[str], list[str]]:
    raw_words = re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+", text)
    norm_words = [normalize_token(w) for w in raw_words]
    return norm_words, raw_words


def build_source_index(
    source_paths: list[Path], n: int
) -> tuple[dict[tuple[str, ...], set[str]], list[str]]:
    index: dict[tuple[str, ...], set[str]] = defaultdict(set)
    loaded_names: list[str] = []
    for sp in source_paths:
        text = read_text_file(sp)
        if not text.strip():
            continue
        norm, _ = tokenize_with_originals(text)
        if len(norm) < n:
            continue
        label = sp.name
        loaded_names.append(label)
        for i in range(len(norm) - n + 1):
            shingle = tuple(norm[i : i + n])
            index[shingle].add(label)
    return index, loaded_names


def collect_source_files(inputs: list[str], draft_path: Path) -> list[Path]:
    files: list[Path] = []
    draft_resolved = draft_path.resolve()
    for raw in inputs:
        p = Path(raw)
        if p.is_dir():
            for child in sorted(p.rglob("*")):
                if (
                    child.is_file()
                    and child.suffix.lower() in SUPPORTED_EXTS
                    and child.resolve() != draft_resolved
                ):
                    files.append(child)
        elif p.is_file() and p.resolve() != draft_resolved:
            files.append(p)
        else:
            print(f"[warn] Source path not found or ignored: {raw}", file=sys.stderr)
    return files


def extract_paragraphs(text: str) -> list[str]:
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]
    if len(blocks) <= 1:
        blocks = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return blocks


def analyze_paragraph(
    para_text: str,
    source_index: dict[tuple[str, ...], set[str]],
    n: int,
) -> dict[str, Any]:
    norm, raw = tokenize_with_originals(para_text)
    total = len(norm)
    if total < n:
        return {
            "word_count": total,
            "matched_words": 0,
            "similarity_pct": 0.0,
            "source_word_counts": {},
            "matched_spans": [],
        }

    # Track per-word which sources matched it
    word_sources: list[set[str]] = [set() for _ in range(total)]
    for i in range(total - n + 1):
        shingle = tuple(norm[i : i + n])
        hits = source_index.get(shingle)
        if hits:
            for k in range(i, i + n):
                word_sources[k].update(hits)

    matched_mask = [bool(s) for s in word_sources]
    matched_count = sum(matched_mask)

    source_word_counts: dict[str, int] = defaultdict(int)
    for srcs in word_sources:
        for s in srcs:
            source_word_counts[s] += 1

    # Extract contiguous matched spans
    spans: list[dict[str, Any]] = []
    i = 0
    while i < total:
        if not matched_mask[i]:
            i += 1
            continue
        start = i
        span_sources: set[str] = set()
        while i < total and matched_mask[i]:
            span_sources.update(word_sources[i])
            i += 1
        span_len = i - start
        if span_len >= n:
            spans.append(
                {
                    "word_count": span_len,
                    "text": " ".join(raw[start:i]),
                    "sources": sorted(span_sources),
                }
            )

    return {
        "word_count": total,
        "matched_words": matched_count,
        "similarity_pct": round((matched_count / total) * 100.0, 2),
        "source_word_counts": dict(source_word_counts),
        "matched_spans": spans,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compare a thesis/paper draft against local sources for n-gram similarity."
    )
    parser.add_argument("--draft", required=True, help="Draft file (.txt, .md, .tex, .docx, .pdf)")
    parser.add_argument(
        "--sources",
        nargs="+",
        required=True,
        help="One or more source files or directories to compare against",
    )
    parser.add_argument(
        "--ngram",
        type=int,
        default=6,
        help="Minimum consecutive matching word n-gram size (default: 6)",
    )
    parser.add_argument(
        "--threshold",
        type=float,
        default=15.0,
        help="Max acceptable overall similarity percentage (default: 15.0)",
    )
    parser.add_argument(
        "--exclude-refs",
        action="store_true",
        help="Exclude Referencias / Anexos sections from the draft",
    )
    parser.add_argument(
        "--exclude-quotes",
        action="store_true",
        help="Exclude text enclosed in double/guillemet quotation marks",
    )
    parser.add_argument("--json", action="store_true", help="Output full JSON report to stdout")
    args = parser.parse_args()

    draft_path = Path(args.draft)
    if not draft_path.is_file():
        print(f"Draft file not found: {draft_path}", file=sys.stderr)
        return 2

    source_files = collect_source_files(args.sources, draft_path)
    if not source_files:
        print("No valid source files found to compare against.", file=sys.stderr)
        return 2

    draft_text = read_text_file(draft_path)
    if args.exclude_refs:
        draft_text = strip_references_section(draft_text)
    if args.exclude_quotes:
        draft_text = strip_quotes(draft_text)

    source_index, loaded_sources = build_source_index(source_files, n=args.ngram)
    paragraphs = extract_paragraphs(draft_text)

    total_words = 0
    total_matched = 0
    per_source_words: dict[str, int] = defaultdict(int)
    flagged_paragraphs: list[dict[str, Any]] = []

    for idx, para in enumerate(paragraphs, start=1):
        res = analyze_paragraph(para, source_index, n=args.ngram)
        total_words += res["word_count"]
        total_matched += res["matched_words"]
        for src, cnt in res["source_word_counts"].items():
            per_source_words[src] += cnt
        if res["matched_spans"]:
            flagged_paragraphs.append(
                {
                    "paragraph_index": idx,
                    "similarity_pct": res["similarity_pct"],
                    "matched_words": res["matched_words"],
                    "word_count": res["word_count"],
                    "preview": para[:140] + ("..." if len(para) > 140 else ""),
                    "matched_spans": res["matched_spans"],
                }
            )

    overall_pct = round((total_matched / total_words) * 100.0, 2) if total_words else 0.0
    source_breakdown = [
        {
            "source": src,
            "matched_words": cnt,
            "similarity_pct": round((cnt / total_words) * 100.0, 2) if total_words else 0.0,
        }
        for src, cnt in sorted(per_source_words.items(), key=lambda x: -x[1])
    ]

    report = {
        "draft": str(draft_path),
        "sources_checked": loaded_sources,
        "ngram_size": args.ngram,
        "exclude_refs": args.exclude_refs,
        "exclude_quotes": args.exclude_quotes,
        "total_words": total_words,
        "matched_words": total_matched,
        "overall_similarity_pct": overall_pct,
        "threshold_pct": args.threshold,
        "passed": overall_pct <= args.threshold,
        "source_breakdown": source_breakdown,
        "flagged_paragraphs": sorted(
            flagged_paragraphs, key=lambda x: -x["similarity_pct"]
        ),
    }

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        verdict = "PASS" if report["passed"] else "ABOVE THRESHOLD"
        print(f"Similarity Audit ({verdict}): {overall_pct:.2f}% (threshold: {args.threshold:.1f}%)")
        print(
            f"  Draft words: {total_words} | Matched words: {total_matched} | "
            f"Sources checked: {len(loaded_sources)} | n-gram: {args.ngram}"
        )
        if source_breakdown:
            print("  Top matching sources:")
            for s in source_breakdown[:5]:
                print(f"    - {s['source']}: {s['similarity_pct']:.2f}% ({s['matched_words']} words)")
        if report["flagged_paragraphs"]:
            print(f"  Flagged paragraphs ({len(report['flagged_paragraphs'])}):")
            for fp in report["flagged_paragraphs"][:10]:
                print(
                    f"    [P{fp['paragraph_index']}] {fp['similarity_pct']:.1f}% "
                    f"({fp['matched_words']}/{fp['word_count']} words): {fp['preview']}"
                )
                for span in fp["matched_spans"]:
                    srcs = ", ".join(span["sources"])
                    print(f'      -> ({span["word_count"]}w | {srcs}): "{span["text"]}"')
        else:
            print("  No verbatim n-gram matches found against the provided sources.")

    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
