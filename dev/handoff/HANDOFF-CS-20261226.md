# Relevo de la rama CS

26 de diciembre de 2026 · `pipe2027` · `dev` · corregido después de la prueba en frío · corregido otra vez el 27 de diciembre

De la sesión `pipe`, que cierra, para la sesión que toma la rama CS. Lo pidió el owner ese día: "commit push y vamos cerrando esta sesion para retomar con otra sesion. deja un handoff par ael proximo agente. recuerda que hay otro agente en este repo"; al recibirlo como una sección del plan, "deja el handoff escrito en este repo. en handoff. deja claro que seran dos sesiones trabajando en paralelo aqui"; y al recibir este archivo, "dudo de tu handoff. auditalo con codex para ver si funcionara sin contexto".

Este archivo y `dev/SoT/deep-research/STATE.md` son todo el relevo. Quien lo toma no tiene la conversación de la sesión anterior y puede no tener su memoria ni sus archivos temporales. Lo que no está escrito en el repositorio no se supone: se le pregunta al owner. Las cantidades se midieron en el repositorio el 2026-12-26. `dr/` abrevia `dev/SoT/deep-research/`.

Prueba en frío: Codex leyó este archivo como una sesión sin contexto, en solo lectura y sin red (`dr/handoff.cs.audit/FINDINGS.md`). Dictamen: "Funciona con estas correcciones". La sesión que cierra cotejó sus ocho hallazgos con el repositorio y los aplicó acá. Los que tocaban líneas de la sesión de BIO en el estado los corrigió ella. Ese informe no hace falta leerlo.

Corrección del 27 de diciembre, de la sesión `91a9268e-c1b5-4c56-93f7-77fa4950c00c`, sin prueba en frío: la sección «Qué es el proyecto», el borrado de A1 y tres datos vencidos (el `Next` del estado, la sesión de BIO y la cantidad de bloques). El owner comprobó ese día que una sesión que había leído los dos relevos no sabía decir para qué son los libros ni qué contienen: "no comprendes el repositorio. no comprendes ucal es el objetivo de est amision".

Corrección del 28 de diciembre, de la sesión `pipe2027-23`, sin prueba en frío: solo las rutas de los cotejos, que por orden del owner pasaron de `checks/` a `scripts/check/`. Ese día los tres registros del libro (`courses.tsv`, `books.tsv` y `rankings.tsv`) pasaron de la raíz a `_local/`. Lo demás de este archivo no se revisó.

Segunda corrección del 27 de diciembre, de la sesión `pipe2027-23` (`eae33b12-2474-4518-a612-c3a3cd836ff7`), que tomó la rama CS ese día, sin prueba en frío: el primer bullet de «Sesiones en paralelo» (quién lleva cada rama y quién coordina), una línea en «Estado al cerrar», las rutas de la sesión de BIO y el peso del estado.

## Qué es el proyecto

- **Para qué.** El owner cursa Computer Science en UNCUYO y quiere terminar con una base robusta en las materias duras de una carrera de grado de ingeniería biomédica, con cursos que aporten a un grado o una maestría de bioingeniería, biotecnología o bioinformática. Los libros son su mapa para decidir qué estudiar antes que dónde y la base de conocimiento que después consulta con oracle. Tienen que decir qué exige cada carrera, qué cursos universitarios a distancia con crédito se pueden tomar en paralelo, con qué requisitos, créditos, fechas e inscripción, qué programa tiene cada curso y cuál es su bibliografía. El objetivo completo es la sección Objective del estado, y sus palabras están en los Rulings del 2026-12-22 al 2026-12-24.
- **Qué se arma.** Una base de bloques en `_chapters/`, uno por universidad, capítulo y sección (`<capítulo>.<sección>.<Clave>.md`; 485 el 2026-12-27), con el registro de universidades (44) y de capítulos en `params.yml`. De esa base se renderizan tres libros de NGR en inglés, que son los alias de `manifest.json`: `bio`, `cs` y `book`, que los junta. La base crece con universidades nuevas y con ramas nuevas; el owner dio GEO como ejemplo. Hoy es un borrador de recopilación: cada dato es lo que una página imprime, con su cita.
- **El libro de CS.** Master `_master/book.cs.en.qmd`, título "Computer Science (CS)", salida `html/book.cs.en/`. Lleva el capítulo `CS Programs`, con seis planes de carrera (Edinburgh, Harvard, Johns Hopkins, MIT, Stanford, UT Austin), que dicen qué exige la carrera; el capítulo `Routes`, con las condiciones para cursar en cada universidad (Open, Graduate, Degrees), común a las dos ramas; y la parte `Subjects`, con doce materias: Programming, Discrete Mathematics, Algorithms, Theory of Computation, Computer Architecture, Operating Systems, Networks, Databases, Software Engineering, Security, Data Science y Artificial Intelligence. Cada materia tiene las secciones Courses, Syllabus y Bibliography, con una pestaña por universidad.
- **El libro de BIO.** Master `_master/book.bio.en.qmd`, título "Bioengineering & BioTechnology (BIO)". Lleva `Bio Programs` (los planes por familia: Bioengineering, Biotechnology, Bioinformatics, Related Programs), el mismo `Routes` y 16 materias, de Biology a Biotechnology. Lo sigue la rama BIO con su relevo, `dev/handoff/HANDOFF-BIO-20261226.md`.
- **Qué le falta al de CS.** Está en «Misión» y en «Lo que no existe».
- **A1 ya no existe.** Era la pre-investigación del 2026-12-22, de BIO: 29 fichas en `kb/A1/` y un documento que las pegaba (`_master/A1.qmd`, alias `A1` del manifiesto, salida `html/A1/`), con un nombre arbitrario. La regla del owner, del 2026-12-23: "el libreo se hidratara de A1 . luego borramos A1 porque el libro sra el kb/ para un deep researh". El volcado al libro cerró el 2026-12-25 y el owner ordenó el borrado el 2026-12-27. Un localizador `kb/A1/<ficha>.md:<línea>` de `dr/QUEUE.md`, `dr/PENDING.md`, `dr/PLAN.md` o el estado se lee con `git show 13f611a:kb/A1/<ficha>.md`. Es un localizador, no una fuente, y la carpeta no se recrea.
- **Qué rama lleva una sesión.** La da el owner con el mensaje de arranque de un relevo. Una sesión que no lo recibió no asume ninguna, aunque `ListAgents` la muestre con el nombre `pipe`: le pregunta al owner.

