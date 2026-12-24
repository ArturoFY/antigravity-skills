# Discussion, Conclusions & Thesis Defense Playbook

## 1. Anatomy of *Análisis y Discusión de Resultados*

Write one structured block for the General Hypothesis and each Specific
Hypothesis (`HE1..HEn`):
1. **Main Finding**: Summarize the observed numerical change and statistical
   decision in 1–2 sentences.
2. **Contrast with Antecedents (Cap. II)**:
   - *Agreement*: Cite 1–2 international/national antecedents that found a
     similar direction/magnitude and explain the shared engineering reason.
   - *Difference/Nuance*: If magnitudes differ, explain why (hardware, workload,
     sample size, architecture, organizational maturity).
3. **Theoretical Explanation**: Connect the finding back to *Bases Teóricas*
   (e.g., caching theory, queueing latency, ISO/IEC 25010 characteristics).
4. **Limitations & Threats to Validity**: Be transparent about sample size,
   lack of randomized control group (if pre-experimental), environment scope,
   or observation window.

## 2. Conclusiones & Recomendaciones Formula

- **Conclusión General**: Directly answers the *Objetivo General* + exact
  metric (`%` improvement or correlation) + test result (`p < 0.001`).
- **Conclusiones Específicas (1..k)**: One bullet/paragraph per *Objetivo
  Específico*, each citing the exact dimension metric and `p`-value.
- **Recomendaciones**: Pair each recommendation with a specific conclusion,
  naming (a) target stakeholder (company IT area, future researchers), (b)
  concrete engineering action, and (c) expected benefit.

## 3. 15–20 Minute Engineering Thesis Defense Blueprint (12–14 Slides)

| Slides | Section | Time | Key Focus |
| :-: | :--- | :-: | :--- |
| 1 | Cover | 0.5 min | Title, author, advisor, university |
| 2–3 | Problem & Objectives | 2.5 min | Real metrics of the pain point + General & Specific Objectives |
| 4 | Antecedents & Theoretical Basis | 1.5 min | Compact comparison table (3–4 top papers + key standard) |
| 5 | Hypotheses & Variables | 1.5 min | Visual diagram `VI -> VD (Dims)` |
| 6–7 | Methodology & Engineering Solution | 4 min | Design (`O1-X-O2`), sample, instrument validity/reliability + **architecture/prototype diagram** |
| 8–10 | Results & Hypothesis Testing | 5 min | High-impact charts (Before vs After), normality + `p`-values + effect sizes |
| 11 | Discussion & Limitations | 2 min | Contrast with 2–3 key authors + honest limits |
| 12–13 | Conclusions & Recommendations | 2 min | Crisp 1-to-1 summary with numbers |

## 4. Top High-Frequency Jury Questions (Engineering Quantitative Theses)

Prepare 30–60 second evidence-backed answers for:
1. *"¿Por qué eligió ese diseño metodológico (pre-experimental / cuasi-experimental) y no un experimento puro?"* -> Cite real-world organizational/ethical constraints + how pre/post measurements controlled baseline variation.
2. *"¿Cómo garantizó que su instrumento es válido y confiable?"* -> Cite expert judgment count, V de Aiken, Cronbach's `α` / KR-20, or benchmark protocol/calibration.
3. *"¿Por qué aplicó Wilcoxon / Mann-Whitney en vez de t-Student (o viceversa)?"* -> Cite exact Shapiro-Wilk / Kolmogorov-Smirnov `p`-value and sample size `n`.
4. *"Más allá del valor `p`, ¿cuál es el impacto real de ingeniería / negocio?"* -> Cite delta (`-42%` time, hours saved/month, error reduction, cost/ROI).
5. *"¿Cuál es la principal limitación de su estudio y cómo la superaría?"* -> State scope/sample/time horizon honestly + concrete future extension.
6. *"¿Qué diferencia su solución de los antecedentes que citó?"* -> Highlight exact architectural, contextual, or metric gap closed.
