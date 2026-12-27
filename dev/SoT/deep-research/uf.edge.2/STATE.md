## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/uf.edge.2/`, la ficha, el programa y los libros de EMA 6136, EML 6934 y EEE 6512 de la University of Florida por la vía "Single courses of UF EDGE" (lugar 28 de `dev/SoT/deep-research/QUEUE.md`), desde las copias que el lote `uf.edge.1` ya guardó en `evidence/uf.edge/`, sin pedir nada a la red. El hijo no toca el libro: el coordinador integra los candidatos y comprueba el render.

## Rulings
- Owner, 2026-12-27, textual, al coordinador (sesión `pipe2027-b6`, rama BIO): "lanza los subagtentes codex astra". El ejecutor de este lote es Codex (`codex exec`, con el modelo y el esfuerzo de su configuración).
- Las reglas de este lote están en `dev/SoT/deep-research/route.rules.md`, entero y con su sección final "Reglas de forma del 2026-12-27", y obligan como este estado: se leen antes de la primera acción. Donde este estado dice otra cosa, vale este estado.
- Este lote no hace ningún pedido a la red: el horario de UF EDGE, las fichas del catálogo y el programa de EML 6934 ya están copiados en `evidence/uf.edge/` (`index.tsv`, `raw/` y `text/`). Qué copia imprime cada dato lo dicen el recuento de `dev/SoT/deep-research/uf.edge.1/STATE.md` y `dev/SoT/deep-research/uf.edge.1/PENDING.md`, que se leen como localizadores: un hecho es lo que imprime la copia. Si un dato no está en ninguna copia, va a `PENDING.md`.
- Clave de la universidad en `params.yml`: `UF`. Capítulo de cada curso, elegido por el coordinador por su título: EMA 6136 Diffusion, Kinetics, and Transport Phenomena y EML 6934 Energy Transport at the Nanoscale en `transport`; EEE 6512 Image Processing and Computer Vision en `signals`. EEL 6825 no entra. Nombre de la vía en el libro, que los candidatos repiten tal cual: `**Single courses of UF EDGE**`. Claves de cita: `grep` en `bib/UF.bib`; el horario de UF EDGE es `UF2026ab` y sus preguntas `UF2026ac`; una copia sin clave lleva una entrada nueva en `references.add.bib`, con la URL y la fecha de su línea en `evidence/uf.edge/index.tsv`.
- Candidatos: `_chapters/transport.courses.UF.md`, `_chapters/transport.syllabus.UF.md`, `_chapters/signals.courses.UF.md`, `_chapters/signals.syllabus.UF.md` y, si una copia imprime libros, `_chapters/transport.bibliography.UF.md` o `_chapters/signals.bibliography.UF.md`. Los bullets van con la misma forma que los del lote `uf.edge.1` (`dev/SoT/deep-research/uf.edge.1/_chapters/instrum.courses.UF.md`): bajo `**Candidates**` si el horario no imprime un término vigente para el curso.
- El programa de EML 6934 es de un período pasado: sus datos van en el bloque de programa bajo una línea con ese período tal como lo imprime el programa y nada más, después de los datos de la ficha vigente del catálogo, que van sin línea de período; sus libros, bajo la misma línea de período en el bloque de libros.
- Las condiciones de la vía ya están en `_chapters/routes.graduate.UF.md` y no se repiten bajo cada curso ni en un candidato de `routes`.
- Límites: 40 llamadas a herramientas; sin mutaciones de Git; no se le pregunta nada al owner. Otras sesiones trabajan en esta copia: no se escribe nada fuera de `dev/SoT/deep-research/uf.edge.2/`; `evidence/uf.edge/` solo se lee.
- Comprobación antes de cerrar: `python3 -I -B checks/lot.py . dev/SoT/deep-research/uf.edge.2 evidence/uf.edge` tiene que terminar con `'failures': 0`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"2026-12-27. Cinco candidatos en uf.edge.2. python3 -I -B checks/lot.py . dev/SoT/deep-research/uf.edge.2 evidence/uf.edge dio 28 citas, 17 elementos y 0 fallas. La integración y el render son del coordinador.","id":"uf-edge-lot-2"}
- 30 llamadas a functions.exec, incluido el cierre. Sin descargas de fuentes ni rechazos de hosts. Ocho copias de evidence/uf.edge/index.tsv (SHA-256 5a0d0dd627c5ced3ae1885ed19340a50ec5f2a420249be3253a7eff2dde7ad58) cotejadas con urls.tsv y los hashes de raw/. No repetir los pedidos. Las rutas text/ que siguen son relativas a evidence/uf.edge/.
- text/schedule.txt:3-7,134-136,147,195-196,201 y text/faq.txt:10-22. Los tres cursos son de posgrado, en línea, de tres créditos en Spring 2026. Quedan en Candidates sin término vigente. PENDING.md:1-34 detalla las ausencias, incluida la carga, los laboratorios y el destino de los créditos de cada curso.
- EMA 6136, difusión, en Transport. text/ema6136.txt:11-17 da descripción, requisito EMA 4125 o equivalente y calificación por letra. 0 libros recuperados. Sin programa completo en las copias.
- EML 6934, energía a nanoescala, en Transport. text/mae.txt:932-936 da la ficha general, separada del programa de Shi de Spring 2026 en text/eml6934.txt:1,5-19,31. Descripción, EML 4140 o equivalentes, secciones y horario de clases, tres objetivos, dos parciales, cuatro componentes de la nota de posgrado y cinco temas con duración. Dos libros recomendados, Kittel y Fisher. El ISBN de Kittel figura con doce cifras y Fisher trae DOI. Los apuntes de Tong se identifican en review/provenance.md. text/syllabi.txt:3,38 y raw/syllabi.html:982-985 enlazan el programa con el curso, sin asignar a EDGE una sección concreta.
- EEE 6512, imágenes y visión, en Signals and Imaging. text/eee6512.txt:11-17 da descripción, requisito Digital Signal Processing y calificación por letra. 0 libros recuperados. Sin programa completo. Para EMA y EEE la búsqueda de libros en text/books.txt:12-14 requiere formulario.
- grep -nF confirmó las 28 citas por renglón. Pandoc resolvió seis claves. writing audit.py deliver dio ready, 36 unidades y 6 hallazgos resueltos. SHA-256 de review/candidate.md 97b6297853d1429aef48f97ec4905b5a3d4242f03eb311b28d9fc6745d5899f1 y de review/audit.json c9e41625c09cdab556f561c1f28e40ae4138849a7451b6cbe4acb67c50a00bf5. Salida idéntica a los cinco fragmentos en el orden de review/formal.md. review/candidate.entities.txt marcó Single, parte del nombre de la vía. Se conservó el espacio original de EMA 4125. Contrato, pasajes y veredicto en review/contract.md, review/provenance.md y review/verdict.txt.
- Para el coordinador, params.yml:285-295 registra courses y syllabus en transport. Al integrar los libros de EML 6934 hace falta registrar bibliography.

## Effects
- En dev/SoT/deep-research/uf.edge.2/ quedan este STATE.md, _chapters/transport.courses.UF.md, _chapters/transport.syllabus.UF.md, _chapters/transport.bibliography.UF.md, _chapters/signals.courses.UF.md, _chapters/signals.syllabus.UF.md, references.add.bib (UF2026aj a UF2026am), PENDING.md, urls.tsv y review/. Sin cambios al libro, las copias ni Git. Carpeta conservada para el join del coordinador según maintenance.

## Blocker
none

## Next
none

## Status
DONE