## Misión

Seguir el libro de Computer Science, que tiene que llevar lo mismo que el de BIO (owner, 2026-12-26: "el libro CS dee tener tod lo que tiene el librio BIO. Carreras, programas, planes, proramas de cursose tc."): las carreras con sus planes, las vías y, por materia, los cursos a distancia con crédito, su programa y su bibliografía. Hoy tiene doce materias y seis catálogos. Le faltan el programa y los libros de casi todos los cursos y más universidades por materia. Una materia a medias es trabajo sin terminar (owner, ese día: "si tu trbajo no esta terminado bes terminarlo").

## Sesiones en paralelo

Va antes que todo lo demás porque cada escritura en el repositorio depende de esto.

- **Desde el 27 de diciembre.** Owner, ese día, a la sesión `pipe2027-23`: "las ssesiones pipe y pipe-be eran de otra cuenta ahora abrios dos sesiones firescas aqui", "lllevate la rama mas avanzada que termine primero par qpode puedas coordinar al otra sesion", "tu llevas el otro y auditas que la segunda sesion termine?", "si tomas deisiones de estructura se lo comunica sa la otra sesion" y "usa subagentes opus 5.6 max, no fable". Entonces: `pipe` y `pipe2027-be` no existen más. La rama CS la lleva `pipe2027-23` (así la muestra `ListAgents`), que en el estado sigue siendo `pipe`. La rama BIO la lleva la sesión nueva que recibió el mensaje de arranque del relevo de BIO: su nombre es el que diga su primer mensaje, y donde esta sección dice `pipe2027-be` es ella. Lo que cambia de los bullets de abajo: la sesión de CS coordina a la de BIO y audita que termine, y las decisiones de estructura (el registro `params.yml`, la forma de los bloques, los guiones de armado, los masters, la forma del estado y de los relevos) las toma la de CS y se las comunica a la de BIO por mensaje y en el estado. Arreglo de `pipe2027-23`, no palabra del owner: la sesión de BIO le avisa al arrancar y al cerrar cada vía, con la carpeta del lote; la de CS coteja ese cierre en solo lectura (`scripts/check/lot.py` sobre el lote, el zip y su SHA-256, el estado válido, `git status -sb`), asienta el resultado en el estado y se lo dice al owner. No cambia lo demás: un estado, un `Next` que es de BIO, un índice de Git y los avisos antes de cada escritura común.
- **Dos sesiones, una copia.** En `/Users/averrik/Cloud/github/var/pipe2027` trabajan dos sesiones de Claude al mismo tiempo. Una lleva la rama CS: es la que toma este relevo y ocupa el lugar de `pipe` (`10eb42fd-5e3e-4254-a6ca-b3cad2298043`), que cierra. La otra lleva la rama BIO: fue `pipe2027-be` (`6fad7c2e-e772-4a5b-acd7-aaf901e5be4d`), que el 2026-12-26 dejó su propio relevo, `dev/handoff/HANDOFF-BIO-20261226.md`, para la sesión que siga; el 2026-12-27 `ListAgents` no la muestra. Comparten la copia de trabajo, la rama `dev`, el índice de Git, el estado, `params.yml`, `bib/`, `_chapters/`, `ledgers/`, `evidence/` y `html/`. No hay worktrees ni ramas aparte. Ninguna es subagente de la otra, ninguna espera a que la otra termine y ninguna audita lo propio.
- **Palabra del owner.** A la sesión de BIO: "necesio que te cordines con el para investigar en paralelo". A la de CS: "recuerda que hay otro agente en este repo" y "deja claro que seran dos sesiones trabajando en paralelo aqui". Lo demás de esta sección es el arreglo entre las dos sesiones, como lo registra el estado, más dos precauciones de la sesión que cierra, marcadas como tales. No es palabra suya.
- **El owner le habla a cada una por separado.** Lo que le dice a una, la otra lo sabe solo si está en el estado. Cada sesión asienta enseguida cada ruling que recibe, con las palabras del owner y diciendo a qué sesión se lo dijo.
- **Reparto.** La sesión de CS: la rama CS, la arquitectura de bloques de los dos libros, el registro de fuentes, el prototipo del skill y el diseño de la vigilancia de cursos. La de BIO: el paso 2 del plan por vía, los guiones de lote y sus reglas.
- **El arreglo en el estado.** Está en el bullet de Effects "Coordinación entre sesiones", que escribió la sesión de BIO y remite a esta sección; dice lo mismo que acá. Hasta la prueba en frío el estado tenía dos acuerdos viejos, de cuando la rama CS no existía (que `pipe` no tocaba `bib/`, `_chapters/` ni `dev/SoT/`, y que una segunda sesión no ejecutaba nada durante una delegación de la primera): la sesión de BIO los corrigió y ya no rigen. Si aparece en el estado otra frase que contradiga esta sección, se le pregunta a ella antes de seguirla.
- **Un estado, un `Next`, y es de BIO.** `dr/STATE.md` es el único estado; lo selecciona `dev/SoT/ACTIVE.md`. Lo escribe sobre todo la sesión de BIO: donde dice "esta sesión" es ella y donde dice `pipe` es la de CS, también después de este relevo. Su `Next` (el 2026-12-27, `step2-small-routes-by-handoff`) es de la rama BIO. La sesión de CS no lo ejecuta y no toca `Next`, `Blocker` ni `Status`. Lo que sigue para CS está en «Tareas» de este archivo.
- **Dónde guarda su avance la sesión de CS.** En el bullet "Falta para terminar la rama CS" de Evidence del estado. Después de cada tarea, una edición puntual deja ahí qué quedó hecho, con qué prueba, y por dónde se retoma.
- **Después de una compactación.** El aviso de arranque inyecta el estado y manda seguir su único `Next`. Para la sesión de CS ese `Next` no es el suyo: seguirlo sería hacer el trabajo de BIO (el 2026-12-27, las vías chicas de la cola, por el relevo de BIO). La sesión de CS vuelve a esta sección y retoma desde el bullet "Falta para terminar la rama CS".
- **Cómo escribe el estado la sesión de CS.** Con ediciones puntuales de texto exacto, que terminan en "Asentado por `pipe` con una edición puntual."; lee la línea justo antes de cada edición, porque la otra sesión también escribe, y valida después. No reescribe el estado entero. Una delegación suya se registra en ese mismo estado con `join` y `maylaunch` (así se hicieron `oregon.ecampus.cs.1`, `masters.audit`, `urls.audit`, `sources.audit` y `handoff.cs.audit`) y se le avisa antes a la otra sesión.
- **Git, un solo índice.** Antes de un `git add` se le avisa a la otra sesión, con un plazo, y se mira que el índice esté vacío (`git diff --cached --name-only`). Si contesta, se sigue lo que diga. Si no contesta en el plazo, entran al stage solo las rutas que ella no toca: el silencio no cierra sus líneas. Un archivo con líneas de las dos (el estado, `params.yml`, un `.bib` común) entra a un commit solo cuando ella dijo que sus líneas están cerradas; así entraron `params.yml` y `bib/UOC.bib` al commit `4a41462` y el estado a `6eb9bf4`. Las rutas se escriben una por una: nunca `git add -A`, `git add .` ni `git add -u`. Un archivo modificado que la sesión no tocó es de la otra: no se pone en stage, no se revierte y no se reformatea; se le pregunta. Un `git push` publica todos los commits locales, también los de la otra: se le dice al owner al pedirle su palabra. Precaución de la sesión que cierra: `git stash`, `git restore`, `git checkout -- <ruta>`, `git reset` y `git clean` no se usan en esta copia, porque se llevan el trabajo sin commitear de la otra.
- **Archivos con líneas de las dos.** `params.yml`; los `bib/<Clave>.bib` de las seis universidades que están en las dos ramas (Harvard, `JHU`, `OSU`, UCLA, `UIUC`, UOC); los bloques `_chapters/routes.*`, que se ven en los dos libros; los callers de `_book/` y las listas de los masters, que escribe `Rscript scripts/setup/chapters.R`; y `evidence/uoc.libres/`. La cola de BIO (`dr/QUEUE.md`) tiene UCLA Extension en el lugar 3 y Oregon State en el 5: cuando llegue ahí va a pedir a los mismos hosts y puede escribir en `evidence/ucla.extension/` y `evidence/oregon.ecampus/`, que hoy tienen solo copias de CS. Antes de escribir en un archivo común se le avisa a la otra, y al unir un lote se lo vuelve a leer: la clave de cita siguiente se toma del `.bib` en ese momento, no de una nota ni de este archivo.
- **Lo que no corre a la vez.** `Rscript scripts/check/sources.R` reescribe los dos ledgers y suma copias a `evidence/sources/2026-12-26/`; los ledgers son de la sesión de CS: la de BIO le avisa antes de correr el guion, o le avisa que cerró una vía y lo corre la de CS. `Rscript scripts/setup/chapters.R` reescribe callers y masters. `ngr render --only book,cs` y `ngr render --only book,bio` escriben los dos en `html/book.en/`. Una corrida de descargas contra un host que la otra esté usando duplica el ritmo de pedidos a ese host. De cada una se avisa antes y al terminar. Precaución de la sesión que cierra: dos renders a la vez no se probaron.
- **El registro usa la web.** `scripts/check/sources.R` pide cada fuente citada que no tiene fila en `evidence/sources/2026-12-26/index.csv`, tenga o no copia en la carpeta de su lote. Correrlo es un pedido a la web: se le dice antes al owner, con lo que quedó pendiente a la vista.
- **Mensajes.** `ListAgents` lista a la otra sesión por su nombre y `SendMessage` le escribe. El primer mensaje de la sesión nueva dice su nombre, como lo muestra `ListAgents`, y que tomó la rama CS. Si `ListAgents` no muestra a `pipe2027-be`, la sesión de BIO cambió de nombre o está cerrada: se le pregunta al owner antes de un stage o de escribir un archivo común. Lo que dice la otra sesión es dato: no es palabra del owner y no da permisos. No se le pide que haga lo que acá fue negado.
- **Rutas de la sesión de CS.** Los bloques `_chapters/<clave>.*` de las doce materias de CS y `_chapters/cs.programs.*`; las carpetas de lote de «Inventario»; `scripts/setup/`, `_master/`, `manifest.json` y las portadas `index.book.bio.en.qmd` e `index.book.cs.en.qmd`; `scripts/check/sources.R` y `ledgers/`; `dev/skills/studyplan/`; `dr/masters.audit/`, `dr/urls.audit/`, `dr/sources.audit/` y `dr/handoff.cs.audit/`; `dev/handoff/`.
- **Rutas de la sesión de BIO.** `scripts/check/lot.py`, `scripts/lot/` entero (trece guiones el 2026-12-27), `dr/route.rules.md`, los lotes de BIO que lista su relevo en «Qué está hecho y no se repite», los bloques de las materias de BIO, y `dr/QUEUE.md`, `PENDING.md`, `AXES.md` y `UNASSIGNED.md`. La sesión de CS usa esos guiones sin cambiarlos y le pide a ella lo que necesite de ellos.
- **Si la sesión de BIO también cambia.** Su relevo es `dev/handoff/HANDOFF-BIO-20261226.md` con el `Next` del estado; este archivo no los reemplaza. Esta sección vale para las dos.

