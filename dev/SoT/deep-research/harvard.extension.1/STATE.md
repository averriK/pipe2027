## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/harvard.extension.1/`, la ficha, el programa y los libros de ocho cursos de la vía "Harvard Extension School course registration", leídos en las páginas públicas de Harvard, con las copias de lo leído en `evidence/harvard.extension/`. Es el primer lote medido del paso 2. El hijo no toca el libro: el coordinador integra los candidatos y comprueba el render.

## Rulings
- Owner, 2026-12-26, textual, al coordinador: "listo, compactad. chequea tu contexto yavanza coordinado con la otra sesion de pipe". Antes, el 2026-12-25: "Si usás subagentes, nunca Fable: Codex con `codex exec`, o Claude Opus 5.6 con esfuerzo máximo." El ejecutor de este lote es un subagente de Claude, modelo `opus`, esfuerzo `max`.
- Las reglas de este lote están en `dev/SoT/deep-research/route.rules.md` y obligan como este estado.
- Ficha de la vía: `kb/A1/harvard.md`. Etiqueta de pestaña: `Harvard`. Nombre de la vía en el libro: `Harvard Extension School course registration`, en `_chapters/routes.open.md`.
- Cursos del lote, con el capítulo donde ya están: BIOS E-1ax, BIOS E-1bx, BIOS E-1axl, BIOS E-1bxl, BIOS E-16 y BIOS E-12 en `biology`; BIOS E-10 en `biochem`; BIOS E-14 en `genetics`.
- Períodos: oferta del año académico 2026-27, cada dato con su período.

## Evidence and no-repeat
- Las tres tandas corrieron el 2026-12-26 entre 13:16Z y 13:27Z; no se baja nada más en este lote. `evidence/harvard.extension/index.tsv` tiene 34 líneas (la del coordinador y 33 de este lote); `raw/` 34 archivos; `text/` 33 (el código de la página de programa no se pasó a texto). `urls.tsv` lista las 34 URL con curso y clase de página.
- Ningún host rechazó. `harvard.simplesyllabus.com` devolvió a las ocho páginas de programa el mismo HTML de 18227 bytes sin texto; su código (`raw/simplesyllabus.main.4209ab0ee5a28957.js`) arma `/api/syllabus/<período>/<sigla>/<número>/<sección>` y las ocho direcciones respondieron 500 con cuerpo vacío. El programa vigente se sirve por `/api2/doc-full-page-get` con `entity_id` y `term_id`, que piden una consulta previa: sería una cuarta tanda.
- Los enlaces de programa de las secciones a distancia de E-1axl (sección 2), E-1bxl (sección 2) y E-10 (sección 2 y Spring Term 2027) aparecieron en la tercera tanda y no se pidieron.
- Las páginas `...-lab-2`, `introduction-to-biochemistry-3` e `introduction-to-biochemistry-4` se ubicaron por el sufijo `-N` de las demás páginas, no por la búsqueda; respondieron 200 e imprimen su propio CRN y sección.
- Recuento por curso (sección a distancia, período, página, clases recuperadas, libros):
  - BIOS E-1ax: sección 2, CRN 17005, Fall Term 2026, Online Synchronous, Credits: 3, Undergraduate, `Harvard2026w`; Description y Meetings; 0 libros.
  - BIOS E-1bx: sección 2, CRN 26632, Spring Term 2027, Online Synchronous, Credits: 3, Undergraduate, `Harvard2026y`; Description, Prerequisites y Meetings; 0 libros.
  - BIOS E-1axl: sección 2, CRN 17008, Fall Term 2026, Online Synchronous, Credits: 1, Undergraduate, `Harvard2026x`; Description, Prerequisites, Meetings, Sections and laboratories; 0 libros.
  - BIOS E-1bxl: sección 2, CRN 26634, Spring Term 2027, Online Synchronous, Credits: 1, Undergraduate, `Harvard2026z`; Description, Prerequisites, Meetings, Sections and laboratories; 0 libros.
  - BIOS E-16: sección 1, CRN 17421, "Aug 31 to Dec 19" (la página no imprime el nombre del período), Online Synchronous, Credits: 4, Graduate, Noncredit, Undergraduate, `Harvard2026aa`; Description, Prerequisites, Meetings; 0 libros.
  - BIOS E-12: sección 1, CRN 22965, Spring Term 2027, Online Asynchronous or Online Synchronous, Credits: 4, Graduate, Noncredit, Undergraduate, `Harvard2026ab`; Description, Prerequisites, Meetings, Sections and laboratories; 0 libros.
  - BIOS E-14: sección 1, CRN 26516, Spring Term 2027, Online Synchronous, Credits: 4, Graduate, Noncredit, Undergraduate, `Harvard2026ac`; Description, Prerequisites, Meetings, Sections and laboratories; 0 libros.
  - BIOS E-10: sección 2, CRN 17321, "Aug 31 to Dec 19", Online Synchronous, `Harvard2026ad`, y sección 1, CRN 26917, Spring Term 2027, Online Asynchronous or Online Synchronous, `Harvard2026ae`; Credits: 4, Graduate, Noncredit, Undergraduate; Description, Prerequisites, Meetings, Sections and laboratories; 0 libros.
- Comprobación del 2026-12-26: 41 cotejos de cita con `grep -F` en la copia de cada clave citada, sin fallas; los elementos de cada bullet de cursos están en su copia; cada clave citada tiene una sola entrada entre `bib/references.bib` y `references.add.bib`; ninguna URL nueva está en `bib/references.bib`; cada `title` es el `<title>` de su página; sin líneas de tabla, bullets anidados, bullets sin clave final ni caracteres fuera de ASCII en los candidatos. Puerta de entidades de `writing`: 0 siglas y 0 números sin fuente; un nombre sin fuente, el rótulo de clase `Description` que fija `route.rules.md`; las marcas de registro caen dentro de citas textuales. `audit.py deliver` no se corrió.
- NEXT-CLOSED {"evidence":"superseded on 2026-12-26: continuity read, rules and route sheet read, urls.tsv built, three batches downloaded and indexed in evidence/harvard.extension/index.tsv; the remaining steps moved to harvard-extension-lot-1-candidates","id":"harvard-extension-lot-1"}
- NEXT-CLOSED {"evidence":"completed on 2026-12-26: seven candidates in _chapters/, references.add.bib with Harvard2026w to Harvard2026ae and PENDING.md with 21 lines written in this folder; the checks listed above passed; maintenance brought (unchanged) and read before DONE","id":"harvard-extension-lot-1-candidates"}
- Llamadas a herramientas del lote: 52 de 70, con la validación de este estado y la entrega.

## Effects
- `evidence/harvard.extension/raw/` y `text/`: 13 páginas de `coursebrowser`, 8 páginas de programa, el código de la página de programa y 8 respuestas vacías de la dirección de datos, cada una con su línea en `index.tsv`.
- En esta carpeta: `urls.tsv`; `_chapters/biology.courses.md`, `_chapters/biology.syllabus.md`, `_chapters/biochem.courses.md`, `_chapters/biochem.syllabus.md`, `_chapters/genetics.courses.md`, `_chapters/genetics.syllabus.md`, `_chapters/routes.open.md`; `references.add.bib`; `PENDING.md`. Sin archivos de bibliography: ninguna página leída imprime libros.

## Blocker
none

## Next
none

## Status
DONE
