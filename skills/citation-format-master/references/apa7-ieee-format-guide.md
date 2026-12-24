# APA 7th Edition, IEEE, ISO 690 & Vancouver Reference Guide

## 1. APA 7th Edition Templates (Engineering & Spanish Theses)

### Journal Article (with DOI)
> Apellido, A. A., & Apellido, B. B. (2024). Título del artículo en tipo oración. *Nombre de la Revista en Cursiva*, *15*(2), 45–62. https://doi.org/10.xxxx/xxxxx

### Conference Proceedings Paper
> Apellido, A. A., Apellido, B. B., & Apellido, C. C. (2023). Título de la ponencia. En *Actas de la Conferencia Internacional de Ingeniería de Software* (pp. 110–118). IEEE. https://doi.org/10.xxxx/xxxxx

### University Thesis (Repository / RENATI)
> Apellido, A. A. (2024). *Título de la tesis en cursiva y tipo oración* [Tesis de pregrado, Universidad Peruana Los Andes]. Repositorio Institucional UPLA. https://repositorio.upla.edu.pe/...

### Technical Standard (ISO / IEEE)
> International Organization for Standardization. (2023). *Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE)* (ISO/IEC Standard No. 25010:2023). https://www.iso.org/standard/78176.html

### Software / Dataset
> Autor/Organización. (2024). *Nombre del software* (Versión 2.1) [Software de computadora]. https://github.com/...

### Direct Quote Rules (APA 7)
- `< 40 words`: inline inside `"double quotes"` with page number `(Pérez, 2024, p. 18)`.
- `>= 40 words`: block quote indented `1.27 cm` from left margin, **no quotation marks**, period *before* parenthetical citation `(Pérez, 2024, p. 18)`.

---

## 2. IEEE Citation Templates

### Journal Article
> [1] A. A. Apellido and B. B. Apellido, "Título del artículo en tipo oración," *IEEE Trans. Softw. Eng.*, vol. 50, no. 4, pp. 112–125, Apr. 2024, doi: 10.1109/TSE.2024.0000000.

### Conference Paper
> [2] A. A. Apellido, B. B. Apellido, and C. C. Apellido, "Título de la ponencia," in *Proc. IEEE Int. Conf. Softw. Eng. (ICSE)*, Lisbon, Portugal, Apr. 2024, pp. 88–95, doi: 10.1109/ICSE.2024.0000000.

### Thesis / Dissertation
> [3] A. A. Apellido, "Título de la tesis," Tesis de pregrado, Fac. de Ingeniería, Univ. Peruana Los Andes, Huancayo, Perú, 2024. [En línea]. Disponible en: https://repositorio.upla.edu.pe/...

### Technical Standard
> [4] *Systems and Software Engineering — SQuaRE — Product Quality Model*, ISO/IEC Standard 25010:2023, Nov. 2023.

### Book
> [5] R. S. Pressman and B. R. Maxim, *Software Engineering: A Practitioner's Approach*, 9th ed. New York, NY, USA: McGraw-Hill, 2020.

### IEEE In-Text Citation Rules
- Never write *"En la referencia [3]..."* unnecessarily; prefer *"Como demostró Pérez [3]..."* or *"El algoritmo reduce la latencia en 24% [3]."*
- Multiple citations: `[1], [3]` (separate brackets); contiguous range of 3+: `[2]–[5]`.
- First occurrence order: the very first citation in the manuscript must be `[1]`, the second new source `[2]`, etc.

---

## 3. Secondary Formats (Reglamento 2024 Compatibility)

### ISO 690 (Common in Engineering in Peru/Latin America)
- **Author-date or Numeric** (confirm which variant the faculty asks for).
- Example (Article): `APELLIDO, Nombre y APELLIDO, Nombre. Título del artículo. *Nombre de la revista*. 2024, vol. 15, n.º 2, pp. 45–62. Disponible en: https://doi.org/10.xxxx/xxxxx`

### Vancouver (Health / Biomedical Engineering)
- Numeric in order of appearance `(1)` or superscript `¹`.
- Example (Article): `1. Apellido AA, Apellido BB. Título del artículo. Nombre Rev Abrev. 2024;15(2):45-62. doi:10.xxxx/xxxxx`

---

## 4. LaTeX / BibTeX Quick Setup

- **IEEE in LaTeX**:
  ```latex
  \bibliographystyle{IEEEtran}
  \bibliography{referencias}
  ```
- **APA 7 in LaTeX (`biblatex`)**:
  ```latex
  \usepackage[backend=biber,style=apa]{biblatex}
  \addbibresource{referencias.bib}
  ```
- Protect acronyms and proper nouns inside BibTeX titles with braces:
  `title = {Evaluación de arquitectura {REST} y {SQL} en {AWS}}`.