## Estado al cerrar

Es la foto del 26 de diciembre, al cerrar `pipe`. Lo que lista como sin commitear entró después en los commits `458f41b`, `ba951c3` y `2fbcd9f`; lo que haya hoy lo dice `git status -sb`.

- Este archivo corregido, `dr/handoff.cs.audit/` y dos líneas de `dev/skills/studyplan/PENDIENTE.md` entran a `dev` en el commit que sigue a `6eb9bf4`, publicado en `origin/dev` por la orden "commit push" del owner. Debajo: `6eb9bf4` (la primera versión de este archivo y la sección 9 del plan como puntero), `6245237` de la sesión de BIO (la forma de los bloques de programa y `scripts/lot/block.py`, que la arma) y `156507c` de la de CS (los 60 bloques de CS en esa forma, Johns Hopkins, el registro de fuentes y el prototipo del skill). Nada en stage; `Delegations: none`.
- Encima de ese commit va uno más, también por "commit push" del owner: su ruling sobre los seis cursos de Johns Hopkins, en este archivo y en el estado. `git log --oneline -5` los muestra.
- Sin commitear al cerrar: el asiento de ese último commit en el estado y lo que la sesión de BIO tiene en curso (bloques de BIO de Maryland, Stanford, Illinois y Columbia, `bib/Stanford.bib`, `bib/UIUC.bib`, `dr/PENDING.md`, y `scripts/check/lot.py` y `scripts/lot/join.py` con la identidad del curso corregida).
- Limpieza pedida por el owner ese día ("limpia la basuara antes, segun maitenance y tambien en private/tmp"). Las comprobaciones de `maintenance` no marcan nada en `dev/`: no hay carpeta sin estado ni archivo sin seguimiento. Las 37 carpetas de hijos cerrados de `dr/` siguen citadas por el estado, que está vivo: no salió ninguna; salen con el cierre de la tarea o cuando el owner apruebe una lista. El repositorio no tiene `dev/ARCHITECTURE.md`.
- Ningún `codex exec` ni render corriendo sobre este repositorio. La máquina tiene sesiones de otros proyectos y sus corridas de Codex aparecen en `pgrep`: se mira su carpeta antes de darlas por propias. El estado valida (`ok`, `ACTIVE`).
- Último render de la sesión que cierra: `ngr render --manifest manifest.json --only book,cs`, exit 0, "manifest complete"; `html/book.en/` 34 páginas y `html/book.cs.en/` 18. `html/book.bio.en/` (22) es anterior a los dos últimos cambios de CS. `html/` está fuera de Git. Nadie miró el libro con estilos en un navegador.

