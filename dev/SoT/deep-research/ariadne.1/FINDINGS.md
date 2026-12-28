# Ariadne: propuesta de arquitectura

28 de diciembre de 2026. Responde la consulta "Ariadne — Propuesta independiente de arquitectura". Lo escribe un fork de la sesión `pipe2027-23`, que lleva Computer Science y la arquitectura de los libros. Solo se leyó el repositorio `pipe2027`: no se cambió ningún contenido, no se corrió ningún guion del repositorio y no se pidió ninguna página.

Cada afirmación lleva una de cuatro marcas:

- **Hecho**: leído o contado en esta tarea, con `ruta:renglones` o con el recuento.
- **Inferencia**: lo que deduzco de los hechos. Puede estar mal.
- **Recomendación**: lo que propongo.
- **Decisión del owner**: lo que no le toca decidir a un agente.

El árbol leído es la rama `dev` con la partición de dos materias de la otra sesión todavía sin commitear (`histopath` pasó a `histology` y `pathology`; de `signals` salió `imaging`). Los recuentos son de ese árbol.

## En corto

1. Lo que hay es una base de texto en la que cada dato tiene su cita y cada cita tiene guardada la copia de su página, más un motor que arma cuatro libros. Eso sirve de base para Ariadne y no hay que rehacerlo.
2. Para alimentar una aplicación le faltan tres cosas:
   - Que cada cosa tenga identidad propia. Hoy un curso se identifica con su materia adentro, y una carrera de una universidad y una vía de inscripción no tienen clave.
   - Que las relaciones estén como datos. Hoy varias están solo en un nombre de archivo o en un renglón de texto.
   - Que una fuente tenga identidad estable y fecha.
3. Propongo no sumar base de datos, servidor ni framework. La misma base (tablas de texto, un Markdown por entidad, los `.bib` y las copias) y un generador que escribe dos productos: los libros NGR, como hoy, y un sitio estático que se sube a Netlify.
4. Lo único difícil de revertir son las claves y los nombres de archivo. Conviene decidirlos antes de escribir una línea de la aplicación.

## 1. Diagnóstico de la situación actual

### 1.1 Qué tenemos

| Qué | Cuánto |
|:--|--:|
| Libros NGR declarados en `manifest.json` | 4 |
| Universidades del registro | 44 |
| Universidades con cursos | 27 |
| Universidades con carreras en Programs | 20 |
| Universidades con vías en Enrollment | 27 |
| Materias | 30 |
| Renglones de curso en `courses.tsv` | 504 |
| Cursos distintos (universidad y código) | 487 |
| Fichas de curso en `_chapters/` | 456 |
| Bloques de carreras | 32 |
| Bloques de inscripción | 46 |
| Renglones de `books.tsv` | 165 |
| Obras distintas | 137 |
| Renglones de `rankings.tsv` | 320 |
| Referencias en `bib/` | 866 |
| Carpetas de copias con índice en `evidence/` | 33 |

- **Hecho.** `manifest.json` declara cuatro artefactos `quarto` de perfil `book`, con alias `bioengineering`, `biotechnology`, `bioinformatics` y `cs`, salida `html/book.<alias>.en` y `siteSlug` y `domain` en `null`: ningún libro está publicado. El manifiesto registra además dos fuentes de recursos, `ngr` (2 archivos) y `sha` (391 archivos, del proyecto `reports/sha`).
- **Hecho.** Un master trae solo título, idioma, la lista de `.bib` y la lista de capítulos: portada, el capítulo de carreras, `_book/routes.qmd`, la parte "Subjects" con 18 materias y la página de referencias (`_master/book.bioengineering.en.qmd:1-64`).
- **Hecho.** El contenido está en `_chapters/`, 534 archivos de tres clases (`README.md:63-78`):
  - 456 fichas de curso, `<materia>.<Universidad>.<curso>.md`.
  - 32 bloques de carreras, `<carrera>.programs.<Universidad>.md`.
  - 46 bloques de inscripción, `routes.<sección>.<Universidad>.md` (15 `open`, 13 `graduate`, 18 `degrees`).
- **Hecho.** Cuatro tablas de texto llevan los datos:
  - `params.yml`: las universidades con clave y etiqueta (`params.yml:3-5`) y los capítulos con su título, su parte, los libros que los llevan y, si las tienen, sus secciones (`params.yml:117-137`).
  - `courses.tsv`: un renglón por curso de una materia, con `chapter`, `university`, `course`, `name`, `level`, `format`, `page`, `own` y `confirmed`.
  - `books.tsv`: un renglón por libro de una materia y página que lo lista, con la referencia de la obra y el texto que imprime esa página.
  - `rankings.tsv`: un renglón por universidad y tabla de ranking, de diez tablas de THE y ARWU.
