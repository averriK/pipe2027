## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/a1.utexas/`, el volcado al libro de las fichas `kb/A1/utexas.md`, `kb/A1/asu.md` y `kb/A1/penn.md`: sus vías para el capítulo `Routes` y sus cursos para las secciones `Courses` y `Syllabus` de los capítulos de materia. Es recopilación de datos ya investigados: no hay investigación nueva, ni descargas, ni prosa. El hijo no toca el libro; el coordinador une los lotes y los integra.

## Rulings
- Owner, 2026-12-25, textual, al resultado del primer lote y a la pregunta de quién compila el resto: "ok. que siga codex." El ejecutor de este lote es Codex, con el modelo y el esfuerzo de su configuración.
- Las reglas de este lote están en `dev/SoT/deep-research/a1.rules.md`. Se lee entero antes de escribir y obliga como este estado: reúne las reglas del owner con su fecha y la forma exacta de cada archivo.
- Fichas de este lote: `kb/A1/utexas.md` (reúne más de una institución), `kb/A1/asu.md` y `kb/A1/penn.md`.
- Sin red, sin descargas, sin mutaciones de Git, sin tocar archivos fuera de `dev/SoT/deep-research/a1.utexas/`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Candidatos de las tres fichas en a1.utexas. El cotejo local con grep y diff contra kb/A1/utexas.md, asu.md y penn.md dio 23 citas textuales íntegras (21 condiciones y dos descripciones), 17 cursos distintos por código y título y 23 pares de título y URL coincidentes. Las 23 claves citadas tienen una sola entrada cada una entre bib/references.bib y references.add.bib. Sin líneas de tabla ni listas anidadas.","id":"a1-dump-utexas"}
- `kb/A1/utexas.md:9-13,21-37,43-54,62-63,69-72`. 5 vías, 16 condiciones (UT Austin Extension 6, Ingeniería 3, másteres de informática y datos 1, UTHealth Houston 5, UT Arlington 1). De 12 filas, 11 dan 15 cursos en Courses (4, 6 y 5 por institución respectivamente). 0 candidatos, 0 pendientes, 0 sin asignar y 0 ya presentes. La fila 44 descarta ME 389M para Biomaterials. No es una oferta de esa materia. La ficha identifica los dos cursos de Ingeniería por esa vía, sin confirmar en qué semestre se abren (línea 82). BIOL 5366 abarca plantas y animales (línea 52).
- `kb/A1/asu.md:9-10,16-18,24`. 2 vías y 1 condición en ASU Online. Universal Learner Courses lleva la fuente del curso sin condición. L100 solo cita el pago. 1 fila, 0 publicados, 1 candidato (BIO 160, un solo curso en Anatomy y Physiology), 0 sin asignar y 0 ya presentes. Aparte hay 3 pendientes en Evidence por presencialidad en Tempe (CHM 237, CHM 238 y BCH 467). La ficha no atribuye esos laboratorios a ninguna de las dos vías.
- `kb/A1/penn.md:9,17-21,27-28`. 1 vía, 4 condiciones. 2 filas, 0 publicados, 1 candidato (PHYL 1200), 0 pendientes, 0 sin asignar y 0 ya presentes. La segunda fila, PHYL 2200, se excluye por `a1.rules.md:45`. El cotejo con `grep` de `_chapters/biochem.courses.md` no encontró ese código ni título. L119 trata de la concentración de Physical and Life Sciences.
- `kb/A1/options.md:23-24,37,44,53` y `kb/A1/utexas.md:9-13` fijan las secciones y el uso del crédito. ASU y Penn no indican el destino del crédito. No se imprimieron como condiciones sin cita textual el primer título de UTHealth, la formación en biología de UT Arlington, la admisión a los másteres ni el acceso sin admisión a una carrera de Universal Learner Courses. No se afirmó equivalencia ni disponibilidad por período. `grep` de `_chapters/physio.courses.md` no encontró BIO 160 ni BIOL 5366.

## Effects
- Dentro de `dev/SoT/deep-research/a1.utexas/` quedan para el coordinador `_chapters/routes.open.md`, `_chapters/routes.graduate.md`, `_chapters/routes.degrees.md`, los nueve `_chapters/*.courses.md` (anatomy, bioinf, biology, biostat, histopath, physio, signals, sysbio, transport), `_chapters/bioinf.syllabus.md`, `_chapters/histopath.syllabus.md`, `references.add.bib` y `PENDING.md`. 8 vías, 21 condiciones, 15 cursos y 2 candidatos distintos en 18 bullets. No hay filas para UNASSIGNED.md. Sin integración al libro ni mutación de Git.

## Blocker
none

## Next
none

## Status
DONE
