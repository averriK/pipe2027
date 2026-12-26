# Relevo de la rama CS

26 de diciembre de 2026 · `pipe2027` · `dev` · el commit que sigue a `6245237`

De la sesión `pipe`, que cierra, para la sesión que toma la rama CS. Lo pidió el owner ese día: "commit push y vamos cerrando esta sesion para retomar con otra sesion. deja un handoff par ael proximo agente. recuerda que hay otro agente en este repo" y, al recibirlo como una sección del plan, "deja el handoff escrito en este repo. en handoff. deja claro que seran dos sesiones trabajando en paralelo aqui".

Este archivo y `dev/SoT/deep-research/STATE.md` son todo el relevo. Quien lo toma no tiene la conversación de la sesión anterior y puede no tener su memoria ni sus archivos temporales. Lo que no está escrito en el repositorio no se supone: se le pregunta al owner. Las cantidades se midieron en el repositorio el 2026-12-26. El relevo no tiene prueba en frío: el owner no la pidió, y una como `prompt-test` costó 350.247 tokens de Codex. `dr/` abrevia `dev/SoT/deep-research/`.

## Misión

Seguir el libro de Computer Science, que tiene que llevar lo mismo que el de BIO (owner, 2026-12-26: "el libro CS dee tener tod lo que tiene el librio BIO. Carreras, programas, planes, proramas de cursose tc."): las carreras con sus planes, las vías y, por materia, los cursos a distancia con crédito, su programa y su bibliografía. Hoy tiene doce materias y seis catálogos. Le faltan el programa y los libros de casi todos los cursos y más universidades por materia. Una materia a medias es trabajo sin terminar (owner, ese día: "si tu trbajo no esta terminado bes terminarlo").

## Sesiones en paralelo

Va antes que todo lo demás porque cada escritura en el repositorio depende de esto.