- **Hecho.** Las referencias están en 47 archivos de `bib/`, uno por universidad más `THE.bib`, `ARWU.bib` y `verri.bib`. De 866 entradas, 857 son `@online`, con dirección y fecha de lectura entre el 22 y el 28 de diciembre de 2026.
- **Hecho.** Las copias de las páginas están en `evidence/`, fuera de Git (`.gitignore:8`), 379 MB: 33 carpetas con un `index.tsv` (fecha, dirección pedida, estado, dirección final, archivo, bytes y SHA-256) y un registro aparte, `evidence/sources/2026-12-26/index.csv`. El relevo de bibliografía dice que están "fuera de Git y solo en esta máquina" (`dev/handoff/HANDOFF-BOOKS-20261228.md:68`).
- **Hecho.** Un cotejo compara el libro con esas copias sin pedir nada a la web (`checks/lines.py:1-17`). Su resultado es `ledgers/lines.csv`. Busca:
  - el texto que precede a cada cita de una ficha, entero, en la página de esa cita;
  - el nombre y la modalidad de cada curso en su página;
  - cada libro, y cada campo de su referencia, en el texto de alguna de sus páginas.
- **Hecho.** Hay 15 guiones de Python en `scripts/lot/`, con nombre de universidad o de vía, y un borrador de skill, `dev/skills/studyplan/SKILL.md`, que su cabecera declara "not in the catalogue and not an approved procedure".

### 1.2 Cómo se arma un libro

- **Hecho.** `scripts/setup/chapters.R` lee `params.yml`, `courses.tsv`, `books.tsv`, `rankings.tsv` y `manifest.json`, y escribe los callers de `_book/`, las listas de capítulos y de `.bib` de cada master y dos tablas para cada portada (`scripts/setup/chapters.R:1-38`).
- **Hecho.** El motor se detiene en trece inconsistencias (`chapters.R:49-168`). Entre ellas: un archivo de un capítulo que el registro no lista, un curso de una universidad que no está en el registro, un curso repetido en un capítulo, una obra con dos referencias, una página sin dirección en `bib/`.
- **Hecho.** La página de una materia se escribe entera y estática: título, un bloque de CSS, la tabla de cursos, la sección Bibliography y, por curso, un encabezado con su nombre, la universidad con el enlace y el `include` de su ficha (`chapters.R:121-141`; `_book/biostat.qmd:1-22, 56-59, 260-264`).
- **Hecho.** Los capítulos de carreras y de inscripción se arman de otra manera, al renderizar: su caller llama a `scripts/setup/book.R`, que lee los bloques con `readLines` y los imprime como pestañas por universidad (`_book/routes.qmd:1-12`; `scripts/setup/book.R:25-35`).

### 1.3 Relaciones explícitas e implícitas

Explícitas, como dato:

- **Hecho.** Curso con materia, universidad y página: columnas `chapter`, `university` y `page` de `courses.tsv`. También si la página es la del curso o una que lo lista (`own`) y si hay una sección a distancia vigente confirmada (`confirmed`); la nota de la tabla dice "† No current distance section confirmed in the pages read." (`chapters.R:131`).
- **Hecho.** Materia con los libros que la llevan: lista `books` de cada capítulo (`params.yml:131-137`).
- **Hecho.** Obra con materia y con cada página que la lista: `books.tsv`.
- **Hecho.** Universidad con su lugar en cada ranking: `rankings.tsv`. Qué portada muestra cada tabla está en una columna con alias separados por un espacio.
- **Hecho.** Clave de cita con dirección (`bib/`), y dirección con copia (los índices de `evidence/`). La universidad de una cita sale del prefijo de la clave (`chapters.R:43-44, 177`): la forma de la clave es parte del mecanismo.

Implícitas, solo en un nombre de archivo o en el texto:

- **Hecho.** Una carrera de una universidad (un programa) no tiene clave. Es un renglón en negrita dentro de un bloque (`_chapters/bioengineering.programs.JHU.md:1`), junto con rótulos de grupo también en negrita (`…JHU.md:5, 9`). Su universidad y su carrera están en el nombre del archivo.
- **Hecho.** Los cursos que pide un programa son renglones de lista con código, nombre y créditos, por ejemplo "EN.580.111 Biomedical Engineering: Health and Human Physiology, 2 credits" (`bioengineering.programs.JHU.md:42`). No hay dato que diga a qué materia corresponde cada uno. Los 32 bloques tienen 1081 renglones de lista.
- **Hecho.** Una vía de inscripción tampoco tiene clave: es un nombre en negrita dentro de un bloque. El de Washington trae tres (`_chapters/routes.graduate.UW.md:1, 8, 20`). Sus datos son bullets con un rótulo delante ("Admission:", "English proficiency:", "Study from abroad:").
- **Hecho.** Ningún dato une un curso con la vía por la que se cursa. La vía aparece solo en el nombre de la carpeta de copias (`evidence/uw.certificates/`) y en el de la carpeta de trabajo del lote.
- **Hecho.** Ningún dato une un libro con el curso que lo declara; se llega por la página. El curso BIOST 511 tiene en `courses.tsv` la página `UW2026i`, y sus libros están en `books.tsv` con la página `UW2026l`, que es el programa en PDF y que la ficha cita (`_chapters/biostat.UW.BIOST511.md:3, 11`).
- **Hecho.** Un curso que es de dos materias está dos veces: 17 cursos tienen dos renglones en `courses.tsv`. En los siete pares de fichas que comparé, las dos son idénticas byte a byte (por ejemplo `anatomy.Harvard.BIOSE65c.md` y `physio.Harvard.BIOSE65c.md`).
- **Hecho.** Los requisitos entre cursos, los temas y la evaluación están dentro de la ficha, bajo rótulos en negrita. Contados por patrón: "Requirements." 299 veces, "Objectives" 130, "Examinations" 90, "Topics" 80, "Grading" 42 y "Resources" 12. El motor cuenta los temas leyendo ese rótulo con una expresión regular (`chapters.R:92-98`).
- **Hecho.** La modalidad está como la imprime cada página: "Online", "online", "fully online", "100% Online", "Live Online", "Online Distance Learning", "Self-Paced Online" o vacía (renglones de `biostat` de `courses.tsv`).

