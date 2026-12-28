# pipe2027

Base de bloques de la que se renderizan libros HTML de NGR, en inglés, uno por
carrera. Cada libro se renderiza por separado. Los libros son el mapa de los cursos universitarios a
distancia con crédito que se pueden tomar mientras se cursa una carrera local
de Computer Science, y la base de conocimiento que después se consulta con
oracle. Dicen qué exige cada carrera, qué cursos se pueden tomar, con qué
requisitos, créditos, fechas e inscripción, qué programa tiene cada curso y
cuál es su bibliografía.

Entran solo cursos con crédito hacia un título o una certificación oficial.
Los libros son hoy un borrador de recopilación: cada dato es lo que imprime la
página de la universidad, con su cita.

## Libros

Son cuatro, uno por carrera, alias de `manifest.json`, y se renderizan con el
perfil `book`. El título de cada uno es el nombre de su carrera y está en su
master y en su portada.

- `bioengineering`: Bioengineering.
- `biotechnology`: Biotechnology.
- `bioinformatics`: Bioinformatics.
- `cs`: Computer Science.

De cada alias: master `_master/book.<alias>.en.qmd`, portada
`index.book.<alias>.en.qmd` y salida `html/book.<alias>.en/`.

La portada de un libro incluye su resumen, `_book/summary.<alias>.md`: una fila
por materia con sus universidades, sus cursos, los cursos que traen temas y los
libros de su bibliografía, y una fila final con el total del libro. Incluye
también sus rankings, `_book/rankings.<alias>.md`: una fila por universidad que
el libro cita, con su lugar en cada tabla de `rankings.tsv` que nombra al libro.

Cada libro tiene tres clases de capítulo:

- `Programs`: los planes de carrera de cada universidad, que dicen qué exige
  la carrera del libro. Es un capítulo por libro, con la misma clave que su
  alias, y tiene una sola sección, `programs`, sin título.
- `Enrollment` (clave `routes`): las condiciones para cursar en cada
  universidad (admisión, cursar desde el exterior, idioma, exámenes, topes,
  reconocimiento del crédito), escritas una sola vez para los cuatro libros, en
  las secciones Open Enrollment, Non-Degree Graduate Study y Degrees (claves
  `open`, `graduate` y `degrees`).
- `Subjects`: un capítulo por materia. La página de una materia es la tabla de
  sus cursos, la bibliografía de la materia y una sección por curso con su
  ficha. Los tres libros de bio llevan las mismas 18 materias, escritas una
  sola vez.

Materias de los tres libros de bio: Biology, Biochemistry, Genetics, Organic Chemistry, Anatomy,
Physiology, Histology, Pathology, Biostatistics, Biomechanics, Biomaterials,
Instrumentation, Signals, Imaging, Transport Phenomena, Bioinformatics, Systems
Biology y Biotechnology.

Materias de CS: Programming, Discrete Mathematics, Algorithms, Theory of
Computation, Computer Architecture, Operating Systems, Networks, Databases,
Software Engineering, Security, Data Science y Artificial Intelligence.

La lista vigente de capítulos, secciones y universidades es la de `params.yml`.

## Bloques y fragmentos

El contenido está en `_chapters/`, en dos formas.

Los capítulos `Programs` y `Enrollment` están en bloques, un archivo por
capítulo, sección y universidad: `_chapters/<capítulo>.<sección>.<Clave>.md`.
Un bloque es lo que una universidad aporta a una sección, sin encabezado
propio: `_chapters/routes.open.Harvard.md` es la pestaña Harvard de la sección
Open Enrollment de Enrollment.

Los capítulos de materia están en fragmentos, un archivo por curso:
`_chapters/<materia>.<Clave>.<curso>.md`. Un fragmento es la ficha de un curso
(la descripción, los requisitos y las listas, con sus citas), sin ningún título
adentro. Los libros no van en la ficha: la bibliografía es de la materia y sale
de `books.tsv`. La página de una materia es su título, la tabla de sus cursos,
la sección Bibliography cuando `books.tsv` tiene libros de esa materia y una
sección por curso con el nombre del curso, la universidad con la dirección de
la página del curso y su ficha.

