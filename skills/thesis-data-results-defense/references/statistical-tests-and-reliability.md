# Statistical Test Selection, Reliability & Reporting Guide

## 1. Normality & Hypothesis Test Decision Matrix

First check normality on continuous/interval/ratio data (or paired differences
`O2 - O1` for pre/post designs):
- `n <= 50`: **Shapiro-Wilk** (`p >= 0.05` -> normal; `p < 0.05` -> non-normal)
- `n > 50`: **Kolmogorov-Smirnov (Lilliefors)** (`p >= 0.05` -> normal)

| Scenario | Parametric (Normal + Interval/Ratio) | Non-Parametric (Non-Normal or Ordinal) | Effect Size |
| :--- | :--- | :--- | :--- |
| Pre-test vs Post-test (same group, `O1 - X - O2`) | Paired t-Student (`scipy.stats.ttest_rel`) | Wilcoxon signed-rank (`scipy.stats.wilcoxon`) | Cohen's `d_z` or rank-biserial `r` |
| Experimental vs Control (2 independent groups) | Independent t-Student / Welch (`ttest_ind(equal_var=False)`) | Mann-Whitney U (`scipy.stats.mannwhitneyu`) | Cohen's `d` / Hedges' `g` or `r = Z / sqrt(N)` |
| 3+ independent groups / algorithms | One-way ANOVA (`f_oneway`) + Tukey HSD | Kruskal-Wallis (`kruskal`) + Dunn post-hoc | `η²` or `ε²` |
| Correlation between 2 variables | Pearson `r` (`pearsonr`) | Spearman `ρ` (`spearmanr`) | `r` / `ρ` (`0.1` small, `0.3` med, `0.5` large) |
| Association between 2 categorical variables | — | Chi-square (`chi2_contingency`) or Fisher's exact (expected freq < 5) | Cramér's `V` |

## 2. Instrument Validity & Reliability Thresholds

- **V de Aiken (Content Validity by Expert Judgment)**:
  - Formula: `V = (S) / (n * (c - 1))` where `S = sum(ratings - lowest)`, `n = experts`, `c = scale categories`.
  - Benchmark: `V >= 0.80` indicates strong content validity.
- **Cronbach's Alpha (`α`) / KR-20 (Reliability)**:
  - `>= 0.90`: Excellent (watch for item redundancy if `> 0.95`)
  - `0.80 – 0.89`: Good
  - `0.70 – 0.79`: Acceptable (minimum standard for thesis questionnaires)
  - `< 0.70`: Revise or drop low item-total correlation items before full data collection.

## 3. Standard Statistical Reporting (APA 7 & IEEE)

- **Paired t-test**: `t(29) = -6.42, p < .001, d = 1.17` (in Spanish APA 7,
  use `p < 0.001` or `p < .001` consistently with decimal convention; never
  report `p = 0.000` — write `p < 0.001`).
- **Wilcoxon**: `W = 18.0, Z = -4.12, p < 0.001, r = 0.75`.
- **Spearman**: `ρ(48) = 0.72, p < 0.001`.
- **Descriptive reporting**:
  - Normal data -> report **Mean (`M`)** and **Standard Deviation (`DE` / `SD`)**.
  - Skewed/ordinal data -> report **Median (`Me`)** and **Interquartile Range (`RIC` / `IQR`)** alongside `M` if required by university tables.