### 1.4 Auditoría contra el modelo documental de NGR

El contrato es el de la forma de libro de documentación (`.claude/skills/ngr/references/render.md:142-183`).

Lo que cumple:

- **Hecho.** El master trae solo claves que NGR lee (`render.md:144-148`; master, 1-64) y lista `bib/verri.bib` primero.
- **Hecho.** La portada lleva el título en la forma `"# <title> {.unnumbered}"` y ningún encabezado de nivel 1 en el cuerpo (`index.book.bioengineering.en.qmd:1-11`; `render.md:179-181`).
- **Hecho.** Las referencias están separadas del contenido, en `bib/`, y el estilo de cita se declara una sola vez, en `yml/_quarto.yml:8`.
- **Hecho.** Las dos fichas de curso que leí no tienen ningún título adentro, y el README lo da como regla (`README.md:71-73`): título, orden y tabla salen de las tablas y del motor.

Lo que no cumple:

- **Hecho.** La forma pide callers sin front matter, con un título, un renglón en blanco y el `include` del manuscrito (`render.md:167-169`). Acá no es así:
  - El caller de una materia es una página generada, con datos (la tabla, las referencias de los libros), estructura (un encabezado por curso) y presentación (un bloque `<style>`, `_book/biostat.qmd:3-11`).
  - El caller de carreras y el de inscripción son código R que arma el capítulo al renderizar.
- **Hecho.** La forma pide que un manuscrito que cita termine con su encabezado de referencias y un div `#refs` (`render.md:169-171`). Las fichas citan y no lo tienen; el libro tiene una sola página de referencias (`_book/references.qmd:1-4`).
- **Hecho.** En carreras e inscripción la estructura está dentro del contenido, como tipografía: nombres de programa, grupos de cursos y nombres de vía en negrita, y rótulos al principio de cada bullet (`bioengineering.programs.JHU.md:1, 5, 9`; `routes.open.Berkeley.md:1-6`).
- **Hecho.** Hay presentación en el motor: el CSS de la tabla y los anchos de columna están escritos en `chapters.R:100-108, 130`.
- **Hecho.** `ngr check` no llegó a dar veredicto sobre la forma: se corta antes, en una comprobación de la fuente `sha` (ruling del 2026-12-27, `dev/SoT/deep-research/STATE.md:71`).

Lectura de conjunto:

- **Inferencia.** Referencias y contenido están bien separados. Contenido y estructura lo están en las materias y no en carreras ni en inscripción. La presentación se filtra por el motor, no por el contenido.
- **Inferencia.** Como los bloques de carreras e inscripción entran por `readLines` y no por `include`, las advertencias de `ngr check`, que miran los manuscritos incluidos (`resources-manifest.md:133-142`), no los alcanzan.

### 1.5 Lo que facilita Ariadne

- **Hecho.** La unidad que el owner fijó para la aplicación ya es la unidad del contenido: "la materia es la unidad central. pero tambien quiero poder entrar por carrera, por universidad o por curso" (`STATE.md:88`). Y 456 de los 504 renglones de curso ya tienen su archivo.
- **Hecho.** Todo es texto en Git: tablas separadas por tabuladores, Markdown y BibTeX. Las tablas se leen con una línea (`chapters.R:55-57, 68, 77`).
- **Hecho.** Cada dato tiene su cita y un cotejo mecánico contra la copia de la página.
- **Hecho.** Los productos ya se generan: el motor escribe los callers y las listas de cada master. **Inferencia:** sumar un producto es sumar un escritor al motor.
- **Hecho.** NGR ya tiene el contrato para publicar en Netlify un directorio que no renderiza él: el artefacto de clase `static` (`resources-manifest.md:189-196`) y `ngr deploy` (`deploy.md:10-17`).

### 1.6 Lo que la dificulta

- **Hecho.** La identidad de un curso lleva su materia (`chapters.R:61, 63`). Por eso un curso de dos materias está copiado, y partir una materia obliga a renombrar archivos: en `git status` figuran borradas 11 fichas `histopath.*` y no menos de 16 `signals.*` por la partición de hoy.
- **Hecho.** Programa y vía no tienen clave. **Inferencia:** una página de la aplicación no puede enlazar a "MS in Biotechnology" de Johns Hopkins (`routes.degrees.JHU.md:8`) ni a "Graduate Non-Matriculated" de Washington.
- **Hecho.** La relación que contesta la primera pregunta del owner ("qué conocimientos necesito adquirir") no existe como dato: ningún renglón de plan dice a qué materia corresponde.
- **Hecho.** Lo que se sabe de una fuente está en cuatro lugares: `bib/` (dirección y fecha), los índices por vía, el registro de fuentes y `ledgers/sources.csv`. La clave lleva el año de la lectura, y el relevo dice que "desde el 1 de enero las claves nuevas llevan 2027" (`HANDOFF-BOOKS-20261228.md:80`).
- **Hecho.** Las copias están en una sola máquina y fuera de Git. El cotejo depende de ellas.
- **Hecho.** `ledgers/quotes.csv` nombra 168 archivos de `_chapters/` y 122 ya no existen: es el ledger de una forma anterior del libro.
- **Hecho.** El texto de las fichas está en el idioma de la página: las de UOC están en castellano ("M0.155 Inferencia estadística") dentro de libros en inglés.
- **Inferencia.** Una ficha fechada necesita su fecha a la vista. El programa del que salen los libros de BIOST 511 es de otoño de 2019 (`bib/UW.bib`, entrada `UW2026l`), y la página de la materia no lo dice.