- **Dos sesiones, una copia.** En `/Users/averrik/Cloud/github/var/pipe2027` trabajan dos sesiones de Claude al mismo tiempo. Una lleva la rama CS: es la que toma este relevo y ocupa el lugar de `pipe` (`10eb42fd-5e3e-4254-a6ca-b3cad2298043`), que cierra. La otra lleva la rama BIO: hoy es `pipe2027-be` (`6fad7c2e-e772-4a5b-acd7-aaf901e5be4d`) y sigue abierta. Comparten la copia de trabajo, la rama `dev`, el índice de Git, el estado, `params.yml`, `bib/`, `_chapters/`, `ledgers/`, `evidence/` y `html/`. No hay worktrees ni ramas aparte. Ninguna es subagente de la otra, ninguna espera a que la otra termine y ninguna audita lo propio.
- **Palabra del owner.** A la sesión de BIO: "necesio que te cordines con el para investigar en paralelo". A la de CS: "recuerda que hay otro agente en este repo" y "deja claro que seran dos sesiones trabajando en paralelo aqui". Lo demás de esta sección es el arreglo entre las dos sesiones, como lo registra el estado, más dos precauciones de la sesión que cierra, marcadas como tales. No es palabra suya.
- **El owner le habla a cada una por separado.** Lo que le dice a una, la otra lo sabe solo si está en el estado. Cada sesión asienta enseguida cada ruling que recibe, con las palabras del owner y diciendo a qué sesión se lo dijo.
- **Reparto.** La sesión de CS: la rama CS, la arquitectura de bloques de los dos libros, el registro de fuentes, el prototipo del skill y el diseño de la vigilancia de cursos. La de BIO: el paso 2 del plan por vía, los guiones de lote y sus reglas.
- **Un estado, un `Next`, y es de BIO.** `dr/STATE.md` es el único estado; lo selecciona `dev/SoT/ACTIVE.md`. Lo escribe sobre todo la sesión de BIO: donde dice "esta sesión" es ella y donde dice `pipe` es la de CS, también después de este relevo. Su `Next` (`step2-identity-fix-then-queue`) es de la rama BIO. La sesión de CS no lo ejecuta y no toca `Next`, `Blocker` ni `Status`. Lo que sigue para CS está en «Tareas» de este archivo y en el bullet "Falta para terminar la rama CS" del estado.
- **Después de una compactación.** El aviso de arranque inyecta el estado y manda seguir su único `Next`. Para la sesión de CS ese `Next` no es el suyo: vuelve a este archivo.
- **Cómo escribe el estado la sesión de CS.** Con ediciones puntuales de texto exacto, que terminan en "Asentado por `pipe` con una edición puntual."; busca la línea antes de cada edición, porque la otra sesión también escribe, y valida después. No reescribe el estado entero. Una delegación suya se registra en ese mismo estado con `join` y `maylaunch` (así se hicieron `oregon.ecampus.cs.1`, `masters.audit`, `urls.audit` y `sources.audit`) y se le avisa antes a la otra sesión.
- **Git, un solo índice.** Antes de un `git add` se le avisa a la otra sesión y se espera su respuesta o el plazo que se le dijo. Entran al stage solo las rutas propias, escritas una por una: nunca `git add -A`, `git add .` ni `git add -u`. Un archivo modificado que la sesión no tocó es de la otra: no se pone en stage, no se revierte y no se reformatea; se le pregunta. Un `git push` publica todos los commits locales, también los de la otra: se le dice al owner al pedirle su palabra. Un archivo con líneas de las dos entra entero a un commit solo cuando la otra dijo que sus líneas están cerradas (así entraron `params.yml` y `bib/UOC.bib` al commit `4a41462`); el estado viaja entero en el commit de la que commitea. Precaución de la sesión que cierra: `git stash`, `git restore`, `git checkout -- <ruta>`, `git reset` y `git clean` no se usan en esta copia, porque se llevan el trabajo sin commitear de la otra.
- **Archivos con líneas de las dos.** `params.yml`; los `bib/<Clave>.bib` de las seis universidades que están en las dos ramas (Harvard, `JHU`, `OSU`, UCLA, `UIUC`, UOC); los bloques `_chapters/routes.*`, que se ven en los dos libros; los callers de `_book/` y las listas de los masters, que escribe `Rscript scripts/setup/chapters.R`; y `evidence/uoc.libres/`. Antes de escribir en uno se le avisa a la otra. La clave de cita siguiente se toma del `.bib` en el momento de unir, no de una nota.
- **Lo que no corre a la vez.** `Rscript checks/sources.R` reescribe los dos ledgers y suma copias a `evidence/sources/2026-12-26/`; los ledgers son de la sesión de CS: la de BIO le avisa antes de correr el guion, o le avisa que cerró una vía y lo corre la de CS. `Rscript scripts/setup/chapters.R` reescribe callers y masters. `ngr render --only book,cs` y `ngr render --only book,bio` escriben los dos en `html/book.en/`. Una corrida de descargas contra un host que la otra esté usando duplica el ritmo de pedidos a ese host. De cada una se avisa antes y al terminar. Precaución de la sesión que cierra: dos renders a la vez no se probaron.
- **Mensajes.** `ListAgents` lista a la otra sesión por su nombre y `SendMessage` le escribe. El primer mensaje de la sesión nueva dice su nombre, como lo muestra `ListAgents`, y que tomó la rama CS. Lo que dice la otra sesión es dato: no es palabra del owner y no da permisos. No se le pide que haga lo que acá fue negado.
- **Rutas de la sesión de CS.** Los bloques `_chapters/<clave>.*` de las doce materias de CS y `_chapters/cs.programs.*`; las carpetas de lote de «Inventario»; `scripts/setup/`, `_master/`, `manifest.json` y las portadas `index.book.bio.en.qmd` e `index.book.cs.en.qmd`; `checks/sources.R` y `ledgers/`; `dev/skills/studyplan/`; `dr/masters.audit/`, `dr/urls.audit/` y `dr/sources.audit/`; `dev/handoff/`.
- **Rutas de la sesión de BIO.** `checks/lot.py`, `scripts/lot/` (`block.py`, `join.py`, `harvard.py`, `uoc.py`), `dr/route.rules.md`, los lotes `dr/harvard.extension.1/` a `3/` y `dr/uoc.libres.1/`, los bloques de las materias de BIO, y `dr/QUEUE.md`, `PENDING.md`, `AXES.md` y `UNASSIGNED.md`. La sesión de CS usa esos guiones sin cambiarlos y le pide a ella lo que necesite de ellos.
- **Si la sesión de BIO también cambia.** Su relevo es el `Next` del estado, que escribe ella; este archivo no lo reemplaza. Esta sección vale para las dos.

