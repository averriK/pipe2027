## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/a1.oregon/`, el volcado al libro de las fichas `kb/A1/oregonstate.md`, `kb/A1/umd.md` y `kb/A1/uf.md`: sus vías para el capítulo `Routes` y sus cursos para las secciones `Courses` y `Syllabus` de los capítulos de materia. Es recopilación de datos ya investigados: no hay investigación nueva, ni descargas, ni prosa. El hijo no toca el libro; el coordinador une los lotes y los integra.

## Rulings
- Owner, 2026-12-25, textual, al resultado del primer lote y a la pregunta de quién compila el resto: "ok. que siga codex." El ejecutor de este lote es Codex, con el modelo y el esfuerzo de su configuración.
- Las reglas de este lote están en `dev/SoT/deep-research/a1.rules.md`. Se lee entero antes de escribir y obliga como este estado: reúne las reglas del owner con su fecha y la forma exacta de cada archivo.
- Fichas de este lote: `kb/A1/oregonstate.md`, `kb/A1/umd.md` y `kb/A1/uf.md`.
- Sin red, sin descargas, sin mutaciones de Git, sin tocar archivos fuera de `dev/SoT/deep-research/a1.oregon/`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Cotejo con grep y diff contra las tres fichas y las dos bibliografías. Las 11 citas de Routes están completas, las 13 claves tienen una sola entrada cada una con la URL de su fuente (9 nuevas y 4 reutilizadas) y los fragmentos no tienen tablas ni listas anidadas. De 26 códigos, 21 figuran en los archivos de cursos y listas, 3 ya estaban en el libro y 2 de Bioquímica están excluidos.","id":"a1-dump-oregon"}
- Oregon State (`kb/A1/oregonstate.md:9–32,44–47`). Una vía de Ecampus, 3 condiciones de solicitud, crédito y laboratorio. 7 filas, 9 cursos. 0 publicados, 0 candidatos, 7 pendientes de fuente por curso o tabla, 0 sin asignar y 0 ya presentes. Otros 2, BB 450 y BB 451, excluidos por `../a1.rules.md:45` aunque no figuran en `_chapters/biochem.courses.md:1–37`. Se suma fuera de tabla CH 337, pendiente por presencialidad, para 8 pendientes en total. L80 respalda la atribución al profesorado y L81 identifica el laboratorio. La ficha no atribuye la tabla a L80 ni CH 331 a L81. La restricción de BHS 329 no tiene cita textual.
- Maryland (`kb/A1/umd.md:9–34,44–48`). Una vía de M.Eng. con 3 condiciones de admisión, examen y modalidad. 6 filas, 6 cursos. 5 publicados en los fragmentos con B64 y B65, 0 candidatos, 0 pendientes, 1 sin asignar (BIOE651, Mathematics), 0 ya presentes. El tamaño de la maestría no se tomó como tope. La admisión a la carrera y la modalidad en vivo o grabada carecen de cita textual específica.
- Florida (`kb/A1/uf.md:9–35,45–50`). 4 vías y 5 condiciones. BCH 4024 y solicitud semestral en open, UF Medical Sciences Online y UF EDGE en graduate. UF EDGE se ubicó por su nivel, sin afirmar que exige un primer título. 5 filas, 10 cursos. 0 publicados, 6 candidatos GMS (certificado, L114, sin destino del crédito por la vía non-degree), 1 pendiente (BME 5580, falta la fuente del horario), 0 sin asignar, 3 ya presentes (BCH 4024 en `_chapters/biochem.courses.md:27`, GMS 6440 y GMS 6474 en `_chapters/physio.courses.md:55,77`). Sin cita textual del primer título de Medical Sciences ni de los exámenes supervisados de EDGE.

## Effects
- En `dev/SoT/deep-research/a1.oregon/` quedan para el coordinador `_chapters/routes.open.md`, `_chapters/routes.graduate.md`, `_chapters/routes.degrees.md`, `_chapters/anatomy.courses.md`, `_chapters/histopath.courses.md`, `_chapters/physio.courses.md`, `_chapters/signals.courses.md`, `_chapters/instrum.courses.md`, `_chapters/bioinf.courses.md`, `_chapters/biotech.courses.md`, `references.add.bib`, `PENDING.md` y `UNASSIGNED.md`. Ninguna ficha transcribe descripciones de catálogo para Syllabus. Sin integración al libro ni mutaciones de Git.

## Blocker
none

## Next
none

## Status
DONE