### 1.7 Problemas vividos

Son experiencia de las sesiones que armaron los libros. Donde hay un asiento, lo cito.

- **Hecho.** La estructura se decidió antes que el propósito y hubo que rehacerla. El owner rechazó las páginas por secciones y pestañas: "la alucinacion es la estructura. no tiene ningun proposito, nnguna funcion" (`STATE.md:67`). El recorte a una ficha por curso partió de 565 bloques (`STATE.md:71`).
- **Hecho.** La unidad de conteo estuvo mal: "64carreras es u n error" y "1586 cursos? como es posible? deberian ser 40, 80 a lo mas" (`STATE.md:12`).
- **Hecho.** Los títulos llevaban metadata y hubo que auditarlos todos (`STATE.md:18, 73`).
- **Hecho.** La bibliografía cambió de dueño dos veces el mismo día: de cada curso a la materia, y de archivos a un registro (`STATE.md:73, 91`).
- **Hecho.** El corte en libros cambió más de una vez: un libro en partes, un libro por rama con uno conjunto, y un libro por carrera (`STATE.md:24, 30, 75, 81`). Cada cambio tocó `params.yml`, el manifiesto, los masters y nombres de archivo. Los alias `engineering`, `technology` e `informatics` se aprobaron y se rechazaron el mismo día (`STATE.md:84`).
- **Hecho.** El owner desconfió de que un subagente leyera páginas y redactara ("opus inventa y alucina masivamente", `STATE.md:56`). El contenido entra por guion y cotejo (`STATE.md:56-57`).
- **Hecho.** Quince hosts rechazan la lectura automática y cinco piden navegador (`ledgers/hosts.csv`). La regla es no rodear un rechazo (`STATE.md:48`).
- **Hecho.** La memoria de lo ya investigado vive en el estado de la tarea, que pesa 488 KB y hoy no entró en una sola lectura, y en las 98 entradas de `dev/SoT/deep-research/`.
- **Inferencia.** Varios son el mismo problema: la identidad de las cosas estaba atada a cómo se mostraban (el capítulo, la sección, la pestaña, el libro). Cada cambio de presentación movió archivos y claves.

### 1.8 Qué cambiaría sabiendo que esto alimenta una aplicación

- **Recomendación.** Darle a cada cosa una clave que no dependa de dónde se muestra: universidad, materia, carrera, programa, vía, curso, obra y fuente.
- **Recomendación.** Escribir como tabla cada relación que hoy está en un nombre de archivo o en un renglón de texto.
- **Recomendación.** Separar lo que imprime una página de lo que se escribe sobre ella. Lo primero se refresca desde la fuente; lo segundo no lo toca un refresco.
- **Recomendación.** Llevar una sola lista de fuentes, con clave estable y la fecha de cada lectura.
- **Recomendación.** Empezar por las preguntas que la base tiene que contestar y derivar de ahí las tablas. El owner las dio el 2026-12-24: dónde cursar a distancia una disciplina, y qué cursos tienen contenido que su programa no incluye (`STATE.md:13`).

## 2. Arquitectura propuesta

### 2.1 Una base, dos productos

```
 fuentes                 base (en Git)                      productos (generados)

 páginas web             tablas .tsv
 y PDF                   entidades y relaciones   ───────►  libros NGR
    │                                                       (ngr render)
    ▼                    _chapters/
 evidence/   ◄─cotejo─►  un Markdown por entidad  ───────►  sitio Ariadne
 copias                                                     (estático, a Netlify
 + registro              bib/                                con ngr deploy)
   de fuentes            referencias
```

La base es lo único que se edita. Los libros y el sitio se generan y no se editan. El cotejo ata la base a las copias.

### 2.2 Dónde vive cada cosa

Los nombres de tablas y archivos de esta sección son provisorios: los fija la política de nombres del owner (`STATE.md:17, 84`), que no leí en esta tarea.

