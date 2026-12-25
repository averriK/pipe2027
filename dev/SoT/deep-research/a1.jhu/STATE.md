## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/a1.jhu/`, el volcado al libro de la ficha `kb/A1/jhu.md`: sus vías para el capítulo `Routes` y sus cursos para las secciones `Courses` y `Syllabus` de los capítulos de materia. Es recopilación de datos ya investigados: no hay investigación nueva, ni descargas, ni prosa. El hijo no toca el libro; el coordinador une los lotes y los integra.

## Rulings
- Owner, 2026-12-25, textual, al resultado del primer lote y a la pregunta de quién compila el resto: "ok. que siga codex." El ejecutor de este lote es Codex, con el modelo y el esfuerzo de su configuración.
- Las reglas de este lote están en `dev/SoT/deep-research/a1.rules.md`. Se lee entero antes de escribir y obliga como este estado: reúne las reglas del owner con su fecha y la forma exacta de cada archivo.
- Fichas de este lote: `kb/A1/jhu.md`.
- Sin red, sin descargas, sin mutaciones de Git, sin tocar archivos fuera de `dev/SoT/deep-research/a1.jhu/`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Lote JHU escrito y cotejado con kb/A1/jhu.md. diff sin diferencias para los 40 códigos distintos y las rutas de las 17 fuentes. comm sin faltantes para las 28 citas textuales y las 17 claves con entrada única. grep sin tablas ni listas anidadas.","id":"a1-dump-jhu"}
- `kb/A1/jhu.md:9–15,21–46,89–93` y `kb/A1/options.md:20,32–33,50–53`. Routes suma 7 vías y 21 condiciones. Open incluye Nursing y EP Visiting Special Student (3 condiciones). Graduate incluye EP Special Student, AAP y Bloomberg (13). Degrees incluye MS in Applied Biomedical Engineering y MS in Biotechnology (5).
- `kb/A1/jhu.md:56–74,80–83`. 19 filas de materias, dos sin curso. 40 menciones en la tabla principal, 38 códigos distintos porque EN.585.601 y EN.585.602 se repiten. De las 4 descripciones, 2 agregan códigos. Total de 40 cursos distintos. Publicados nuevos 0, candidatos 36 (23 EN, 9 AS, 4 NR), pendientes 0, sin asignar 2 (EN.585.615 y EN.605.205 sin etiqueta de materia), ya presentes 2 (EN.585.601 en `_chapters/physio.courses.md:37` y `_chapters/physio.syllabus.md:21–25`, NR.110.207 en `_chapters/biochem.courses.md:15`).
- Criterio de lectura para el cotejo del coordinador. Visiting admite matrícula de grado (líneas 10 y 22). Bloomberg figura como graduate (12), sin requisito expreso de título previo. Sin cita específica para la modalidad del MS in Bioinformatics (15). No se agregó el certificado EP que solo aparece en Evidence (33), ni la visa cuya cita aislada no identifica el beneficio (93). Los créditos EN y AS proceden de la línea 52 y las fuentes de cada curso, sin usar el arancel de la línea 25. Falta modalidad por curso EN y AS o destino del crédito en Nursing. AS.410.656 consta como presencial o mixto (74).

## Effects
- En `dev/SoT/deep-research/a1.jhu/` quedan 18 fragmentos de `_chapters/` (3 de Routes, 14 de Courses y `physio.syllabus.md`), `references.add.bib` (10 entradas, JHU2026n a JHU2026w) y `UNASSIGNED.md`. Sin filas para `PENDING.md`. Lote disponible para el join del coordinador, sin integración al libro ni mutaciones de Git.

## Blocker
none

## Next
none

## Status
DONE
