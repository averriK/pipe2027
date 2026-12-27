## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/cwru.online.1/`, la ficha, el programa y los libros de los cursos de Case Western Reserve University que el libro tiene bajo la vía "MS in Biomedical Engineering (Online)" (lugar 33 de `dev/SoT/deep-research/QUEUE.md`), leídos en las páginas públicas de la universidad, con las copias de lo leído en `evidence/cwru.online/`. El hijo no toca el libro: el coordinador integra los candidatos y comprueba el render.

## Rulings
- Owner, 2026-12-27, textual, al coordinador (sesión `pipe2027-b6`, rama BIO): "lanza los subagtentes codex astra". El ejecutor de este lote es Codex (`codex exec`, con el modelo y el esfuerzo de su configuración).
- Las reglas de este lote están en `dev/SoT/deep-research/route.rules.md`, entero y con su sección final "Reglas de forma del 2026-12-27", y obligan como este estado: se leen antes de la primera acción. Donde este estado dice otra cosa, vale este estado.
- Ficha de la vía: `kb/A1/case.md`, que ya no está en el árbol: se lee entera con `git show 13f611a:kb/A1/case.md`. Es un localizador y no una fuente: un hecho es lo que imprime una página leída en este lote.
- Clave de la universidad en `params.yml`: `CWRU`. Bloques a leer: `_chapters/*.courses.CWRU.md` y `_chapters/routes.degrees.CWRU.md`; los bloques `bio.*` y `cs.*`, si existen, son planes de carrera y no se leen. Claves de cita y hosts ya citados (`bulletin.case.edu`, `online-engineering.case.edu`): `grep` en `bib/CWRU.bib`. Nombre de la vía en el libro, que los candidatos repiten tal cual: `**MS in Biomedical Engineering (Online)**`.
- Cursos del lote, con el capítulo donde ya están, hoy bajo `**MS in Biomedical Engineering (Online)**`: EBME 451 en `biology` y en `physio`; EBME 406 en `biomat`; EPOM 405 en `biostat`; EBME 401D en `instrum`; EBME 432 en `physio` y en `transport`; EBME 410 y EBME 421 en `signals`. El lote busca la página propia de cada curso (el catálogo o el sitio del programa), su oferta vigente a distancia, su programa y sus libros. Los bullets del candidato van bajo `**MS in Biomedical Engineering (Online)**`, el mismo grupo en que el libro los tiene, citando primero la página del curso; un curso cuya página no imprime una sección o un período vigente a distancia no cambia: se deja su bullet como está en el libro (no se escribe candidato de cursos para él) y el motivo va a `PENDING.md`; su bloque de programa sí se escribe con lo que la página imprime.
- Es una vía con admisión a una maestría. Las condiciones de admisión y de cursado que una página leída imprima y el libro todavía no tenga van al candidato `_chapters/routes.degrees.CWRU.md`, bajo `**MS in Biomedical Engineering (Online)**`, sin aranceles.
- Una página que se arma con JavaScript y llega sin su texto no se lee con navegador en este lote: va a `PENDING.md` con `JavaScript page not read`. El primer pedido a un host sin probar es una sonda.
- Límites: 70 llamadas a herramientas; sin mutaciones de Git; no se le pregunta nada al owner; ningún pedido lleva datos personales. Otras sesiones trabajan en esta copia: no se escribe nada fuera de `dev/SoT/deep-research/cwru.online.1/` y `evidence/cwru.online/`.
- Comprobación antes de cerrar: `python3 -I -B checks/lot.py . dev/SoT/deep-research/cwru.online.1 evidence/cwru.online` tiene que terminar con `'failures': 0`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Siete programas parciales en nueve ubicaciones, 27 condiciones de la vía y cinco claves nuevas. python3 -I -B checks/lot.py . dev/SoT/deep-research/cwru.online.1 evidence/cwru.online devolvió {'quotes': 65, 'elements': 0, 'failures': 0}.","id":"lot-cwru-online-1"}
- Sonda y tres tandas terminadas. 55 llamadas a functions.exec, incluida la de cierre. Las 14 URL de `urls.tsv` dieron HTTP 200 sin redirecciones. Ningún host rechazó. No repetir. SHA-256 de `evidence/cwru.online/index.tsv` 86c6261da85da9775d43c1c3ae8d14009ca3cca41e4d8c7107607f219b6502a6. Los 14 SHA-256 concuerdan con los archivos de raw/.
- Recuento por código. Rutas de las copias relativas a `evidence/cwru.online/text/`. El boletín 2026–27 imprime 3 Units en los seis registros encontrados. Ninguna de las seis secciones indica modalidad a distancia. Se conservan los títulos de la vía y los bullets del libro. Los siete tienen descripción y cero libros verificados.
- EBME 451, Fall 2026 500/7717. Requisito y objetivo, biology y physio. `ebme-term.txt` 415–419, `ebme.txt` 207–209 y `program.txt` 69–89. El boletín invierte el orden del nombre y excluye el curso del núcleo general de posgrado. El MS en línea lo lista entre las opciones del núcleo. No conciliar ambas afirmaciones.
- EBME 406, Spring 2027 500/6637. Contenido clínico, preparación y requisito, biomat. `ebme-spring.txt` 493–497 y `ebme.txt` 139–141.
- EPOM 405, Spring 2027 500/7182. Métodos, aplicaciones y software, biostat. `epom-spring.txt` 15–19 y `epom.txt` 15–17 usan Applied Statistics for Engineers. `program.txt` 101–105 usa Applied Engineering Statistics. La relación se registra por código.
- EBME 401D, Spring 2027 500/6638. Práctica, preparación y cursado obligatorio, instrum. `ebme-spring.txt` 485–489, `ebme.txt` 131–133 y `program.txt` 69–77.
- EBME 432, sin período ni crédito individual verificados. Modelado, preparación y temas, physio y transport. `program.txt` 79–83. El boletín pasa de 431 a 433 en `ebme.txt` 175–179.
- EBME 410, Fall 2026 500/7718. Métodos de imagen, preparación y requisitos, signals. `ebme-term.txt` 369–373 y `ebme.txt` 147–149.
- EBME 421, Fall 2026 500/7721. Preparación, requisitos y proyecto grupal, signals. `ebme-term.txt` 387–391 y `ebme.txt` 163–165.
- `PENDING.md` registra los vacíos por curso, entre ellos programa completo y semanal, prácticas de laboratorio, exámenes, evaluación, horas y libros. La última tanda localizó la librería en `evidence/cwru.online/raw/graduate.html` 673, https://case.bncollege.com/. No se visitó. Las fechas de Summer 2027 son de admisión al MS (`admissions.txt` 95–119). Las 15–20 horas semanales por curso son estimaciones generales (`study.txt` 57).

## Effects
- Candidatos en `_chapters/` de este lote, siete archivos syllabus y uno routes.degrees. Sin archivos courses ni bibliography. `references.add.bib` añade CWRU2026d–h como candidatos. Sin integrar, renderizar ni mutar Git. La carpeta queda para la lectura y unión del coordinador.
- Las 65 citas coincidieron con grep -nF en un renglón de su copia. Pandoc --citeproc --fail-if-warnings terminó con código 0. En `evidence/cwru.online/` quedan contract.md, provenance.md, formal.md, lot.entities.txt, lot.audit.json y lot.verdict. La operación audit.py deliver dio ready en 45 unidades con un hallazgo corregido y lot.checked.md coincide byte por byte con los ocho bloques concatenados con línea en blanco. SHA-256 de ese texto f248748586007daf9001b47b7783848e0342ed6206b95a1672d0fd4b8346e654.

## Blocker
none

## Next
none

## Status
DONE
