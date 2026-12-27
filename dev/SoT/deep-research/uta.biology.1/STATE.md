## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/uta.biology.1/`, la ficha, el programa y los libros de los cursos de la University of Texas at Arlington que el libro tiene bajo la vía "MS in Biology, non-thesis" (lugar 35 de `dev/SoT/deep-research/QUEUE.md`), leídos en las páginas públicas de la universidad, con las copias de lo leído en `evidence/uta.biology/`. El hijo no toca el libro: el coordinador integra los candidatos y comprueba el render.

## Rulings
- Owner, 2026-12-27, textual, al coordinador (sesión `pipe2027-b6`, rama BIO): "lanza los subagtentes codex astra". El ejecutor de este lote es Codex (`codex exec`, con el modelo y el esfuerzo de su configuración).
- Las reglas de este lote están en `dev/SoT/deep-research/route.rules.md`, entero y con su sección final "Reglas de forma del 2026-12-27", y obligan como este estado: se leen antes de la primera acción. Donde este estado dice otra cosa, vale este estado.
- Ficha de la vía: `kb/A1/utexas.md`, que ya no está en el árbol: se lee entera con `git show 13f611a:kb/A1/utexas.md`. Es un localizador y no una fuente: un hecho es lo que imprime una página leída en este lote. La ficha trae también UT Austin y UTHealth Houston, que no son de este lote.
- Clave de la universidad en `params.yml`: `UTArlington`. Bloques a leer: `_chapters/*.courses.UTArlington.md` y `_chapters/routes.degrees.UTArlington.md`; los bloques `bio.*` y `cs.*`, si existen, son planes de carrera y no se leen. Claves de cita y hosts ya citados (`catalog.uta.edu`, `www.uta.edu`): `grep` en `bib/UTArlington.bib`. Nombre de la vía en el libro, que los candidatos repiten tal cual: `**MS in Biology, non-thesis**`.
- Cursos del lote, con el capítulo donde ya están, hoy bajo `**MS in Biology, non-thesis**`: BIOL 5340 y BIOL 5335 en `bioinf`; BIOL 5359 en `biology`; BIOL 5341 en `histopath`; BIOL 5366 en `physio`. El lote busca la página propia de cada curso (el catálogo o el sitio del programa), su oferta vigente a distancia, su programa y sus libros. Los bullets del candidato van bajo `**MS in Biology, non-thesis**`, el mismo grupo en que el libro los tiene, citando primero la página del curso; un curso cuya página no imprime una sección o un período vigente a distancia no cambia: se deja su bullet como está en el libro (no se escribe candidato de cursos para él) y el motivo va a `PENDING.md`; su bloque de programa sí se escribe con lo que la página imprime.
- Es una vía con admisión a una maestría. Las condiciones de admisión y de cursado que una página leída imprima y el libro todavía no tenga van al candidato `_chapters/routes.degrees.UTArlington.md`, bajo `**MS in Biology, non-thesis**`, sin aranceles.
- Una página que se arma con JavaScript y llega sin su texto no se lee con navegador en este lote: va a `PENDING.md` con `JavaScript page not read`. El primer pedido a un host sin probar es una sonda.
- Límites: 70 llamadas a herramientas; sin mutaciones de Git; no se le pregunta nada al owner; ningún pedido lleva datos personales. Otras sesiones trabajan en esta copia: no se escribe nada fuera de `dev/SoT/deep-research/uta.biology.1/` y `evidence/uta.biology/`.
- Comprobación antes de cerrar: `python3 -I -B checks/lot.py . dev/SoT/deep-research/uta.biology.1 evidence/uta.biology` tiene que terminar con `'failures': 0`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Candidatos en uta.biology.1, comprobados con python3 -I -B checks/lot.py . dev/SoT/deep-research/uta.biology.1 evidence/uta.biology (38 citas, 0 elementos de courses, 0 fallas). El coordinador revisa e integra. No repetir las 14 URL del índice.","id":"lot-uta-biology-1"}
- Catálogo 2026-2027, raw/biol.html:264 y raw/degree.html:264. Los cinco cursos figuran con 3 Hours cada uno en text/biol.txt y entre las opciones de la vía en text/degree.txt:41,53-57,67-69 y text/masters.txt:18-47. Ninguno tiene sección vigente a distancia comprobada. Sin candidatos de courses ni bibliography, se conservan los bullets del libro.
- BIOL 5340 Bioinformatics (bioinf), text/biol.txt:485-487. Descripción, perfil y análisis genómicos, 1 cita, 0 libros.
- BIOL 5335 Essentials of Genomics (bioinf), text/biol.txt:477-479. Descripción y tecnologías de análisis, 1 cita, 0 libros. Título del catálogo, también en degree:53, frente a Genomics en masters:39.
- BIOL 5359 Medical Molecular Biology (biology), text/biol.txt:521-523. Descripción, proyectos, ejercicios y temas posibles, 1 cita, 0 libros.
- BIOL 5341 Histology (histopath), text/biol.txt:489-491. Descripción, objetivo, preparación de portaobjetos e imágenes, 1 cita, 0 libros.
- BIOL 5366 Advanced Organismal Physiology (physio), text/biol.txt:525-527. Niveles, temas y conocimiento previo esperado, 2 citas, 0 libros. La primera oración contiene comillas rectas y se dejó en PENDING.md según route.rules.md:105.
- Routes, 24 condiciones, 32 citas. El manual (text/handbook.txt:71,261, pp. 6 y 19) remite al Graduate Catalog ante discrepancias. Se usan text/degree.txt:31-34 y text/masters.txt:102-105 (carrera afín, TOEFL iBT Speaking 23 o IELTS Speaking 7 o TSE 45) sin combinar con el manual (otra disciplina, 21, 6.5, admite Duolingo). Se conserva la documentación común sin elegir entre las oficinas que nombran degree:25 y masters:115. El inglés general consta aparte en international:30,60. Las fechas de prioridad y de revisión no identifican una sección de curso.
- Único rechazo, arcs-prd.utshare.utsystem.edu (redirección al acceso con cookies, text/classes.txt:3-7). www.uta.edu y www.bkstr.com entregaron buscador de programas y librería sin resultados estáticos (raw/syllabi.html:442-481 y raw/bookstore.html:355-356). No usar navegador ni repetir. Faltan programa completo, semanas, exámenes, laboratorios, evaluación, carga y libros. Tampoco se verificó cursado desde el exterior o sin admisión. PENDING.md detalla los límites por curso.