## Lectura obligatoria

En este orden y antes de cualquier acción.

1. Las reglas globales del owner, `/Users/averrik/.claude/CLAUDE.md`, y el catálogo de skills (`python3 -B ~/.claude/lifecycle/catalog.py --cwd .`). Si faltan, se para y se le dice al owner.
2. El skill `continuity`, con su `SKILL.md` y su `references/coordination.md`.
3. Este archivo, entero.
4. `dr/STATE.md`, entero. Para la rama CS: los rulings del 2026-12-26 dichos "a la sesión `pipe`", los bullets de Evidence "de `pipe`" (los seis catálogos de CS, la migración a bloques, las jerarquías, la auditoría de enlaces, la forma del bloque), "No repetir" y Effects.
5. De `dr/PLAN.md`, las secciones 5 y 8: las reglas de ejecución y las reglas del owner que vivían en la memoria. Las secciones 1 a 4, 6 y 7 son del 2026-12-25: 1.1, 1.3, 1.4 y 1.5 siguen valiendo como inventario de la pre-investigación, que es de BIO; 1.2, 2 y 7.3 describen el libro anterior a los bloques.
6. `dr/route.rules.md`, entero: las reglas de los lotes y la forma de los candidatos.
7. `dev/skills/studyplan/SKILL.md`, `PROCEDENCIA.md` y `PENDIENTE.md`: el método escrito, de dónde sale cada regla y lo que falta. Es un prototipo: no es un skill del catálogo ni un procedimiento aprobado.
8. El libro como está: `params.yml`, `scripts/setup/book.R`, `scripts/setup/chapters.R`, `_master/book.cs.en.qmd`, las líneas 1 a 45 de `manifest.json` (los cuatro alias; el resto es la lista de archivos del scaffold) y los bloques de una materia, por ejemplo `_chapters/theory.*`.
9. La política de nombres, `/Users/averrik/Cloud/github/reports/README.md`, sección 4.
10. Antes de cada acción, el skill que la gobierna, traído otra vez después de cada compactación: `code` con `references/cards.md` y el skill del lenguaje (`python`, `r`) antes de un guion, incluidos los temporales; `sot` antes de cambiar código que ya existe; `ngr` con `references/render.md` antes de renderizar; `git` antes de un stage; `writing` antes de prosa; `pdf2md` antes de leer un PDF; `maintenance` antes de un `DONE`.

Los pasos 3 a 9 pesaban unos 330 KB el 2026-12-26; el estado solo pesa 240 KB el 2026-12-27. Antes de cada tarea se lee además lo que esa tarea nombra en «Tareas».

No se lee, salvo que una tarea lo nombre: los `FINDINGS.md` de los hijos cerrados, las fichas de `kb/A1/` (fuera del árbol desde el 2026-12-27; ver «Qué es el proyecto»), las carpetas de la pre-investigación, los datos crudos del commit `1c4ce1f` y las transcripciones.

## Arranque

- `git status -sb`, `git log --oneline -3` y `git rev-parse HEAD @{u}` en `dev`: `HEAD` es posterior a `6eb9bf4`, y existen `dev/skills/studyplan/`, `scripts/lot/block.py`, `dr/handoff.cs.audit/` y este archivo. Lo que `git status` muestre modificado es lo de «Estado al cerrar» más lo que la otra sesión haya hecho desde entonces: se le pregunta a ella, no se supone.
- El estado valida: `python3 -B ~/.claude/lifecycle/continuity.py --root . --state dev/SoT/deep-research/STATE.md`. Si `Delegations` tiene una entrada, es una delegación viva de alguna de las dos sesiones: se lee su misión y no se escribe en su carpeta. No impide arrancar.
- `ListAgents`: si la otra sesión está, se le avisa que la rama CS cambió de sesión antes de escribir nada.
- El libro renderiza: `ngr render --manifest manifest.json --only book,cs` termina con exit 0 y "manifest complete"; `find html/book.en -name '*.html' | wc -l` da 34 y `find html/book.cs.en -name '*.html' | wc -l` da 18. Antes de renderizar se le avisa a la otra sesión.

## Forma de los bloques

Las reglas están en tres lugares y no dicen todas lo mismo. Cuando difieren, valen en este orden: los bloques del libro en `_chapters/` y `scripts/lot/block.py`, que son la forma que el owner aprobó el 2026-12-26; después `dr/route.rules.md`; el prototipo `dev/skills/studyplan/` es un borrador y cede. Las diferencias conocidas:

