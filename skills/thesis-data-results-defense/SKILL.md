---
name: thesis-data-results-defense
description: >-
  Guides quantitative engineering thesis Chapter V (Resultados: descriptive
  statistics, instrument reliability & validity, normality & hypothesis
  testing), Análisis y Discusión de Resultados, Conclusiones, Recomendaciones,
  and thesis defense preparation (slide deck outline, 15-20 min script, and
  hard jury Q&A). Enforces reproducible statistical computation, APA 7 / IEEE
  table and statistic reporting, and 1-to-1 alignment with objectives and
  antecedents. Use when analyzing thesis datasets, selecting/running statistical
  tests, writing results/discussion/conclusions, or preparing a thesis defense.
---

# Thesis Data, Results & Defense (Quantitative Engineering)

Turn raw experimental or survey datasets into rigorous, reproducible Chapter V
results, grounded discussion, airtight conclusions, and a confident thesis
defense.

## Core Scientific Rules

1. **Never fabricate or fudge statistics**: Always compute descriptive metrics,
   reliability coefficients, normality tests, and hypothesis tests from the
   user's real dataset (via Python `scipy`/`pandas`/`statsmodels`, R, or SPSS
   exports). If data is not yet collected, output a reproducible analysis script
   + empty template tables marked `[DATO PENDIENTE]`.
2. **Test assumptions before choosing the inferential test**: Check sample size
   (`n <= 50` -> Shapiro-Wilk; `n > 50` -> Kolmogorov-Smirnov) and measurement
   scale (Nominal/Ordinal vs Interval/Ratio) before selecting parametric vs.
   non-parametric tests.
3. **Report effect size and practical engineering impact, not just `p < 0.05`**:
   A statistically significant `p = 0.003` is meaningless in engineering unless
   paired with magnitude (e.g., `-42% response latency`, `Cohen's d = 1.18`,
   `+18% throughput`).
4. **Strict traceability across closing sections**:
   - **Resultados (Cap. V)** -> objective data & test decisions only (no
     speculation or citations to antecedents).
   - **Análisis y Discusión** -> interprets *why* and explicitly contrasts each
     finding with international and national antecedents from **Capítulo II**
     (agreements, discrepancies, and limitations).
   - **Conclusiones** -> strictly 1-to-1 with General Objective and every
     Specific Objective, backed by exact numbers (`p`, `%`, mean/median).
   - **Recomendaciones** -> actionable, tied to specific conclusions and
     explicitly naming *who* should do *what*.

## Workflow

### Phase 1: Instrument Validity & Reliability (Required Annex + Cap. IV/V)
Consult [Statistical Tests & Reliability](./references/statistical-tests-and-reliability.md)
and compute/report:
- **Content validity**: Expert judgment (*Juicio de expertos*, typically 3–5
  specialists) summarized via **V de Aiken** (`>= 0.80` acceptable) or
  percentage agreement.
- **Internal consistency / reliability**:
  - Likert/polytomous questionnaire -> **Cronbach's Alpha (`α`)** (pilot `n >= 15–30`).
  - Dichotomous items (`0/1`) -> **KR-20**.
  - Objective system/sensor logs -> document calibration, repeatability, test
    environment hardware/software specs, and number of benchmark runs.

### Phase 2: Chapter V (*Resultados*)
1. **5.1 Descripción de resultados**:
   - Present clean tables and figures (formatted in **APA 7** or **IEEE** as
     configured) by variable and dimension: `n`, mean, SD (or median & IQR when
     skewed), min/max, pre-test vs. post-test deltas (`Δ%`).
   - Write 1 concise analytical paragraph below each table/figure highlighting
     the dominant pattern without repeating every single cell verbatim.
2. **5.2 Contrastación de hipótesis**:
   - Follow the 5-step formal structure for the General Hypothesis and every
     Specific Hypothesis (`HE1..HEn`):
     1. Formulate `H0` (null) and `Ha` (alternative).
     2. Set significance level (`α = 0.05`).
     3. Run normality check + select exact test statistic (`t`, `Z`, `U`, `r`,
        `ρ`, `F`, `χ²`).
     4. Decision rule (`p < 0.05` -> reject `H0`).
     5. Concrete statistical + engineering decision with exact `p`-value and
        effect size.

### Phase 3: Discussion, Conclusions, Recommendations & Defense
Consult [Discussion, Conclusions & Defense Playbook](./references/discussion-conclusions-and-defense.md) to draft:
- **Análisis y Discusión**: Contrast each hypothesis outcome against at least
  2–3 verified antecedents from Chapter II (using APA 7 or IEEE citations),
  explain engineering mechanisms behind the result, and state honest
  threats to validity / limitations.
- **Conclusiones & Recomendaciones**: 1 General + `k` Specific conclusions
  mirroring Chapter I objectives, followed by concrete operational and future-
  research recommendations.
- **Sustentación (Defense)**: Build a 12–15 slide deck outline timed for
  15–20 minutes plus tailored answers to the jury's hardest methodological and
  engineering questions.

## Verification Checklist
Before finishing results, discussion, or defense materials, verify:
- [ ] Every statistical value (`mean`, `SD`, `p`, `α`, `d`) matches the actual
      script/SPSS output (zero hand-invented numbers).
- [ ] Normality test choice matches sample size (`Shapiro-Wilk` for `n <= 50`,
      `Kolmogorov-Smirnov` for `n > 50`).
- [ ] Every table/figure follows APA 7 or IEEE caption placement and is
      referenced in prose.
- [ ] Discussion explicitly cites antecedents already present in Chapter II
      (no orphan citations).
- [ ] Every Conclusion maps 1-to-1 to an Objective from Chapter I with exact
      supporting numbers.
