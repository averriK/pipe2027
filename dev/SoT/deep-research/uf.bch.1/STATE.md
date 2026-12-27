## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/uf.bch.1/`, la ficha, el programa y los libros de BCH 4024 de la University of Florida por la vía "College of Medicine, nondegree enrollment" (la sección en línea del curso con estado nondegree; lugar 14 de `dev/SoT/deep-research/QUEUE.md`), leídos en las páginas públicas de la universidad, con las copias de lo leído en `evidence/uf.bch/`. El hijo no toca el libro: el coordinador integra los candidatos y comprueba el render.

## Rulings
- Owner, 2026-12-27, textual, al coordinador (sesión `pipe2027-b6`, rama BIO), que le preguntó si lanzaba tres subagentes, uno por vía y con contexto chico: "lanza los subagtentes codex astra". El ejecutor de este lote es Codex (`codex exec`, con el modelo y el esfuerzo de su configuración).
- El contrato del lote es dev/SoT/deep-research/route.rules.md. Este hijo solo escribe candidatos y sus comprobaciones en dev/SoT/deep-research/uf.bch.1/ y las copias en evidence/uf.bch/. Integración, zip y render corresponden al coordinador. Sin mutaciones Git. La carpeta del hijo queda para join según maintenance.
- **College of Medicine, nondegree enrollment** y **Non-degree application for semester courses** conservan los nombres en _chapters/routes.open.UF.md. Los requisitos específicos de la sección en línea se toman de su propia página. Sin navegador para JavaScript ni reintentos de URL. No entran UF Medical Sciences Online ni UF EDGE.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"BCH 4024, candidatos y pendientes contrastados. python3 -I -B checks/lot.py . dev/SoT/deep-research/uf.bch.1 evidence/uf.bch dio {'quotes': 26, 'elements': 7, 'failures': 0}. writing audit.py deliver devolvió ready para 16 unidades con 3 hallazgos resueltos, según review/verdict.txt.","id":"uf-bch-lot-1"}
- Sonda y tres tandas, 16 URL distintas el 2026-12-27. urls.tsv se cotejó en orden con evidence/uf.bch/index.tsv (SHA-256 d769a82191ccce45d439ebcca83d5877d5d622ad80d1f9d31751b3c5c7a36df2). Los 16 SHA-256 de raw/ coincidieron y las 26 citas se encontraron con grep -F en text/. Ningún host rechazó la lectura. Total de llamadas de herramienta del lote, incluido este cierre, 54 (49 functions.exec y 5 functions.wait).
- Un curso verificado. BCH 4024 Introduction to Biochemistry and Molecular Biology, 4 Credits, Undergraduate, Online, Spring 2027. Class Number 10245 | Section WBMB y Class Number 10247 | Section WUFO (text/course.txt:30,44,49-54,83, text/catalog.txt:21-25, text/department.txt:46). UF admite estado nondegree, sin precisar cuál de esas secciones le corresponde. Descripción, prerrequisitos de la sección en línea (text/course.txt:77 difiere de catalog.txt:27 y undergraduate.txt:46), oferta semestral, apuntes y videos, UF Online Degree Coursework, Letter Grade y tres temas del catálogo. Sin atribuirles un calendario semanal. Plazos de ambas solicitudes sin año en text/course.txt:93-101. La aprobación para visitantes internacionales en text/registrar.txt:35 no aclara si se puede cursar desde el exterior.
- Cero libros verificables para la vía y ningún archivo de bibliografía vacío. PENDING.md recoge los datos faltantes. Las secciones 10245 y 10247 en ufl.simplesyllabus.com y la librería www.bkstr.com requieren JavaScript. Summer 2020 y Fall 2019 redirigieron a 404. El PDF Spring 2012 quedó indexado antes del error de decodificación HTML de fetch y se extrajo con pdftotext -layout. Corresponde a la sección presencial 6680 (text/syllabus.2012.txt:5,11-12,20-23,33-35). No trasladar su libro, carga, exámenes ni temas. No citar la redirección visiting.
- Entrega local en _chapters/biochem.courses.UF.md, _chapters/biochem.syllabus.UF.md y _chapters/routes.open.UF.md del lote. references.add.bib contiene UF2026m a UF2026p y se reutilizaron UF2026j y UF2026l. Sin duplicar las condiciones publicadas. La vía se suma a mano al integrar.
- review/BCH4024.md (SHA-256 73beb341aa75b97f2720f047e7fa6e5d03b6dadaccc213c8ab92568fa0758a70) coincide byte por byte con los tres bloques separados por una línea vacía y con la salida de audit.py deliver. En review/ quedan contract.md, baseline.md, provenance.md, BCH4024.md.entities.txt (0 entidades sin respaldo, 6 avisos justificados), formal.md (ASCII y Pandoc con citeproc), audit.json (SHA-256 57c8b2498f11448098e36d14ca379a48310f532e15def045a434ccc613670899) y verdict.txt.

## Effects
none

## Blocker
none

## Next
none

## Status
DONE
