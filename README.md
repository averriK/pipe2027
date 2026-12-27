# pipe2027

Base de bloques de la que se renderizan libros HTML de NGR, en inglés, uno por
rama de carreras. Los libros son el mapa de los cursos universitarios a
distancia con crédito que se pueden tomar mientras se cursa una carrera local
de Computer Science, y la base de conocimiento que después se consulta con
oracle. Dicen qué exige cada carrera, qué cursos se pueden tomar, con qué
requisitos, créditos, fechas e inscripción, qué programa tiene cada curso y
cuál es su bibliografía.

Entran solo cursos con crédito hacia un título o una certificación oficial.
Los libros son hoy un borrador de recopilación: cada dato es lo que imprime la
página de la universidad, con su cita.

## Libros

Los tres son alias de `manifest.json` y se renderizan con el perfil `book`.

- `bio`: "Bioengineering & BioTechnology (BIO)". Master
  `_master/book.bio.en.qmd`, portada `index.book.bio.en.qmd`, salida
  `html/book.bio.en/`.
- `cs`: "Computer Science (CS)". Master `_master/book.cs.en.qmd`, portada
  `index.book.cs.en.qmd`, salida `html/book.cs.en/`.
- `book`: "Remote Study Plan", los dos juntos. Master `_master/book.en.qmd`,
  portada `index.qmd`, salida `html/book.en/`.

Cada libro tiene tres clases de capítulo:

- Programas (`Bio Programs`, `CS Programs`): los planes de carrera de cada
  universidad, que dicen qué exige cada carrera. En BIO van por familia:
  Bioengineering, Biotechnology, Bioinformatics y Related Programs.
- `Routes`: las condiciones para cursar en cada universidad (admisión, cursar
  desde el exterior, idioma, exámenes, topes, reconocimiento del crédito), una
  sola vez para los tres libros, en las secciones Open, Graduate y Degrees.
- `Subjects`: un capítulo por materia, con una pestaña por universidad en cada
  sección. La forma aprobada de una materia es Courses, Syllabus y
  Bibliography.

Materias de BIO: Biology, Biochemistry, Genetics, Organic Chemistry, Anatomy,
Physiology, Histology and Pathology, Biostatistics, Biomechanics, Biomaterials,
Instrumentation, Signals and Imaging, Transport, Bioinformatics, Systems
Biology y Biotechnology.

Materias de CS: Programming, Discrete Mathematics, Algorithms, Theory of
Computation, Computer Architecture, Operating Systems, Networks, Databases,
Software Engineering, Security, Data Science y Artificial Intelligence.

La lista vigente de capítulos, secciones y universidades es la de `params.yml`.

## Bloques

El contenido está en `_chapters/`, un archivo por capítulo, sección y
universidad: `_chapters/<capítulo>.<sección>.<Clave>.md`. Un bloque es lo que
una universidad aporta a una sección, sin encabezado propio:
`_chapters/physio.syllabus.Harvard.md` es la pestaña Harvard de la sección
Syllabus de Physiology.

- `params.yml`: el registro. `params.book.universities` da la clave y la
  etiqueta de pestaña de cada universidad, y su orden es el de las pestañas.
  `params.book.chapters` da de cada capítulo la clave, el título, la parte, los
  libros que lo llevan y las secciones.
- `bib/<Clave>.bib`: las referencias de cada universidad. La clave de una cita
  es la clave de su universidad, el año y letras (`Harvard2026d`).
- `scripts/setup/book.R`: arma en el render las secciones de un capítulo y sus
  pestañas desde los bloques, en el orden del registro. Un bloque que el
  registro no lista detiene el render con su nombre.
- `scripts/setup/chapters.R`: escribe, desde el registro y los bloques, los
  callers `_book/<capítulo>.qmd` y las listas de capítulos y de bibliografías
  de cada master.

Una universidad, un capítulo o una sección nuevos son una entrada en
`params.yml` y una corrida, desde la raíz, de:

```text
Rscript scripts/setup/chapters.R
```

## Render

Desde la raíz del repositorio:

```text
ngr render --manifest manifest.json --only bio,cs,book --dry-run
ngr render --manifest manifest.json --only bio,cs,book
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
- `checks/lot.py` coteja el lote con las copias: cada frase entre comillas
  tiene que estar en la página de su clave.
- `scripts/lot/join.py` une el lote a los bloques y suma sus referencias a
  `bib/<Clave>.bib`.

```text
python3 -I -B checks/lot.py . dev/SoT/deep-research/<lote> evidence/<vía>
python3 -I -B scripts/lot/join.py . dev/SoT/deep-research/<lote>
```

`evidence/` está fuera de Git: el estado de la tarea cita la ruta y el SHA-256
del zip de cada vía.

## Fuentes

`checks/sources.R` pide una vez cada página que el libro cita y compara con
ella las frases entre comillas del libro:

```text
Rscript checks/sources.R <proyecto> <copias>
```

Reescribe `ledgers/sources.csv`, con una fila por fuente, y
`ledgers/quotes.csv`, con una por frase y página. `ledgers/hosts.csv` lista los
hosts que no se piden (`refused`) y los que piden navegador (`browser`).

`checks/lines.py` coteja, sin pedir nada, cada línea con cita del libro contra
las copias ya guardadas de sus páginas, las de cada vía y las del registro: las
frases entre comillas y, en los bullets sin comillas, el código, el título y
los demás elementos:

```text
python3 -I -B checks/lines.py . ledgers/lines.csv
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