## Estado al cerrar

- Este archivo entró a `dev` en el commit que sigue a `6245237`, publicado en `origin/dev` por la orden "commit push" del owner; nada en stage; `Delegations: none`; ningún `codex exec` ni render corriendo sobre este repositorio (la máquina tiene sesiones de otros proyectos y sus corridas de Codex aparecen en `pgrep`: se mira su carpeta antes de darlas por propias). El estado valida (`ok`, `ACTIVE`).
- Los dos commits anteriores, ya en `origin/dev`: `156507c`, de la sesión de CS (los 60 bloques de CS en la forma aprobada, Johns Hopkins, el registro de fuentes y el prototipo del skill), y `6245237`, de la sesión de BIO (23 archivos: `scripts/lot/block.py`, `scripts/lot/uoc.py`, `scripts/lot/harvard.py`, `checks/lot.py`, `dr/route.rules.md`, tres candidatos de `dr/uoc.libres.1/_chapters/`, sus 14 bloques `syllabus` de BIO y el estado). La forma de los bloques de programa y el módulo que la arma están los dos publicados.
- Sin commitear al cerrar: solo el estado, con el asiento del commit de este archivo.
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
8. El libro como está: `params.yml`, `scripts/setup/book.R`, `scripts/setup/chapters.R`, `_master/book.cs.en.qmd`, `manifest.json` y los bloques de una materia, por ejemplo `_chapters/theory.*`.
9. La política de nombres, `/Users/averrik/Cloud/github/reports/README.md`, sección 4.
10. Antes de cada acción, el skill que la gobierna, traído otra vez después de cada compactación: `code` con `references/cards.md` y el skill del lenguaje (`python`, `r`) antes de un guion, incluidos los temporales; `sot` antes de cambiar código que ya existe; `ngr` con `references/render.md` antes de renderizar; `git` antes de un stage; `writing` antes de prosa; `pdf2md` antes de leer un PDF; `maintenance` antes de un `DONE`.

No se lee, salvo que una tarea lo nombre: los `FINDINGS.md` de los hijos cerrados, `kb/A1/`, las carpetas de la pre-investigación, los datos crudos del commit `1c4ce1f` y las transcripciones.

## Arranque

- `git status -sb`, `git log --oneline -3` y `git rev-parse HEAD @{u}` en `dev`: `HEAD` es posterior a `6245237`, y existen `dev/skills/studyplan/`, `scripts/lot/block.py` y este archivo. Lo que `git status` muestre modificado es lo de «Estado al cerrar» más lo que la otra sesión haya hecho desde entonces: se le pregunta a ella, no se supone.
- El estado valida: `python3 -B ~/.claude/lifecycle/continuity.py --root . --state dev/SoT/deep-research/STATE.md`. `Delegations` dice `none`.
- `ListAgents`: si la otra sesión está, se le avisa que la rama CS cambió de sesión antes de escribir nada.
- El libro renderiza: `ngr render --manifest manifest.json --only book,cs` termina con exit 0 y "manifest complete"; `find html/book.en -name '*.html' | wc -l` da 34 y `find html/book.cs.en -name '*.html' | wc -l` da 18. Antes de renderizar se le avisa a la otra sesión.

## Inventario

**En el libro.**

