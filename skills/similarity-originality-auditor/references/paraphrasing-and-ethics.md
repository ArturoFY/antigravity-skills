# Legitimate Academic Paraphrasing & Turnitin Pre-Audit Guide

## 1. High-Quality Paraphrasing Protocol (Engineering Prose)

Follow this 4-step method instead of word-by-word substitution:
1. **Extract the core claim as bullets**: Actor/system, method/mechanism,
   quantitative outcome, and limitation.
2. **Change the rhetorical angle**:
   - *Source*: "In 2024, Pérez implemented a Kafka-based pipeline and reduced
     order processing time from 45 seconds to 12 seconds across 500 users."
   - *Weak patchwriting (BAD)*: "In 2024, Pérez built a Kafka pipeline and
     decreased order handling duration from 45 s to 12 s for 500 clients."
   - *Strong conceptual paraphrase (GOOD)*: "La adopción de mensajería
     asíncrona mediante Kafka ha demostrado recortar en 73 % la latencia de
     procesamiento de pedidos en escenarios de carga moderada (500 usuarios),
     según la evaluación empírica de Pérez (2024)." *(IEEE: `...de Pérez [4].`)*
3. **Synthesize multiple sources together**: Group 2–3 studies that support or
   contrast the same engineering mechanism in one paragraph—this naturally drops
   similarity and raises thesis depth.
4. **Preserve invariant technical terms**: Never distort domain terms
   (`normalización 3FN`, `prueba de Shapiro-Wilk`, `tiempo de respuesta`,
   `API REST`) into awkward synonyms just to chase 0%.

## 2. Typical University Similarity Thresholds (Reference)

- **Target safe zone**: `< 10% – 15%` overall (excluding bibliography and
  properly formatted quotes, depending on university regulation) and `< 1% – 2%`
  from any single source.
- **Warning signs**:
  - Any single paragraph with `>= 25%` unquoted overlap with one paper.
  - Consecutive unquoted strings of `>= 8` identical words copied from an
    abstract or theoretical definition.

## 3. Common False Positives in Engineering Theses

Do not panic if a similarity detector flags:
- Institutional cover text, official resolution numbers, and chapter headings.
- Mathematical equations, SQL/code standard boilerplate, and ISO/IEEE standard
  titles.
- Properly formatted *Referencias Bibliográficas* (universities normally enable
  "exclude bibliography" and "exclude quotes" in Turnitin—confirm with your
  advisor).
