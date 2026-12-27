## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/stanford.ndo.1/`, el programa de los cursos BMDS de Stanford que el libro ya cita y la ficha de tres cursos pendientes, por la vía "Non-Degree Option (NDO)" (lugar 19 de `dev/SoT/deep-research/QUEUE.md`), leídos en las páginas públicas del catálogo de Stanford, con las copias de lo leído en `evidence/stanford.ndo/`. El hijo no toca el libro: el coordinador integra los candidatos y comprueba el render.

## Rulings
- Owner, 2026-12-27, textual, al coordinador (sesión `pipe2027-b6`, rama BIO): "lanza los subagtentes codex astra". El ejecutor de este lote es Codex (`codex exec`, con el modelo y el esfuerzo de su configuración).
- Las reglas de este lote están en `dev/SoT/deep-research/route.rules.md`, entero y con su sección final "Reglas de forma del 2026-12-27", y obligan como este estado: se leen antes de la primera acción. Donde este estado dice otra cosa, vale este estado.
- Ficha de la vía: `kb/A1/stanford.md`, que ya no está en el árbol: se lee entera con `git show 13f611a:kb/A1/stanford.md`. Es un localizador y no una fuente: un hecho es lo que imprime una página leída.
- Clave de la universidad en `params.yml`: `Stanford`. Bloques a leer: `_chapters/*.courses.Stanford.md`, `_chapters/*.syllabus.Stanford.md` y `_chapters/routes.graduate.Stanford.md`; los bloques `bio.*` y `cs.*` son planes de carrera y no se leen. Claves de cita: `grep` en `bib/Stanford.bib`. Nombre de la vía en el libro, que los candidatos repiten tal cual: `**Non-Degree Option (NDO)**`.
- Cursos que el libro ya tiene bajo `**Candidates**`, cada uno citando la página de su curso en el catálogo: BMDS 210 (`sysbio`, clave `Stanford2026i`), BMDS 214 (`bioinf` y `sysbio`, `Stanford2026j`), BMDS 224 (`genetics`, `Stanford2026k`) y BMDS 260 (`signals`, `Stanford2026l`). Sus páginas ya están copiadas en `evidence/stanford.ndo/` (estado `browser` en `index.tsv`): de esas copias, sin ningún pedido, sale el bloque de programa de BMDS 210, BMDS 224 y BMDS 260 con lo que su página imprime (BMDS 214 ya lo tiene) y se comprueba el bullet de los cuatro.
- Cursos pendientes, conocidos solo por resúmenes de búsqueda: EE 369B, EE 225 y BIOE 103. Se lee la página de cada uno en el catálogo, `https://bulletin.stanford.edu/courses/<sigla>-<número>` en minúsculas (`ee-369b`, `ee-225`, `bioe-103`). Capítulo que eligió el coordinador por lo que se sabe de cada curso, sin validar: EE 369B y EE 225 en `signals`, BIOE 103 en `physio`. Si el título que imprime la página no es de ese capítulo, el curso va a `PENDING.md` con su título impreso y no se escribe su candidato.
- Navegador: `bulletin.stanford.edu/courses/` responde solo a un navegador. En este lote sus páginas se leen con `browse` de `scripts/lot/copies.py` (Chrome headless con perfil descartable, sin cuenta), una página por curso. `online.stanford.edu` y `cgoe.stanford.edu` no se piden: ya rechazaron la lectura. Cualquier otro host público de Stanford se prueba una vez con `fetch`.
- Qué cursos se dictan por la vía NDO y en qué trimestre lo imprime `online.stanford.edu`, que no abre: por eso los cursos de este lote van bajo `**Candidates**`, salvo que una página leída imprima su oferta vigente a distancia.
- Límites: 70 llamadas a herramientas; sin mutaciones de Git; no se le pregunta nada al owner; ningún pedido lleva datos personales. Otras sesiones trabajan en esta copia: no se escribe nada fuera de `dev/SoT/deep-research/stanford.ndo.1/` y `evidence/stanford.ndo/`.
- Comprobación antes de cerrar: `python3 -I -B checks/lot.py . dev/SoT/deep-research/stanford.ndo.1 evidence/stanford.ndo` tiene que terminar con `'failures': 0`.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"python3 -I -B checks/lot.py . dev/SoT/deep-research/stanford.ndo.1 evidence/stanford.ndo dio 54 citas, 33 elementos y 0 fallas. grep -F encontró las 54 citas en un solo renglón cada una. 119 pendientes sin duplicados y 12 URL de trabajo presentes en el índice.","id":"stanford-ndo-lot-1"}
- `evidence/stanford.ndo/index.tsv`, SHA-256 `683cc42566c70b3b91e67031ee30d78824f78ede17cb54a086a7eb3f5b3238f8`. Las 13 filas coinciden en URL, bytes y SHA-256 con sus registros y archivos. No repetir los cinco pedidos del 26 ni los ocho del 27. En tres tandas se agregaron tres páginas del catálogo con browse y cinco lecturas con fetch, una por cada otro host. Ningún rechazo nuevo. Los rechazos previos de online.stanford.edu y cgoe.stanford.edu se respetaron. El horario de EE 225 en navigator.stanford.edu dio 200 sin la ficha en el texto (JavaScript). Los listados de med y sts no acreditan una sección NDO.
- Ninguna oferta a distancia vigente por NDO en las páginas leídas. Siete cursos candidatos según la regla de este lote. In Person es la modalidad principal que define el catálogo, sin afirmar exclusividad. Solo BMDS 224 indica World Wide Web. Salvo BIOE 103 no hay período de dictado identificado. Líneas de las copias en `evidence/stanford.ndo/text/`:
- BMDS 210, Graduate, 3 unidades, sin libros identificados. Descripción, temas y preparación recomendada (CS 107). Spring es frecuencia habitual, no un trimestre confirmado. Se conserva sysbio y el título del catálogo. `bulletin.bmds-210.dom.txt` 5, 21–35, 51–59.
- BMDS 214, Graduate, 1–4 unidades, sin libros identificados. Dos bullets cotejados (bioinf y sysbio). Programa existente sin reemplazo por alcance del lote. La línea 23 incluye también el temario y el requisito firme CS 106B que no están en el bloque existente. `bulletin.bmds-214.dom.txt` 5, 23–27, 53–61.
- BMDS 224, Graduate, 3 unidades, sin libros identificados. Descripción, videos, pruebas cortas, lecturas, presentaciones, problemas, proyecto y requisitos. `bulletin.bmds-224.dom.txt` 5, 21–25, 51–59.
- BMDS 260, Graduate, 3 unidades, sin libros identificados. Descripción, temas, casos, proyecto, consentimiento para 3 unidades, requisitos y recomendaciones. `bulletin.bmds-260.dom.txt` 5, 23–27, 53–61.
- EE 369B, Graduate, 3 unidades. Descripción y recomendación EE 261 o equivalente en `bulletin.ee-369b.dom.txt` 5, 21–25, 51–59 y 74–99. En `web.ee-369b.syllabus.txt` 29–75 figuran EE261 como pre o correquisito, clases en aulas, 3 objetivos, 2 exámenes, 4 componentes con peso, 7 temas incluido laboratorio de RM y 1 libro listado de D. Nishimura. Sin año ni trimestre. No atribuir esas fechas a la oferta actual.
- EE 225, Graduate, 3 unidades, sin libros identificados. Descripción y temas en `bulletin.ee-225.dom.txt` 5, 22–26 y 52–60.
- BIOE 103, Undergraduate, 4 unidades, sin libros identificados. Descripción y preparación sugerida en `bulletin.bioe-103.dom.txt` 5, 13–17, 43–51 y 68–137. En `explorecourses.bioe-103.schedule.txt` 36–53 constan 2026-2027 Spring, sección 01 LEC y 02 DIS del 29 de marzo al 2 de junio de 2027. Su nivel de grado deja pendiente la elegibilidad para NDO.

## Effects
- Diez bloques en `_chapters/` del lote (5 courses, 4 syllabus, 1 bibliography), `urls.tsv`, `references.add.bib` (Stanford2026m–q) y `PENDING.md`. Los candidatos usan solo la modalidad principal del catálogo. Integrar las fichas modificaría las menciones de distance learning con Stanford2026f en BMDS 210, 214 y 260. No se tocó el libro.
- 51 llamadas a herramientas de esta sesión (invocaciones de functions.exec, incluido el cierre). Sin mutaciones de Git ni render. El coordinador conserva el cotejo independiente y la integración.

## Blocker
none

## Next
none

## Status
DONE