- El libro de CS es el alias `cs` de `manifest.json`: master `_master/book.cs.en.qmd`, título "Computer Science (CS)", producto `html/book.cs.en/`. Lleva los capítulos sueltos `CS Programs` (seis planes, `_chapters/cs.programs.<Clave>.md`) y `Routes` (común a las dos ramas) y la parte `Subjects` con doce materias. El libro conjunto es el alias `book`.
- Las doce materias, con la clave de su capítulo y los cursos de cada universidad en `_chapters/<clave>.courses.<Clave>.md` (Harvard, `JHU` Johns Hopkins, `OSU` Oregon State, UCLA, `UIUC` Illinois, UOC):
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
- `Syllabus` (`<clave>.syllabus.<Clave>.md`) tiene bloque de cada universidad que tiene `Courses` en esa materia, en la forma aprobada el 2026-12-26: lo que la página de cada curso imprime (descripción, requisitos y, según el catálogo, objetivos, horarios o temas). `Bibliography` (`<clave>.bibliography.<Clave>.md`) tiene Oregon State en las doce y UCLA en `programming`, `databases`, `security`, `data` y `ai`. `_chapters/` tiene 378 bloques entre las dos ramas.
- Los cursos de Johns Hopkins van bajo `**Candidates**`: su catálogo no imprime período ni modalidad por curso.
- Bibliografía de citas en `bib/<Clave>.bib`. Próxima clave libre al cerrar: `Harvard2026dv`, `JHU2026cd`, `OSU2026cd`, `UCLA2026am`, `UIUC2026am`, `UOC2026af`.
- Registro de fuentes: `ledgers/sources.csv` (604 fuentes), `ledgers/quotes.csv` (2115 filas) y `ledgers/hosts.csv` (20 hosts). Lo escribe `Rscript checks/sources.R <proyecto> evidence/sources/2026-12-26`, que pide una vez cada página que todavía no tiene copia, con seis segundos de pausa. Última corrida: 1862 frases comparadas y 3 faltantes, las de `Stanford2026e`, que es de BIO.

**Lotes.** Cada catálogo es una carpeta `dr/<lote>/` ya unida al libro. Ninguna se compila ni se pide otra vez.

- `dr/oregon.ecampus.cs.1/` (por subagente): `FINDINGS.md`, el informe del hijo; `courses.md`, los 71 cursos `CS` del listado de Ecampus, de los que 34 no entraron a ninguna materia; `syllabus.md`, `bibliography.md`, `routes.open.md`; `PENDING.md` (31 líneas).
- `dr/oregon.ecampus.cs.2/` (por guion): `oregon_blocks.py`; `courses.tsv` (41 cursos); `_chapters/` (32 candidatos); `notes.tsv` (47 notas de clase que no entraron a las fichas); `PENDING.md` (48).
- `dr/harvard.extension.cs.1/`: `harvard_blocks.py`; `courses.tsv` (83 filas); `_chapters/` (16); `courses.md` y `syllabus.md`, 27 cursos leídos que no tienen materia; `PENDING.md` (86: las 22 secciones que quedaron afuera con su motivo y, por curso, el localizador de su programa en `harvard.simplesyllabus.com`).
- `dr/ucla.extension.cs.1/`: `ucla_blocks.py`; `list.tsv`, los 80 cursos del listado de computación, con los 38 fuera del alcance (`COM SCI` 700 a 900, `MGMT X`, `GEOG`, `MATH XL 33A`); `courses.tsv` (42); `_chapters/` (19, que conservan las 35 líneas de certificado que salieron del libro); `courses.md` y `syllabus.md` (2 cursos sin materia); `notes.tsv` (36); `PENDING.md` (92).
- `dr/illinois.online.cs.1/`: `illinois_blocks.py`; `list.tsv`, las 33 secciones de la tabla Computer Science de Spring 2027; `courses.tsv` (21); `_chapters/` (13); `courses.md` y `syllabus.md` (5 cursos sin materia); `PENDING.md` (41).
- `dr/uoc.libres.cs.1/`: sin guion propio, se hizo con `scripts/lot/uoc.py`; `courses.tsv` (26 asignaturas), `courses.run.tsv`, `held.tsv` y `held/` (la asignatura que el guion retuvo y entró a mano); `_chapters/` (20); `PENDING.md` (69).
- `dr/jhu.ep.cs.1/`: `jhu_blocks.py`; `list.tsv`, los 106 cursos de la serie EN.605, con los 47 fuera del alcance; `courses.tsv` (59); `_chapters/` (24, los `syllabus` ya en la forma aprobada); `notes.tsv` (14); `PENDING.md` (121).
- En cada carpeta, `urls.tsv` lista las páginas pedidas y `references.add.bib` las entradas que el lote sumó. El `PENDING.md` de un lote dice, curso por curso, qué no imprime su página: antes de salir a buscar un dato de un curso se lee ahí.

