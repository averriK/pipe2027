## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/edinburgh.ppd.1/`, la ficha, el programa y los libros de los cursos de la University of Edinburgh por la vía "Postgraduate Professional Development" (lugar 24 de `dev/SoT/deep-research/QUEUE.md`), leídos en las páginas públicas de la universidad, con las copias de lo leído en `evidence/edinburgh.ppd/`. El hijo no toca el libro: el coordinador integra los candidatos y comprueba el render.

## Rulings
- Owner, 2026-12-27, textual, al coordinador (sesión `pipe2027-b6`, rama BIO): "lanza los subagtentes codex astra". El ejecutor de este lote es Codex (`codex exec`, con el modelo y el esfuerzo de su configuración).
- Las reglas de este lote están en `dev/SoT/deep-research/route.rules.md`, entero y con su sección final "Reglas de forma del 2026-12-27", y obligan como este estado: se leen antes de la primera acción. Donde este estado dice otra cosa, vale este estado.
- Ficha de la vía: `kb/A1/edinburgh.md`, que ya no está en el árbol: se lee entera con `git show 13f611a:kb/A1/edinburgh.md`. Es un localizador y no una fuente: un hecho es lo que imprime una página leída en este lote.
- Clave de la universidad en `params.yml`: `Edinburgh`. Bloques a leer: `_chapters/*.courses.Edinburgh.md`, `_chapters/*.syllabus.Edinburgh.md` y `_chapters/routes.graduate.Edinburgh.md`. Claves de cita y hosts ya citados (`study.ed.ac.uk`, `www.drps.ed.ac.uk`): `grep` en `bib/Edinburgh.bib`. Nombre de la vía en el libro, que los candidatos repiten tal cual: `**Postgraduate Professional Development**`.
- Cursos del lote, con su capítulo: BIME11111 Histology, que el libro tiene bajo `**Candidates**` en `histopath`; y seis que hoy están en `dev/SoT/deep-research/PENDING.md` sin fuente de curso, con el capítulo que eligió el coordinador por su título: BIME11108 Advanced Human Anatomy 1 y BIME11109 Advanced Human Anatomy 2 en `anatomy`; BIME11110 Imaging en `signals`; BIME11156 Artificial Organs en `biomat`; HEIN11039 Introduction to statistics in health and social care y PUHR11064 Statistical Modelling for Epidemiology en `biostat`. El código y el título de cada bullet son los que imprime su página. Los cuatro cursos que la ficha da como no dictados en 2026/27 (BIME11103 Fundamentals of Human Anatomy 1, Fundamentals of Human Anatomy 2, Embryology y Neuroanatomy) no se piden, salvo que el catálogo del año en curso los liste: si no, siguen pendientes.
- Para cada curso hay que establecer con una página leída dos cosas: lo que imprime su ficha del catálogo (créditos, nivel, modalidad, período, programa, evaluación, libros) y si se puede cursar por la vía Postgraduate Professional Development. Si ninguna página imprime lo segundo, el curso va bajo `**Candidates**` y el motivo a `PENDING.md`.
- Una página que se arma con JavaScript y llega sin su texto no se lee con navegador en este lote: va a `PENDING.md` con `JavaScript page not read`.
- Límites: 70 llamadas a herramientas; sin mutaciones de Git; no se le pregunta nada al owner; ningún pedido lleva datos personales. Otras sesiones trabajan en esta copia: no se escribe nada fuera de `dev/SoT/deep-research/edinburgh.ppd.1/` y `evidence/edinburgh.ppd/`.
- Comprobación antes de cerrar: `python3 -I -B checks/lot.py . dev/SoT/deep-research/edinburgh.ppd.1 evidence/edinburgh.ppd` tiene que terminar con `'failures': 0`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Candidatos de los siete cursos PPD, cuatro libros y condiciones de la vía. El 2026-12-27 python3 -I -B checks/lot.py . dev/SoT/deep-research/edinburgh.ppd.1 evidence/edinburgh.ppd dio 92 citas, 107 elementos, 0 fallas. Las 92 citas se cotejaron también con grep -F, cada una en una línea de su copia.","id":"edinburgh-ppd-lot-1"}
- 49 llamadas a herramientas (funciones de la sesión, incluido el cierre). Se cotejaron URL, tamaño y SHA-256 de los 22 pedidos únicos. Índice `evidence/edinburgh.ppd/index.tsv`, SHA-256 `db0ad4291edb34030b3fe1a0c4a0419c74b80d8106afc620751039820036fa3c`.
- Las 22 solicitudes (sonda más tres tandas) están en `urls.tsv` y `evidence/edinburgh.ppd/index.tsv`, 2026-12-27. No repetir. La 19, horario de Histology en browser.ted.is.ed.ac.uk, redirigió al login de edadfed.ed.ac.uk (`text/BIME11111.txt:1,9`), sin consultar más horarios. La 22, biblioteca, redirigió a 404 en library.ed.ac.uk. Las otras 20 dieron 200 sin redirección.
- Contrato de extracción. Los candidatos en inglés para revisión del coordinador son datos y citas literales, sin traducción ni prosa de informe. Ficha, programa y libros por curso y año para elegir estudios a distancia. Forma de `../route.rules.md:48-68,94-107`, `scripts/lot/block.py:10-30`, `_chapters/histopath.courses.Edinburgh.md` y `_chapters/routes.graduate.Edinburgh.md`. No inferir admisión. Las claves remiten a lecturas puntuales de las fuentes oficiales en `evidence/edinburgh.ppd/text/`, fichas cx... de las filas 1-7 y sus tablas PPD de las filas 9, 13 y 20, condiciones comunes de la 11.
- Anatomical Sciences (`ptpdvanasc1u.txt:13-22,30-70`) y Epidemiology (`ptpdvepdly1u.txt:13-39`) listan los cinco BIME y PUHR11064 en Year 2. Data Science for Health and Social Care (`ptpdvdshsc1u.txt:13-40,96-119`) lista HEIN11039 en ambos años. `cxbime11103.txt:43`, `cxbime11104.txt:44`, `cxbime11105.txt:43` y `cxbime11106.txt:45` dicen Not being delivered.
- Fichas y programas de 2026/27. Cada ficha `text/cx<código en minúsculas>.txt:13,18,20,22` identifica curso, nivel SCQF 11, modalidad a distancia y créditos SCQF y ECTS. Los siete tienen descripción, carga, objetivos, temas y evaluación por coursework (100 %). Las líneas siguientes corresponden a las mismas copias.
- BIME11111, 12/04/2027, 10 SCQF, 100 h, 2 objetivos, prueba de clase, 0 libros (28-34,48-74,85-93,102).
- BIME11108, 21/09/2026, 20 SCQF, 200 h, 3 objetivos, autoevaluación MCQ/EMQ, 0 libros (26-30,44-74,81-90,99).
- BIME11109, 11/01/2027, 20 SCQF, 200 h, 3 objetivos, dos pruebas de clase, 0 libros (26-30,44-70,81-89).
- BIME11110, 24/05/2027, 10 SCQF, 100 h, 5 objetivos, casos y evaluación final, 1 libro sugerido (26-30,44-76,83-95).
- BIME11156, 12/04/2027, 10 SCQF, 100 h, 3 objetivos, crítica y evaluación final, 2 libros sugeridos (26-30,44-76,83-95).
- HEIN11039, 11/01/2027, 10 SCQF, 100 h, 4 objetivos, conocimientos previos, trabajo final escrito, 1 libro recomendado (28-30,52-79,90-100). No se atribuyeron las cinco semanas de Usher al curso de 2026/27 porque el enlace de esa ficha remite a 2022/23.
- PUHR11064, 24/05/2027, 10 SCQF, 100 h, 5 objetivos, prerrequisito y proyecto, 0 libros (26-36,43,58-84,91-101). La oferta SS1 restringe visiting students aunque el campo general de la línea 20 diga Available to all students.
- Para el coordinador. Al integrar Histology, sustituir el bullet de Candidates y la descripción previa. El candidato de Routes añade condiciones sin repetir las tres existentes. El calendario semanal, la admisión nueva donde sólo hay Year 2, los plazos, los horarios, los laboratorios y las lecturas incompletas quedan delimitados en `PENDING.md`. No interpretar la presencia en una tabla PPD como admisión abierta.

## Effects
- Dentro de la carpeta del lote quedan 14 candidatos en `_chapters/` (cinco courses, cinco syllabus, tres bibliography, uno routes.graduate), `references.add.bib` (Edinburgh2026g a Edinburgh2026o), `PENDING.md` y `urls.tsv`. Las copias se conservan en `evidence/edinburgh.ppd/`. No se integró ni se renderizó el libro. Sin mutaciones de Git.

## Blocker
none

## Next
none

## Status
DONE
