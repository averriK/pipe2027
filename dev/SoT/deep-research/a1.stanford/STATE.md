## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/a1.stanford/`, el volcado al libro de las fichas `kb/A1/stanford.md` y `kb/A1/uiuc.md`: sus vías para el capítulo `Routes` y sus cursos para las secciones `Courses` y `Syllabus` de los capítulos de materia. Es recopilación de datos ya investigados: no hay investigación nueva, ni descargas, ni prosa. El hijo no toca el libro; el coordinador une los lotes y los integra.

## Rulings
- Owner, 2026-12-25, textual, al resultado del primer lote y a la pregunta de quién compila el resto: "ok. que siga codex." El ejecutor de este lote es Codex, con el modelo y el esfuerzo de su configuración.
- Las reglas de este lote están en `dev/SoT/deep-research/a1.rules.md`. Se lee entero antes de escribir y obliga como este estado: reúne las reglas del owner con su fecha y la forma exacta de cada archivo.
- Fichas de este lote: `kb/A1/stanford.md` y `kb/A1/uiuc.md`.
- Sin red, sin descargas, sin mutaciones de Git, sin tocar archivos fuera de `dev/SoT/deep-research/a1.stanford/`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Cotejo local de los 12 archivos candidatos con kb/A1/stanford.md y kb/A1/uiuc.md por grep, comm y diff. Coinciden las 29 citas textuales y los 13 títulos y URL. Cada clave tiene una sola entrada entre bib/references.bib y references.add.bib. Los 35 bullets de los fragmentos llevan cita. Cero tablas o listas anidadas. Los códigos coinciden con ambas fichas al contar BMDS 214 una sola vez.","id":"a1-dump-stanford"}
- Stanford (`kb/A1/stanford.md:9-32,36-51,83`). Tres vías y 14 condiciones en Routes, 9 de NDO, 3 del certificado y 2 del MS HCP. Cuatro filas de cursos y tres menciones fuera de tabla. 0 publicados, 4 candidatos sin confirmación individual de inscripción por NDO, 3 pendientes de fuente leída, 0 sin asignar y 0 ya presentes en Courses. BMDS 214 está en Courses y Syllabus de Bioinformatics y Systems Biology. El requisito de tres cursos por NDO para el certificado no tiene cita textual. Las restricciones de otras carreras de la tabla Limits no se trasladaron al MS en Biomedical Data Science.
- UIUC (`kb/A1/uiuc.md:9-29,31-52,60,75-83`). Tres vías y 12 condiciones en Routes, 5 de Grainger, 5 de Illinois Online y 2 del M.Eng. Nueve filas, 16 registros por vía y 15 códigos distintos. 2 publicados, 0 candidatos, 14 pendientes, 0 sin asignar y 0 ya presentes. Las primeras cinco filas no atribuyen una fuente a sus diez cursos, incluidos BIOE 571 y 572 del M.Eng. B23 consta para la duración del semestre. La tabla con F34 y F35 admite BIOE 432 y HK 209 sin carrera y excluye cuatro secciones sin otra vía documentada. BIOE 432 solo queda pendiente por Grainger.

## Effects
- Candidatos verificados en `dev/SoT/deep-research/a1.stanford/` para integración por el coordinador. En `_chapters/` quedaron `routes.open.md`, `routes.graduate.md`, `routes.degrees.md`, `bioinf.courses.md`, `genetics.courses.md`, `signals.courses.md`, `sysbio.courses.md`, `biostat.courses.md`, `bioinf.syllabus.md` y `sysbio.syllabus.md`. En la raíz del lote quedaron `references.add.bib` y `PENDING.md`.

## Blocker
none

## Next
none

## Status
DONE
