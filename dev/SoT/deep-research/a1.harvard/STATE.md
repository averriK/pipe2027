## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/a1.harvard/`, el volcado al libro de los cursos de las fichas `kb/A1/harvard.md` y `kb/A1/ucla.md`, para las secciones `Courses` y `Syllabus` de los capítulos de materia. Es recopilación de datos ya investigados: no hay investigación nueva, ni descargas, ni prosa. El hijo no toca el libro; el coordinador une los lotes y los integra.

## Rulings
- Owner, 2026-12-25, textual, al resultado del primer lote y a la pregunta de quién compila el resto: "ok. que siga codex." El ejecutor de este lote es Codex, con el modelo y el esfuerzo de su configuración.
- Las reglas de este lote están en `dev/SoT/deep-research/a1.rules.md`. Se lee entero antes de escribir y obliga como este estado: reúne las reglas del owner con su fecha y la forma exacta de cada archivo.
- Fichas de este lote: `kb/A1/harvard.md` y `kb/A1/ucla.md`. Sus vías ya están volcadas en `_chapters/routes.open.md`, `_chapters/routes.graduate.md` y `_chapters/routes.degrees.md`: este lote no escribe fragmentos de `Routes` y usa en `Courses` los nombres de vía que ya están ahí (se listan con `grep '^\*\*' _chapters/routes.*.md`).
- Sin red, sin descargas, sin mutaciones de Git, sin tocar archivos fuera de `dev/SoT/deep-research/a1.harvard/`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Fragmentos y pendientes escritos. diff sin diferencias para códigos en alcance, nombres de vías, cinco citas textuales y tres URL. grep confirma una entrada por clave, cero bullets del libro sin cita, cero tablas y cero bullets anidados.","id":"a1-dump-harvard"}
- `kb/A1/harvard.md:47-78,122` (S24), `kb/A1/ucla.md:9-10,20-22,28-37,47-50` (L35 y L54) y `kb/A1/options.md:11,13`. Nombres de vía de `_chapters/routes.open.md:5,28,35`. Biochemistry queda fuera por `dev/SoT/deep-research/a1.rules.md:45`.
- Harvard (`kb/A1/harvard.md:51-68`): 0 vías y 0 condiciones nuevas de Routes. 18 filas leídas, 6 sin cursos, 12 con 23 códigos, incluido BIOS E-10 ya en `_chapters/biochem.courses.md:7`. Fuera de Biochemistry, 22 códigos y 24 destinos de capítulo. 21 entradas para publicar (20 códigos distintos), 0 candidatos, 1 pendiente (BIOS E-207 solo presencial), 0 sin asignar, 2 entradas ya presentes en `_chapters/physio.courses.md:5,15` (BIOS E-65C y BIOS E-163). BIOS E-65c entra solo en Anatomy, BIOS E-65d en Anatomy y Physiology. Para los cuatro códigos de la fila 51 la ficha no da títulos. Las 5 descripciones de las líneas 74-78 van una vez cada una.
- UCLA (`kb/A1/ucla.md:28-37`): 0 vías y 0 condiciones nuevas de Routes. 10 filas leídas, 14 códigos, incluido CHEM XL 153A excluido por Biochemistry, sin contarlo como publicado. De los 13 restantes, 0 publicados, 1 candidato (PATH X 406, la ficha no indica uso del crédito para un título), 11 pendientes sin fuente propia, 0 sin asignar, 1 ya presente (PHYSCI XL 3 en `_chapters/physio.courses.md:115`). Sin descripciones transcritas.
- `bib/references.bib:218-223,1177-1182` da UCLA2026b (L35) y Harvard2026t (S24). `references.add.bib:1-6` añade UCLA2026e (L54). Las 28 menciones de clave corresponden a 22 entradas de Courses y 5 de Syllabus.

## Effects
Candidatos en `dev/SoT/deep-research/a1.harvard/` para el coordinador. En `_chapters/`, los diez archivos `*.courses.md` de anatomy, bioinf, biology, biostat, biotech, genetics, histopath, orgchem, physio y sysbio, y los cinco `*.syllabus.md` de anatomy, bioinf, biology, biostat y genetics. Además `references.add.bib` y `PENDING.md` (12 líneas). Sin `UNASSIGNED.md`. El hijo conserva su carpeta para join y no integra al libro.

## Blocker
none

## Next
none

## Status
DONE