- `params.yml`: el registro. `params.book.universities` da la clave y la
  etiqueta de cada universidad, y su orden es el de las pestañas y el de la
  tabla de una materia. `params.book.chapters` da de cada capítulo la clave, el
  título, la parte y los libros que lo llevan; un capítulo en bloques lleva
  además sus secciones, y un capítulo sin secciones es una página de materia.
- `_local/courses.tsv`: un renglón por curso de una materia, en el orden de la tabla:
  materia, universidad, el nombre de archivo del curso, su nombre, el nivel, la
  modalidad, la clave de la página que enlaza (`page`), si esa página es la
  propia del curso o una que lo lista (`own`) y si tiene confirmada una sección
  a distancia vigente (`confirmed`).
- `_local/books.tsv`: un renglón por libro de una materia y página que lo lista: la
  materia, la obra (`work`, la misma clave en cada renglón del mismo libro), su
  referencia (autor, título, edición, editorial, año e ISBN) y, como evidencia,
  la clave de la página (`page`) y el texto con que esa página imprime el libro
  (`text`). La bibliografía de una materia muestra cada obra una vez, en el
  orden del registro, como referencia y con la cita de cada página que la
  lista. Cada campo de una referencia se escribe como lo imprime alguna de las
  páginas de la obra: nada se completa de memoria. Un libro que declara un
  curso del libro entra con esa sola página; uno que viene de otra fuente entra
  cuando lo listan dos o más. Se escribe la edición más nueva que liste una
  fuente.
- `_local/rankings.tsv`: un renglón por universidad y tabla de ranking que la lista:
  universidad, ranking, edición, tabla, los libros cuya portada la muestra
  (`books`, alias separados por un espacio; la tabla que nombra a todos va
  primera), el lugar, el nombre y el país como los imprime la tabla, y la clave
  de la página de la tabla. El orden de sus tablas es el de las columnas.
  `bib/THE.bib` y `bib/ARWU.bib` tienen las referencias de esas páginas y cada
  master los lista a mano.
- `bib/<Clave>.bib`: las referencias de cada universidad. La clave de una cita
  es la clave de su universidad, el año y letras (`Harvard2026d`).
- `scripts/setup/book.R`: arma en el render las secciones de un capítulo en
  bloques y sus pestañas, en el orden del registro. Un bloque que el registro
  no lista detiene el render con su nombre.
- `scripts/setup/chapters.R`: escribe los callers `_book/<capítulo>.qmd`, el
  resumen y los rankings de cada libro y las listas de capítulos y de bibliografías de cada
  master. El caller de un capítulo en bloques tiene su título y la llamada a
  `book.R`; el de una materia es la página entera, escrita desde `courses.tsv`,
  `books.tsv` y los fragmentos, con la bibliografía de la materia y el include
  de cada ficha.

Una universidad, un capítulo o una sección nuevos son una entrada en
`params.yml`; un curso nuevo de una materia es un renglón de `courses.tsv` y su
fragmento. Después de cualquiera de esos cambios, o de cambiar `books.tsv`,
`rankings.tsv` o los temas de un fragmento, se corre desde la raíz:

```text
Rscript scripts/setup/chapters.R
```

## Render

Desde la raíz del repositorio:

```text
ngr render --manifest manifest.json --only bioengineering,biotechnology,bioinformatics,cs --dry-run
ngr render --manifest manifest.json --only bioengineering,biotechnology,bioinformatics,cs
```

La primera línea valida el manifiesto y la selección sin renderizar. La salida
va a `html/`, que Git ignora. El render necesita `quarto` y R con `knitr`
(`yml/_quarto.yml` declara `engine: knitr`), `here`, `data.table` y `yaml`;
`scripts/setup/chapters.R` usa además `jsonlite`.

## Lotes

