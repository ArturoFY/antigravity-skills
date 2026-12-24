#!/usr/bin/env python3
"""Audit in-text citations vs. reference list for APA 7th ed. and IEEE manuscripts.

Zero external dependencies (Python 3 stdlib). Supports .md, .txt, .tex, and .docx.
Checks:
  - Orphan in-text citations (cited in body, missing from References)
  - Uncited references (listed in References, never cited in body)
  - IEEE numbering order of first appearance & missing sequence numbers
  - Mixed-style contamination (e.g., APA citations inside IEEE or vice versa)

Examples:
    python3 audit_citations.py --input tesis.docx --style apa7
    python3 audit_citations.py --input paper.md --style ieee --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any

REF_HEADING_RE = re.compile(
    r"^\s*(?:#{1,6}\s*|(?:[IVX]+\.|\d+\.)\s*)?"
    r"(?:referencias(?:\s+bibliogr[aá]ficas)?|bibliograf[ií]a|references)\s*:?\s*$",
    re.IGNORECASE,
)
ANNEX_HEADING_RE = re.compile(
    r"^\s*(?:#{1,6}\s*)?(?:anexos?|ap[eé]ndices?|appendi(?:x|ces))\s*:?\s*$",
    re.IGNORECASE,
)


def read_document_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".docx":
        with zipfile.ZipFile(path) as zf:
            xml_bytes = zf.read("word/document.xml")
        root = ET.fromstring(xml_bytes)
        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        lines = []
        for p in root.findall(".//w:p", ns):
            text = "".join(t.text for t in p.findall(".//w:t", ns) if t.text)
            lines.append(text)
        return "\n".join(lines)
    return path.read_text(encoding="utf-8", errors="replace")


def split_body_and_references(text: str) -> tuple[str, str]:
    lines = text.splitlines()
    ref_start = None
    for idx, line in enumerate(lines):
        if REF_HEADING_RE.match(line.strip()):
            ref_start = idx
    if ref_start is None:
        return text, ""
    ref_end = len(lines)
    for idx in range(ref_start + 1, len(lines)):
        if ANNEX_HEADING_RE.match(lines[idx].strip()):
            ref_end = idx
            break
    body = "\n".join(lines[:ref_start])
    refs = "\n".join(lines[ref_start + 1 : ref_end])
    return body, refs


def normalize_surname(raw: str) -> str:
    norm = unicodedata.normalize("NFKD", raw)
    ascii_only = "".join(ch for ch in norm if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]", "", ascii_only.lower())


def parse_ieee_citations(body: str) -> list[int]:
    """Return citation numbers in exact order of appearance (including ranges)."""
    seen_order: list[int] = []
    # Match [1], [1, 2], [1-3], [1]–[4]
    range_brackets = re.finditer(r"\[(\d+)\]\s*[-–—]\s*\[(\d+)\]", body)
    # Build spans covered by [a]-[b] so single-bracket pass doesn't double-count poorly
    expanded_positions: list[tuple[int, list[int]]] = []
    covered: list[tuple[int, int]] = []
    for m in range_brackets:
        a, b = int(m.group(1)), int(m.group(2))
        if 0 < a <= b and (b - a) <= 50:
            expanded_positions.append((m.start(), list(range(a, b + 1))))
            covered.append((m.start(), m.end()))

    for m in re.finditer(r"\[(\d+(?:\s*(?:,|[-–—])\s*\d+)*)\]", body):
        if any(s <= m.start() < e for s, e in covered):
            continue
        nums: list[int] = []
        for token in m.group(1).split(","):
            token = token.strip()
            rm = re.match(r"^(\d+)\s*[-–—]\s*(\d+)$", token)
            if rm:
                a, b = int(rm.group(1)), int(rm.group(2))
                if 0 < a <= b and (b - a) <= 50:
                    nums.extend(range(a, b + 1))
            elif token.isdigit():
                val = int(token)
                if 0 < val < 2000:
                    nums.append(val)
        if nums:
            expanded_positions.append((m.start(), nums))

    expanded_positions.sort(key=lambda x: x[0])
    for _, nums in expanded_positions:
        seen_order.extend(nums)
    return seen_order


def parse_ieee_references(refs_text: str) -> list[int]:
    ids: list[int] = []
    for line in refs_text.splitlines():
        m = re.match(r"^\s*\[(\d+)\]\s+\S", line)
        if m:
            ids.append(int(m.group(1)))
    return ids


def parse_apa_citations(body: str) -> set[tuple[str, str]]:
    """Extract (normalized_first_surname, year) pairs from APA in-text citations."""
    found: set[tuple[str, str]] = set()
    # Parenthetical: (García, 2024), (García & López, 2024; Pérez et al., 2023a)
    for paren in re.finditer(r"\(([^()\n]{4,220})\)", body):
        content = paren.group(1)
        if not re.search(r"\b(?:19|20)\d{2}[a-z]?\b|s\.\s*f\.", content, re.IGNORECASE):
            continue
        for seg in content.split(";"):
            seg = seg.strip()
            ym = re.search(r"\b((?:19|20)\d{2}[a-z]?|s\.\s*f\.)\b", seg, re.IGNORECASE)
            if not ym:
                continue
            year = re.sub(r"\s+", "", ym.group(1).lower())
            author_part = seg[: ym.start()].strip().rstrip(",")
            # Drop prefixes like "véase", "e.g.", "cf."
            author_part = re.sub(
                r"^(?:v[eé]ase|cfr?\.|e\.g\.|por ejemplo|como en)\s+",
                "",
                author_part,
                flags=re.IGNORECASE,
            ).strip()
            first = re.split(r"\s+(?:et al\.?|y|&)\b|,", author_part, maxsplit=1)[0].strip()
            # Take last word if multiple words (e.g., "De la Cruz" -> normalize full)
            key = normalize_surname(first)
            if len(key) >= 2:
                found.add((key, year))

    # Narrative: García (2024), García y López (2024), García et al. (2023a)
    narrative_re = re.compile(
        r"\b([A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚÑáéíóúñ\-]{1,30})"
        r"(?:\s+(?:et al\.?|(?:y|&)\s+[A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚÑáéíóúñ\-]{1,30}))?"
        r"\s*\(((?:19|20)\d{2}[a-z]?|s\.\s*f\.)(?:,\s*pp?\.\s*[\d\-–]+)?\)"
    )
    for m in narrative_re.finditer(body):
        key = normalize_surname(m.group(1))
        year = re.sub(r"\s+", "", m.group(2).lower())
        if len(key) >= 2:
            found.add((key, year))
    return found


def parse_apa_references(refs_text: str) -> list[tuple[str, str, str]]:
    """Return list of (normalized_first_surname, year, raw_line) from References."""
    entries: list[tuple[str, str, str]] = []
    # Merge wrapped lines if separated by blank lines; otherwise treat non-empty lines as entries
    raw_entries = [p.strip() for p in re.split(r"\n\s*\n", refs_text) if p.strip()]
    if len(raw_entries) <= 1 and "\n" in refs_text.strip():
        raw_entries = [ln.strip() for ln in refs_text.splitlines() if ln.strip()]

    for entry in raw_entries:
        flat = " ".join(entry.splitlines()).strip()
        flat = re.sub(r"^[-*•]\s+", "", flat)
        ym = re.search(r"\(((?:19|20)\d{2}[a-z]?|s\.\s*f\.)\)", flat, re.IGNORECASE)
        if not ym:
            continue
        year = re.sub(r"\s+", "", ym.group(1).lower())
        author_chunk = flat[: ym.start()].strip()
        first_surname = author_chunk.split(",")[0].strip()
        key = normalize_surname(first_surname)
        if len(key) >= 2:
            entries.append((key, year, flat[:110]))
    return entries


def audit_ieee(body: str, refs_text: str) -> dict[str, Any]:
    cited_seq = parse_ieee_citations(body)
    cited_set = set(cited_seq)
    ref_list = parse_ieee_references(refs_text)
    ref_set = set(ref_list)

    orphan_citations = sorted(cited_set - ref_set)
    uncited_references = sorted(ref_set - cited_set)

    # Check first-appearance order: 1, 2, 3, ...
    first_seen: list[int] = []
    for n in cited_seq:
        if n not in first_seen:
            first_seen.append(n)
    out_of_order: list[dict[str, int]] = []
    max_so_far = 0
    for n in first_seen:
        if n != max_so_far + 1:
            out_of_order.append({"found": n, "expected_next": max_so_far + 1})
        if n > max_so_far:
            max_so_far = n

    # Check stray APA citations
    stray_apa = sorted(parse_apa_citations(body))

    return {
        "style": "ieee",
        "references_section_found": bool(refs_text.strip()),
        "total_unique_citations": len(cited_set),
        "total_references": len(ref_list),
        "orphan_citations": orphan_citations,
        "uncited_references": uncited_references,
        "out_of_order_first_appearances": out_of_order,
        "possible_mixed_apa_citations": [f"{a} ({y})" for a, y in stray_apa[:10]],
        "passed": bool(refs_text.strip())
        and not orphan_citations
        and not uncited_references
        and not out_of_order,
    }


def audit_apa7(body: str, refs_text: str) -> dict[str, Any]:
    cited_set = parse_apa_citations(body)
    ref_entries = parse_apa_references(refs_text)
    ref_keys = {(k, y) for k, y, _ in ref_entries}

    # Match allowing surname prefix match (handles compound Hispanic surnames like "García López")
    def matches_any(target: tuple[str, str], pool: set[tuple[str, str]]) -> bool:
        tk, ty = target
        for pk, py in pool:
            if ty == py and (tk == pk or pk.startswith(tk) or tk.startswith(pk)):
                return True
        return False

    orphan_citations = sorted(
        f"{k} ({y})" for k, y in cited_set if not matches_any((k, y), ref_keys)
    )
    uncited_references = [
        f"{k} ({y}): {preview}"
        for k, y, preview in ref_entries
        if not matches_any((k, y), cited_set)
    ]

    # Check alphabetical ordering of reference surnames
    surnames = [k for k, _, _ in ref_entries]
    alphabetical_issues = []
    for i in range(1, len(surnames)):
        if surnames[i] < surnames[i - 1]:
            alphabetical_issues.append(
                {"entry": surnames[i], "placed_after": surnames[i - 1]}
            )

    stray_ieee = sorted(set(parse_ieee_citations(body)))

    return {
        "style": "apa7",
        "references_section_found": bool(refs_text.strip()),
        "total_unique_citations": len(cited_set),
        "total_references": len(ref_entries),
        "orphan_citations": orphan_citations,
        "uncited_references": uncited_references,
        "alphabetical_order_issues": alphabetical_issues,
        "possible_mixed_ieee_citations": stray_ieee[:10],
        "passed": bool(refs_text.strip())
        and not orphan_citations
        and not uncited_references
        and not alphabetical_issues,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit in-text citations against References for APA 7 or IEEE."
    )
    parser.add_argument("--input", required=True, help="Path to .md, .txt, .tex, or .docx file")
    parser.add_argument("--style", required=True, choices=("apa7", "ieee"), help="Citation style")
    parser.add_argument("--json", action="store_true", help="Print JSON report to stdout")
    args = parser.parse_args()

    path = Path(args.input)
    if not path.exists():
        print(f"File not found: {path}", file=sys.stderr)
        return 2

    text = read_document_text(path)
    body, refs = split_body_and_references(text)
    report = audit_ieee(body, refs) if args.style == "ieee" else audit_apa7(body, refs)

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        status = "PASS" if report["passed"] else "ISSUES FOUND"
        print(f"Citation Audit ({report['style'].upper()}): {status}")
        print(
            f"  Unique in-text citations: {report['total_unique_citations']} | "
            f"References listed: {report['total_references']}"
        )
        if not report["references_section_found"]:
            print("  [!] Could not locate a 'Referencias' / 'References' section heading.")
        if report["orphan_citations"]:
            print(f"  [!] Orphan citations (missing from References): {report['orphan_citations']}")
        if report["uncited_references"]:
            print("  [!] Uncited references (never cited in body):")
            for item in report["uncited_references"]:
                print(f"      - {item}")
        if report.get("out_of_order_first_appearances"):
            print(
                f"  [!] Out-of-order first appearances: {report['out_of_order_first_appearances']}"
            )
        if report.get("alphabetical_order_issues"):
            print(f"  [!] Alphabetical order issues: {report['alphabetical_order_issues']}")
        if report.get("possible_mixed_apa_citations"):
            print(f"  [warn] Possible stray APA citations: {report['possible_mixed_apa_citations']}")
        if report.get("possible_mixed_ieee_citations"):
            print(
                f"  [warn] Possible stray IEEE brackets: {report['possible_mixed_ieee_citations']}"
            )

    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
