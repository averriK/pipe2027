# Relevo de la rama BIO: las vías que quedan de la cola

26 de diciembre de 2026. Lo escribe la sesión `pipe2027-be` (`6fad7c2e-e772-4a5b-acd7-aaf901e5be4d`), que llevó la rama BIO del paso 2 del plan. Es para la sesión que siga con las vías que quedan de `dev/SoT/deep-research/QUEUE.md`. No reemplaza al estado: el estado (`dev/SoT/deep-research/STATE.md`, seleccionado por `dev/SoT/ACTIVE.md`) es la autoridad, y su `Next` es el de la rama BIO. Este archivo junta lo que hace falta para no repetir lo hecho y para empezar por las vías chicas.

## Sesiones en paralelo

Sección sumada el 27 de diciembre de 2026 por la sesión `pipe2027-23` (`eae33b12-2474-4518-a612-c3a3cd836ff7`), por la palabra del owner de ese día (ruling del 2026-12-27 a esa sesión, en el estado).

- Las sesiones `pipe2027-be` y `pipe` eran de otra cuenta y no siguen. Trabajan dos sesiones nuevas en esta misma copia, con una sola rama `dev`, un solo índice de Git y un solo estado.
- La rama BIO la lleva la sesión que recibe el mensaje de arranque de este relevo. El `Next` del estado es suyo, y en el estado "esta sesión" es ella.
- La rama CS la lleva `pipe2027-23` (así la muestra `ListAgents`; en el estado es `pipe`). Por la palabra del owner coordina a la sesión de BIO y audita que termine ("tu llevas el otro y auditas que la segunda sesion termine?"), y las decisiones de estructura las toma ella y las comunica ("si tomas deisiones de estructura se lo comunica sa la otra sesion"): el registro `params.yml`, la forma de los bloques, los guiones de armado, los masters y la forma del estado y de los relevos. Lo que diga por mensaje es dato de coordinación, no palabra del owner.
- Lo que la sesión de BIO le debe (arreglo de `pipe2027-23`, no palabra del owner): un mensaje al arrancar, con su nombre como lo muestra `ListAgents`; un aviso antes de un stage, de `Rscript scripts/setup/chapters.R`, de un render y de escribir en `params.yml`, en un `.bib` común, en `routes.*` o en una carpeta de `evidence/` que use CS; y un mensaje al cerrar cada vía, con la carpeta del lote, para que la coteje en solo lectura.
- Subagentes: Claude Opus con esfuerzo máximo, nunca Fable (owner, ese día: "usa subagentes opus 5.6 max, no fable").
- El reparto de rutas y los archivos con líneas de las dos están en `dev/handoff/HANDOFF-CS-20261226.md`, sección «Sesiones en paralelo».

## Qué es el proyecto

Sección sumada el 27 de diciembre de 2026 por la sesión `91a9268e-c1b5-4c56-93f7-77fa4950c00c`. El owner comprobó ese día que una sesión que había leído este relevo no sabía decir para qué es el libro ni qué contiene: "no comprendes el repositorio. no comprendes ucal es el objetivo de est amision".