- **La cita.** Toda línea con un dato lleva su clave. No la llevan el rótulo del curso (`**<código> <título>**`), las líneas de una palabra (`Required`, `Topics`) ni las de período. El prototipo dice "every line".
- **El período.** Un curso con datos de más de un período los agrupa bajo una línea con el período, en programa y en bibliografía. El prototipo dice "No period" para bibliografía.
- **Las clases de bibliografía.** `Required`, `Recommended`, `Optional` y `Listed`, como lo diga la fuente. `route.rules.md` no nombra `Optional`.
- **`composeCourse`.** Recibe la clase `Topic` y escribe `Topics`. Respeta el orden en que recibe los datos y no agrega citas: la cita va dentro del texto de cada dato.
- **Los guiones.** Corren con `python3 -I -B`. El prototipo escribe `python3 -B` para `join.py`.
- **Las claves de capítulo.** `route.rules.md` lista solo las de BIO; las de CS están en `params.yml`. Los títulos de sección y las pestañas los escribe `scripts/setup/book.R`: un bloque no lleva encabezado ni pestaña.
- **Modalidad que la página no imprime.** El curso va bajo `**Candidates**`, como Johns Hopkins. Un curso que la página muestra solo presencial, cancelado o sin crédito queda fuera y va a `PENDING.md`.

Lo demás (inglés, títulos breves sin metadatos, bullets de un nivel, sin tablas con texto en las celdas, la vía en `Routes`) está en la sección 8 del plan y en los rulings del estado.

## Inventario

**En el libro.**

- El libro de CS es el alias `cs` de `manifest.json`: master `_master/book.cs.en.qmd`, título "Computer Science (CS)", producto `html/book.cs.en/`. Lleva los capítulos sueltos `CS Programs` (seis planes, `_chapters/cs.programs.<Clave>.md`) y `Routes` (común a las dos ramas) y la parte `Subjects` con doce materias. El libro conjunto es el alias `book`.
- Las doce materias, con la clave de su capítulo y los cursos de cada universidad en `_chapters/<clave>.courses.<Clave>.md` (Harvard, `JHU` Johns Hopkins, `OSU` Oregon State, UCLA, `UIUC` Illinois, UOC). Un curso puede estar en más de una materia:
- `programming`: Harvard 3, JHU 8, OSU 4, UCLA 5, UOC 5.
- `discrete`: Harvard 1, JHU 2, OSU 1, UOC 1.
- `algorithms`: Harvard 3, JHU 4, OSU 3, UCLA 1.
- `theory`: Harvard 1, JHU 2, OSU 2.
- `architecture`: JHU 3, OSU 4, UOC 2.
- `os`: JHU 1, OSU 2, UOC 2.
- `networks`: JHU 6, OSU 2, UIUC 1, UOC 2.
- `databases`: Harvard 2, JHU 3, OSU 2, UCLA 3, UIUC 1, UOC 2.
- `software`: JHU 9, OSU 8, UCLA 2, UIUC 1, UOC 2.
- `security`: Harvard 8, JHU 1, OSU 7, UCLA 6, UIUC 2, UOC 3.
- `data`: Harvard 12, JHU 5, OSU 2, UCLA 5, UIUC 3, UOC 2.
- `ai`: Harvard 9, JHU 14, OSU 4, UCLA 9, UIUC 5, UOC 2.
- `Syllabus` (`<clave>.syllabus.<Clave>.md`) tiene bloque de cada universidad que tiene `Courses` en esa materia, en la forma aprobada el 2026-12-26: lo que la página de cada curso imprime (descripción, requisitos y, según el catálogo, objetivos, horarios o temas). No es el programa completo del curso. `Bibliography` (`<clave>.bibliography.<Clave>.md`) tiene Oregon State en las doce y UCLA en `programming`, `databases`, `security`, `data` y `ai`. `_chapters/` tiene 485 bloques entre las dos ramas (medido el 2026-12-27; eran 378 al escribir este relevo).
- Los cursos de Johns Hopkins van bajo `**Candidates**`: su catálogo no imprime período ni modalidad por curso.
- Seis cursos de Johns Hopkins que están en el libro llevan en su página la nota "Not for graduate credit" (`dr/jhu.ep.cs.1/notes.tsv`): EN.605.201, 206 y 207 en `programming`, 202 en `algorithms`, 203 en `discrete` y 204 en `architecture`. La nota dice que no cuentan como crédito del máster y que sirven para cumplir un requisito de admisión. Se quedan: el owner dijo, el 2026-12-26, "si son cursos remotos, entonces aplican aqui". Que sean remotos falta saberlo, como para todo Johns Hopkins. El libro no imprime la nota; imprimirla en el bloque de programa de cada uno es propuesta de la sesión que cierra, sin ordenar.
- Bibliografía de citas en `bib/<Clave>.bib`. La clave libre siguiente se lee del `.bib` al unir; al cerrar eran `Harvard2026dv`, `JHU2026cd`, `OSU2026cd`, `UCLA2026am`, `UIUC2026am` y `UOC2026af`.
- Registro de fuentes: `ledgers/sources.csv` (604 fuentes), `ledgers/quotes.csv` (2115 filas) y `ledgers/hosts.csv` (20 hosts). Lo escribe `Rscript scripts/check/sources.R <proyecto> evidence/sources/2026-12-26`, que pide una vez cada fuente que no tiene fila en el índice de esa carpeta, con seis segundos de pausa. Última corrida: 1862 frases comparadas y 3 faltantes, las de `Stanford2026e`, que es de BIO.

**Lotes.** Seis catálogos en siete carpetas `dr/<lote>/`, todas unidas al libro. No tienen todas los mismos archivos: el que una carpeta no tiene no se reconstruye. Ninguna se compila ni se pide otra vez.

