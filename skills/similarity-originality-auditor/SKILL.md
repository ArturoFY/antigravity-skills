---
name: similarity-originality-auditor
description: >-
  Audits thesis drafts, papers, and literature reviews for textual similarity
  against local reference sources (.txt, .md, .docx, .pdf) using
  scripts/check_similarity.py (word n-gram shingling and longest contiguous
  match detection, pre-Turnitin style). Reports overall and per-paragraph
  similarity percentages, flags verbatim spans, and guides legitimate academic
  paraphrasing with proper APA 7 or IEEE attribution. Use when checking
  originality before university similarity screening (constancia de similitud),
  reducing accidental copy-paste, or improving paraphrasing quality.
---

# Similarity & Originality Auditor

Detect unintentional verbatim overlap against source papers before submitting
for official university similarity screening (e.g., Turnitin / *Constancia de
similitud*), and rewrite flagged passages through genuine conceptual
paraphrasing with explicit citation.

## Academic Integrity Rules (Non-Negotiable)

1. **Paraphrase conceptually, never "spin" synonyms**: Replacing every third
   word with a thesaurus synonym while keeping the same sentence skeleton is
   still patchwriting/plagiarism and fails both Turnitin and jury review.
2. **Always keep attribution**: Paraphrasing a source idea still requires an
   in-text citation in **APA 7** (`Autor, 2024`) or **IEEE** (`[1]`). Only
   common disciplinary knowledge or your own original results need no citation.
3. **Never use obfuscation tricks**: Never suggest invisible characters,
   homoglyphs (Cyrillic letters), image-as-text, or broken punctuation to evade
   detectors—they trigger instant integrity flags.
4. **Be honest about scope**: Local `check_similarity.py` compares the draft
   against the source files/papers you provide in your workspace; it is a fast
   **pre-audit** complement, not a replacement for the university's full
   Turnitin index.

## Workflow

### Phase 1: Run Programmatic Similarity Audit
Run the bundled zero-dependency Python analyzer against the draft and your
folder of source papers/antecedents:
```bash
python3 scripts/check_similarity.py \
  --draft capitulo2.docx \
  --sources ./fuentes/ \
  --ngram 6 \
  --threshold 15
```
Useful flags:
- `--exclude-refs`: Ignore the *Referencias Bibliográficas* and *Anexos*
  sections (mirrors standard Turnitin bibliography exclusion).
- `--exclude-quotes`: Ignore properly double-quoted passages (`"..."` / `«...»`).
- `--json`: Machine-readable report for programmatic triage.

### Phase 2: Triage Flagged Passages
Classify every flagged span before rewriting:
1. **False positive / unavoidable boilerplate**: Official law/resolution titles,
   ISO standard names, mathematical formulas, university cover text, or exact
   bibliographic titles -> leave intact (verify proper formatting).
2. **Valid direct quote missing quotes/page**: Short key definition (`<40`
   words in APA 7) that *should* stay verbatim -> enclose in quotation marks
   and add exact citation + page number `(Autor, 2024, p. 12)`.
3. **Verbatim or patchwritten prose**: `>=6–8` consecutive matching words or
   paragraph similarity `>20%` -> **rewrite conceptually** using
   [Paraphrasing & Originality Guide](./references/paraphrasing-and-ethics.md).

### Phase 3: Conceptual Rewrite & Re-Audit
1. Read the source idea, close the original phrasing, and synthesize it in your
   own analytical structure (e.g., lead with the engineering implication,
   combine findings from 2+ studies, or switch from chronological narrative to
   metric-first synthesis).
2. Preserve technical precision: keep exact standard terms (`latencia p95`,
   `Alfa de Cronbach`, `arquitectura de microservicios`, `ISO/IEC 25010`) and
   exact numerical values intact—change sentence architecture and synthesis,
   not technical terminology.
3. Attach the exact APA 7 or IEEE citation.
4. **Re-run `scripts/check_similarity.py`** after editing and report before vs.
   after similarity `%` to confirm every flagged paragraph dropped cleanly.

## Verification Checklist
Before completing an originality audit or rewrite, verify:
- [ ] `scripts/check_similarity.py` ran both before and after edits, reporting
      concrete before/after `%` overall and per flagged paragraph.
- [ ] Every paraphrased passage retains accurate technical meaning, exact
      numbers, and an explicit APA 7 or IEEE citation.
- [ ] Remaining exact quotes are intentionally formatted as direct quotes with
      citation (and page number for APA 7).
- [ ] Zero synonym-spinning artifacts or unnatural phrasing introduced.
