## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/a1.columbia/`, el volcado al libro de las fichas `kb/A1/columbia.md`, `kb/A1/uoc.md` y `kb/A1/ou.md`: sus vías para el capítulo `Routes` y sus cursos para las secciones `Courses` y `Syllabus` de los capítulos de materia. Es recopilación de datos ya investigados: no hay investigación nueva, ni descargas, ni prosa. El hijo no toca el libro; el coordinador une los lotes y los integra.

## Rulings
- Owner, 2026-12-25, textual, al resultado del primer lote y a la pregunta de quién compila el resto: "ok. que siga codex." El ejecutor de este lote es Codex, con el modelo y el esfuerzo de su configuración.
- Las reglas de este lote están en `dev/SoT/deep-research/a1.rules.md`. Se lee entero antes de escribir y obliga como este estado: reúne las reglas del owner con su fecha y la forma exacta de cada archivo.
- Fichas de este lote: `kb/A1/columbia.md` (nombra cursos también en un párrafo fuera de las tablas), `kb/A1/uoc.md` y `kb/A1/ou.md`.
- Sin red, sin descargas, sin mutaciones de Git, sin tocar archivos fuera de `dev/SoT/deep-research/a1.columbia/`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Candidatos de las tres fichas escritos y cotejados en a1.columbia. Los diff de textos literales, URL, claves y cursos cerraron sin diferencias. El recuento por ficha queda debajo.","id":"a1-dump-columbia"}
- Los recuentos son de cursos distintos, sin duplicar las apariciones en dos capítulos. Publicado significa que el curso figura en los fragmentos del lote fuera de Candidates. La integración queda a cargo del coordinador.
- Columbia (`kb/A1/columbia.md:9-49`). Tres vías y seis condiciones en Routes, una de OPEN, cuatro de CVN sin matrícula en carrera y una del M.S. Ocho filas de ingeniería con 14 cursos y un párrafo con cuatro cursos de OPEN. De los 18 hay 0 publicados, 17 candidatos, 0 pendientes, 1 sin asignar (NURS4110N, Microbiology) y 0 ya presentes. La ficha no confirma la oferta por CVN ni el destino del crédito de OPEN. NURS4105N y NURS4106N se incluyen en Anatomy y Physiology. BMEN E4001 aporta la única descripción de catálogo.
- UOC (`kb/A1/uoc.md:9-43,53`). Tres vías y cuatro condiciones, dos de Asignaturas libres, una del grado y una del máster. Doce filas con 18 títulos. Hay 0 publicados, 17 candidatos en 11 bullets sin códigos, 0 pendientes, 0 sin asignar y 1 ya presente (Bioquímica en `_chapters/biochem.courses.md:29-35`). La oferta como Asignaturas libres no se confirma por materia.
- The Open University (`kb/A1/ou.md:9-20,28-30,44-47`). Dos vías y cuatro condiciones, tres de módulos individuales y una de la fila que agrupa los dos BSc. Tres filas con cinco cursos. Hay 1 publicado (S296 en Biology y Genetics), 0 candidatos, 2 pendientes (S317 y S290 sin fuente identificada que los nombre), 2 sin asignar (SK190 y SK299 por la etiqueta conjunta) y 0 ya presentes. La ficha tampoco identifica fuente propia para los dos sin asignar. N24 no identifica el módulo en la cita de ingreso. La acreditación profesional de N30 no acredita el reconocimiento de créditos.
- Sin cita textual para imprimir en Routes quedan la admisión al programa OPEN, el idioma español o catalán de UOC, el ingreso abierto de los BSc de OU y los requisitos de admisión a las carreras consignados solo en las columnas de Routes.
- Cotejo con `grep` y `diff` de 14 condiciones, una descripción de catálogo y 41 títulos. Las 47 citas de los fragmentos resuelven a nueve claves con una sola entrada por clave y URL coincidentes con las fichas. Se reutiliza `UOC2026a` de `bib/references.bib:330-335`. Ninguna tabla, lista anidada ni apertura o cierre de panel en los fragmentos.

## Effects
Solo candidatos en `dev/SoT/deep-research/a1.columbia/`. En `_chapters/` quedan `routes.open.md`, `routes.graduate.md`, `routes.degrees.md`, `physio.syllabus.md` y los doce `.courses.md` de anatomy, bioinf, biology, biomat, biomech, biostat, genetics, histopath, instrum, physio, signals y transport. En la raíz del lote quedan `references.add.bib` (ocho entradas), `PENDING.md` (dos líneas) y `UNASSIGNED.md` (tres líneas). Sin integración, render ni mutación de Git.

## Blocker
none

## Next
none

## Status
DONE