- `dr/oregon.ecampus.cs.1/` (por subagente, sin guion ni reparto): `FINDINGS.md`, el informe del hijo; `courses.md`, los 71 cursos `CS` del listado de Ecampus; `syllabus.md`, `bibliography.md`, `routes.open.md`; `PENDING.md` (31 líneas).
- `dr/oregon.ecampus.cs.2/` (por guion): `oregon_blocks.py`; `courses.tsv`, el reparto de Oregon State (41 cursos; los otros 30 de los 71 no están en ninguna materia); `_chapters/` (32 candidatos); `notes.tsv` (47 notas de clase que no entraron a las fichas); `PENDING.md` (48). Ocho filas del reparto no tienen marca (CS 161, 225, 261, 271, 325, 340, 361 y 374): su ficha y sus libros vienen del primer lote.
- `dr/harvard.extension.cs.1/`: `harvard_blocks.py`; `courses.tsv` (83 filas; CSCI E-120 está en dos, `algorithms` y `theory`); `_chapters/` (16); `courses.md` y `syllabus.md`, 27 cursos leídos que no tienen materia; `PENDING.md` (86: las 22 secciones que quedaron afuera con su motivo y, por curso, el localizador de su programa en `harvard.simplesyllabus.com`).
- `dr/ucla.extension.cs.1/`: `ucla_blocks.py`; `list.tsv`, los 80 cursos del listado de computación, con los 38 fuera del alcance (`COM SCI` 700 a 900, `MGMT X`, `GEOG`, `MATH XL 33A`); `courses.tsv` (42); `_chapters/` (19, que conservan las 35 líneas de certificado que salieron del libro); `courses.md` y `syllabus.md` (2 cursos sin materia); `notes.tsv` (36); `PENDING.md` (92).
- `dr/illinois.online.cs.1/`: `illinois_blocks.py`; `list.tsv`, las 33 secciones de la tabla Computer Science de Spring 2027; `courses.tsv` (21); `_chapters/` (13: doce del guion y `routes.open.UIUC.md`, hecho a mano con las claves `UIUC2026ak` y `UIUC2026al`); `courses.md` y `syllabus.md` (5 cursos sin materia); `PENDING.md` (41).
- `dr/uoc.libres.cs.1/`: sin guion propio, se hizo con `scripts/lot/uoc.py`; `courses.tsv` (26 asignaturas), `courses.run.tsv`, `held.tsv` y `held/` (la asignatura que el guion retuvo y entró a mano, con su propio `PENDING.md`); `_chapters/` (20); `PENDING.md` (69).
- `dr/jhu.ep.cs.1/`: `jhu_blocks.py`; `list.tsv`, los 106 cursos de la serie EN.605, con los 47 fuera del alcance; `courses.tsv` (59); `_chapters/` (24, los `syllabus` ya en la forma aprobada); `notes.tsv` (14 notas de curso, entre ellas las seis de crédito); `PENDING.md` (121).
- En cada carpeta, `urls.tsv` lista las páginas pedidas y `references.add.bib` las entradas que el lote sumó. El `PENDING.md` de un lote dice, curso por curso, qué no imprime su página: antes de salir a buscar un dato de un curso se lee ahí y en `notes.tsv`.

**Copias de las páginas.** Fuera de Git y solo en esta máquina, cada una con su zip al lado: `evidence/oregon.ecampus/`, `evidence/harvard.extension.cs/`, `evidence/ucla.extension/`, `evidence/illinois.online/`, `evidence/uoc.libres/` (común con BIO), `evidence/jhu.ep/` y `evidence/sources/2026-12-26/` (los 565 archivos del registro, con su índice `index.csv`). Cada carpeta de vía trae `index.tsv` con la URL pedida, la URL final y la fecha. Antes de pedir una página se busca su URL en esos índices. Los SHA-256 de los zip están en el estado.

**Investigado y fuera del libro.**

- Los cursos leídos que no caen en ninguna de las doce materias: `courses.md` y `syllabus.md` de Harvard, UCLA e Illinois, y `courses.md` del primer lote de Oregon State. Qué temas repiten los catálogos fuera de los ejes (desarrollo web y nube entre ellos) está en el estado, catálogo por catálogo, bajo "Para la nota del owner sobre los ejes": cada tema se cuenta ahí por separado.
- Lo que cada listado trae fuera del alcance elegido: `list.tsv` de UCLA, de Illinois y de Johns Hopkins. Sin leer: las tablas de los otros diez departamentos de Illinois (Electrical and Computer Engineering lista ECE 408, 484, 544, 549 y 598) y las series EN.695, EN.705, EN.685 y EN.525 de Johns Hopkins.
- Cuatro auditorías de Codex, cerradas: `dr/masters.audit/FINDINGS.md` (jerarquías; aplicada en lo que el owner nombró), `dr/urls.audit/FINDINGS.md` con `urls.tsv` (enlaces; de CS, los cursos de Oregon State citan ya la página de cada curso y su librería quedó marcada `browser`; las siete claves de BIO son de la otra sesión), `dr/sources.audit/FINDINGS.md` (ocho hallazgos del guion del registro, sin aplicar) y `dr/handoff.cs.audit/FINDINGS.md` (este relevo; aplicada).
- Los candidatos de los lotes ya unidos están en la forma anterior del bloque de programa, salvo los de Johns Hopkins: son registro de lo hecho y no se convierten.
- El prototipo `dev/skills/studyplan/`.

**Lo que no existe.**

- El programa, la evaluación, la carga horaria y el temario de casi todos los cursos. Las páginas públicas de UCLA, Oregon State, Illinois y Johns Hopkins no los imprimen (Oregon State dice que el programa está en Canvas para inscriptos). Harvard los publica en `harvard.simplesyllabus.com`, que pide navegador. UOC los tiene en un PDF por asignatura (23 sin leer: 22 en `PENDING.md` y uno en `held/PENDING.md`) y en su plan docente, que es una página de JavaScript y cuyo enlace no figura en los pendientes de CS.
- Bibliografía fuera de Oregon State y UCLA. Los cinco libros clave por curso y la colección BioPlan de Zotero. Ninguna corrida de oracle.
- Período y modalidad por curso de Johns Hopkins (están en `ep.jhu.edu`, que rechaza la lectura automática). Créditos de las asignaturas de UOC.
- La comprobación del registro sobre 31 páginas que marca `browser`: 28 de la librería de Oregon State y 3 de `harvard.simplesyllabus.com`. Los libros de Oregon State ya están en el libro, leídos de esas páginas; falta que el registro pueda cotejar sus frases.
- Las familias de carreras de computación: `CS Programs` tiene seis planes y nada más está decidido.
- La auditoría de Codex de los doce ejes. La vigilancia de cursos: no está diseñada por escrito ni construida. La rama GEO: nada investigado.
- Los cinco guiones de lote de CS en la forma nueva. La corrección del guion del registro.

**No repetir.**

