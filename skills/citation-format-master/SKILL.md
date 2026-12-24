---
name: citation-format-master
description: >-
  Formats and audits academic citations, reference lists, tables, figures,
  headings, and BibTeX/Word/LaTeX manuscripts in APA 7th edition and IEEE
  styles (with secondary support for ISO 690 and Vancouver). Includes
  scripts/audit_citations.py to cross-check in-text citations against the
  reference list in .md, .txt, .tex, and .docx files to catch orphan citations,
  uncited references, and numbering gaps. Use when formatting references,
  converting between APA 7 and IEEE, preparing BibTeX, formatting tables/figures,
  or auditing bibliography consistency in a thesis or paper.
---

# Citation & Academic Format Master (APA 7 & IEEE)

Enforce exact, publication-grade formatting for **APA 7th edition** and
**IEEE** (plus ISO 690 / Vancouver when required) across Markdown, Word
(`.docx`), and LaTeX/BibTeX (`.tex`/`.bib`).

## Core Formatting Rules

1. **One style per document — never mix**: Do not mix APA author-year citations
   `(Pérez, 2024)` with IEEE bracket numbers `[1]` in the same manuscript.
2. **100% bijective correspondence**: Every in-text citation MUST appear in
   *Referencias Bibliográficas*, and every entry in *Referencias Bibliográficas*
   MUST be cited at least once in the body text.
3. **Never invent missing bibliographic fields**: If volume, pages, publisher,
   or DOI is missing, verify via `literature-review-synthesizer/scripts/verify_doi.py`
   or mark `[COMPLETAR: campo]` rather than guessing.
4. **Match language conventions**: For Spanish theses in APA 7, use `y` in
   narrative citations (*Pérez y Gómez (2024)*) and follow the university's
   convention (`y` or `&`) consistently in parenthetical citations and
   references; use `s. f.` for undated works and `p.`/`pp.` for pages.

## Quick Decision Matrix: APA 7 vs IEEE

| Element | APA 7th Edition (Spanish/English) | IEEE Style |
| :--- | :--- | :--- |
| **In-text citation** | Parenthetical: `(Pérez, 2024)` / Narrative: `Pérez (2024)`; 3+ authors from first mention: `(Pérez et al., 2024)` | Bracketed numbers in order of first appearance: `[1]`, `[2], [3]`, `[1]–[4]`; punctuation *after* bracket: `...según [1].` |
| **Reference ordering** | **Alphabetical** by first author's surname; hanging indent (`1.27 cm` / `0.5 in`) | **Numerical** (`[1]`, `[2]`, ...) strictly in order of first citation in text |
| **Author format** | `Apellido, N. M.` (up to 20 authors listed) | `N. M. Apellido` (up to 6 authors; 7+ use `Primer Autor et al.`) |
| **Article title** | Sentence case, no quotes | Title inside `"quotes,"` with comma inside closing quote |
| **Journal / Book** | *Title Case in Italics* | *Abbreviated Title in Italics* (IEEE standard abbreviations) |
| **Table caption** | **Above** table: **Tabla 1** (bold) + newline + *Título en cursiva*; `Nota.` below | **Above** table: `TABLA I` (Roman numeral, centered) + `TÍTULO EN MAYÚSCULAS` |
| **Figure caption** | **Above** figure (APA 7): **Figura 1** + *Título en cursiva*; `Nota.` below | **Below** figure: `Fig. 1. Descripción breve de la figura.` |

For full templates (journal articles, conferences, theses, ISO/IEEE standards,
books, software/datasets, websites, BibTeX, ISO 690, Vancouver), read
[APA 7, IEEE, ISO 690 & Vancouver Guide](./references/apa7-ieee-format-guide.md).

## Workflow

### Phase 1: Format or Convert References
1. Confirm target style (**APA 7** or **IEEE**, or conversion `APA 7 <-> IEEE`)
   and output medium (`.md`, `.docx`, or `.tex`/`.bib`).
2. Format every entry according to its exact source type (journal, conference
   proceedings, undergraduate/graduate thesis, technical standard, software,
   web/dataset) using [APA 7 & IEEE Format Guide](./references/apa7-ieee-format-guide.md).
3. For IEEE, renumber all in-text brackets `[1..N]` sequentially in exact order
   of first appearance and reorder the reference list to match.
4. For APA 7, sort the reference list strictly A–Z by first author surname,
   then chronologically for the same author (`2023a`, `2023b`).

### Phase 2: Audit Consistency Programmatically
Run the zero-dependency Python auditor on the manuscript (`.md`, `.txt`, `.tex`,
or `.docx`):
```bash
python3 scripts/audit_citations.py --input tesis.docx --style apa7
python3 scripts/audit_citations.py --input tesis.md --style ieee --json
```
Review every flagged issue:
- **Orphan citations** (cited in body text, missing from References).
- **Uncited references** (listed in References, never cited in body text).
- **IEEE numbering gaps or out-of-order first appearances** (e.g., `[5]` cited
  before `[3]`).
- **Mixed-style contamination** (e.g., stray `(Author, 2023)` inside an IEEE
  document or stray `[1]` inside an APA 7 document).

### Phase 3: Tables, Figures & Manuscript Layout Check
- Verify every Table and Figure is explicitly referenced in the prose *before*
  or right alongside its placement (e.g., `como se muestra en la Tabla 3` /
  `Fig. 2`).
- Check APA 7 vs IEEE placement rules (APA 7 puts both Table and Figure titles
  above; IEEE puts Table caption above with Roman numerals and Figure caption
  below with `Fig. N.`).

## Verification Checklist
Before finishing any formatting or bibliography task, verify:
- [ ] `scripts/audit_citations.py` reports **0 orphan citations** and **0
      uncited references** (or all remaining flags are explicitly listed for the
      user).
- [ ] Zero mixed-style citations remain in the manuscript.
- [ ] Every URL/DOI uses active canonical format (`https://doi.org/...` for APA
      7; `doi: 10.xxxx/...` for IEEE).
- [ ] Tables and figures follow the chosen style's numbering, caption position,
      and source note rules.