**Copias de las páginas.** Fuera de Git y solo en esta máquina, cada una con su zip al lado y el SHA-256 del zip en el estado: `evidence/oregon.ecampus/`, `evidence/harvard.extension.cs/`, `evidence/ucla.extension/`, `evidence/illinois.online/`, `evidence/uoc.libres/` (común con BIO), `evidence/jhu.ep/` y `evidence/sources/2026-12-26/` (los 565 archivos del registro, con su índice `index.csv`). Cada carpeta de vía trae `index.tsv` con la URL pedida, la URL final y la fecha. Antes de pedir una página se busca su URL en esos índices.

**Investigado y fuera del libro.**

- Los cursos leídos que no caen en ninguna de las doce materias: `courses.md` y `syllabus.md` de cada lote. Qué temas repiten los catálogos fuera de los ejes (web, nube y móvil en cuatro; ciencia de datos y redes ya entraron) está en el estado, catálogo por catálogo, bajo "Para la nota del owner sobre los ejes".
- Lo que cada listado trae fuera del alcance elegido: `list.tsv` de UCLA, de Illinois y de Johns Hopkins. Sin leer: las tablas de los otros diez departamentos de Illinois (Electrical and Computer Engineering lista ECE 408, 484, 544, 549 y 598) y las series EN.695, EN.705, EN.685 y EN.525 de Johns Hopkins.
- Tres auditorías de Codex, cerradas: `dr/masters.audit/FINDINGS.md` (jerarquías; aplicada en lo que el owner nombró), `dr/urls.audit/FINDINGS.md` con `urls.tsv` (enlaces; de CS, los cursos de Oregon State citan ya la página de cada curso y su librería quedó marcada `browser`; las siete claves de BIO son de la otra sesión) y `dr/sources.audit/FINDINGS.md` (ocho hallazgos del guion del registro, sin aplicar).
- Los candidatos de los lotes ya unidos están en la forma anterior del bloque de programa, salvo los de Johns Hopkins: son registro de lo hecho y no se convierten.
- El prototipo `dev/skills/studyplan/`.

**Lo que no existe.**

- El programa, la evaluación, la carga horaria y el temario de casi todos los cursos. Las páginas públicas de UCLA, Oregon State, Illinois y Johns Hopkins no los imprimen (Oregon State dice que el programa está en Canvas para inscriptos). Harvard los publica en `harvard.simplesyllabus.com`, que pide navegador. UOC los tiene en un PDF por asignatura y en su plan docente, que es una página de JavaScript.
- Bibliografía fuera de Oregon State y UCLA. Los cinco libros clave por curso y la colección BioPlan de Zotero. Ninguna corrida de oracle.
- Período y modalidad por curso de Johns Hopkins (están en `ep.jhu.edu`, que rechaza la lectura automática). Créditos de las asignaturas de UOC. Libros de las 31 páginas de la librería de Oregon State que el registro marca `browser`.
- Las familias de carreras de computación: `CS Programs` tiene seis planes y nada más está decidido.
- La auditoría de Codex de los doce ejes. La vigilancia de cursos: no está diseñada por escrito ni construida. La rama GEO: nada investigado.
- Los cinco guiones de lote de CS en la forma nueva y en `scripts/lot/`. La corrección del guion del registro.

**No repetir.**

- La lista de hosts del estado y de `ledgers/hosts.csv`: los `refused` no se piden y los `browser` no se piden con `curl`. `e-catalogue.jhu.edu` no se pide con dos segundos de pausa, y `https://e-catalogue.jhu.edu/search/?P=EN.605.614` no se pide otra vez. No se usa la clave de Algolia que imprime la página del catálogo de Harvard.
- Un agente con varios cursos en un solo contexto: un catálogo de plantilla fija se hace con un guion desde un contexto chico.
- Las tres auditorías de arriba y la conversión de los 60 bloques de CS.

## Tareas

