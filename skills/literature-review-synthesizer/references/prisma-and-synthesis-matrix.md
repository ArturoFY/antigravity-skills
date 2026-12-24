# PRISMA-Lite Screening & Antecedentes Synthesis Guide

## 1. Boolean Query Builder (Engineering Theses)

Structure queries in 3 blocks (`Concept A AND Concept B AND Context`):
- **English (IEEE Xplore / Scopus / ACM)**:
  `("microservice*" OR "serverless") AND ("latency" OR "throughput" OR "performance") AND ("benchmark" OR "empirical" OR "evaluation")`
- **Spanish (RENATI / Alicia / SciELO / Redalyc)**:
  `("sistema web" OR "aplicación móvil" OR "inteligencia artificial") AND ("gestión" OR "tiempo de respuesta" OR "eficiencia") AND ("tesis" OR "cuantitativo")`

## 2. Antecedent Extraction & Comparison Matrix

Build this matrix before writing prose in Section 2.1:

| # | Scope (Int/Nac) | Author(s) & Year | Study / Objective | Methodology & Sample | Key Quantitative Results | Relevance & Gap vs. Our Thesis |
| :- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Internacional | ... | ... | ... | ... | ... |
| 2 | Nacional | ... | ... | ... | ... | ... |

## 3. Single-Paragraph Formula for Each Antecedent (APA 7 / IEEE)

Avoid copying abstracts. Synthesize each antecedent in 120–170 words covering:
1. **Attribution & Objective**: Who investigated what, where, and with what
   purpose (in APA 7: `García y López (2024)` / in IEEE: `García y López [1]`).
2. **Method**: Design, sample/dataset, and engineering tool/architecture used.
3. **Quantitative Result**: Exact numbers (`p < 0.05`, `-38% latency`,
   `F1 = 0.92`, `Cronbach α = 0.89`).
4. **Link to Thesis**: One sentence connecting the finding or unanswered gap to
   your own methodology or variables.

## 4. PRISMA-Lite Tracking Table (Optional Annex / Methodology Evidence)

| Stage | Count | Notes / Reasons |
| :--- | :-: | :--- |
| Records identified (IEEE, Scopus, SciELO, RENATI) | N | Document exact query date |
| Duplicates removed | n1 | Deduplicated by DOI/title |
| Screened by title & abstract | n2 | Excluded non-empirical / off-topic |
| Full-text assessed for eligibility | n3 | Excluded >5 years or missing metrics |
| Studies included in synthesis | n4 | Split: X international, Y national |