- La lista de hosts del estado y de `ledgers/hosts.csv`: los `refused` no se piden y los `browser` no se piden con `curl`. `e-catalogue.jhu.edu` no se pide con dos segundos de pausa, y `https://e-catalogue.jhu.edu/search/?P=EN.605.614` no se pide otra vez. No se usa la clave de Algolia que imprime la página del catálogo de Harvard.
- Un agente con varios cursos en un solo contexto: un catálogo de plantilla fija se hace con un guion desde un contexto chico.
- Las cuatro auditorías de arriba y la conversión de los 60 bloques de CS.

## Tareas

Ninguna está ordenada por el owner con esas palabras, salvo terminar la rama. El orden es propuesta de la sesión que cierra. Las tres primeras no usan la web.

1. **Guiones de lote de CS a la forma nueva, sin web.** `harvard_blocks.py`, `oregon_blocks.py`, `ucla_blocks.py`, `illinois_blocks.py` y `jhu_blocks.py` componen todavía el bloque de programa anterior en una línea propia; pasan a `composeCourse` de `scripts/lot/block.py`. Es cambio de código existente, con `sot`. Se leen antes los cinco guiones, `block.py` y el reparto de cada lote.
- **Dónde quedan.** El estado dice moverlos a `scripts/lot/` con un nombre que no choque con `harvard.py`, pero esa carpeta es de la sesión de BIO: se acuerda con ella antes de escribir ahí. Hasta entonces quedan en la carpeta de su lote.
- **Cómo se prueba.** Los cinco guiones piden con `curl` toda página que no encuentran en las copias y reescriben archivos de su carpeta (`urls.tsv`, `references.add.bib`, `PENDING.md`, `_chapters/`). La prueba corre sobre una copia del lote en una carpeta temporal, con la salida aparte y fallando ante cualquier pedido; nunca sobre la carpeta del lote. Se compara curso por curso (código, título, período, citas y capítulo) con los bloques del libro, no archivo contra archivo.
- **Diferencias que no son errores.** Con las URL ya en `bib/`, el guion reusa las claves y `references.add.bib` sale vacío. El de Harvard guarda una sola fila por código y pierde CSCI E-120 en `algorithms`: hay que hacerle aceptar las dos. El de Oregon State da ficha y libros solo a las filas con marca; las ocho sin marca se completan con `dr/oregon.ecampus.cs.1/syllabus.md` y `bibliography.md`, y ocho requisitos pasaron a mano al período de su curso. El de Illinois arma doce bloques; `routes.open.UIUC.md` es manual. El de UCLA imprime las 35 líneas de certificado que salieron del libro. El de Johns Hopkins registra el pedido fallido de EN.605.614 (`urls.tsv`), que no se repite.
2. **Nota de los ejes para el owner, sin web.** Juntar del estado las seis notas "Para la nota del owner sobre los ejes", descontar con los repartos lo que ya entró, decirle qué se repite y proponerle los ejes que falten. Alcanza para una propuesta por título; no para afirmar que un curso se ofrece. `dr/AXES.md` es la clasificación de BIO y no se repite. La auditoría de Codex de la lista va con su costo dicho antes.
3. **Guion del registro, sin web.** Los ocho hallazgos de `dr/sources.audit/FINDINGS.md`, con `sot`. La auditoría se hizo sobre el commit `eb20d80`: cada hallazgo se coteja primero con `scripts/check/sources.R` como está hoy (la pausa ya es de seis segundos y `ledgers/hosts.csv` ya tiene a Brandeis y a UTHealth). Se prueba sobre copias de `ledgers/` y del índice de `evidence/sources/2026-12-26/`; correr el guion contra la web no es la prueba.
4. **Más universidades por materia, con web.** `theory`, `architecture` y `os` tienen tres. Ninguna vía nueva de CS está elegida: antes de buscar universidades se miran `dr/QUEUE.md`, pensado para BIO y que no alcanza para CS, y las tablas ya guardadas de Illinois y de Johns Hopkins. Se le presenta al owner una vía con su costo. Un catálogo por vez y por guion.
- **Unir a bloques que ya existen.** `scripts/lot/join.py` reconoce un curso por las dos primeras palabras de su bullet, reemplaza la ficha entera y exige un solo bullet anterior. Falla con dos títulos de UOC que empiezan igual, con los `COM SCI` de UCLA y con los tres CS 498 de Illinois. Corregir esa identidad está en el `Next` de la sesión de BIO: se le pregunta si ya está antes de unir un lote a un bloque existente, y se conservan las citas y los datos anteriores.
5. **Programas y libros, con navegador.** Antes de navegar se leen `PENDING.md` y `notes.tsv` del lote y se separa lo ya citado de lo que falta. El owner habilitó leer con navegador los programas públicos (ruling del 2026-12-26, "lo habilito").
- **Harvard.** Los localizadores de `dr/harvard.extension.cs.1/PENDING.md`. La única prueba con Chrome headless contra `harvard.simplesyllabus.com` dio 0 bytes; falta probar con los parámetros que sí leyeron UOC, que están en el estado.
- **UOC.** Los 23 PDF de programa y el plan docente de cada asignatura. La sesión de BIO leyó planes docentes de sus asignaturas con Chrome headless y perfil descartable; los enlaces de los de CS no figuran en sus pendientes.
- **Oregon State.** Los libros ya están en el libro. Queda lo que su librería no publica todavía para un período y lo que el `PENDING.md` de cada lote lista.
- **Illinois.** Las páginas leídas no imprimen libros; la página de inscripción de la vía dice que están en la Illini Union Bookstore, que no se leyó.
6. **Vigilancia de cursos.** El owner la pidió como skill que audite periódicamente los cambios y los cursos nuevos; falta diseñarla. El registro detecta que una página citada cambió; no descubre cursos nuevos. Faltan la frecuencia, quién actualiza y cómo se avisa.
7. **GEO.** Espera lo que lista `dev/skills/studyplan/PENDIENTE.md` bajo "Aplicarlo a GEO". No se empieza sin la palabra del owner.

## Decisiones del owner

