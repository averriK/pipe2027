## Objective
Preparar para el coordinador de BIO las fichas, los programas y los libros de ME 383M, ME 384M y PSY 317L de UT Austin (lugares 27 y 29).

## Rulings
- Delegación del 2026-12-27, sesión pipe2027-b6, por pedido del owner "lanza los subagtentes codex astra". Rigen `dev/SoT/deep-research/route.rules.md` y la forma del 27. El hijo entrega candidatos y copias. La integración y el render corresponden al coordinador.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"El 2026-12-27 python3 -I -B checks/lot.py . dev/SoT/deep-research/utaustin.nondegree.1 evidence/utaustin.nondegree dio 44 citas, 5 elementos y 0 fallas. Cotejo con grep -nF, registro en review/quotes.tsv. writing audit.py deliver devolvió ready en 23 unidades y cmp confirmó los cinco bloques.","id":"utaustin-nondegree-lot-1"}
- `urls.tsv` y `evidence/utaustin.nondegree/index.tsv` (SHA-256 6b231b1a15f892cbca4768d8f04c3d5ce4210058045dde1cb1f5b8e02770a62f). Dos sondas y tres tandas. Veinte URL únicas con tamaños y SHA-256 comprobados. Dieciocho 200 sin redirección, dos 404 (horario Spring 2025 y manual 2024-25 con redirección). Ningún host rechazó. No repetir. Las rutas de copias siguientes son relativas a `evidence/utaustin.nondegree/`.
- ME 383M, 3 créditos. Figura en Spring 2027 bajo aprobación en `text/txee-courses.txt` 3,80-82. Descripción, horas y requisitos en `text/me-catalog.txt` 1938-1952. Sin ficha individual ni confirmación de sección a distancia abierta a no matriculados en la maestría. Sin programa completo, 0 libros verificados.
- ME 384M, 3 créditos. Summer 1 sin año en `text/curriculum.txt` 39-48. Falta en la lista de Spring 2027 de `text/txee-courses.txt` 76-90. Descripción, horas y requisitos en `text/me-catalog.txt` 2024-2038. Sin ficha individual ni sección vigente confirmada. Sin programa completo, 0 libros verificados.
- El catálogo restringe ambos a la maestría Option III. La vía exige consultar la oferta individual (`text/single.txt` 44-48). El buscador de programas usa formulario, sin enviar (`raw/course-docs.html` 105). Sin candidato de Transport según route.rules.md:104. Revisar al integrar los dos bullets existentes en `_chapters/transport.courses.UTAustin.md` 3-4.
- PSY 317L, 3 créditos, Lower Division, Self-Paced Online, Anytime. `text/all-courses.txt` 18,93, `text/section-22320.txt` 3-36 y `text/psy-catalog.txt` 115-127. Sin otros cursos de biología, química, anatomía o fisiología en el listado leído. Programa oficial enlazado en `raw/section-22320.html` 509. Descripción, requisitos, restricción de crédito, trabajo por módulo, examen, evaluación y 12 temas, 4 libros obligatorios. Sin carga total ni número de sección identificado. El plazo común de cinco meses va en Routes.
- PDF de la fila 17 (SHA-256 efe98518659fbd6b51d0cb77a387000f6bc5895ab5df440b8316654eedcf5255). Tras el error UTF-8 del lector HTML, pdf2md convert leyó la misma descarga sin repetirla. Cotejo visual de pp. 3-4 en `pdf/check-psy/`. Se corrigió solo el orden de celdas en `text/psy-syllabus.txt` 49 según p. 4 (11 entregas, 40 puntos). Extracción original en `pdf/psy-syllabus.extracted.txt`.

## Effects
- En esta carpeta quedan `_chapters/biostat.courses.UTAustin.md`, `_chapters/biostat.syllabus.UTAustin.md`, `_chapters/biostat.bibliography.UTAustin.md`, `_chapters/routes.graduate.UTAustin.md`, `_chapters/routes.open.UTAustin.md`, `references.add.bib` (UTAustin2026p a UTAustin2026t), `PENDING.md` y `urls.tsv`. Sin cambios al libro ni mutaciones de Git.
- Cotejo de escritura en `evidence/utaustin.nondegree/review/verdict.json`, candidato f11f31daa358f2c3b3d8c55ccc87eed7e43d942d88ae1557e882926d46855f67, auditoría 991dd142240bcfa9d663471b13f80630bbecb3338c7f854e767c5ef25041970c. Carpeta del hijo conservada para join según maintenance. 53 llamadas a herramientas.

## Blocker
none

## Next
none

## Status
DONE