## Effects
- Candidatos en este lote, `_chapters/{bioinf,biology,histopath,physio}.syllabus.UTArlington.md`, `_chapters/routes.degrees.UTArlington.md`, `PENDING.md`, `urls.tsv` y `references.add.bib` (UTArlington2026d y UTArlington2026e). Sin integración, render ni mutaciones de Git. 47 llamadas a herramientas (functions.exec), incluidos el cierre y su validación.
- `evidence/uta.biology/index.tsv` SHA-256 6d1a27cad298bac6a2a3623eefa0a06e061c4f06ad4f7b80f36f46fdb7362bcb. Comprobadas las 14 URL, tamaños, SHA-256 y copias de texto. El PDF se registró antes del fallo de decodificación HTML de fetch. pdf2md convert produjo text/handbook.txt y handbook/ en la carpeta de evidencia, 19 páginas, ninguna sin resolver. No se citaron tablas del PDF.
- `evidence/uta.biology/review/candidate.md` SHA-256 7c11591e1cabb09b0f5eaa32152d1f14efee3aa94a8ee8a78a2e5a1c5dacb15e coincide con los cinco bloques. grep -nF comprobó las 38 citas en los renglones correspondientes. Pandoc con citeproc resolvió las claves. writing audit.py deliver devolvió ready para 13 unidades y 6 observaciones resueltas, review/final.json SHA-256 8827b4b2ad00d755d1f3de33491a0359763ff32f919854b443c17d034baf9ec9, review/verdict.txt y registros del cotejo en review/. El directorio del hijo queda para el join del coordinador.

## Blocker
none

## Next
none

## Status
DONE