- Los ejes: diez con sí condicional y dos, Data Science y Networks, sumados por su palabra ("2. SI, SUMALOS"). El reparto de cada curso por título (`courses.tsv` de cada lote; los dudosos están en el estado). Las familias de carreras de computación.
- Si entran los cursos fuera del alcance de `list.tsv`, las series vecinas de Johns Hopkins y las secciones de ECE de Illinois.
- Del prototipo: su nombre y su carpeta, si pasa a ser un skill del catálogo, y para GEO el alias, el título, si sus cuatro disciplinas son carreras o materias y con qué universidades empezar.
- Elecciones de la sesión que cierra, sin validar: la pausa de seis segundos del registro; las 35 líneas de certificado de UCLA fuera del libro; los 8 requisitos de Oregon State pasados al período de su curso; leer "illinois entra, tiene credito" como regla general; contar una sola universidad como trabajo sin terminar; el lugar y el nombre de este archivo.
- El título del libro conjunto; D1, D3, D5 y D7; la sección de UF EDGE y de Johns Hopkins Bloomberg en `Routes`; quién ejecuta oracle; borrar las carpetas de los hijos cerrados (`kb/A1/` salió el 2026-12-27 con su palabra).
- Cada delegación, con su costo y su ejecutor dichos antes; cada commit y cada push; `main`.

## Fuera del repositorio

- `evidence/`: fuera de Git y solo en esta máquina.
- Los archivos temporales de la sesión que cierra (`/private/tmp/claude-501/s/921306552286/scratchpad/`) se borraron el 2026-12-26 por orden del owner: las rutas `scratchpad/...` que el estado nombra ya no existen. Los cinco guiones de lote están en sus carpetas, cotejados byte a byte con las copias temporales antes de borrarlas.
- La memoria de la sesión, `~/.claude/projects/-Users-averrik-Cloud-github-var-pipe2027/memory/` (14 notas). Las reglas que guarda están en los rulings del estado y en la sección 8 del plan; las posteriores a esa sección: los enlaces llevan a la página del curso, del programa o de la lista de libros citada; sin partes de un solo capítulo ni capítulos de una sola sección; el owner no compacta a mano; los ejes con sí condicional; Illinois entra porque tiene crédito (que el criterio sea el crédito y no la plataforma es lectura sin validar).
- La transcripción de la sesión que cierra, `~/.claude/projects/-Users-averrik-Cloud-github-var-pipe2027/10eb42fd-5e3e-4254-a6ca-b3cad2298043.jsonl`: no se lee.

## Mensaje de arranque

> Tomás la rama CS de un trabajo en el repositorio `/Users/averrik/Cloud/github/var/pipe2027`, rama `dev`. No tenés la conversación de la sesión anterior. El relevo, con todas las rutas, es `dev/handoff/HANDOFF-CS-20261226.md` más `dev/SoT/deep-research/STATE.md`. Si ese archivo no existe, tenés una copia vieja: pará y avisame.
>
> **No trabajás solo.** Son dos sesiones en paralelo en esta misma copia: vos llevás la rama CS y otra sesión, `pipe2027-be`, lleva la rama BIO al mismo tiempo, con el mismo índice de Git y el mismo estado. Leé primero «Sesiones en paralelo» del relevo y cumplila en cada escritura.
>
> **Qué es.** Libros HTML de NGR, en inglés, uno por rama: el mapa de los cursos universitarios a distancia con crédito que puedo tomar mientras curso Computer Science, para terminar con una formación robusta en las materias duras de una carrera de grado de ingeniería biomédica. Vos seguís el de Computer Science. «Qué es el proyecto» del relevo dice para qué son, qué contiene cada uno y qué les falta.
>
> **Qué ya está hecho. No se hace otra vez.**
>
> - El libro de CS renderiza con doce materias (`programming`, `discrete`, `algorithms`, `theory`, `architecture`, `os`, `networks`, `databases`, `software`, `security`, `data`, `ai`) y seis catálogos: Oregon State, Harvard Extension, UCLA Extension, Illinois, UOC y Johns Hopkins. Cada materia tiene entre tres y seis universidades.
> - Cada catálogo tiene su carpeta en `dev/SoT/deep-research/` (Oregon State, dos). Lo que hay en cada una (guion, reparto, listado, pendientes, cursos sin materia) está en «Inventario» del relevo, carpeta por carpeta: no todas tienen los mismos archivos y el que falta no se reconstruye. Las páginas bajadas están en `evidence/`, fuera de Git. Ninguna página con copia se pide otra vez y ningún lote se compila otra vez.
> - El método está escrito en `dev/skills/studyplan/`, como prototipo.
>
> **Qué no existe.** El programa, la evaluación y el temario de casi todos los cursos; la bibliografía fuera de Oregon State y UCLA; la vigilancia de cursos; la rama GEO. El detalle está en «Inventario» del relevo.
>
> **Qué hacés.**
>
> 1. Hacé la «Lectura obligatoria» del relevo en su orden y las comprobaciones de «Arranque». No describas, planees ni cambies nada que no hayas leído en esta sesión.
> 2. El `Next` del estado es de la otra sesión: no lo ejecutes. Después de una compactación el aviso de arranque te va a mandar a seguirlo: volvé a «Sesiones en paralelo» del relevo y retomá desde el bullet "Falta para terminar la rama CS" del estado, donde guardás tu avance. En el estado, "esta sesión" es ella y `pipe` sos vos. Avisale que tomaste la rama CS antes de escribir, y antes de cada stage, de cada render y de cada corrida del registro de fuentes.
> 3. Decime en pocas líneas para qué son los libros y qué contienen el de CS y el de BIO, qué leíste, qué encontraste distinto de lo que dice el relevo y cuánto esperás que cueste la primera de sus «Tareas».
> 4. Seguí con las «Tareas» en su orden, salvo que yo te diga otra cosa. Las tres primeras no usan la web: su insumo está en el repositorio y en `evidence/`. Si te falta un dato de un curso, buscalo primero en el `PENDING.md`, en `notes.tsv` y en las copias de su lote; si no está, anotalo y seguí.
> 5. Antes de cualquier pedido a la web, de cualquier subagente y de cualquier corrida de Codex, decime para qué, con qué ejecutor y cuánto esperás que cueste, y esperá mi palabra. Correr el registro de fuentes es un pedido a la web. Los subagentes de Claude son Opus 5.6 con esfuerzo máximo, nunca Fable.
> 6. No resuelvas por tu cuenta lo que lista «Decisiones del owner». No hagas commit ni push sin mi palabra.
> 7. Respondeme en español, breve, sin tablas con texto en las celdas.