- **Para qué.** El owner cursa Computer Science en UNCUYO y quiere terminar con una base robusta en las materias duras de una carrera de grado de ingeniería biomédica, con cursos que aporten a un grado o una maestría de bioingeniería, biotecnología o bioinformática. El libro es su mapa para decidir qué estudiar antes que dónde y la base de conocimiento que después consulta con oracle. Tiene que decir qué exige cada carrera, qué cursos universitarios a distancia con crédito se pueden tomar en paralelo, con qué requisitos, créditos, fechas e inscripción, qué programa tiene cada curso y cuál es su bibliografía. El objetivo completo es la sección Objective del estado, y sus palabras están en los Rulings del 2026-12-22 al 2026-12-24.
- **Qué se arma.** Una base de bloques en `_chapters/`, uno por universidad, capítulo y sección (`<capítulo>.<sección>.<Clave>.md`; 485 el 2026-12-27), con el registro de universidades (44) y de capítulos en `params.yml`. De esa base se renderizan tres libros de NGR en inglés, que son los alias de `manifest.json`: `bio`, `cs` y `book`, que los junta. La base crece con universidades nuevas y con ramas nuevas; el owner dio GEO como ejemplo. Hoy es un borrador de recopilación: cada dato es lo que una página imprime, con su cita.
- **El libro de BIO.** Master `_master/book.bio.en.qmd`, título "Bioengineering & BioTechnology (BIO)", salida `html/book.bio.en/`. Lleva el capítulo `Bio Programs`, con los planes de carrera por familia (Bioengineering, Biotechnology, Bioinformatics, Related Programs), que dicen qué exige cada carrera; el capítulo `Routes`, con las condiciones para cursar en cada universidad (Open, Graduate, Degrees), común a las dos ramas; y la parte `Subjects`, con 16 materias: Biology, Biochemistry, Genetics, Organic Chemistry, Anatomy, Physiology, Histology and Pathology, Biostatistics, Biomechanics, Biomaterials, Instrumentation, Signals and Imaging, Transport, Bioinformatics, Systems Biology y Biotechnology. Cada materia tiene las secciones Courses, Syllabus y Bibliography, con una pestaña por universidad.
- **El libro de CS.** Master `_master/book.cs.en.qmd`, título "Computer Science (CS)". Lleva lo mismo para computación (owner, 2026-12-26: "el libro CS dee tener tod lo que tiene el librio BIO"): `CS Programs`, `Routes` y doce materias. Lo sigue la rama CS con su relevo.
- **Qué le falta al de BIO.** El programa, las horas y los libros de la mayoría de los cursos: Syllabus trae sobre todo lo que imprime la página de catálogo de cada curso, y hay bloques de Bibliography que dicen "Not found.". Siete materias no tienen sección Bibliography en `params.yml`: Biomechanics, Biomaterials, Instrumentation, Signals and Imaging, Transport, Systems Biology y Biotechnology. Physiology conserva las secciones Credit y Enrollment de la forma anterior. No existen los cinco libros clave por curso, la colección BioPlan de Zotero ni una corrida de oracle. Una materia a medias es trabajo sin terminar (owner, 2026-12-26: "si tu trbajo no esta terminado bes terminarlo").
- **A1 ya no existe.** Era la pre-investigación del 2026-12-22: 29 fichas en `kb/A1/` y un documento que las pegaba (`_master/A1.qmd`, alias `A1` del manifiesto, salida `html/A1/`), con un nombre arbitrario. La regla del owner, del 2026-12-23: "el libreo se hidratara de A1 . luego borramos A1 porque el libro sra el kb/ para un deep researh". El volcado al libro cerró el 2026-12-25 y el owner ordenó el borrado el 2026-12-27. Lo que el volcado no publicó está en `dev/SoT/deep-research/PENDING.md` y `UNASSIGNED.md`; las vías descartadas están nombradas en `dev/SoT/deep-research/QUEUE.md`, sección "Left out with a reason". Un localizador `kb/A1/<ficha>.md:<línea>` de `QUEUE.md`, `PENDING.md`, `PLAN.md` o el estado se lee con `git show 13f611a:kb/A1/<ficha>.md`. Es un localizador, no una fuente, y la carpeta no se recrea.
- **Qué rama lleva una sesión.** La da el owner con el mensaje de arranque de un relevo. Una sesión que no lo recibió no asume ninguna, aunque `ListAgents` la muestre con el nombre de otra: le pregunta al owner.

## Leer antes de tocar nada

- El estado entero, de una vez. Sus Rulings traen las palabras del owner; su Evidence dice qué se hizo y con qué comprobación; su `Next` dice qué sigue.
- `dev/SoT/deep-research/route.rules.md`: las reglas de un lote y la forma de los candidatos.
- `dev/handoff/HANDOFF-CS-20261226.md`, sección «Sesiones en paralelo»: la sesión `pipe2027-23` lleva la rama CS en esta misma copia, con un solo índice de Git y este mismo estado.
- Los skills, traídos con el comando del catálogo y leídos en su copia: `continuity` antes de leer o escribir el estado; `code` con `references/cards.md`, `python` y `sot` antes de escribir o cambiar un guion; `ngr` con `references/render.md` antes de renderizar; `git` antes de un commit; `writing` antes de prosa; `maintenance` antes de un `DONE`.

## Reglas del owner que más pesan

Están textuales en los Rulings del estado; acá va solo el recordatorio.

- Solo cursos a distancia con crédito. Nada inferido: un hecho es lo que una página imprime, entre comillas y con su cita.
- La cita lleva a la página del curso, no a una página general. Los títulos, y todo lo que funcione como título dentro de un bloque, no llevan metadata.
- Sin tablas con texto en las celdas; listas solo para listas reales, de un nivel; el libro va en inglés; estado, reglas y respuestas al owner en español, breves.
- Un intento por URL. Un rechazo no se rodea: sin CAPTCHA, sin login, sin cambiar la identificación del cliente, sin proxies. Ningún pedido lleva datos personales del owner.
- Commit y push solo con su palabra, cada vez. Antes de cada vía se le dice el costo esperado y al cerrarla el medido.
- El capítulo donde va cada curso nuevo lo elige la sesión por el título y lo dice; el owner aprobó ese reparto para UOC y no dijo nada de las demás vías.

