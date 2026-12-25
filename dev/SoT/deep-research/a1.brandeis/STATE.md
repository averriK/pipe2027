## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/a1.brandeis/`, el volcado al libro de las fichas `kb/A1/brandeis.md`, `kb/A1/uw.md`, `kb/A1/nyu.md` y `kb/A1/northeastern.md`: sus vías para el capítulo `Routes` y sus cursos para las secciones `Courses` y `Syllabus` de los capítulos de materia. Es recopilación de datos ya investigados: no hay investigación nueva, ni descargas, ni prosa. El hijo no toca el libro; el coordinador une los lotes y los integra.

## Rulings
- Owner, 2026-12-25, textual, al resultado del primer lote y a la pregunta de quién compila el resto: "ok. que siga codex." El ejecutor de este lote es Codex, con el modelo y el esfuerzo de su configuración.
- Las reglas de este lote están en `dev/SoT/deep-research/a1.rules.md`. Se lee entero antes de escribir y obliga como este estado: reúne las reglas del owner con su fecha y la forma exacta de cada archivo.
- Fichas de este lote: `kb/A1/brandeis.md`, `kb/A1/uw.md`, `kb/A1/nyu.md` y `kb/A1/northeastern.md`.
- Sin red, sin descargas, sin mutaciones de Git, sin tocar archivos fuera de `dev/SoT/deep-research/a1.brandeis/`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Volcado local de las cuatro fichas según dev/SoT/deep-research/a1.rules.md. grep cotejó las 25 citas literales de Routes con sus respectivas fichas. diff sin diferencias para los 32 códigos y títulos, las 20 claves frente a sus entradas únicas y los 18 pares de título y URL nuevos. Cero líneas de tabla, listas anidadas o bullets de contenido sin cita.","id":"a1-dump-brandeis"}
- `kb/A1/options.md:38-52` sitúa las vías en posgrado y títulos. Dos claves reutilizadas por URL en `bib/references.bib:722-734`, NYU2026a (F14) y Northeastern2026b (F21).
- `kb/A1/brandeis.md:9-36,44`. Take a Course, 2 condiciones. MS in Bioinformatics y MS in Applied Biotechnology and Enterprise, 4 condiciones en un bloque. 5 filas, 0 publicados y 12 candidatos por falta de confirmación de acceso individual, 14 apariciones. Faltan citas literales para el tope de dos cursos y los 30 créditos de cada maestría. F2 no enumera en la ficha los prerrequisitos ni los certificados.
- `kb/A1/uw.md:9-38,48-53`. Certificados en Basic Bioscience y Applied Biostatistics, 6 condiciones en un bloque. Master of Pharmaceutical Bioengineering, 2 condiciones. 2 filas, 2 publicados por la maestría y 0 candidatos. B46 excluye a candidatos internacionales del estatus GNM, F46 trata los documentos de visa y F44 admite solicitudes para Basic Bioscience. Faltan citas literales para los 39 créditos, el número de cursos de los certificados y el uso del crédito en Applied Biostatistics. Sin Syllabus para PHARBE 505 porque el texto de contenido está atribuido al certificado F44 y la ficha identifica B48 por separado como catálogo.
- `kb/A1/nyu.md:9-33,38-39`. Visiting or non-degree registration, 4 condiciones. MS in Bioinformatics, 2 condiciones. 5 filas, 9 publicados por la maestría y 0 candidatos, 10 apariciones.
- `kb/A1/northeastern.md:9-32,40`. Special student (nondegree), 2 condiciones. MS in Bioinformatics (Online), 3 condiciones. 4 filas, 9 publicados por la maestría y 0 candidatos. Las fichas de NYU y Northeastern no confirman la inscripción individual desde el exterior.
- En cada ficha, 0 pendientes, 0 sin asignar y 0 descontados como ya presentes en Courses. Los planes de maestría en `_chapters/bio.informatics.md:82-116` son otro destino. De 16 filas salen 20 cursos publicados en los fragmentos y 12 candidatos. Las 35 apariciones incluyen RBIF 102 y RABE 105 en Biology y Genetics, y BI-GY 7683 en Biology y Biotechnology, por las etiquetas dobles de las fichas.

## Effects
- Candidatos en esta carpeta para el coordinador. `_chapters/routes.graduate.md` contiene 14 condiciones y `_chapters/routes.degrees.md` contiene 11. Cursos en `_chapters/biology.courses.md`, `_chapters/genetics.courses.md`, `_chapters/histopath.courses.md`, `_chapters/biostat.courses.md`, `_chapters/bioinf.courses.md`, `_chapters/sysbio.courses.md` y `_chapters/biotech.courses.md`. Bibliografía en `references.add.bib`. Sin integración en el libro. La carpeta del hijo queda para el join del coordinador.

## Blocker
none

## Next
none

## Status
DONE