- **Universidad.** Clave de hoy (`UW`). Hoy está en `params.yml` con su etiqueta. **Recomendación:** una tabla propia con nombre, país y dirección. El nombre y el país hoy solo están como los imprime cada ranking, en `rankings.tsv`.
- **Materia.** Clave de hoy (`biostat`). Hoy es un capítulo de `params.yml`. **Recomendación:** una tabla de materias con clave, título y familia (bio, computación, después geo). Qué libro lleva cada materia pasa a ser una relación.
- **Carrera.** Clave de hoy (`bioengineering`). **Recomendación:** una tabla de carreras con su familia.
- **Programa**, la carrera de una universidad. **Recomendación:** una tabla con clave, universidad, carrera, nombre como lo imprime la página, nivel y clave de la página; y un Markdown por programa, que hoy es un tramo de un bloque.
- **Renglón de plan.** **Recomendación:** una tabla con programa, renglón, materia y certeza de la asignación. No reemplaza el texto del plan: lo indexa. La delegación `dev/SoT/deep-research/books.3/` está haciendo hoy una primera lectura de esa relación, para otra tarea.
- **Vía de inscripción.** **Recomendación:** una tabla con clave, universidad, clase (abierta, posgrado sin título, título), nombre y página; y un Markdown por vía.
- **Curso.** **Recomendación:** la clave pasa a ser universidad y código, sin la materia. `courses.tsv` queda con un renglón por curso y gana la vía. La relación de curso con materia va en una tabla aparte, de dos columnas.
- **Obra.** `books.tsv` como está. Se le puede sumar el curso que la declara cuando la página es de un curso.
- **Fuente.** **Recomendación:** un solo registro con clave, dirección, clase de página, host, primera y última lectura, estado, SHA-256 y ruta de la copia. Los `.bib` se generan de ahí: son la vista que necesita Pandoc. Las claves que ya existen no se tocan.
- **Ranking.** `rankings.tsv` como está.

Contenido documental libre:

- **Recomendación.** Un Markdown por entidad en `_chapters/`, sin títulos adentro, como las fichas de hoy. Entra entero a los dos productos. No se parte en campos: los temas, los objetivos y la evaluación siguen siendo texto con sus citas.
- **Recomendación.** Lo que escriba el owner o un editor sobre una entidad (una nota, una comparación, su plan) va en un archivo aparte del que copia la fuente. Hoy las portadas llevan texto editorial (`index.book.bioengineering.en.qmd:5-7`).
- **Recomendación.** La modalidad se guarda dos veces: como la imprime la página (`format`, hoy) y en un vocabulario cerrado para poder filtrar. La consulta pide responder por educación a distancia "conservando también información sobre otras modalidades".

### 2.3 Cómo consume cada producto

- **Libros NGR.** El motor sigue escribiendo los callers desde las tablas.
  - La página de una materia sale de la relación curso–materia e incluye la ficha única de cada curso. Un curso de dos materias se incluye dos veces desde un solo archivo.
  - Con un archivo por programa y por vía, los capítulos de carreras e inscripción se pueden escribir estáticos, como las materias. `book.R` deja de hacer falta.
- **Sitio.** El mismo motor escribe una página por materia, curso, universidad, carrera, programa, vía y obra. Cada una lleva el `include` del Markdown de su entidad y sus relaciones resueltas como enlaces. Más un catálogo en JSON de entidades y relaciones para filtrar.
- **oracle.** Lee la base tal cual: las tablas y los Markdown son su base de conocimiento, que es el objetivo de origen (`STATE.md:2`).

### 2.4 Componentes y por qué

- **Git con tablas de texto.** Ya está. El diff de un cambio de oferta se lee renglón por renglón, y no hay servicio que mantener.
- **Markdown con Pandoc y Quarto.** Ya está. Es lo que hace que una cita, una tabla o un enlace se vean igual en el libro y en el sitio.
- **Un generador en R.** Ya está: es `chapters.R` con un escritor más. Más adelante pasa a una librería con su comando, que es el modelo AOM (`.claude/skills/aom/SKILL.md:3`).
- **Quarto como sitio web**, en lugar de como libro, para Ariadne. Es un uso nuevo de algo instalado.
  - **Hecho.** Los libros de hoy ya salen con su índice de búsqueda (`html/book.cs.en/search.json`, 232 entradas).
  - **Inferencia.** Usado como sitio, Quarto trae listados con filtro y búsqueda de texto completo, y alcanza para empezar. No lo probé con este contenido: hay que medirlo con un piloto de una materia.
- **Netlify como hosting estático, con `ngr deploy`.** El sitio no es uno de los cuatro perfiles que renderiza NGR (`book`, `html`, `revealjs`, `docx`; `resources-manifest.md:193`). Entra al manifiesto como artefacto `static`: lo produce el generador y NGR solo lo sube (`render.md:193-194`; `deploy.md:10-17, 31-36`).
- **Lo que no introduzco:** base de datos servida, backend, framework de JavaScript, CMS, grafo.

### 2.5 Qué conservo y qué cambio

Conservo:

- La materia como unidad.
- Un archivo por curso, sin títulos adentro.
- Las tablas de texto y un `.bib` por universidad.
- El cotejo contra las copias.
- El motor que genera los callers, y los cuatro libros.

Cambio:

- La clave del curso.
- Programa y vía pasan a tener clave y archivo propio.
- Cuatro relaciones nuevas como tabla: curso–materia, curso–vía, renglón de plan–materia y materia–libro.
- Un solo registro de fuentes.
- Las copias, en un lugar con respaldo.

## 3. Ejemplo concreto: Biostatistics

La elijo porque es de las tres carreras de bio, tiene muchas universidades, cursos sin sección confirmada, libros repetidos entre páginas y un curso con programa en PDF.

### 3.1 Cómo está hoy