Ninguna está ordenada por el owner con esas palabras, salvo terminar la rama. El orden es propuesta de la sesión que cierra. Las tres primeras no usan la web.

1. **Guiones de lote de CS a la forma nueva, sin web.** `harvard_blocks.py`, `oregon_blocks.py`, `ucla_blocks.py`, `illinois_blocks.py` y `jhu_blocks.py` componen todavía el bloque de programa anterior en una línea propia; pasan a `composeCourse` de `scripts/lot/block.py` y a `scripts/lot/`, con un nombre que no choque con `harvard.py`. Es cambio de código existente, con `sot`. Oráculo: cada guion, sobre las copias guardadas y sin ningún pedido, regenera candidatos iguales a los bloques del libro, salvo las 35 líneas de certificado de UCLA y los 8 requisitos de Oregon State que cambiaron de período a mano. `block.py` y `scripts/lot/` son de la otra sesión: se coordina con ella antes de escribir ahí.
2. **Nota de los ejes para el owner, sin web.** Juntar del estado lo que cada catálogo deja fuera de los doce ejes, decirle qué se repite y proponerle los ejes que falten. La auditoría de Codex de la lista va con su costo dicho antes.
3. **Guion del registro, sin web.** Los ocho hallazgos de `dr/sources.audit/FINDINGS.md`, con `sot`.
4. **Más universidades por materia, con web.** `theory`, `architecture` y `os` tienen tres. Ninguna vía nueva de CS está elegida: antes de buscar universidades se miran `dr/QUEUE.md` y `kb/A1/`, pensados para BIO. Un catálogo por vez, con el costo dicho antes y por guion.
5. **Programas y libros, con navegador.** Los localizadores de Harvard de `dr/harvard.extension.cs.1/PENDING.md`, las páginas de la librería de Oregon State, y el PDF y el plan docente de cada asignatura de UOC. El owner habilitó leer con navegador los programas públicos (ruling del 2026-12-26, "lo habilito"); la otra sesión leyó UOC con Chrome headless y perfil descartable.
6. **Vigilancia de cursos.** El owner la pidió como skill que audite periódicamente los cambios y los cursos nuevos; falta diseñarla.
7. **GEO.** Espera lo que lista `dev/skills/studyplan/PENDIENTE.md` bajo "Aplicarlo a GEO".

## Decisiones del owner

- Los doce ejes, con sí condicional, y el reparto de cada curso por título (`courses.tsv` de cada lote; los dudosos están en el estado). Las familias de carreras de computación.
- Si entran los cursos fuera del alcance de `list.tsv`, las series vecinas de Johns Hopkins y las secciones de ECE de Illinois.
- Del prototipo: su nombre y su carpeta, si pasa a ser un skill del catálogo, y para GEO el alias, el título, si sus cuatro disciplinas son carreras o materias y con qué universidades empezar.
- Elecciones de la sesión que cierra, sin validar: la pausa de seis segundos del registro; las 35 líneas de certificado de UCLA fuera del libro; los 8 requisitos de Oregon State pasados al período de su curso; leer "illinois entra, tiene credito" como regla general; contar una sola universidad como trabajo sin terminar; el lugar y el nombre de este archivo.
- El título del libro conjunto; D1, D3, D5 y D7; la sección de UF EDGE y de Johns Hopkins Bloomberg en `Routes`; quién ejecuta oracle; borrar `kb/A1/` y las carpetas de los hijos cerrados.
- Cada delegación, con su costo y su ejecutor dichos antes; cada commit y cada push; `main`.

## Fuera del repositorio

- `evidence/`: fuera de Git y solo en esta máquina.
- Los archivos temporales de la sesión que cierra, en `/private/tmp/claude-501/s/921306552286/scratchpad/`: un reinicio puede borrarlos y no hacen falta. Los cinco guiones de lote están copiados en sus carpetas y el piloto de bloques (`run/`) quedó superado por la migración.
- La memoria de la sesión, `~/.claude/projects/-Users-averrik-Cloud-github-var-pipe2027/memory/` (14 notas). Las reglas que guarda están en los rulings del estado y en la sección 8 del plan; las posteriores a esa sección: los enlaces llevan a la página del curso, del programa o de la lista de libros citada; sin partes de un solo capítulo ni capítulos de una sola sección; el owner no compacta a mano; los doce ejes con sí condicional; el criterio es el crédito y no la plataforma.
- La transcripción de la sesión que cierra, `~/.claude/projects/-Users-averrik-Cloud-github-var-pipe2027/10eb42fd-5e3e-4254-a6ca-b3cad2298043.jsonl`: no se lee.

