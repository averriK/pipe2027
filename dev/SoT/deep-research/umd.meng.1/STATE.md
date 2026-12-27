## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/umd.meng.1/`, la ficha, el programa y los libros de los cursos de la University of Maryland que el libro tiene bajo la vía "M.Eng. in Bioengineering" (lugar 34 de `dev/SoT/deep-research/QUEUE.md`), leídos en las páginas públicas de la universidad, con las copias de lo leído en `evidence/umd.meng/`. El hijo no toca el libro: el coordinador integra los candidatos y comprueba el render.

## Rulings
- Owner, 2026-12-27, textual, al coordinador (sesión `pipe2027-b6`, rama BIO): "lanza los subagtentes codex astra". El ejecutor de este lote es Codex (`codex exec`, con el modelo y el esfuerzo de su configuración).
- Las reglas de este lote están en `dev/SoT/deep-research/route.rules.md`, entero y con su sección final "Reglas de forma del 2026-12-27", y obligan como este estado: se leen antes de la primera acción. Donde este estado dice otra cosa, vale este estado.
- Ficha de la vía: `kb/A1/umd.md`, que ya no está en el árbol: se lee entera con `git show 13f611a:kb/A1/umd.md`. Es un localizador y no una fuente: un hecho es lo que imprime una página leída en este lote.
- Clave de la universidad en `params.yml`: `UMD`. Bloques a leer: `_chapters/*.courses.UMD.md` y `_chapters/routes.degrees.UMD.md`; los bloques `bio.*` y `cs.*`, si existen, son planes de carrera y no se leen. Claves de cita y hosts ya citados (`academiccatalog.umd.edu`, `grad-bioengineering.umd.edu`, `mage.umd.edu`): `grep` en `bib/UMD.bib`. Nombre de la vía en el libro, que los candidatos repiten tal cual: `**M.Eng. in Bioengineering**`.
- Cursos del lote, con el capítulo donde ya están, hoy bajo `**M.Eng. in Bioengineering**`: BIOE658F en `bioinf`; BIOE658G en `biotech`; BIOE658W en `instrum`; BIOE654 en `physio`; BIOE658B en `signals`. El lote busca la página propia de cada curso (el catálogo o el sitio del programa), su oferta vigente a distancia, su programa y sus libros. Los bullets del candidato van bajo `**M.Eng. in Bioengineering**`, el mismo grupo en que el libro los tiene, citando primero la página del curso; un curso cuya página no imprime una sección o un período vigente a distancia no cambia: se deja su bullet como está en el libro (no se escribe candidato de cursos para él) y el motivo va a `PENDING.md`; su bloque de programa sí se escribe con lo que la página imprime.
- Es una vía con admisión a una maestría. Las condiciones de admisión y de cursado que una página leída imprima y el libro todavía no tenga van al candidato `_chapters/routes.degrees.UMD.md`, bajo `**M.Eng. in Bioengineering**`, sin aranceles. El catálogo da BIOE658W como un código anterior y no lista BIOE658B, F ni G: lo que una página leída imprima de ese cambio va a `PENDING.md`.
- Una página que se arma con JavaScript y llega sin su texto no se lee con navegador en este lote: va a `PENDING.md` con `JavaScript page not read`. El primer pedido a un host sin probar es una sonda.
- Límites: 70 llamadas a herramientas; sin mutaciones de Git; no se le pregunta nada al owner; ningún pedido lleva datos personales. Otras sesiones trabajan en esta copia: no se escribe nada fuera de `dev/SoT/deep-research/umd.meng.1/` y `evidence/umd.meng/`.
- Comprobación antes de cerrar: `python3 -I -B checks/lot.py . dev/SoT/deep-research/umd.meng.1 evidence/umd.meng` tiene que terminar con `'failures': 0`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Cuatro candidatos comprobados en la carpeta del hijo. checks/lot.py terminó con 51 citas, 6 elementos y 0 fallas. Verificación de las 24 copias con shasum -a 256 -c, 24 OK. No repetir los pedidos de index.tsv.","id":"lot-umd-meng-1"}
- BIOE654, Spring 2027, 3 créditos, BI01 ONLINE. Descripción, restricción y permiso alternativo, remisión a ELMS y crédito excluyente con BIOE658P. 0 libros. evidence/umd.meng/text/BIOE654.txt 59-91,107-119.
- BIOE658W, Summer 2026, BI01 ONLINE, 3 créditos. Reuniones del 13 de julio al 21 de agosto y ELMS. 0 libros. BIOE658W.txt 59-103. Sin ficha vigente. catalog.txt 340-348 lo llama código anterior de BIOE631, que restringe la admisión. degree.txt 41 conserva BIOE658W. Sin sustitución.
- BIOE658B Spring 2025, BIOE658F Summer 2021 y BIOE658G Summer 2024, últimas filas leídas en department.txt 115,119,120. Cada enlace de Testudo devuelve una búsqueda sin resultados, línea 63 de su copia. Ninguno con ficha vigente ni programa citable, 0 libros por curso. No atribuirles las condiciones genéricas de BIOE658 ni el contenido oculto en un atributo de BIOE658B.
- Ningún programa semanal completo ni libro verificable. Syllabus Repository (0) y enlaces de librería con href="#" en las dos fichas leídas. Sin navegador. PENDING.md individualiza ausencias, datos que requieren JavaScript y diferencias en el plazo de Summer 2027 (14 o 15 de mayo) y en las optativas técnicas (tres o cuatro). No decidir entre esas fuentes.
- 50 llamadas a functions.exec, 70 operaciones internas incluidas las de cierre. Sonda y tres tandas. Ningún host rechazó. 24 URL únicas con HTTP 200 y URL final idéntica. evidence/umd.meng/index.tsv SHA-256 afa1a8ed31d4915865c6e0d007e7da1d9e9ad8276e4b2bc09c0c6bfe623744f7.