- **Hecho.** `biostat` es un capítulo de la parte Subjects de los tres libros de bio. Tiene 32 renglones en `courses.tsv`, de 17 universidades; 25 con sección a distancia confirmada. Tiene 30 fichas: dos cursos, RBIF 111 de Brandeis y Bioestadística de UOC, no tienen archivo.
- **Hecho.** Tiene 39 renglones en `books.tsv`, que son 31 obras listadas por 8 páginas. La obra `w082`, de Dupont, está en tres páginas (`Purdue2026h`, `UW2026m` y `UW2026n`), cada una con su texto.
- **Hecho.** El registro guarda una referencia por obra y el texto de cada página. La obra `w077`, "R for Data Science", lleva la referencia de la segunda edición, de 2023, que imprime Berkeley, y conserva el renglón de UT Austin, que imprime "Grolemund G & Wickham H, 2017, R for Data Science".
- **Hecho.** Varios planes piden estadística, y ninguno está unido a `biostat`:
  - "STATS 141 Introduction to Statistics for Biology, 5 Units" (`_chapters/bioengineering.programs.Stanford.md:28`).
  - "BME 335 Engineering Probability and Statistics, 3" (`bioengineering.programs.UTAustin.md:12`).
  - "EN.605.657 Statistics for Bioinformatics" (`bioinformatics.programs.JHU.md:34`).
- **Hecho.** El bloque de inscripción de Washington describe un "Certificate in Applied Biostatistics" (`_chapters/routes.graduate.UW.md:20`), y las copias de BIOST 511, 512 y 513 están en `evidence/uw.certificates/`. **Inferencia:** se cursan por esa vía; ningún dato lo dice.

### 3.2 Cómo quedaría

Tablas, con renglones reales. Lo nuevo está marcado con `+`. La asignación del renglón de Stanford es un ejemplo de forma, no una asignación validada.

```
materias         biostat   Biostatistics   bio

cursos           UW.BIOST511   UW   BIOST 511 Medical Biometry I   Online   UW2026i   TRUE   TRUE
                 + vía: la clave de "Certificate in Applied Biostatistics"
                 + modalidad normalizada

curso–materia    UW.BIOST511        biostat
                 Harvard.BIOSE65c   anatomy
                 Harvard.BIOSE65c   physio          (un curso, dos materias, una ficha)

vías             + clave   UW   graduate   Certificate in Applied Biostatistics   + página

programas        + clave   Stanford   bioengineering   + nombre como lo imprime la página   Stanford2026a

renglón–materia  + programa de Stanford   renglón 28   biostat   + certeza

libros           biostat   w082   Dupont WD   Statistical Modeling for Biomedical Researchers
                 2nd edition   Cambridge University Press   2009   9780521614801   UW2026m   <texto de la página>

fuentes          UW2026l   https://www.biostat.washington.edu/sites/default/files/2020-01/2019_AUT_BIOST_511_HughesJ.pdf
                 + clase: programa   + primera lectura 2026-12-27   + última lectura   + sha256   + copia
```

Archivos:

```
_chapters/
  <curso>.UW.BIOST511.md          la ficha de hoy, sin cambios de texto (hoy biostat.UW.BIOST511.md)
  <vía>.UW.<clave>.md             el tramo de routes.graduate.UW.md que empieza en el renglón 20
  <programa>.Stanford.<clave>.md  el tramo de bioengineering.programs.Stanford.md de esa carrera
bib/UW.bib                        generado del registro de fuentes
evidence/uw.certificates/         las copias, como hoy
```

### 3.3 Qué se hace con esa misma información

- **Construir los libros.** El motor escribe `_book/biostat.qmd` como hoy: la tabla sale de cursos y curso–materia, la sección Bibliography de `books.tsv`, y cada sección incluye la ficha del curso. Los tres libros de bio la listan porque la relación materia–libro lo dice.
- **Verla en Ariadne.**
  - La página de Biostatistics muestra lo mismo que la del libro y suma qué programas la piden y con qué curso propio, y los cursos filtrados por modalidad, nivel y sección confirmada.
  - La página de BIOST 511 muestra la ficha entera, su página y la fecha de lectura, la vía, las otras materias del curso y los libros que su programa lista.
- **Navegar.** Desde Dupont se llega a los cursos que lo listan y de ahí a sus universidades. Desde Bioengineering se llega a los programas, de cada programa a las materias que pide, y de cada materia a los cursos a distancia que la dictan.
- **Actualizarla con un skill.** El skill recorre las fuentes de la materia en el registro y pide las que tocan, un intento cada una. Compara el SHA-256 con el anterior; si cambió, guarda la copia nueva y marca los renglones y fichas que citan esa clave. El agente corrige esos textos y corre el cotejo. Lo que no cambió no se toca.
- **Sumar una universidad o un curso.** Una universidad es un renglón de su tabla y su `.bib`. Un curso es un renglón de cursos, uno o más de curso–materia, sus fuentes en el registro con sus copias y su ficha. Después se corren el motor y el cotejo. Ninguna página se escribe a mano.
- **Resolver el cambio de un plan.** Se pide otra vez la página del plan. Si cambió, se guarda la copia nueva al lado de la anterior, se corrige el Markdown del programa contra la copia nueva y se revisan sus renglones en renglón–materia. La copia vieja y la fecha quedan: se puede decir qué cambió y cuándo.

## 4. Mantenimiento y actualización

Flujo de un agente, en orden:

