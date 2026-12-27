## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/uf.mso.1/`, la ficha, el programa y los libros de los cursos de la University of Florida por la vía "UF Medical Sciences Online, non-degree" (lugar 23 de `dev/SoT/deep-research/QUEUE.md`) que no son de Physiology, leídos en las páginas públicas de la universidad, con las copias de lo leído en `evidence/uf.mso/`. El hijo no toca el libro: el coordinador integra los candidatos y comprueba el render.

## Rulings
- Owner, 2026-12-27, textual, al coordinador (sesión `pipe2027-b6`, rama BIO): "lanza los subagtentes codex astra". El ejecutor de este lote es Codex (`codex exec`, con el modelo y el esfuerzo de su configuración).
- Las reglas de este lote están en `dev/SoT/deep-research/route.rules.md`, entero y con su sección final "Reglas de forma del 2026-12-27", y obligan como este estado: se leen antes de la primera acción. Donde este estado dice otra cosa, vale este estado.
- Ficha de la vía: `kb/A1/uf.md`, que ya no está en el árbol: se lee entera con `git show 13f611a:kb/A1/uf.md`. Es un localizador y no una fuente: un hecho es lo que imprime una página leída en este lote.
- Clave de la universidad en `params.yml`: `UF`. Bloques a leer: `_chapters/*.courses.UF.md` y `_chapters/routes.graduate.UF.md`. Claves de cita: `grep` en `bib/UF.bib`. Nombre de la vía en el libro, que los candidatos repiten tal cual: `**UF Medical Sciences Online, non-degree**`.
- Cursos del lote: los que están bajo `**Candidates**` de esa vía en los bloques `_chapters/*.courses.UF.md`, salvo los de `physio`; hoy, GMS 5605 Medical Human Anatomy y GMS 5606L Medical Anatomy Lab en `anatomy` y GMS 5630 Medical Histology en `histopath`. Cada curso va al capítulo donde ya está.
- Physiology queda fuera de este lote. Los bloques `_chapters/physio.*.UF.md` (GMS 6440 y los demás cursos de fisiología de esta vía) están en una forma anterior, con rótulos como `**Unit.**` y `**Level.**`, que otra tarea pasa a la forma común: no se escribe ningún candidato `physio.*`. Si una página leída imprime algo de esos cursos, se anota en `PENDING.md`.
- Las otras vías de Florida no entran: BCH 4024 ya se trabajó en el lote `uf.bch.1` y UF EDGE es otro lugar de la cola.
- Hosts: `distance.physiology.med.ufl.edu` y los de las claves `UF2026a` a `UF2026d` de `bib/UF.bib`, sin probar en un lote; `biochem.med.ufl.edu`, `catalog.ufl.edu` y `registrar.ufl.edu` respondieron a `curl` el 2026-12-27; `ufl.simplesyllabus.com` llega sin texto (JavaScript) y no se lee con navegador en este lote: va a `PENDING.md` con `JavaScript page not read`. El primer pedido a un host sin probar es una sonda.
- Límites: 70 llamadas a herramientas; sin mutaciones de Git; no se le pregunta nada al owner; ningún pedido lleva datos personales. Otras sesiones trabajan en esta copia: no se escribe nada fuera de `dev/SoT/deep-research/uf.mso.1/` y `evidence/uf.mso/`.
- Comprobación antes de cerrar: `python3 -I -B checks/lot.py . dev/SoT/deep-research/uf.mso.1 evidence/uf.mso` tiene que terminar con `'failures': 0`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Candidatos de uf.mso.1 preparados. python3 -I -B checks/lot.py . dev/SoT/deep-research/uf.mso.1 evidence/uf.mso dio 128 citas, 21 elementos y 0 fallas. grep -F confirmó cada cita en una sola línea de su copia. pandoc --citeproc sin avisos. El coordinador coteja e integra por separado.","id":"uf-mso-lot-1"}
- No repetir las 20 URL de urls.tsv ni las del lote uf.bch.1. SHA-256 de evidence/uf.mso/index.tsv: 4815b3cb652c7b0b287c8a5fe97b4c000279e9f288178d43bb1a7159f20e330d. Se comprobaron los 19 SHA-256 de raw/. Texto en text/ y controles de pdf2md convert en pdf/ dentro de evidence/uf.mso/.
- Tres tandas después de la sonda. 18 respuestas 200 sin cambio de URL. La de acb.med.ufl.edu para GMS 5630 terminó en la portada de physiology.med.ufl.edu y no se cita. anatomy.acb.med.ufl.edu para GMS 5606L falló con curl 35, sin respuesta ni copia. Ningún 401 o 403. ufl.simplesyllabus.com sin lectura por JavaScript, según el encargo. 50 llamadas a functions.exec, con 67 operaciones de herramientas contando las internas y la validación de cierre.
- Las tres fichas de text/{5605,5606l,5630}.txt:347-357 y el catálogo text/catalog.txt:144-178 acreditan modalidad en línea, posgrado y 3 créditos por curso. Fall, Spring, and Summer sin año ni sección. Siguen bajo Candidates. El calendario de la vía en text/dates.txt:413-521 no acredita oferta individual. Programas de muestra sin período, supervisión con HonorLock frente a ProctorU en text/faq.txt:476-478. No atribuir el programa, los libros ni el servicio a una sección de 2027.
- GMS 5605, 30 citas, 5 objetivos, 16 entradas de temario, 4 exámenes y calificación sobre 400 puntos. Un texto recomendado, Principles of Human Anatomy, 14th or 15th Edition, 2014. text/5605.txt:361-381, 5605.syllabus.txt:9-19,45-46,57-99,109 y 5605.sample.txt:47-48. La muestra enlazada también dice “required text”. Se conservó la clasificación explícita de ambas, con el detalle bibliográfico de la segunda.
- GMS 5606L, 30 citas, 4 objetivos, 16 entradas de laboratorio, 4 exámenes y calificación sobre 400 puntos. Un texto recomendado, mismo título y ediciones, 2014. text/5606l.txt:361-385 y 5606l.syllabus.txt:39-41,47-50,65-119,133. El programa informático obligatorio figura aparte del libro en PENDING.md.
- GMS 5630, 33 citas, 4 objetivos, 16 entradas de temario, 4 exámenes de 90 minutos, 400 puntos, tres horas semanales de videos. Un texto obligatorio, mismo título y ediciones, 2017. text/5630.txt:361-382 y 5630.syllabus.txt:48-59,70-113,125-134. Sin sumar horas ni separar teoría y laboratorio por inferencia.
- Vía, 35 citas en 28 bullets sobre requisitos, inscripción, calendario, modalidad y transferencia. text/admissions.txt:357-419, apply.txt:369-402,432, nondegree.txt:355-378, faq.txt:357-359,435-455 y dates.txt:413-521. El límite ya impreso en _chapters/routes.graduate.UF.md no se duplica.
- Para el cotejo del coordinador, los destinos del crédito por curso se leen en listas y encabezados, sin convertir rótulos en afirmaciones. text/certificate.txt:347,418-424 incluye los tres en el núcleo obligatorio del Graduate Certificate in Medical Anatomy and Physiology. text/master.txt:345,438-462 incluye GMS 5605 y GMS 5630 como obligatorios y GMS 5606L como optativo de la maestría. Otras listas por curso en text/syllabi.txt:170-177,207-211,273-278. La transferencia desde non-degree depende de admisión y nota B o superior.

## Effects
- En dev/SoT/deep-research/uf.mso.1/ quedan _chapters/{anatomy,histopath}.{courses,syllabus,bibliography}.UF.md, _chapters/routes.graduate.UF.md, references.add.bib (11 claves nuevas, UF2026q a UF2026aa), urls.tsv y PENDING.md. Candidatos en inglés y copias externas para revisión del coordinador. Sin bloque de Physiology, integración, render ni mutaciones de Git.

## Blocker
none

## Next
none

## Status
DONE