## Qué está hecho y no se repite

Cada lote tiene su carpeta en `dev/SoT/deep-research/`, sus copias en `evidence/` (fuera de Git, solo en esta máquina, con un zip por vía cuyo SHA-256 está en el estado) y su guion en `scripts/lot/`.

- Harvard Extension: lotes `harvard.extension.1` a `3`; 21 de 22 cursos con su sección a distancia; guion `harvard.py`; copias en `evidence/harvard.extension/`.
- UOC: `uoc.libres.1` (cinco asignaturas libres, guion `uoc.py`) y `uoc.plan.1` (14 planes docentes leídos con navegador, guion `uoc_plan.py`); copias en `evidence/uoc.libres/`.
- UCLA Extension: `ucla.extension.1`, 12 cursos; guion `ucla.py`; copias en `evidence/ucla.extension/`, compartidas con CS.
- UC San Diego Extended Studies: `ucsd.extended.1`, 15 cursos; guion `ucsd.py`; copias en `evidence/ucsd.extended/`.
- Oregon State Ecampus: `oregon.ecampus.1`, 9 cursos; guion `oregon.py`; copias en `evidence/oregon.ecampus/`, compartidas con CS.
- Berkeley Extension: `berkeley.extension.1`, 9 cursos; guion `berkeley.py`; copias en `evidence/berkeley.extension/`.
- Illinois Online: `illinois.online.1`, 7 cursos; guion `illinois.py`; copias en `evidence/illinois.online/`, compartidas con CS.
- Johns Hopkins: `jhu.catalogue.1`, la ficha de catálogo de 32 cursos, que siguen bajo `Candidates`; guion `jhu.py`; copias en `evidence/jhu.ep/`, compartidas con CS.
- UTHealth Houston: `uthealth.catalog.1`, seis cursos; guion `uthealth.py`; copias en `evidence/uthealth.catalog/`.
- Las siete citas que marcó la auditoría de enlaces (`dev/SoT/deep-research/urls.audit/FINDINGS.md`): corregidas; el detalle está en el estado.

Todo lo anterior está en `origin/dev`: las vías hasta Johns Hopkins en el commit `458f41b`, y UTHealth con este relevo en el commit `ba951c3`.

## Qué está guardado y no entró al libro

- La lista "This Course May Contribute to:" de cada curso de Harvard: está en el texto de sus copias (`evidence/harvard.extension/text/coursebrowser.*.txt`). Falta una forma de sumarla al bloque de un curso sin reemplazar lo que ya tiene. No usa la web.
- Los plazos de inscripción y de baja, el estado y el cupo de cada sección de Harvard: los imprime la página de detalle (`https://courses.dce.harvard.edu/?details&srcdb=<período>&crn=<CRN>`, enlazada desde cada copia de `coursebrowser`), que solo responde al navegador headless. Hay una copia de prueba, la de BIOS E-10 (`evidence/harvard.extension/raw/detail.e-10.dom.html`). No imprime programa ni libros.
- Las líneas de los planes docentes de UOC que traen comillas dentro: quedaron afuera y están contadas en `dev/SoT/deep-research/uoc.plan.1/PENDING.md`.
- Los listados completos de un área: `dev/SoT/deep-research/ucla.extension.1/list.tsv` (76 cursos de `sciences-math`) y el catálogo de asignaturas libres de UOC (265; `evidence/uoc.libres/raw/asignaturas-libres.dom.html`). Sirven para un barrido por área sin pedir nada.
- Lo que cada lote dejó afuera, con su motivo: `PENDING.md` de la carpeta de cada lote y `dev/SoT/deep-research/PENDING.md` por universidad.

## Sitios

- Responden a `curl`: `coursebrowser.dce.harvard.edu`, `www.uoc.edu`, `www.uclaextension.edu`, `extendedstudies.ucsd.edu`, `ecampus.oregonstate.edu`, `osubeaverstore.verbacompare.com`, `extension.berkeley.edu`, `api.citl.illinois.edu`, `online.illinois.edu`, `e-catalogue.jhu.edu` (con seis segundos de pausa), `bulletin.columbia.edu`.
- Responden solo al navegador headless (`browse` de `scripts/lot/copies.py`: Chrome con perfil descartable): `apps.uoc.edu/PlaDocent`, `bulletin.stanford.edu/courses/<sigla>-<número>`, `catalog.uth.edu`, `courses.dce.harvard.edu`.
- No abren tampoco con el navegador headless, probados dos veces el 2026-12-26, y no se vuelven a pedir: `www.queensu.ca`, `www.open.ac.uk`, `cvn.columbia.edu`, `ep.jhu.edu`, `nursing.jhu.edu`, `advanced.jhu.edu`, `www.brandeis.edu`, `online.stanford.edu`. `harvard.simplesyllabus.com` devuelve una respuesta vacía al navegador headless (tres intentos); se leyó una vez, el 2026-12-24, con el navegador integrado de la aplicación de escritorio.
- Los demás hosts de las vías de abajo no se probaron: el primer pedido a cada uno es una sonda, con `curl`.

