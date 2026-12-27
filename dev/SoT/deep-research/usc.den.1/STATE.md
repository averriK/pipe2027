## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/usc.den.1/`, la ficha, el programa y los libros de los cursos de la University of Southern California que el libro tiene bajo la vía "MS in Biomedical Engineering through DEN@Viterbi" (lugar 32 de `dev/SoT/deep-research/QUEUE.md`), leídos en las páginas públicas de la universidad, con las copias de lo leído en `evidence/usc.den/`. El hijo no toca el libro: el coordinador integra los candidatos y comprueba el render.

## Rulings
- Owner, 2026-12-27, textual, al coordinador (sesión `pipe2027-b6`, rama BIO): "lanza los subagtentes codex astra". El ejecutor de este lote es Codex (`codex exec`, con el modelo y el esfuerzo de su configuración).
- Las reglas de este lote están en `dev/SoT/deep-research/route.rules.md`, entero y con su sección final "Reglas de forma del 2026-12-27", y obligan como este estado: se leen antes de la primera acción. Donde este estado dice otra cosa, vale este estado.
- Ficha de la vía: `kb/A1/usc.md`, que ya no está en el árbol: se lee entera con `git show 13f611a:kb/A1/usc.md`. Es un localizador y no una fuente: un hecho es lo que imprime una página leída en este lote.
- Clave de la universidad en `params.yml`: `SouthernCalifornia`. Bloques a leer: `_chapters/*.courses.SouthernCalifornia.md` y `_chapters/routes.degrees.SouthernCalifornia.md`; los bloques `bio.*` y `cs.*`, si existen, son planes de carrera y no se leen. Claves de cita y hosts ya citados (`viterbigradadmission.usc.edu`): `grep` en `bib/SouthernCalifornia.bib`. Nombre de la vía en el libro, que los candidatos repiten tal cual: `**MS in Biomedical Engineering through DEN@Viterbi**`.
- Cursos del lote, con el capítulo donde ya están, hoy bajo `**MS in Biomedical Engineering through DEN@Viterbi**`: BME 501, BME 511 y BME 502 en `physio`; BME 513, BME 525 y BME 527 en `signals`. El lote busca la página propia de cada curso (el catálogo o el sitio del programa), su oferta vigente a distancia, su programa y sus libros. Los bullets del candidato van bajo `**MS in Biomedical Engineering through DEN@Viterbi**`, el mismo grupo en que el libro los tiene, citando primero la página del curso; un curso cuya página no imprime una sección o un período vigente a distancia no cambia: se deja su bullet como está en el libro (no se escribe candidato de cursos para él) y el motivo va a `PENDING.md`; su bloque de programa sí se escribe con lo que la página imprime.
- Es una vía con admisión a una maestría. Las condiciones de admisión y de cursado que una página leída imprima y el libro todavía no tenga van al candidato `_chapters/routes.degrees.SouthernCalifornia.md`, bajo `**MS in Biomedical Engineering through DEN@Viterbi**`, sin aranceles. `classes.usc.edu` se arma con JavaScript. El nombre de la vía lleva un `@` que es parte del nombre y no una cita: se copia tal cual.
- Una página que se arma con JavaScript y llega sin su texto no se lee con navegador en este lote: va a `PENDING.md` con `JavaScript page not read`. El primer pedido a un host sin probar es una sonda.
- Límites: 70 llamadas a herramientas; sin mutaciones de Git; no se le pregunta nada al owner; ningún pedido lleva datos personales. Otras sesiones trabajan en esta copia: no se escribe nada fuera de `dev/SoT/deep-research/usc.den.1/` y `evidence/usc.den/`.
- Comprobación antes de cerrar: `python3 -I -B checks/lot.py . dev/SoT/deep-research/usc.den.1 evidence/usc.den` tiene que terminar con `'failures': 0`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Lote entregado en su carpeta el 2026-12-27. python3 -I -B checks/lot.py . dev/SoT/deep-research/usc.den.1 evidence/usc.den terminó con 108 citas, 0 elementos de Courses y 0 fallas. Los cuatro controles de escritura devolvieron ready. Integración y render a cargo del coordinador.","id":"lot-usc-den-1"}
- 61 llamadas de herramientas de la sesión, incluidas las esperas y el cierre. Sonda y tres tandas agotadas. 23 URL en urls.tsv y 22 respuestas en evidence/usc.den/index.tsv (SHA-256 0181b7eaf5316fd1b28a0f35b7d489c4c585236b5713098ca7b6e0a62f046930). Tamaños y SHA-256 de las 22 copias cotejados. Sin repetir URL. Rechazo de catalogue.usc.edu (HTTP 202, 0 bytes). web-app.usc.edu no resolvió DNS para BME 511 (curl 6, sin respuesta HTTP). classes.usc.edu entregó el aviso de JavaScript y gradadm.usc.edu redirigió. El selector de Spring 2027 de DEN exige un formulario, raw/BME-den.html:93-101.
- Rutas de copia relativas a evidence/usc.den/. Descripciones del catálogo 2013/14 en text/BME-catalogue2013.txt:125,127,133,135,141,143. Ningún dictado a distancia vigente verificado por ficha de curso. Las filas de Fall 2026 terminaron el 4 de diciembre (text/BME-den.txt:7,30-33). La lista de Spring 2027 solo acredita autorización administrativa (text/BME-current.txt:104-121). La carga horaria total, los programas y los libros vigentes no se verificaron. PENDING.md detalla faltantes y motivos.
- BME 501, descripción de 2013/14 y 0 libros. Ese único período consta en el título de la referencia d.
- BME 511, descripción y preparación recomendada de 2013/14, clase 29296 y discusión 29297 de Fall 2026, 0 libros.
- BME 502, descripción de 2013/14, clase 29285 de Fall 2026 y 0 libros.
- BME 513, descripción de 2013/14, D-clearance de Spring 2027 y 0 libros.
- BME 525, descripción, niveles y prerrequisito de 2013/14, D-clearance de Spring 2027 y 0 libros.
- BME 527, registro cruzado en DSCI 562, descripción de 2013/14, programa de Fall 2016 con reunión, laboratorio, tareas, 4 objetivos, 2 exámenes, 3 ponderaciones, 13 entradas temáticas y 1 libro listado. Clase 29305 en Fall 2026. raw/BME527-inf562.pdf quedó indexado por fetch antes de fallar su conversión HTML. pdf2md 2.3.9 lo convirtió a text/BME527-inf562.txt:1-49 y pdf2md/ (4 páginas con texto, avisos de qpdf admitidos por la CLI). No atribuir la modalidad del curso de 2026 ni un ISBN al libro de 2016.
- El plan DEN indica 3 unidades para 525 y 527 y exige 502 y 513 (text/BME-ms.txt:215-231). El departamento indica 4 unidades y ofrece alternativas para 502 y 513 (text/BME-department.txt:17-42,82-86). DSCI 562 remite a BME 527 e indica 4 unidades (text/BME527-datascience.txt:275-282). No resolver esa diferencia por inferencia.

## Effects
- Candidatos en _chapters/ de este lote: physio.syllabus.SouthernCalifornia.md, signals.syllabus.SouthernCalifornia.md, signals.bibliography.SouthernCalifornia.md y routes.degrees.SouthernCalifornia.md (25 condiciones de admisión y cursado, sin aranceles). references.add.bib agrega d a l a las tres claves a-c que ya existen. Sin candidato de Courses. Sin edición del libro ni mutaciones de Git. Se conserva la carpeta del hijo para el join del coordinador.
- evidence/usc.den/review/ conserva contrato, procedencia, controles formales y veredictos de writing. grep -F comprobó los 108 tramos en renglón único. Pandoc --citeproc terminó sin advertencias. audit.py deliver devolvió ready para 14, 31, 3 y 2 bloques respectivamente, con los mismos bytes que los candidatos. Se conservaron dos apóstrofos tipográficos por cotejo literal con USC.

## Blocker
none

## Next
none

## Status
DONE