El contenido entra por lotes: los cursos de una vía de una universidad, leídos
en sus páginas públicas. Las reglas están en
`dev/SoT/deep-research/route.rules.md`.

- Un guion por catálogo, en `scripts/lot/`, pide una vez cada página, guarda su
  copia en `evidence/<vía>/` (`raw/`, `text/` e `index.tsv`) y escribe los
  bloques candidatos en la carpeta del lote, `dev/SoT/deep-research/<lote>/`.
  `scripts/lot/copies.py` lleva las copias y las claves de cita;
  `scripts/lot/block.py` arma el bloque de un curso.
- `scripts/check/lot.py` coteja el lote con las copias: cada frase entre comillas
  tiene que estar en la página de su clave.
- `scripts/lot/join.py` une el lote a los bloques y suma sus referencias a
  `bib/<Clave>.bib`.

```text
python3 -I -B scripts/check/lot.py . dev/SoT/deep-research/<lote> evidence/<vía>
python3 -I -B scripts/lot/join.py . dev/SoT/deep-research/<lote>
```

`evidence/` está fuera de Git: el estado de la tarea cita la ruta y el SHA-256
del zip de cada vía.

## Fuentes

`scripts/check/sources.R` pide una vez cada página que el libro cita y compara con
ella las frases entre comillas del libro:

```text
Rscript scripts/check/sources.R <proyecto> <copias>
```

Reescribe `ledgers/sources.csv`, con una fila por fuente, y
`ledgers/quotes.csv`, con una por frase y página. `ledgers/hosts.csv` lista los
hosts que no se piden (`refused`) y los que piden navegador (`browser`).

`scripts/check/lines.py` coteja, sin pedir nada, cada línea con cita del libro contra
las copias ya guardadas de sus páginas, las de cada vía y las del registro: las
frases entre comillas y, en los bullets sin comillas, el código, el título y
los demás elementos. De una materia coteja cada texto de cada fragmento,
entero, contra la página de su cita, y el nombre y la modalidad de cada renglón
de `courses.tsv` contra su página. De `books.tsv` coteja el texto de cada
renglón, entero, contra la página de su clave, y cada campo de la referencia de
una obra, reducido a sus letras y números, contra los textos de esa obra:

```text
python3 -I -B scripts/check/lines.py . ledgers/lines.csv
```

Reescribe `ledgers/lines.csv`, con una fila por cosa comparada (`TRUE`, `FALSE`
o sin veredicto con su motivo).

## Trabajo en curso

- `dev/SoT/deep-research/STATE.md`: el estado de la tarea, con el objetivo, las
  decisiones del owner, lo hecho que no se repite y el paso siguiente. Es lo
  primero que lee una sesión nueva.
- `dev/SoT/deep-research/PLAN.md`: el plan aprobado. `QUEUE.md` es la cola de
  vías; `PENDING.md` y `UNASSIGNED.md`, lo que todavía no entró al libro.
- `dev/handoff/`: los relevos, uno por rama.
- `dev/skills/studyplan/`: prototipo del método para sumar otra rama. No es un
  skill aprobado.

## Recursos de formato

`bib/apa.csl`, `bib/verri.bib`, `yml/`, `styles/` y `lua/` vienen de los
scaffolds `ngr` y `sha` que registra `manifest.json` en `scaffolds`.

```text
ngr status --check
ngr pull
```

`ngr status --check` los compara con sus fuentes y `ngr pull` los actualiza.

## Historia

- La pre-investigación del 2026-12-22, 29 fichas en `kb/A1/`, se volcó a los
  bloques y salió del árbol. Una ficha se lee con
  `git show 13f611a:kb/A1/<ficha>.md`.
- Hasta el commit `087dec8`, donde sigue la rama `main`, el repositorio
  contenía un relevamiento de planes de estudio y programas de carreras
  (UNCUYO, UBA, UNER, UM, Stanford y MIT). Se lee con
  `git show 087dec8:<ruta>`.
