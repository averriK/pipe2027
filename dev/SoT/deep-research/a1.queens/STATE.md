## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/a1.queens/`, el volcado al libro de las fichas `kb/A1/queens.md`, `kb/A1/purdue.md` y `kb/A1/ucsd.md`: sus vías para el capítulo `Routes` y sus cursos para las secciones `Courses` y `Syllabus` de los capítulos de materia. Es recopilación de datos ya investigados: no hay investigación nueva, ni descargas, ni prosa. El hijo no toca el libro; el coordinador une los lotes y los integra.

## Rulings
- Owner, 2026-12-25, textual, al resultado del primer lote y a la pregunta de quién compila el resto: "ok. que siga codex." El ejecutor de este lote es Codex, con el modelo y el esfuerzo de su configuración.
- Las reglas de este lote están en `dev/SoT/deep-research/a1.rules.md`. Se lee entero antes de escribir y obliga como este estado: reúne las reglas del owner con su fecha y la forma exacta de cada archivo.
- Fichas de este lote: `kb/A1/queens.md`, `kb/A1/purdue.md` y `kb/A1/ucsd.md`.
- Sin red, sin descargas, sin mutaciones de Git, sin tocar archivos fuera de `dev/SoT/deep-research/a1.queens/`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Cotejo local de los 13 archivos candidatos con las tres fichas y el libro. Los 36 códigos cierran. Las 16 citas textuales coinciden completas con sus fichas y las 9 claves tienen entrada única y URL coincidente. Sin tablas ni listas anidadas.","id":"a1-dump-queens"}
- Queen's (`kb/A1/queens.md:9-44`). Una vía abierta con 4 condiciones. De 7 filas y un curso en párrafo salen 10 cursos. Hay 8 para publicar, 1 candidato (ANAT 309, modalidad en línea sin confirmar), 0 pendientes, 0 sin asignar y 1 ya presente (BCHM 270, `_chapters/biochem.courses.md:21`). N46 sostiene los cursos y las dos descripciones de PHGY 216 y PATH 310.
- Purdue (`kb/A1/purdue.md:9-38,55-58`). Dos vías, 4 condiciones de cursado sin admisión a un título y 3 del MS. De 8 filas salen 10 cursos. Hay 0 para publicar, 0 candidatos, 9 pendientes, 1 sin asignar (BME55600, Clinical medicine) y 0 ya presentes. B15 respalda las 30 horas de crédito. La ficha no atribuye la tabla ni sus filas a B15 ni especifica qué cursos admite la vía sin título.
- UC San Diego (`kb/A1/ucsd.md:9-38,44-54`). Una vía abierta con 3 condiciones. De 10 filas salen 16 cursos. Hay 0 para publicar, 0 candidatos, 14 pendientes, 0 sin asignar y 1 ya presente (BIOL-X403.40, `_chapters/physio.courses.md:99`). El restante, BIOL-X403.57, se excluye por Biochemistry (`a1.rules.md:45`). El código no figura en `_chapters/biochem.courses.md`. L57 respalda aranceles y F47 horas de clase. No hay fuente expresa de la tabla o sus filas ni destino de los créditos en un título. La conversión de 4.50 unidades trimestrales a 3 créditos semestrales quedó fuera de Routes por carecer de cita textual (línea 23).
- Verificación con `grep` de textos entre comillas, códigos, claves y URL. Se cotejaron 14 condiciones y 2 descripciones en las tres fichas, 25 citas en los fragmentos y 9 referencias únicas entre `bib/references.bib` y `references.add.bib` (7 nuevas, 2 reutilizadas). Los 33 códigos distintos de Courses, PENDING y UNASSIGNED, los 2 presentes y el excluido completan los 36 de las fichas.

## Effects
Quedan en `dev/SoT/deep-research/a1.queens/` los candidatos para el coordinador. En `_chapters/` están `routes.open.md`, `routes.graduate.md`, `routes.degrees.md`, `anatomy.courses.md`, `biology.courses.md`, `genetics.courses.md`, `histopath.courses.md`, `physio.courses.md`, `histopath.syllabus.md` y `physio.syllabus.md`. Junto a este estado están `references.add.bib`, `PENDING.md` y `UNASSIGNED.md`. Sin integración al libro ni mutaciones de Git.

## Blocker
none

## Next
none

## Status
DONE
