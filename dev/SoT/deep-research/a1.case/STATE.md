## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/a1.case/`, el volcado al libro de las fichas `kb/A1/case.md`, `kb/A1/berkeley.md`, `kb/A1/edinburgh.md` y `kb/A1/usc.md`: sus vías para el capítulo `Routes` y sus cursos para las secciones `Courses` y `Syllabus` de los capítulos de materia. Es recopilación de datos ya investigados: no hay investigación nueva, ni descargas, ni prosa. El hijo no toca el libro; el coordinador une los lotes y los integra.

## Rulings
- Owner, 2026-12-25, textual, al resultado del primer lote y a la pregunta de quién compila el resto: "ok. que siga codex." El ejecutor de este lote es Codex, con el modelo y el esfuerzo de su configuración.
- Las reglas de este lote están en `dev/SoT/deep-research/a1.rules.md`. Se lee entero antes de escribir y obliga como este estado: reúne las reglas del owner con su fecha y la forma exacta de cada archivo.
- Fichas de este lote: `kb/A1/case.md`, `kb/A1/berkeley.md`, `kb/A1/edinburgh.md` y `kb/A1/usc.md`.
- Sin red, sin descargas, sin mutaciones de Git, sin tocar archivos fuera de `dev/SoT/deep-research/a1.case/`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Candidatos cotejados contra las cuatro fichas y a1.rules.md. grep y comm confirmaron las 21 transcripciones. diff confirmó los códigos incluidos, los pares título y URL y una sola entrada por cada una de las 14 claves citadas entre ambas bibliografías. grep no encontró tablas, listas anidadas ni bullets sin cita en los fragmentos.","id":"a1-dump-case"}

- Case Western (`kb/A1/case.md:9-41`). MS in Biomedical Engineering (Online), 1 vía y 5 condiciones. De 6 filas, 7 cursos en el borrador, 0 candidatos y 0 pendientes. EBME 451 figura en Biology y Physiology, con su descripción en ambos. EBME 432 figura en Physiology y Transport por su etiqueta doble. Cada código cuenta una vez.
- Berkeley (`kb/A1/berkeley.md:9-44`). Extension X y XB, 2 vías y 5 condiciones. De 8 filas y 4 cursos en el párrafo, 0 cursos directos, 1 candidato (INTEGBI X104, destino del crédito sin confirmar), 12 pendientes, incluidos 4 presenciales, y 1 excluido. MCELLBI X115A se excluye por Biochemistry (`dev/SoT/deep-research/a1.rules.md:45`). No figura en `_chapters/biochem.courses.md`.
- Edinburgh (`kb/A1/edinburgh.md:9-42,52-56`). Postgraduate Professional Development y máster en Data Science for Health and Social Care, 2 vías y 4 condiciones. De 5 filas y 4 cursos en el párrafo, 0 cursos directos, 1 candidato (BIME11111, inscripción por esta vía sin confirmar) y 10 pendientes, incluidos los 4 sin oferta en 2026/27. N4 no identifica los cursos por nombre en la ficha.
- USC (`kb/A1/usc.md:9-32`). MS in Biomedical Engineering through DEN@Viterbi, 1 vía y 4 condiciones. De 3 filas, 6 cursos en el borrador, 0 candidatos y 0 pendientes. Prefijo SouthernCalifornia porque USC2026a y USC2026b corresponden a Santiago de Compostela (`bib/references.bib:666-671,820-825`).
- Total de 22 filas y 8 cursos fuera de tabla, 38 cursos distintos. En las cuatro fichas, 0 sin asignar y 0 ya presentes. El cotejo de los códigos de fisiología con `grep` en `_chapters/physio.courses.md` no dio coincidencias.
- Sin cita textual en Routes quedaron las indicaciones de admisión a carrera de las tablas Routes, la evaluación por trabajos y el cierre de Anatomical Sciences en Edinburgh, el momento de la aprobación y la restricción de Limited Status en USC. La cita B9 sí documenta que hace falta aprobación para cursar desde fuera de Estados Unidos.

## Effects
En `dev/SoT/deep-research/a1.case/` quedaron `references.add.bib` (14 entradas), `PENDING.md` (22 líneas) y 15 fragmentos en `_chapters/`. Routes tiene `routes.open.md`, `routes.graduate.md` y `routes.degrees.md` (6 vías, 18 condiciones). Courses tiene `anatomy`, `biology`, `biomat`, `biostat`, `histopath`, `instrum`, `physio`, `signals` y `transport` con sufijo `.courses.md` (13 cursos y 2 candidatos, 17 menciones). Syllabus tiene `biology`, `histopath` y `physio` con sufijo `.syllabus.md` (3 menciones). El coordinador conserva la integración del libro.

## Blocker
none

## Next
none

## Status
DONE