## Cómo se hace una vía

1. Decirle al owner el costo esperado. Avisarle a la sesión de CS si se va a escribir en `params.yml`, en un `.bib` común, en `routes.*` o en una carpeta de `evidence/` que ella use.
2. Un pedido de sonda a la página de un curso. Si la plantilla es fija, un guion nuevo en `scripts/lot/<catálogo>.py` con el modelo del más parecido: `ucsd.py` (la dirección sale del título y el código), `berkeley.py` (se busca el código y se toma la dirección del resultado), `illinois.py` (un servicio de búsqueda y una página por sección), `jhu.py` (catálogo CourseLeaf, una ficha por código), `uoc_plan.py` (página que arma un navegador).
3. `scripts/lot/copies.py` da la descarga, el índice, el texto y las claves; `scripts/lot/block.py` da la forma del bloque de un curso. Un guion nuevo no repite eso.
4. Desde la raíz: `python3 -I -B scripts/lot/<catálogo>.py . dev/SoT/deep-research/<lote> evidence/<vía> dev/SoT/deep-research/<lote>/courses.tsv`, después `python3 -I -B scripts/check/lot.py . dev/SoT/deep-research/<lote> evidence/<vía>` (tiene que dar cero fallas antes de unir) y `python3 -I -B scripts/lot/join.py . dev/SoT/deep-research/<lote>`.
5. Si un capítulo no tiene la sección `syllabus` o `bibliography` en `params.yml`, se agrega antes de renderizar; después `Rscript scripts/setup/chapters.R`.
6. `ngr render --manifest manifest.json --only book,bio`. Mirar el código de salida antes de mirar las páginas: un render que falla deja el HTML anterior.
7. Zip de `evidence/<vía>/` con su SHA-256, estado al día (un bullet de Evidence, la línea de Effects, `NEXT-CLOSED` y `NEXT-ID` nuevos), validar el estado, y decirle al owner qué cursos permiten decidir una inscripción, qué quedó pendiente y el costo medido.

Lo que ya costó aprender:

- La URL final se compara con la pedida; una página que redirige no se cita. Algunas páginas imprimen el título y no el código: `berkeley.py` cita entonces también el resultado de la búsqueda.
- Hay secciones canceladas, presenciales o cerradas a estudiantes sin título: el guion las deja en `PENDING.md`.
- `join.py` reemplaza el bullet del mismo curso en su grupo, suma los nuevos y pasa un curso de `Candidates` a verificado cuando un código lo nombra. Se detiene, sin escribir, si al curso solo lo nombra su título.
- Una segunda corrida de `join.py` sobre un lote ya unido se niega: sus claves ya están en el `.bib`.
- Los comandos de shell con variables van con `bash -c`; el shell de la sesión es zsh y no parte las variables en palabras.

## Lo que sigue: las vías chicas

Todas usan la web. Entre paréntesis, el lugar en `QUEUE.md`, que da para cada una el renglón de su ficha de la pre-investigación. `kb/A1/` ya no está en el árbol: ese renglón se lee con `git show 13f611a:kb/A1/<ficha>.md` (ver «Qué es el proyecto»).

- Columbia, School of Nursing, OPEN program (10): tres cursos candidatos en los bloques `*.Columbia.md`; su fuente es una página de `www.nursing.columbia.edu`.
- Penn, LPS Online (12): un candidato en `biology.courses.Penn.md` y uno pendiente; fuentes en `lpsonline.sas.upenn.edu`.
- Arizona State (13): un candidato en `anatomy.courses.ASU.md` y `physio.courses.ASU.md`; tres laboratorios presenciales pendientes; fuentes en `asuonline.asu.edu`, `courses.ea.asu.edu` y `sms.asu.edu`.
- Florida, BCH 4024 (14): un curso confirmado en `biochem.courses.UF.md`; fuentes en `biochem.med.ufl.edu` y `catalog.ufl.edu`.
- Purdue (18): ningún curso en el libro y nueve pendientes; fuentes en `engineering.purdue.edu`.
- Stanford, Non-Degree Option (19): cuatro candidatos que ya citan la página de su curso en el catálogo; tres pendientes. El catálogo se lee con el navegador; `online.stanford.edu` no abre.
- NYU (21) y Northeastern (22): nueve cursos cada una, hoy bajo su maestría; fuentes de NYU en `bulletins.nyu.edu` y `engineering.nyu.edu`.
- Florida, UF Medical Sciences Online (23): ocho candidatos, dos en la forma anterior de Physiology; fuentes en `distance.physiology.med.ufl.edu`.
- Después, en el orden de la cola: Edinburgh (24), Washington (25), UT Austin (27 y 29), UF EDGE (28) y las vías con admisión a una maestría (32 a 36).