**Writing**
- Producto y lector. Un solo lote de candidatos Markdown en inglés para las pestañas UMD del libro BIO, para que el owner pueda verificar oferta, acceso, programa y libros. Estructura y ejemplos leídos en route.rules.md 48-71 y 94-107 y en los cinco bloques _chapters/*.courses.UMD.md 1-3 y routes.degrees.UMD.md 1-5. El coordinador revisa antes de integrar y renderizar. Sin aceptación implícita.
- Fuentes. Páginas oficiales UMD de urls.tsv con lectura dirigida en evidence/umd.meng/text/ vinculada por index.tsv. Cada registro de curso, sección y período se lee por separado. Admisión y condiciones comunes por vía. Citas en inglés sin traducir, solo pasajes documentados, extensión y orden de la ficha aprobada. Sin inferencias, aranceles ni datos personales. Las ausencias quedan en PENDING.md. Localizadores y revisión por bloque en la evidencia del lote.

## Effects
- Cuatro bloques en `_chapters/` del lote, ocho entradas UMD2026f-m en `references.add.bib`, `PENDING.md` y `urls.tsv`. `python3 -I -B checks/lot.py . dev/SoT/deep-research/umd.meng.1 evidence/umd.meng` devolvió 51 citas, 6 elementos, 0 fallas. 51 coincidencias con grep -F y cuatro lecturas Pandoc con citeproc sin avisos ni claves crudas. Candidato reunido en `evidence/umd.meng/review/candidate.md`, SHA-256 d684276b24688cd4a563d3cb9625c7ed5d5362343bee73f7545dd6b2ad3bb7d7.
- Candidatos para el coordinador en _chapters/physio.courses.UMD.md, physio.syllabus.UMD.md, instrum.syllabus.UMD.md y routes.degrees.UMD.md del lote. El libro, la integración y el render quedan a cargo del coordinador. Sin mutaciones de Git.
- evidence/umd.meng/review/ contiene contract.md, provenance.md, candidate.entities.txt, formal.md y audit.json. audit.py deliver devolvió ready, 12 unidades y 4 hallazgos resueltos. cmp confirmó la identidad entre los bloques, el candidato y la salida. verdict.json SHA-256 9d89a22df2a91852371e07f5269e52c98ef0df8a5e9151f51266c79ec4a64b63. Sin aceptación del owner implícita. El hijo deja la carpeta para join.

## Blocker
none

## Next
none

## Status
DONE
