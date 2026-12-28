# Libros de las copias sin bibliografía

Segunda mitad de la tarea 2 de `dev/handoff/HANDOFF-BOOKS-20261228.md`, sin web. Lo produce `missing.py`, que solo lee (corrida del 2026-12-28, exit 0). Lo leído a mano está en `read.tsv` (ruta, renglón, veredicto, texto). La salida es `missing.tsv`: 71 filas, todas de copias.

## Bloques viejos

Los 64 bloques de bibliografía del commit `da85820` tienen 365 ítems.

- 155 están en la bibliografía de hoy de su materia: el mismo ISBN o el mismo texto sin comillas ni espacios.
- 38 son avisos que toma la constante `NOTICE` de `recut/cut.py` o de `recut/books.py`, todos de la librería de Oregon State. Son 20 "See Canvas And/Or Instructor For Course Materials - No Cost", 11 "ECAMPUS - …", 2 "Open Education Resource - No Cost…", 2 de la app Complete Anatomy, 1 de materiales de laboratorio, 1 "No Course Materials Required" y 1 "FREE EBOOK OPTION AVAIL VIA PUBLISHER'S WEBSITE…". Ninguno es un libro. El relevo decía 34.
- 159 están bajo el rótulo "Resources" de UOC.
- 13 faltan por esa prueba, y ninguno está en la bibliografía de otra materia. Leídos uno por uno:
  - 9 son el aviso de UCSD "All course materials are included unless otherwise stated." (anatomy 2, bioinf 1, biology 3, biostat 1, genetics 1, orgchem 1).
  - 4 son libros que la bibliografía de su materia tiene con otro texto y la misma cita. Tortora está en `anatomy.bibliography.UF.md` renglones 5 y 11 (hoy `anatomy`, renglones 5 y 6) y en `histopath.bibliography.UF.md` renglón 5 (hoy `histopath`, renglón 2). Van Belle está en `biostat.bibliography.UW.md` renglón 48 (hoy `biostat`, renglón 25, que cita `@UW2026n`).

Ningún ítem de los bloques entra a `missing.tsv`.

## Copias guardadas

Un libro es cada ISBN de un renglón que imprime esa palabra, más los libros leídos a mano en los pasajes que siguen a `textbook`, `required text`, `required reading`, `reading list` o `bibliograf`.

- Dos números del mismo libro en un renglón (el de 10 y el de 13 dígitos, o los de dos ediciones) cuentan como un libro.
- Un libro está en una bibliografía cuando alguna imprime uno de sus ISBN o cuando uno de los dos textos contiene al otro. Los ISBN se comparan en 13 dígitos: uno de 10 toma el prefijo 978 y su dígito de control.
- Un libro repetido en la misma página cuenta una vez.

Por vía: textos mirados; libros; libros sin bibliografía.

- `oregon.ecampus`: 106; 27; 0. Además hay 23 avisos de la librería con ISBN, ninguno un libro.
- `ucla.extension`: 72; 45; 7.
- `berkeley.extension`: 28; 26; 11.
- `ucsd.extended`: 15; 7; 0.
- `purdue.online`: 21; 11; 0.
- `uf.edge`: 26; 1; 0.
- `uoc.libres`: 46; 12; 7. Los 7 son de un pasaje sin ISBN de Aprendizaje computacional.
- `utaustin.nondegree`: 20; 4; 0. Los 4 de `section-22320.txt` están en `biostat` con otro texto (con el año) y la cita `UTAustin2026r`, cuya dirección es `PSY317L22320.pdf`.
- `edinburgh.ppd`: 22; 4; 0.
- `jhu.ep`: 90; 0; 0.
- `uf.mso`: 22; 3; 0.
- `harvard.extension.cs`: 101; 0; 0.
- `uw.certificates`: 32; 4; 0.
- Registro `evidence/sources/2026-12-26/`: 573 copias.
  - 274 no se leyeron aparte porque su dirección está en una de esas vías.
  - 10 no tienen texto legible.
  - De las 289 leídas salen 51 libros; 46 no están en una bibliografía, todos de 11 guías de UAB.

## Por materia

Filas con materia, todas con vínculo `sure`:

- `ai`: 7, de UOC, Aprendizaje computacional (`UOC2026ad`).
- `biology`: 4, de Berkeley: MCELLBIX110 (2), MCELLBIX116 y MCELLBIX121.
- `security`: 2, de UCLA, COMSCIX4203.
- `anatomy`: 1, de Berkeley, INTEGBIX104.
- `biochem`: 1, de Berkeley, MCELLBIX115A.
- `data`: 1, de UCLA, COMSCIX4501.
- `databases`: 1, de UCLA, COMSCIX4503.
- `programming`: 1, de UCLA, COMSCIX41885A.

Las otras 53 filas no tienen materia.

## Vínculos

Ningún vínculo es `doubtful`. Son `unknown` 53 filas:

- 46 son de las 11 guías de UAB (`UAB2026g`, `l`, `r`, `y`, `z`, `ao`, `ar`, `av`, `ba`, `bg`, `bk`). Ninguna es la página de un curso de `courses.tsv` ni está en los bloques viejos; esas claves se citan en `_chapters/technology.programs.UAB.md`.
- 7 son de páginas cuya dirección no está en ningún `.bib`: 5 de Berkeley (`course.40428`, `40429`, `41335`, `41580`, `41622`) y 2 de UCLA (`machine-learning-system-design-com-sci-x-45043`, `python-programming-i-com-sci-x-418104b`).

## Lo que no se miró

- 61 de las 63 guías de UAB del registro tienen una sección "Bibliografía" de 1506 renglones no vacíos hasta el encabezado "Software". Entraron sus renglones con ISBN. El resto, sin ISBN, pide leer cada lista a mano y no entra en los topes.
- 10 copias del registro no tienen texto legible:
  - `Brandeis2026a` (403).
  - `Brandeis2026b`, `c` y `d` (el host rechazó un pedido anterior).
  - `UTHealth2026a` a `d` (202).
  - `UIUC2026g` (JSON).
  - `UNQ2026b` (PDF sin texto).
- Fuera de los renglones con ISBN y de los pasajes que siguen a esas cinco palabras no se buscaron libros.
- Los 751 pasajes se agruparon por texto igual, con los dígitos y los códigos de curso enmascarados, y se leyó uno de cada grupo.
  - Fuera de UAB, los que imprimen libros sin ISBN son los de Edinburgh, UOC, UT Austin, UW y UF MSO.
  - Dos pasajes de Harvard nombran libros de los profesores en su biografía, no del curso: "Processing of Remotely-Sensed Images: An Introduction, Fifth Edition (2022)" en `coursebrowser.remote-sensing-data-and-applications.txt` renglón 71, y un libro de 2005 sin título en `coursebrowser.data-structures-and-algorithms.txt` renglón 39.
- El texto de una fila es su renglón y, cuando el título está arriba, hasta tres renglones de encima. En `UAB2026bg`, renglón 876, eso suma "Autoantibodies, Third Edition…", otro libro de la lista, sin ISBN.
- En las copias HTML del registro, el renglón es el del texto que extrae `readPage` de `checks/lines.py`, no el del archivo HTML.