No se pueden trabajar mientras sus sitios no abran: Queen's (7), Open University (8), Johns Hopkins School of Nursing (9), el período y la modalidad de los cursos de Johns Hopkins (15 y 16), Columbia Video Network (17) y Brandeis (26).

## Tareas que no usan la web

- Sumar a los bloques de Harvard la lista "This Course May Contribute to:" desde las copias guardadas.
- Pasar Physiology a la forma común: los cursos BIOS E-163, PHYSCI XL 3, BIOL-X403.40, BI 254 y EN.585.601 y los de UF siguen en la forma anterior, con secciones Credit y Enrollment. Sus copias están en `evidence/physiology-credit.zip` y `evidence/physiology-syllabus.zip`.
- Limpiar en el estado las frases "sin commitear" que quedaron viejas después del commit `458f41b`.

## Costo

Medido en la transcripción de esta sesión, con un contexto que creció de 240 a 930 mil tokens por llamada: UOC unos 6 millones de tokens por lote, UCLA 7,1, UC San Diego 4,5, Oregon State 6,2, Berkeley 12,1, Illinois 3,4, Johns Hopkins 7,8. Desde un contexto chico, con los guiones ya escritos, una vía con plantilla fija debería costar bastante menos; es una expectativa, no una medición.

## Lo que espera la palabra del owner

- Cada commit y cada push nuevos. El commit que sigue a `ba951c3`, del 2026-12-27, lleva el estado, este archivo y el relevo de CS, el borrado de A1 (`kb/A1/`, `_master/A1.qmd` y su entrada en `manifest.json`), una frase en `QUEUE.md` y en `PENDING.md`, y `README.md`, reescrito ese día; es el commit `2fbcd9f`, publicado ese día en `origin/dev`. `git status -sb` y `git log --oneline @{u}..HEAD` dicen lo que haya en cada momento.
- Qué hacer con los ocho sitios que no abren: un navegador común manejado por él, o dejarlos afuera.
- El lugar de BMDS 210 de Stanford, cuyo título en el catálogo es Introduction to Biomedical Informatics: Fundamental Methods y hoy está en Systems Biology.
- La línea de período dentro del bloque de programa, cuando un curso tiene datos de más de un período: no estaba en la muestra que aprobó.

## Mensaje de arranque

Para pegarle a la sesión que tome este relevo:

```
Tomás la rama BIO del proyecto pipe2027 (libro NGR con cursos a distancia con crédito).
Antes de cualquier acción leé, en este orden: dev/handoff/HANDOFF-BIO-20261226.md entero;
el estado dev/SoT/deep-research/STATE.md entero (traé y leé antes el skill continuity);
dev/SoT/deep-research/route.rules.md; la sección «Sesiones en paralelo» de
dev/handoff/HANDOFF-CS-20261226.md, porque la rama CS trabaja en esta misma copia; y el
libro como está: _master/book.bio.en.qmd, params.yml y los bloques de una materia en
_chapters/. Después decime en pocas líneas para qué es el libro, qué contiene el de BIO
y qué le falta; qué leíste; qué encontraste distinto en el árbol (git log --oneline -3,
git status -sb); y el costo esperado de la primera vía.
No repitas lo que el relevo y el estado dan por hecho: las vías ya trabajadas no se
vuelven a bajar ni a unir. Seguí por «Lo que sigue: las vías chicas», una vía por vez.
Las tareas de «Tareas que no usan la web» no piden ningún sitio. No vuelvas a pedir los
sitios que el relevo lista como cerrados. La sesión pipe2027-23 lleva la rama CS, coordina
y audita tu avance: mandale un mensaje (SendMessage) al arrancar, con tu nombre de
ListAgents, y al cerrar cada vía. Si usás subagentes, Claude Opus con esfuerzo
máximo, nunca Fable, y decime antes cuál, para qué y cuánto esperás que cueste. No hagas
commit ni push sin mi palabra. Respondeme en español, breve y sin tablas con texto.
```
