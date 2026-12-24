# Consistency & Operationalization Matrices (Engineering Guide)

## 1. Matriz de Consistencia Template

| Problemas | Objetivos | Hipótesis | Variables y Dimensiones | Metodología |
| :--- | :--- | :--- | :--- | :--- |
| **Problema General:** ¿De qué manera [VI] influye en [VD] en [contexto]? | **Objetivo General:** Determinar la influencia de [VI] en [VD] en [contexto]. | **Hipótesis General:** [VI] influye significativamente en [VD] en [contexto]. | **VI:** [Nombre]<br>Dims: D1, D2, D3 | **Método:** Científico / Hipotético-deductivo<br>**Tipo:** Aplicada<br>**Nivel:** Explicativo |
| **PE1:** ¿Cómo influye [VI] en [Dimensión 1 de VD]? | **OE1:** Determinar el efecto de [VI] en [Dimensión 1 de VD]. | **HE1:** [VI] mejora significativamente [Dimensión 1 de VD]. | **VD:** [Nombre]<br>Dims: D1, D2, D3 | **Diseño:** Pre-experimental (`O1 - X - O2`) o Cuasi-experimental |
| **PE2:** ... | **OE2:** ... | **HE2:** ... | | **Población / Muestra:** N / n<br>**Técnicas / Instrumentos:** Observación (ficha técnica / logs), Encuesta (cuestionario)<br>**Análisis:** Descriptivo + prueba inferencial |

## 2. Matriz de Operacionalización de Variables

| Variable | Definición Conceptual (con cita) | Definición Operacional | Dimensiones | Indicadores | Escala de Medición | Instrumento |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **VI:** Sistema/Algoritmo/Modelo X | Definición tomada de autor/estándar (ej. ISO/IEC 25010, Pressman, etc.) | Medida a través de la implementación y evaluación técnica/funcional de ... | Funcionalidad / Eficiencia / Usabilidad | Tasa de completitud (%), Tiempo de respuesta (ms), Puntaje SUS | Razón / Intervalo / Ordinal | Ficha de observación técnica / Benchmark / Cuestionario |
| **VD:** Proceso/Calidad/Desempeño Y | ... | ... | D1, D2, D3 | Tiempo de ciclo (min), Tasa de error (%), Nivel de satisfacción | Razón / Ordinal | Ficha de registro / Cuestionario |

## 3. Matriz de Operacionalización del Instrumento

| Variable | Dimensión | Indicador | Ítem / Medición | Escala / Unidad | Criterio de Valoración |
| :--- | :--- | :--- | :--- | :--- | :--- |
| VD | D1: Eficiencia temporal | Tiempo promedio de atención | M1: Registro de duración (inicio-fin) por operación en logs | Razón (segundos) | Menor tiempo = mayor eficiencia |
| VD | D2: Confiabilidad | Tasa de errores operativos | M2: `(N° errores / N° transacciones) * 100` | Razón (%) | `< 1%` Óptimo, `1–5%` Aceptable, `> 5%` Crítico |
| VD | D3: Usabilidad percibida | Facilidad de uso | Ítems 1–5 (Escala Likert 1–5) | Ordinal (1=Totalmente en desacuerdo .. 5=Totalmente de acuerdo) | Baremo: Bajo / Medio / Alto |

## 4. Engineering Design Compatibility Table

| Research Goal | Typical Engineering Type / Level | Recommended Design | Typical Statistical Test |
| :--- | :--- | :--- | :--- |
| Measure before/after impact of a new software, IoT, or automation system on 1 process/group | Aplicada / Explicativo | Pre-experimental (`G: O1 X O2`) | Paired t-Student (normal) or Wilcoxon signed-rank (non-normal) |
| Compare new system vs existing control process/group | Aplicada / Explicativo | Cuasi-experimental (`GE: O1 X O2`, `GC: O3 - O4`) | Independent t-Student or Mann-Whitney U (on gains/post) |
| Measure association between 2 variables without intervention | Básica o Aplicada / Correlacional | No experimental transversal correlacional | Pearson `r` (normal) or Spearman `rho` (ordinal/non-normal) |
| Benchmark 3+ algorithms, architectures, or parameter configs | Aplicada / Explicativo | Experimental / Cuasi-experimental multigrupo | One-way ANOVA or Kruskal-Wallis + post-hoc |
