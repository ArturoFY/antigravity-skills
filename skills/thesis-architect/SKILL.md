---
name: thesis-architect
description: >-
  Architects quantitative engineering thesis plans (Plan de Tesis) and full
  theses (Tesis Cuantitativa) aligned with university regulations (including
  Reglamento 2024 quantitative structure): title rules (<=20 words, sentence
  case), problem statement, justification (social/theoretical/methodological),
  objectives, hypotheses, consistency matrix, variable & instrument
  operationalization matrices, methodology design, budget/timeline, and
  required annexes. Use when planning, structuring, drafting, or auditing a
  thesis proposal, chapter outline, consistency matrix, or variable
  operationalization. Do not use for citation formatting alone (use
  citation-format-master) or plagiarism checks (use
  similarity-originality-auditor).
---

# Thesis Architect (Quantitative Engineering Theses)

Structure and validate quantitative engineering theses and thesis plans so that
every chapter, variable, objective, hypothesis, and instrument is 100%
internally consistent before writing prose or collecting data.

## Core Methodological Invariants

1. **Strict 1-to-1 Alignment**:
   - `General Problem` <-> `General Objective` <-> `General Hypothesis`.
   - Every `Specific Problem (PE1..PEn)` maps to exactly one `Specific Objective
     (OE1..OEn)` and one `Specific Hypothesis (HE1..HEn)`, derived directly
     from the **dimensions** of the dependent (or independent) variable.
2. **Title & Formal Compliance (Reglamento 2024 Quantitative Baseline)**:
   - **Maximum 20 words**, written in **sentence case** (capitalize only the
     first word and proper nouns/acronyms like IEEE, IoT, SQL, API).
   - Must state clearly: independent variable/solution + dependent variable/effect
     + study unit/context + place/year when required.
   - Pagination rule: **Roman numerals** from Cover (`Carátula`) through
     `Resumen/Abstract`; **Arabic numerals** starting at `Introducción`.
   - Advisor name followed by valid **ORCID**; include institutional research
     line and start/end dates on cover.
3. **Engineering Quantitative Rigor**:
   - Define measurable, objective engineering indicators (e.g., response latency
     in ms, defect rate %, throughput, accuracy/F1, cycle time, ISO/IEC 25010
     quality metrics, SUS usability score) alongside or instead of purely
     subjective surveys whenever an engineering artifact/system is evaluated.
4. **No Placeholder Fluff**: Never leave generic filler like *"mejorar
   significativamente"* without naming the exact dimension, indicator, unit of
   measure, and baseline/target comparison.

## Workflow

### Phase 1: Scope & Structure Selection
1. Confirm whether the user is working on:
   - **Plan de Tesis Cuantitativa** (Chapters I–V + Referencias + Anexos del
     Plan), or
   - **Tesis Cuantitativa Final** (Preliminares + Introducción + Chapters I–V +
     Análisis y Discusión + Conclusiones + Recomendaciones + Referencias +
     Anexos completos).
2. Confirm the target citation style (**APA 7th ed.** or **IEEE** by default;
   also supports ISO 690 / Vancouver) and engineering domain (software/systems,
   AI/data, networks/IoT, industrial/civil/electronic).
3. Load [Quantitative Thesis Structure (Reglamento 2024)](./references/quantitative-thesis-structure-2024.md)
   to enforce exact section numbering, cover elements, and annex checklists.

### Phase 2: Core Logic & Matrices First (Before Drafting Prose)
Never draft Chapter I–IV prose before locking the logical skeleton. Consult
[Consistency & Operationalization Matrices](./references/consistency-and-operationalization-matrices.md)
and build these three tables first:
1. **Matriz de Consistencia** (Problems, Objectives, Hypotheses, Variables &
   Dimensions, Methodology: Method/Type/Level/Design/Population/Sample/
   Techniques & Instruments).
2. **Matriz de Operacionalización de Variables** (Variable, Conceptual
   Definition with citation, Operational Definition, Dimensions, Indicators,
   Measurement Scale: Nominal/Ordinal/Interval/Ratio, Items/Formulas).
3. **Matriz de Operacionalización del Instrumento** (Dimension, Indicator,
   Item/Metric ID, Question or Technical Measurement Protocol, Scale/Units).

### Phase 3: Chapter & Methodology Drafting
- **Chapter I (Planteamiento del Problema)**: Write `1.1 Realidad problemática`
  as a funnel (International -> National -> Local/Organizational with real
  data/metrics and citations), `1.2 Delimitación` (spatial, temporal,
  thematic/social), `1.3 Formulación`, `1.4 Justificación` (1.4.1 Social,
  1.4.2 Teórica, 1.4.3 Metodológica), `1.5 Objetivos`, `1.6 Aspectos éticos`.
- **Chapter III (Hipótesis y Variables)**: State research hypotheses (`H1`) and
  prepare statistical null/alternative forms (`H0`/`Ha`) ready for Chapter V.
- **Chapter IV (Metodología)**: Ensure exact classification consistency (e.g.,
  Method: *Científico / Hipotético-deductivo*; Type: *Aplicada*; Level:
  *Explicativo* or *Correlacional*; Design: *Pre-experimental O1-X-O2*,
  *Cuasi-experimental*, or *No experimental transversal*).
- **Chapter V of Plan (Administración)**: Build realistic itemised
  `5.1 Presupuesto` and Gantt-style `5.2 Cronograma de ejecución` matching the
  start/end dates on the cover.

## Verification Checklist
Before delivering a thesis plan, chapter draft, or matrix, verify:
- [ ] Title is `<= 20 words` and in sentence case (only first word + proper
      nouns/acronyms capitalized).
- [ ] Number of Specific Problems == Specific Objectives == Specific Hypotheses
      == Dimensions covered (no orphan items).
- [ ] Every variable dimension in `Matriz de Consistencia` appears identically
      in `Operacionalización de Variables`, `Marco Conceptual (2.3)`, and
      `Operacionalización del Instrumento`.
- [ ] Research Type, Level, Design, and Statistical Test plan are mutually
      compatible (e.g., experimental design uses pre/post or control-group
      comparison, not just descriptive percentages).
- [ ] All required annexes for the stage (Plan vs Final Thesis) are listed and
      accounted for.
