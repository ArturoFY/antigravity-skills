---
name: literature-review-synthesizer
description: >-
  Conducts structured academic literature reviews and builds Chapter II (Marco
  Teórico): international and national antecedents (Antecedentes), scientific
  theoretical foundations (Bases Teóricas), conceptual framework (Marco
  Conceptual), PRISMA-lite screening logs, comparative synthesis matrices, and
  research-gap analysis. Enforces strict anti-hallucination verification of
  real DOIs and papers via scripts/verify_doi.py (Crossref/OpenAlex). Use when
  searching, screening, synthesizing papers, writing antecedentes/estado del
  arte, or verifying bibliographic metadata. Do not use for final citation
  formatting rules alone (use citation-format-master).
---

# Literature Review Synthesizer

Build rigorous, verifiable literature reviews and Chapter II (*Marco Teórico*)
sections grounded exclusively in real, verified academic sources.

## Anti-Hallucination Iron Rules

1. **Never fabricate citations, DOIs, authors, journals, or page numbers**:
   Every paper cited must come from:
   - User-provided PDFs/BibTeX/documents, OR
   - Verified metadata retrieved via live search / Crossref / OpenAlex using
     [scripts/verify_doi.py](./scripts/verify_doi.py).
2. **Mark unverified sources explicitly**: If a user mentions a paper without a
   DOI or verifiable source and network verification is unavailable, flag it as
   `[VERIFICAR REFERENCIA]` instead of guessing missing years, volumes, or DOIs.
3. **Prioritize recent & peer-reviewed sources**: For engineering theses, target
   articles from the last **5 years** (IEEE Xplore, ACM DL, Scopus/ScienceDirect,
   Springer, SciELO, Redalyc, RENATI/Alicia for Peruvian national theses),
   reserving older works strictly for seminal/foundational theories or active
   standards (e.g., ISO/IEC 25010, RFCs).
4. **Synthesize, never paste abstracts**: Group and contrast studies by
   approach, methodology, metrics, and limitations—never string together
   paraphrased abstracts disconnected from the user's variables.

## Workflow

### Phase 1: Search Strategy & Screening (PRISMA-Lite)
Consult [PRISMA & Synthesis Matrix Guide](./references/prisma-and-synthesis-matrix.md)
and define:
- **Boolean search strings** (English + Spanish) combining independent variable,
  dependent variable, and engineering domain.
- **Databases**: IEEE Xplore, Scopus, ScienceDirect, ACM Digital Library,
  Google Scholar, SciELO, and RENATI/Alicia (national theses).
- **Inclusion / Exclusion criteria**: publication window (e.g., last 5 years),
  language, empirical quantitative results, open/full-text availability.

### Phase 2: Verify Every Source Programmatically
Before including any paper in tables or prose, validate DOIs or query real
metadata with the bundled zero-dependency Python verifier:
```bash
python3 scripts/verify_doi.py --doi 10.1109/ACCESS.2023.XXXXXXX
python3 scripts/verify_doi.py --search "edge computing latency industrial IoT" --limit 5
python3 scripts/verify_doi.py --file references_dois.txt --json
```
Always inspect returned authors, year, title, venue, and DOI—discard or flag
any unverified entry.

### Phase 3: Draft Chapter II (*Marco Teórico*)
Follow the 3-part quantitative thesis structure:
- **2.1 Antecedentes (Internacionales y Nacionales)**:
  - Separate cleanly into **Internacionales** (typically 3–5 indexed papers or
    foreign theses) and **Nacionales** (typically 3–5 Peruvian university
    theses or national indexed articles, ordered newest -> oldest).
  - For each antecedent, write one cohesive academic paragraph (or table +
    analytical synthesis) containing: *Author(s) & year, title/objective,
    methodology/sample, key quantitative findings, and explicit relevance/gap
    relative to the current thesis*.
- **2.2 Bases Teóricas o Científicas**:
  - Organize strictly around **Variable Independiente (and its dimensions)**
    and **Variable Dependiente (and its dimensions)**, citing peer-reviewed
    sources, textbooks, and engineering standards (IEEE, ISO/IEC, NIST).
- **2.3 Marco Conceptual**:
  - Concise, cited operational/conceptual definitions strictly tied to the
    thesis **variables, dimensions, and key technical indicators** (no
    unrelated dictionary glossary).

## Verification Checklist
Before completing a literature review or Chapter II draft, verify:
- [ ] Every cited paper was verified via user-supplied source or
      `scripts/verify_doi.py` (zero invented DOIs or authors).
- [ ] Antecedentes are split clearly into **Internacionales** and
      **Nacionales**, within the target recency window (generally <=5 years).
- [ ] Each antecedent reports concrete quantitative metrics/results AND states
      how it informs or differs from the user's thesis (research gap).
- [ ] Bases Teóricas and Marco Conceptual cover 100% of variables and
      dimensions defined in the Matriz de Consistencia.
