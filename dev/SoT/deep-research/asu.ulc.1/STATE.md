## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/asu.ulc.1/`, la ficha, el programa y los libros de los cursos de Arizona State University por las vías "Universal Learner Courses, per course" y "ASU Online, nondegree admission" (lugar 13 de `dev/SoT/deep-research/QUEUE.md`), leídos en las páginas públicas de la universidad, con las copias de lo leído en `evidence/asu.ulc/`. El hijo no toca el libro: el coordinador integra los candidatos y comprueba el render.

## Rulings
- Owner, 2026-12-27, al coordinador de BIO, sesión `pipe2027-b6`: "lanza los subagtentes codex astra". Lote limitado a BIO 160 y las condiciones de sus vías, según `dev/SoT/deep-research/route.rules.md`. Solo candidatos y copias. El coordinador decide la integración y comprueba el render. Sin Git, navegador ni cambios al libro.
- La sesión `pipe2027-23` dejó las condiciones comunes en Routes. Solo se verifica una oferta si la fuente imprime crédito y período o sección vigente a distancia. Se conserva la forma literal de las citas y las fechas de ASU.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Candidatos para BIO 160 y ambas vías en asu.ulc.1. python3 -I -B checks/lot.py . dev/SoT/deep-research/asu.ulc.1 evidence/asu.ulc terminó con 41 citas, 18 elementos y 0 fallas. audit.py deliver dio ready en 12 unidades. Sin integración al libro.","id":"asu-ulc-lot-1"}
- BIO 160 Introduction to Anatomy and Physiology, un curso verificado por Universal Learner Courses en Anatomía y Fisiología. En `evidence/asu.ulc/text/bio160.txt` 21–49, 55–75 y `ulc.txt` 16, 37, 247 constan 4 créditos, en línea, Spring C 2027 del 12 de enero al 5 de mayo (16 semanas) y On-demand (Anytime). Descripción, preparación recomendada, laboratorio, aplicación a SCIT y 7 objetivos. 0 libros identificados. No se verificó una sección de BIO 160 por ASU Online nondegree.
- `PENDING.md` identifica los huecos, incluidos temario semanal, evaluaciones, horas, fecha límite, bibliografía y modalidad del laboratorio. No atribuir a estas opciones la carga de la oferta de 7 semanas de `text/hyatt.txt` 7–9. Las dos fichas de Simple Syllabus y el enlace de librería a syllabus.apps.asu.edu llegaron sin programa legible por JavaScript. Sin rechazos de host. `staging.ea.asu.edu` no resolvió (curl 6, sin respuesta). Los dos supuestos PDF descargados son HTML. Sin citar las redirecciones. No repetir pedidos.
- 45 llamadas a functions.exec, 64 operaciones de herramienta internas incluido el cierre. `urls.tsv` registra 19 direcciones en tres tandas con la sonda. `evidence/asu.ulc/index.tsv` (SHA-256 fbf318b589c71d5f3a37c018c4a0be73527004e468a5b3e0aeff418b442ff581) registra las 18 respuestas y sus 18 SHA-256 comprobados con shasum.

## Effects
- En `dev/SoT/deep-research/asu.ulc.1/` quedaron `_chapters/anatomy.courses.ASU.md`, `_chapters/physio.courses.ASU.md`, `_chapters/anatomy.syllabus.ASU.md`, `_chapters/physio.syllabus.ASU.md`, `_chapters/routes.open.ASU.md`, `references.add.bib` (ASU2026d–f), `PENDING.md`, `urls.tsv` y este estado. Al integrarlos se debe resolver manualmente la posición actual bajo Candidates de ambos capítulos (líneas 1–5 de los bloques del libro) y agregar solo las condiciones nuevas en Routes, según route.rules.md 90.
- `cmp` comprobó la identidad de cada par de bloques. Pandoc con citeproc terminó sin advertencias. `evidence/asu.ulc/review/asu.md` (SHA-256 4023aad7ff9ff5e3311d33779defde66ce0effaaae4e64a8f31c631a2ec3f979) reúne los bloques únicos. `evidence/asu.ulc/review/verdict.txt` (SHA-256 ace6e509a17112aa856f529728513558e757cb90822110d7d17175409b6f98da) acredita la auditoría y el cotejo de su salida con ese texto. Sin cambios de producto ni publicación.

## Blocker
none

## Next
none

## Status
DONE