1. **Lista de fuentes.** Antes de pedir nada, qué direcciones se van a leer y cuáles ya están en el registro. La lista y su costo se le llevan al owner.
2. **Lectura.** Un intento por dirección. Cada respuesta se guarda con fecha, estado, dirección final y SHA-256. Un rechazo se anota en el host y no se rodea.
3. **Texto.** Una página HTML se guarda con su texto. Un PDF se pasa a texto con el comando `pdf2md`, que lo procesa localmente (`.claude/skills/pdf2md/SKILL.md:35`). El OCR, solo con autorización del owner (`HANDOFF-BOOKS-20261228.md:105`).
4. **Candidatos.** El agente deja renglones de tabla y fichas candidatas en su carpeta. No escribe en la base.
5. **Cotejo.** Cada texto citado tiene que estar en la copia de su página. Lo que no se halla no entra.
6. **Integración.** Una sola sesión suma los candidatos, corre el motor y renderiza.
7. **Lectura del owner.** Un render sin errores no es el cierre.

Casos:

- **Trazabilidad.** Toda afirmación tiene su clave, toda clave su dirección y toda dirección su copia con huella. Es lo que hay hoy; se suma la fecha de cada lectura a la vista del lector.
- **Actualización parcial.** El refresco trabaja por fuente. El registro dice qué fichas y renglones citan cada clave, así que un cambio de página señala qué revisar.
- **Conflicto con texto editorial.** El texto editorial vive en otro archivo, y un refresco no lo toca. Si una nota cita un dato que cambió, el cotejo la marca, porque la nota también cita la clave.
- **Fuente que desaparece.** No se borra nada. La fuente queda con estado "no responde" y su última copia; el curso queda con `confirmed` en falso y la fecha de la última vez que se vio.
- **Cambio de oferta.** `confirmed` gana una fecha. Un curso que dejó de dictarse a distancia sigue en la base, con otra modalidad.
- **No repetir.** Lo que ya se pidió, lo que se rechazó y lo que no se halló tiene que estar en el registro de fuentes y en `ledgers/hosts.csv`, no en el estado de una tarea.
- **Perder información.** Dos riesgos de hoy: las copias en una sola máquina, y las fichas duplicadas de los cursos de dos materias, que un refresco puede dejar distintas.

Del skill a la librería:

- **Recomendación.** Primero fijar el contrato de datos en este repositorio: tablas, claves y nombres de archivo. Cuando deje de moverse, sacar las herramientas (motor, cotejo, lectura de fuentes, generador del sitio) a un módulo, que es una librería de R con su comando (`aom/SKILL.md:3`). El skill opera ese comando y no lee el código (`~/.claude/CLAUDE.md`, sección Skills).
- **Hecho.** Hoy el motor está en R y el cotejo y los guiones de lote en Python.
- **Inferencia.** Los guiones de `scripts/lot/` son adaptadores de un sitio cada uno. Un rediseño del sitio los rompe.

## 5. La aplicación

### 5.1 Desde el usuario

- **Entrada por materia.** La lista de materias por familia, con sus números (universidades, cursos, cursos con temas, libros), que es la tabla de la portada de hoy. La página de una materia trae qué carreras la piden, la tabla de cursos con filtros, la bibliografía y los cursos.
- **Entrada por carrera.** Los programas de referencia uno al lado del otro, las materias que piden y, para cada materia, cuántos cursos a distancia con crédito hay. Es la vista que contesta "qué necesito y dónde lo consigo".
- **Entrada por universidad.** Sus vías de inscripción con las condiciones, sus cursos por materia, sus programas y su lugar en los rankings.
- **Entrada por curso.** La ficha entera, tal como está en la base, con el enlace a la página del curso, la fecha de lectura, la vía y los libros.
- **Búsqueda.** De texto completo sobre todo el contenido, y por código de curso.
- **Lectura.** Ninguna página resume. Las listas y las tablas son índices que llevan a la página entera; el owner lo pidió así: "si no pierdo contenidos ni detalles esta bien" (`STATE.md:88`).
- **Más adelante.** Un plan propio (cursos elegidos, cursados) guardado en el navegador del usuario, no en el sitio.

### 5.2 Construcción y publicación

- **Recomendación.** El generador escribe el proyecto del sitio desde la base y lo renderiza a un directorio. Ese directorio se declara en `manifest.json` como artefacto `static`, con su `siteSlug` y su `domain`, y se sube con `ngr deploy` (`deploy.md:10-17`). El sitio se registra con `ngr deploy init` (`deploy.md:52-69`). La configuración del dominio es otra operación de NGR, que no leí.
- **Hecho.** El dominio no está decidido: el sitio va en `ariadne.<dominio>` (`STATE.md:87`).
- **Recomendación.** Ninguna infraestructura además del hosting estático. La construcción es local, como el render de hoy. La regla de la casa es que el trabajo de `dev` no corre Actions (`.claude/skills/git/SKILL.md:326-328`).
- **Inferencia.** El sitio tendría unas ochocientas páginas chicas, sin código que ejecutar. Cada libro de hoy pesa unos 20 MB renderizado.

## 6. Análisis crítico

### 6.1 Debilidades de la propuesta