## Mensaje de arranque

> Tomás la rama CS de un trabajo en el repositorio `/Users/averrik/Cloud/github/var/pipe2027`, rama `dev`. No tenés la conversación de la sesión anterior. El relevo, con todas las rutas, es `dev/handoff/HANDOFF-CS-20261226.md` más `dev/SoT/deep-research/STATE.md`. Si ese archivo no existe, tenés una copia vieja: pará y avisame.
>
> **No trabajás solo.** Son dos sesiones en paralelo en esta misma copia: vos llevás la rama CS y otra sesión, `pipe2027-be`, lleva la rama BIO al mismo tiempo, con el mismo índice de Git y el mismo estado. Leé primero «Sesiones en paralelo» del relevo y cumplila en cada escritura.
>
> **Qué es.** Libros HTML de NGR, en inglés, uno por rama: el mapa de los cursos universitarios a distancia con crédito que puedo tomar mientras curso Computer Science. Vos seguís el de Computer Science.
>
> **Qué ya está hecho. No se hace otra vez.**
>
> - El libro de CS renderiza con doce materias (`programming`, `discrete`, `algorithms`, `theory`, `architecture`, `os`, `networks`, `databases`, `software`, `security`, `data`, `ai`) y seis catálogos: Oregon State, Harvard Extension, UCLA Extension, Illinois, UOC y Johns Hopkins. Cada materia tiene entre tres y seis universidades.
> - Cada catálogo es una carpeta `dev/SoT/deep-research/<lote>/` con su guion, su reparto (`courses.tsv`), el listado completo (`list.tsv`), lo que cada página no imprime (`PENDING.md`) y los cursos leídos que no entraron a ninguna materia (`courses.md`). Las páginas bajadas están en `evidence/`, fuera de Git. Ninguna página con copia se pide otra vez y ningún lote se compila otra vez.
> - El método está escrito en `dev/skills/studyplan/`, como prototipo.
>
> **Qué no existe.** El programa, la evaluación y el temario de casi todos los cursos; la bibliografía fuera de Oregon State y UCLA; la vigilancia de cursos; la rama GEO. El detalle está en «Inventario» del relevo.
>
> **Qué hacés.**
>
> 1. Hacé la «Lectura obligatoria» del relevo en su orden y las comprobaciones de «Arranque». No describas, planees ni cambies nada que no hayas leído en esta sesión.
> 2. El `Next` del estado es de la otra sesión: no lo ejecutes, tampoco después de una compactación. En el estado, "esta sesión" es ella y `pipe` sos vos. Avisale que tomaste la rama CS antes de escribir, y antes de cada stage, de cada render y de cada corrida del registro de fuentes.
> 3. Decime en pocas líneas qué leíste, qué encontraste distinto de lo que dice el relevo y cuánto esperás que cueste la primera de sus «Tareas».
> 4. Seguí con las «Tareas» en su orden, salvo que yo te diga otra cosa. Las tres primeras no usan la web: su insumo está en el repositorio y en `evidence/`. Si te falta un dato de un curso, buscalo primero en el `PENDING.md` y en las copias de su lote; si no está, anotalo y seguí.
> 5. Antes de cualquier pedido a la web, de cualquier subagente y de cualquier corrida de Codex, decime para qué, con qué ejecutor y cuánto esperás que cueste, y esperá mi palabra. Los subagentes de Claude son Opus 5.6 con esfuerzo máximo, nunca Fable.
> 6. No resuelvas por tu cuenta lo que lista «Decisiones del owner». No hagas commit ni push sin mi palabra.
> 7. Respondeme en español, breve, sin tablas con texto en las celdas.