- Cambiar la clave del curso toca 504 renglones, 456 archivos y el ledger del cotejo. Es mecánico y es grande.
- La integridad entre tablas la cuida un guion, no un motor de base de datos. Hoy son trece comprobaciones; con más tablas son más.
- La asignación de un renglón de plan a una materia es una lectura, no un dato impreso. La regla del owner es que nada se infiere: esa tabla necesita su validación y tiene que mostrarse como asignación, con su certeza.
- No probé Quarto como sitio con este contenido. Los filtros de sus listados pueden quedar cortos para cruzar materia, modalidad y nivel; ahí haría falta un poco de JavaScript propio sobre el catálogo.
- Las fichas siguen siendo texto: una consulta como "cursos que cubren supervivencia" depende de la búsqueda de texto o de oracle, no de un campo.
- Dos idiomas en el contenido y dos lenguajes en las herramientas.
- El modelo de vía es el más flojo: una vía puede ser un certificado, una matrícula sin título o una maestría, y un curso puede cursarse por más de una.

### 6.2 Alternativas

- **Publicar los cuatro libros como están y nada más.** Es lo más barato y sirve hoy. No da entrada por universidad ni por curso, y repite las 18 materias de bio en tres sitios.
- **Más libros NGR como vistas** (uno por universidad, uno de carreras). Todo queda dentro de `ngr render`. No hay página por curso ni filtros, y cada vista vuelve a renderizar el mismo contenido.
- **Una base de datos con una aplicación servida.** Da consultas ricas. Pide un servidor, deja de ser texto en Git y obliga a guardar el Markdown dentro de la base o a mantener dos lugares.
- **Un generador de sitios de JavaScript.** Da más libertad de interfaz. Pierde el procesador de citas de Pandoc: habría que rehacer la resolución de `[@clave]` y mantener dos motores de Markdown, uno para el libro y otro para el sitio.
- **Un CMS.** Sirve cuando editan personas. Acá edita un agente contra copias de fuentes; un CMS saca el contenido de Git y del cotejo.
- **Un grafo de conocimiento.** Modela bien las relaciones. Son pocas clases de entidad y pocas relaciones: tablas alcanzan.

### 6.3 Difícil de revertir, postergable, riesgo de sobreingeniería

Difícil de revertir:

- Las claves de curso, programa y vía, y los nombres de archivo. Todo enlace del sitio y toda cita cuelgan de ellas.
- La forma de la clave de cita y qué significa su año.
- La separación entre texto de la fuente y texto editorial, una vez que haya notas escritas.
- Publicar. El sitio abierto reproduce textos de páginas de universidades.

Se puede postergar:

- El motor de búsqueda y los filtros finos.
- El plan propio del usuario.
- La librería de R y su comando.
- Una base SQLite generada para consultas.
- La interfaz en más de un idioma.

Riesgos de sobreingeniería:

- Partir las fichas en campos para llenar una plantilla. Va contra lo que pide la consulta.
- Un sistema genérico de "tipos de conocimiento" antes de tener el tercer tipo.
- Refrescos automáticos sin que alguien lea el cambio.
- Normalizar todo lo que imprime una página.

### 6.4 Lo indispensable para empezar

1. Fijar las claves y los nombres (decisión del owner).
2. Sacar la materia de la identidad del curso y escribir la tabla curso–materia. Desaparecen las fichas duplicadas.
3. Darles clave y archivo propio a programas y vías.
4. Un piloto del sitio con una materia, sus cursos y sus universidades, generado de la base, para medir si Quarto alcanza.
5. Las copias, en un lugar con respaldo.

Después: renglón de plan–materia, el registro único de fuentes, la modalidad normalizada, el refresco por fuente y la librería.

## Decisiones del owner

1. Si el sitio se genera con Quarto desde la misma base, como propongo, o con otra tecnología.
2. Las claves y los nombres de curso, programa, vía, tablas y archivos, por su política de nombres.
3. Si la clave del curso se separa de la materia ahora, con el renombrado que implica.
4. Dónde viven las copias de las fuentes para que no dependan de una máquina.
5. Si la asignación de renglones de plan a materias entra a la base como dato, y quién la valida.
6. El vocabulario cerrado de la modalidad.
7. Si el año de una clave de cita queda como año de la primera lectura y no cambia al refrescar.
8. Si las herramientas pasan todas a R cuando se arme la librería, o quedan R y Python.
9. Si el sitio es público. Reproduce textos de páginas de universidades y, si lleva un plan personal, datos suyos.
10. El idioma de la interfaz y qué se hace con las fichas en castellano.
11. El dominio.

## Lo que no se miró

- No abrí ninguna copia de `evidence/`; leí solo sus índices.
- No leí la política de nombres ni el proyecto `reports/sha`.
- No leí las referencias de NGR sobre dominios, trabajos largos y evidencia de recetas.
- De `params.yml` leí los renglones 1-70 y 104-150; de `README.md`, 61-128; de `_book/biostat.qmd`, los tramos citados; de los bloques de carreras, los tramos citados y sus renglones en negrita.
- No corrí `ngr check`, el motor, el cotejo ni un render: lo dicho sobre ellos sale de leer su código y sus contratos.
- No probé Quarto como sitio. Lo dicho sobre listados y búsqueda está marcado como inferencia.
- Los recuentos de rótulos de las fichas salen de una búsqueda por patrón sobre `_chapters/`, no de una lectura.
