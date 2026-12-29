# Dashboard de ariadneX | Diseño

29 de diciembre de 2026 · sesión delegada de `pipe2027-23` (Claude Fable 5.2) · para la lectura del owner.

Es un diseño. Nada está construido, nada se tocó en `~/github/projects/ariadne` y no hay commit. Lo que se afirma de un archivo se leyó hoy en el archivo y en las líneas que se citan. La base cambió mientras se escribía: sus tablas son de las 08:58 y su `README.md` de las 08:59, y lo citado es esa versión. Lo que dice «contado hoy» salió de sondas de una línea sobre las fichas, que no se guardaron. No se abrió ninguna página en un navegador.

Rutas cortas:

- `A/` es `~/github/projects/ariadne/` y `X/` es `A/ariadneX/`.
- `N.R` es `~/github/libraries/newmark/lib/R/buildProjectDashboard.R` y `N.test` es su prueba, `~/github/libraries/newmark/lib/tests/testthat/test-buildProjectDashboard.R`.
- `G.html` es la página de registros de gmdb, `~/github/libraries/gmdb/dev/SoT/visor-sismos-plan-20261227/candidato-unico/scripts/app/records.html`.
- `G.audit` es `~/github/libraries/gmdb/dev/dashboard/AUDIT.md` y `G.lecciones` es `~/github/libraries/gmdb/dev/newmark/LECCIONES-pagina-taludes-20261225.md`.
- `FINDINGS` es `dev/SoT/deep-research/reader.audit/FINDINGS.md`, la auditoría de Codex del visor viejo, de hoy.
- `physio.qmd` es `A/pipe2027/_book/physio.qmd`.

## Reglas de newmark y de gmdb

Cada regla dice dónde se la ve y si aplica acá. Las palabras del owner que guardan las lecciones las dijo sobre newmark (`G.lecciones:5`).

**En R**

- La biblioteca da una función que escribe los archivos de datos, y la página es un archivo fijo que no se genera (`N.R:24-252`; `G.lecciones:19`). Aplica.
- La función lee productos guardados y no calcula (`G.lecciones:145`; `G.audit:45`). Aplica: los cruces son de `X/index.R:75-132` y el dashboard no los repite.
- Un producto se comprueba con las reglas del que lo escribe (`N.R:106-114`; `G.lecciones:53`). Aplica: las reglas de las fichas están en `X/index.R:28-54`.
- Cada argumento se comprueba al entrar, con su mensaje (`N.R:25-38`; `N.test:285-299`). Aplica.
- Cada falla nombra el archivo de entrada que encontró mal (`N.R:58-60,275-277`; `G.lecciones:69`). Aplica: `X/index.R:32,43,52,54` ya nombra la ficha. El visor viejo avisa `Invalid catalog flag` sin archivo ni curso (`A/build.R:63`; `FINDINGS:22`).
- Todo o nada: se escribe al lado del destino y se renombra al final, y una falla no deja nada (`N.R:241-251`; `N.test:333-344`). Aplica con un cambio. newmark rechaza un destino que existe (`N.R:43`); acá el archivo se rehace con cada ficha nueva, así que el nuevo reemplaza al anterior recién cuando está completo.
- Ninguna ruta fija: la entrada y el destino son argumentos (`N.R:39-42`; `G.lecciones:61`). Aplica: `X/index.R:13-15` ya recibe la carpeta de la base.
- Los textos que la página muestra entran como un argumento y se escriben sin cambios (`N.R:16-18,238`; `N.test:140`). Aplica: es el lugar de las notas (ver Textos de la interfaz).
- El archivo de datos es una línea `receive("<clave>",<valor>);` que termina en LF, y se abre igual desde el disco y desde un sitio (`N.R:279-287`; `N.test:165-173`; `G.html:170-173`). Aplica.
- Un archivo por caso, pedido cuando hace falta (`N.R:193-200`; `G.html:174-198`). No aplica hoy. Allá son 2596 archivos (`G.lecciones:26`). Acá las 835 fichas pesan 1,9 MB y las tablas 0,3 MB, contado hoy, y entran en un archivo. `FINDINGS:23` llega a lo mismo.
- `yyjsonr`, para conservar los decimales (`N.R:281-286`). No aplica: la base trae textos y cuentas enteras, y `X/index.R:30` ya usa `jsonlite`.
- No se comprueba que lo instalado exista (`G.lecciones:107`). Aplica.
- Se dice qué productos válidos la página no puede leer (`G.lecciones:65`). Aplica a las marcas de los textos (ver Arquitectura).
- Las pruebas corren en carpetas temporales y miran los archivos escritos, que nada más cambió y el mensaje de cada rechazo (`N.test:112-141,285-331`). Aplica.
- El código se acepta por bytes contra el prototipo, y la comparación se muestra fallando con un cambio roto a propósito (`G.lecciones:26-27`). Aplica la forma y no el prototipo: el visor de Codex fue rechazado (`A/dev/bugs/BUG-ARIADNE-INTERFAZ-SIN-RESPALDO-20261228.md:9`). Ver Primer paso.
- Scaffold, tejido con NGR y notas por idioma (`G.lecciones:19,113`). No aplica: acá no se teje un informe y la interfaz va en inglés.

**En JavaScript**

- La página no calcula: dibuja los valores de los archivos (`G.html:147-148`; `G.audit:47,107`). Aplica. La página elige y ordena filas. Las cuentas de la base salen de una tabla (`X/README.md:59`) y la página cuenta las filas que tiene a la vista.
- Lo que el producto declara, la página no lo deduce (`G.audit:103`). Aplica: qué lleva cada columna llega escrito en el archivo de datos.
- Los rótulos son los nombres de las tablas y no palabras en prosa, y la nota de un término se ve al pasar el cursor (`G.lecciones:85`; `G.html:109-112`). Aplica si el owner lo confirma (ver Decisiones del owner).
- Los textos llegan como datos, antes que la página, y la página no elige idioma (`G.html:150-157`). Aplica.
- Una raíz con su `id`, de la que cuelgan los estilos y los demás `id`, y un bloque de script en modo estricto (`G.html:1-14,135-136,149`). Aplica.
- El contenido se arma con `createElement` y `textContent` (`G.html:474-481,1068-1075`). Aplica. El visor viejo arma HTML con cadenas y lo pone con `innerHTML` (`A/reader.js:18,27,34,280`).
- Un cambio arma el estado que sigue, lo comprueba y recién entonces dibuja; el que falla deja lo anterior a la vista y dice la causa (`G.html:236-244,455-460`). Aplica, sin los turnos de `G.html:373-374`: con un archivo de datos no hay lecturas a medias.
- La dirección lleva las elecciones, y una que nombra algo que no existe falla en lugar de caer en otra cosa (`G.html:359-361,383,452-453,1241-1244`). Aplica. Los defectos 1, 3 y 4 del visor viejo son elecciones que se pierden al cambiar de vista (`FINDINGS:7,9,10`).
- Un archivo se toma entero o se rechaza (`G.html:294-303`). Aplica al archivo de datos.
- La falla se ve en una línea, con su archivo y su causa (`G.html:362-367`). Aplica la línea. El botón de reintentar queda afuera: su rótulo sale de un texto aparte (`G.html:157`) y recargar la página alcanza.
- Lista desplegable cuando la cantidad no tiene tope (`G.lecciones:81`; `G.html:109-110`). Aplica: hay 42 universidades y 30 materias.
- Claro y oscuro con las mismas variables (`G.html:3-13`). Aplica siguiendo al sistema, sin el botón de `G.html:115`.
- Foco visible (`G.html:25`). Aplica.
- Carga por partes, lectura adelantada, historias empacadas, gráficos en `canvas` y lectura fijada (`G.html:121-128,201-234`; `G.lecciones:77`). No aplica: acá no hay series ni gráficos.

**De estilo**

- Letra de 13 px del sistema; tablas de 12 px, cifras alineadas, celdas de 2 px por 6 px y una línea bajo cada fila (`G.html:10,55-58`). Aplica a las listas. El visor viejo usa celdas de 13 px por 15 px (`A/reader.css:100`; `FINDINGS:21`).
- Las celdas van en una línea (`G.html:56`). Aplica a claves y cuentas. Los nombres y los títulos son largos y parten en varias.
- Controles en una barra que envuelve, agrupados (`G.html:15-22`). Aplica.
- Paneles con borde de 1 px y 8 px de aire (`G.html:30`). Aplica.
- Claves en letra de ancho fijo (`G.html:48,86-87`). Aplica.
- Una tabla ocupa el ancho de su contenido, varias van lado a lado y la que no entra se desplaza dentro de su caja (`G.lecciones:153`). Aplica a las tablas cortas. La de cursos usa el ancho entero.
- Prosa con interlínea 1,5 y ancho máximo (`G.html:93-94`). Aplica a descripciones, planes y vías.
- Bandas de cuantiles y período cero (`G.lecciones:137,141`). No aplica.

## Arquitectura

Son tres piezas, como en gmdb (`G.audit:15-17`): la que lee y cruza la base, la que escribe el archivo de datos y la página.

**Qué genera R.** Un archivo de datos, que trae:

- las tablas, con sus columnas en el orden de los CSV y las celdas de varios valores como listas;
- de cada columna, qué lleva: claves de otra colección, un sí o no, una cuenta, un texto, una dirección o la clave de una página; sale de las dos constantes que hoy lo dicen en R (`X/index.R:19-22` y `X/index.R:24`);
- de cada colección, el campo con que se la nombra en pantalla: `label`, `title` o `name` (`X/README.md:11-18`);
- la clave de la ficha de cada fila, armada con la regla de `X/index.R:31`;
- las fichas enteras, sin cambios;
- las notas, sin cambios.

**Qué carga la página.** Un archivo HTML fijo, con sus estilos y su script adentro, y el archivo de datos, pedido con una etiqueta `<script>`. Se abre desde el disco.

**El código R.** Tres unidades:

- Leer, comprobar y cruzar. Hoy es el cuerpo de `X/index.R:28-132`. Pasa a ser una función que recibe la carpeta de la base y devuelve las fichas y las tablas.
- Escribir los CSV. Es `X/index.R:133-134`, como hoy.
- Escribir el archivo de datos. Es nueva y recibe la carpeta de la base, las notas y el destino.

Las dos escrituras usan la misma función de cruce. Leer los CSV ya escritos se descarta: una celda de varios valores va unida con `|` (`X/index.R:134`; `X/README.md:59`) y el CSV calla qué columnas son listas. Los nombres de las funciones y de sus argumentos se eligen al construir, con la tabla de la skill `r` y comparados con `buildProjectDashboard(file, root, sites, labels, cuts, bands, notes, path)` (`N.R:24`; `G.lecciones:38-39`).

Ariadne no tiene hoy `lib/`, `cli/` ni `app/`. En un módulo, las funciones y sus pruebas van en `lib/`, el comando en `cli/` y la página en `app/` (`~/github/libraries/gmdb/dev/ARCHITECTURE.md:7-10`). Dónde va el código es la decisión 9 de `A/dev/SoT/data/PLAN.md:45`, que sigue abierta. Este diseño no crea carpetas.

**El JavaScript.** Un archivo, sin bibliotecas de terceros, en este orden:

- un comentario que dice qué muestra la página y que no calcula, como `G.html:137-148`;
- la lectura del archivo de datos y su comprobación;
- el estado: tabla, ficha, filtros, orden y texto buscado, leídos de la dirección;
- el dibujo de una lista y el de una ficha, uno de cada uno para todas las colecciones, guiados por lo que el archivo dice de cada columna;
- el dibujo de un texto con sus marcas;
- los eventos: cambio de dirección, filtros, orden y búsqueda.

**Qué se comprueba y cómo falla**

- Una ficha que rompe una regla de la base detiene la corrida y se nombra, como hoy (`X/index.R:32,43,52,54`). El archivo de datos anterior queda como estaba.
- Un argumento mal dado se rechaza con su mensaje.
- El archivo escrito se relee y se compara con las fichas y con las tablas (ver Primer paso).
- La página rechaza entero un archivo de datos al que le falta algo de lo que dibuja, y muestra una línea con el archivo y la causa.
- Una dirección que nombra una tabla, una ficha, una columna o un valor que no existe deja la vista anterior y dice cuál.
- Un texto con una marca que la base no declara lo detiene R, antes de la página.

**Lo que el dashboard le pide a la base**

- Planes, vías y rankings como tablas. Hoy los planes y las vías son columnas de `universities.csv` (`X/index.R:105-106`) y de los rankings queda una cuenta (`X/index.R:57,107`). `X/index.R:71-72` ya arma las dos primeras por dentro.
- Las marcas de los textos, declaradas y comprobadas. `X/README.md:38` declara una, `[@clave]`. Contado hoy sobre las fichas hay cuatro: negrita `**…**` (185 líneas de planes y vías), renglón de lista `- ` (1627), cita `[@clave]` o `[@a; @b]` (2975) y barra de escape en `\[`, `\]` y `\*` (30). Aparte hay una dirección suelta en un renglón de bibliografía.
- Que la `section` de un programa sea una línea en negrita de la ficha de su vía (`X/README.md:31`). Contado hoy, lo es en los 22 programas con vía.

## Vistas

Lo común a las cinco entradas:

- Arriba va una barra con las tablas y su cantidad de filas, y un cuadro de texto.
- Una tabla se ve como lista, y una fila lleva a su ficha.
- Cada ficha tiene su dirección, por ejemplo `#courses/Harvard.BIOSE65c`. La lista también, con sus filtros y su orden, por ejemplo `#courses?subjects=physio`.
- La página abre en `#subjects`: «la materia es la unidad central».
- En una celda con claves se lee el nombre de la ficha nombrada, y lleva a ella.
- Lo que la base deja en `null` o en lista vacía (`X/README.md:40`) se ve como `–`.
- `format` y `confirmed` son dos columnas (`X/README.md:28-29`), y `careers` y `subjectCareers` otras dos (`X/README.md:63-64`). La página las muestra por separado (`FINDINGS:19`).
- Debajo de los datos de una ficha van las tablas que la nombran, filtradas por ella.

La lista de cursos tiene 16 columnas (`X/tables/courses.csv:1`) y no entra en una pantalla. La propuesta es dejar fuera de la lista `course`, `page`, `own` y `url`, que la ficha muestra. Qué columnas lleva cada lista lo dice el archivo de datos, y se ajusta sobre la primera página que el owner vea.

La barra, con las tablas de hoy:

```text
ariadneX   subjects 30   careers 4   universities 42   programs 30   courses 504   works 146   sources 739      [          ]
```

**Materia.** Usa la ficha (`subject`, `title`, `branch`), su fila de `subjects.csv` (`careers`, `universities`, `courses`, `works`), las filas de `careerSubjects.csv` con esa materia y las de `courses.csv` y `works.csv` que la traen en `subjects`. Los datos del esquema son de `X/tables/subjects.csv:7`, `careerSubjects.csv:6,22`, `courses.csv:2,94` y `works.csv:73`.

```text
subjects / physio
Physiology
branch bio    careers Bioengineering · Biotechnology    universities 16    courses 42    works 11

careerSubjects 2
career           declared   universities
Bioengineering   TRUE       5
Biotechnology    TRUE       5

courses 42      [university] [programs] [level] [format] [confirmed] [careers] [subjectCareers]
university      name                                             level                      credits           format                           confirmed
Arizona State   BIO 160 Introduction to Anatomy and Physiology   –                          4 credits         online                           TRUE
Harvard         BIOS E-65c Clinical Anatomy and Physiology I     Undergraduate · Graduate   Credit Hours: 4   Live Attendance Web Conference   TRUE
…

works 11
author              title                                     edition       publisher          year   isbn
Lauralee Sherwood   Human Physiology: From Cells to Systems   9th edition   Cengage Learning   2016   9780357691373
…
```

**Carrera.** Usa la ficha (`career`, `title`, `branch`, `subjects`), su fila de `careers.csv` (`plans`, `programs`, `courses`), sus filas de `careerSubjects.csv` y las de `programs.csv` que la traen en `careers`. La lista de cursos se filtra por `careers`, que son los de sus programas, o por `subjectCareers`, que son los de sus materias, y abre por `subjectCareers`, que es la cuenta de `careers.csv` (`X/index.R:123`). Los planes y los rankings entran cuando sean tablas. Hoy 22 de los 30 programas no tienen carrera (`X/README.md:81`). Datos de `X/tables/careers.csv:2` y `careerSubjects.csv:2-4`.

```text
careers / bioengineering
Bioengineering
branch bio    plans 8    programs 4    courses 274

careerSubjects 16
subject        declared   universities
Biology        TRUE       6
Biochemistry   TRUE       4
Genetics       TRUE       3
…

programs 4
…
courses 274     [subjectCareers Bioengineering] [careers] [university] [subjects] [level] [format] [confirmed]
…
```

**Universidad.** Usa la ficha (`university`, `label`, `url`, `rankings`), su fila de `universities.csv` (`courses`, `subjects`, `programs`, `plans`, `routes`, `rankings`) y las filas de `programs.csv` y `courses.csv` de esa universidad. Las 42 universidades tienen hoy `url` en `null` (`X/README.md:84`). Datos de `X/tables/universities.csv:12`, `X/universities/Harvard.json:7-32`, `X/routes/degrees.Harvard.json:3`, `X/routes/graduate.Harvard.json:3`, `X/routes/open.Harvard.json:3` y `X/tables/programs.csv:9`.

```text
universities / Harvard
Harvard
url –    courses 59    subjects 19    programs 1    rankings 10
plans Bioengineering · Biotechnology · Computer Science    routes Degrees · Non-Degree Graduate Study · Open Enrollment

rankings 10
ranking   edition   table                       careers                                                             place   name                 country         page
THE       2027      World University Rankings   Bioengineering · Biotechnology · Bioinformatics · Computer Science   6       Harvard University   United States   THE2026a
THE       2026      Engineering                 Bioengineering                                                      1       Harvard University   United States   THE2026c
…

programs 1
title                                          route             section                    careers   courses   page
Harvard Extension School course registration   Open Enrollment   Harvard Extension School   –         59        Harvard2026g

courses 59
…
```

**Programa.** Usa la ficha (`university`, `program`, `title`, `route`, `section`, `careers`, `page`), su fila de `programs.csv` (`courses`, `url`), el texto de la ficha de su vía desde la línea en negrita que dice su `section`, y las filas de `courses.csv` que lo traen en `programs`. Ocho programas no tienen vía ni página (`X/README.md:83`). Datos de `X/tables/programs.csv:9` y `X/routes/open.Harvard.json:6-9`.

```text
programs / Harvard.harvard-extension-school-course-registration
Harvard Extension School course registration
university Harvard    route Open Enrollment    section Harvard Extension School    careers –    courses 59    page Harvard2026g
url https://extension.harvard.edu/registration-admissions/course-registration/

Harvard Extension School
- Admission: "There is no application required to enroll in classes at Harvard Extension School." Harvard2026g
- Credit options: "Courses are offered at one or more credit levels: undergraduate, graduate, or noncredit, as noted in course descriptions." Harvard2026g
…

courses 59
…
```

**Curso.** Usa todos los campos de la ficha y, de su fila de `courses.csv`, lo que sale del cruce: `careers`, `subjectCareers`, `works` y `url`. Datos de `X/courses/Harvard.BIOSE65c.json:1-106` y `X/tables/courses.csv:94`.

```text
courses / Harvard.BIOSE65c
BIOS E-65c Clinical Anatomy and Physiology I
university Harvard    subjects Anatomy · Physiology    programs Harvard Extension School course registration
level Undergraduate · Graduate    credits Credit Hours: 4    format Live Attendance Web Conference    confirmed TRUE
page Harvard2026ar    own TRUE    url https://harvard.simplesyllabus.com/en-US/doc/741ll7ui6
careers –    subjectCareers Bioengineering · Biotechnology    works –

description
This course is an immersive introduction to human anatomy and physiology from a clinical perspective. … Harvard2026d

requirements
BIOS E-1a and BIOS E-1b (offered previously) or BIOS E-1ax and BIOS E-1bx. Harvard2026d

sections
Objectives   Harvard2026ar
- Clinical Anatomy and Physiology aims for broad understanding of body systems that work in unison …
Topics   Harvard2026ar
- Quiz 1: Cells, Tissues, and Membranes
…

listings
block anatomy.courses.Harvard.md    heading Harvard Extension School course registration
BIOS E-65c Clinical Anatomy and Physiology I, Credit Hours: 4, Undergraduate, Graduate, Live Attendance Web Conference, Fall Term 2026 Harvard2026ar
…

sources
key             author               title                                                           url                                                      accessed
Harvard2026ar   Harvard University   BIOS E-65c 1 Clinical Anatomy, Physiology I - Simple Syllabus   https://harvard.simplesyllabus.com/en-US/doc/741ll7ui6   2026-12-24
…
```

Una clave de página en un texto abre su referencia: `key`, `author`, `title`, `url` y `accessed` (`X/README.md:39`).

**Búsqueda y orden**

- El cuadro de texto busca en el texto de las fichas de la tabla a la vista y en su clave, sin distinguir mayúsculas ni acentos. Con un texto escrito, la barra dice en cada tabla cuántas filas coinciden. En el visor viejo la clave `EML6934` da cero resultados en la lista de cursos (`FINDINGS:12`).
- Cada columna que lleva claves, un sí o no o un texto que se repite, como `level` y `format`, tiene su lista desplegable. Sin elegir, la lista muestra el nombre de la columna.
- Un clic en el nombre de una columna ordena por ella, otro invierte y el tercero vuelve al orden de la tabla, que es el de `X/index.R:88,95`.
- Filtros, orden y texto quedan en la dirección, y volver atrás los repone.

Tres límites vienen de la base. `credits` es texto como lo imprime la página (`X/README.md:26`), por ejemplo `Credit Hours: 4` y `4 credits`: se ordena como texto, no por cantidad. `format` tiene 20 escrituras, contado hoy, entre ellas `Online` (151 cursos), `online` (89) y `ONL` (13): se filtra por cada una como está. `level` falta en 341 cursos (`X/README.md:80`).

## Textos de la interfaz

Los que salen de un dato:

- El nombre arriba a la izquierda y el título de la pestaña del navegador: `ariadneX`, el título de `X/README.md:1`.
- Los nombres de las tablas: `subjects`, `careers`, `careerSubjects`, `universities`, `programs`, `courses`, `works` y `sources` (`X/index.R:87-131`; `X/README.md:50-57`).
- Las columnas de `courses.csv:1`: `university`, `course`, `name`, `subjects`, `programs`, `level`, `credits`, `format`, `confirmed`, `careers`, `subjectCareers`, `works`, `sections`, `page`, `own`, `url`.
- Las columnas de `programs.csv:1`: `university`, `program`, `title`, `route`, `section`, `careers`, `courses`, `page`, `url`.
- Las columnas de `universities.csv:1`: `university`, `label`, `url`, `courses`, `subjects`, `programs`, `plans`, `routes`, `rankings`.
- Las columnas de `subjects.csv:1`: `subject`, `title`, `branch`, `careers`, `universities`, `courses`, `works`.
- Las columnas de `careers.csv:1`: `career`, `title`, `branch`, `subjects`, `plans`, `programs`, `courses`.
- Las columnas de `careerSubjects.csv:1`: `career`, `subject`, `declared`, `universities`.
- Las columnas de `works.csv:1`: `work`, `author`, `title`, `edition`, `publisher`, `year`, `isbn`, `subjects`, `courses`, `pages`.
- Las columnas de `sources.csv:1`: `key`, `author`, `title`, `url`, `accessed`.
- Los campos de las fichas que no son columnas: `order`, `description`, `requirements`, `sections`, `listings`, `sources`, `text` y `rankings` (`X/README.md:11-18`).
- Los campos de adentro: `title`, `page` e `items` de una sección (`X/courses/Harvard.BIOSE65c.json:28-31`); `block`, `heading` y `text` de una línea original (`:79-83`); `ranking`, `edition`, `table`, `careers`, `place`, `name`, `country` y `page` de un ranking (`X/universities/Harvard.json:7-21`); `line`, `plan`, `course`, `page`, `subject` y `match` de un curso que nombra un plan (`X/plans/bioengineering.Harvard.json:33-40`); `subject`, `page` y `text` de un renglón de bibliografía (`X/works/w001.json:10-14`).
- Los valores, como están en las fichas: nombres y títulos, `level`, `format`, `credits`, los títulos de `sections`, `branch`, `match` y las claves de página. `TRUE` y `FALSE` van como los escriben los CSV (`X/tables/courses.csv:2`).
- Las direcciones de las páginas, escritas enteras, como en el libro (`physio.qmd:82`).
- El nombre accesible de cada lista desplegable es el de su columna, como en `G.html:109-112`, y el del cuadro de texto es el de la tabla a la vista.
- Signos, que no son palabras: `–` para lo que falta, como en `G.html:255`; `·` entre valores; `/` entre la tabla y la clave; `▲` y `▼` para el orden.

Los que no salen de ningún dato, y son decisión del owner:

- El mensaje de un archivo de datos que falta o que la página no puede leer. En gmdb son causas fijas, en inglés, que nombran el archivo (`G.html:150-152,182-192`).
- El mensaje de una dirección que nombra algo que no existe. En gmdb, `G.html:383,404`.
- Las notas de los campos, por ejemplo qué quiere decir `confirmed`, `own` o `subjectCareers`. La base las tiene en castellano (`X/README.md:22-33`). El libro tiene una en inglés, la de la marca †, que corresponde a `confirmed` (`physio.qmd:64`).
- Lo que ve quien entra sin JavaScript. El visor viejo ponía la palabra `JavaScript` (`A/reader.html:18`).

De los 34 textos que Codex agregó o reutilizó en el visor viejo (`A/dev/bugs/BUG-ARIADNE-SUBJECTS-20261228.md:14-19`) este diseño no usa ninguno.

## Formato de los libros

Los libros no cargan `styles/styles.css`. Ese archivo lo carga el perfil de diapositivas (`A/pipe2027/yml/_quarto-revealjs.yml:48`). El perfil del libro usa `styles/_brand.yml` y `styles/theme.scss` (`A/pipe2027/yml/_quarto-book.yml:15-16`), y cada página de materia trae además su propio estilo de tabla (`physio.qmd:3-11`).

Se toma:

- La tabla compacta de las páginas de materia: letra de 0,85 rem, celdas de 0,3 rem por 0,45 rem, texto arriba a la izquierda y cuentas a la derecha (`physio.qmd:5-7`). La de gmdb usa letra de 12 px y celdas de 2 px por 6 px (`G.html:55-56`).
- El orden de la página de materia: la tabla de cursos, la bibliografía y después cada curso (`physio.qmd:13-62,66,80-84`). La vista de materia lo sigue, y cada curso abre en su ficha.
- La primera línea de cada curso, con la universidad y la dirección de su página (`physio.qmd:82`), como primeros datos de la ficha.
- Títulos en negrita y sin línea debajo (`A/pipe2027/styles/theme.scss:125-143`) y enlaces sin subrayar (`theme.scss:146-148`).

Queda afuera:

- Todo logo: «no inventes logos». También la franja de título (`_quarto-book.yml:17`).
- El índice a la izquierda (`_quarto-book.yml:24`): las entradas van en la barra de arriba.
- Las celdas de 0,75 rem por 1 rem del tema (`theme.scss:76-77`), que las propias páginas de materia achican (`physio.qmd:6`).
- La marca † (`physio.qmd:23,64`): la columna `confirmed` dice lo mismo con el campo.
- Los encabezados `University`, `Course`, `Level`, `Format`, `Topics` y `Bibliography` (`physio.qmd:15,66`), si los rótulos son los nombres de los campos.

La paleta y la letra quedan para el owner. El tema de los libros lleva el nombre de otra marca, `Color Palette - SRK Professional` (`theme.scss:13`), con azul `#003366` en los títulos, naranja `#F37021` en los enlaces (`A/pipe2027/styles/_brand.yml:8,12,72-73`) y Arial (`theme.scss:46`). gmdb usa grises, un azul para lo activo y la letra del sistema (`G.html:7-13`).

## Decisiones del owner

1. **Rótulos.** ¿Los rótulos son los nombres de los campos de la base, como en newmark? Con sí, la interfaz no suma ningún texto y un campo nuevo aparece solo; se lee `confirmed`, `subjectCareers`, `careerSubjects`. Con no, hace falta una lista de campo y palabra escrita por él; los libros dan seis (`physio.qmd:15,66`). Recomendación: sí.
2. **Notas.** ¿Los campos llevan una nota al pasar el cursor? Con sí, el texto en inglés de cada nota es suyo. Con no, la página sale sin definiciones. Recomendación: salir sin notas y sumarlas cuando estén escritas.
3. **Aspecto.** ¿Paleta y letra de gmdb, o las de los libros? Con las de gmdb el dashboard lleva los estilos compactos de esa página, que es lo que pidió tomar de newmark y de gmdb. Con las de los libros lleva los colores que el tema nombra como de otra marca. La página de newmark no se leyó en esta sesión. Recomendación: las de gmdb, con la tabla de las páginas de materia.
4. **Mensajes.** La redacción de los dos mensajes de falla y de lo que se ve sin JavaScript. Recomendación: la forma de gmdb, causa fija en inglés con el nombre del archivo, y nada sin JavaScript.
5. **Pedidos a la base.** ¿La base suma las tablas de planes, vías y rankings, y declara y comprueba las marcas de los textos? Con sí, la página sigue sin deducir. Con no, la página arma esas tres listas desde las fichas y dibuja las marcas sin que nadie las compruebe. Recomendación: sí.
6. **Créditos y modalidad.** ¿La base suma la cantidad de créditos como número con su unidad, y una modalidad de pocas palabras? Con no, los créditos se ordenan como texto y la modalidad se filtra por 20 escrituras. Recomendación: no para la primera versión, porque es contenido nuevo.

Dos decisiones que ya estaban abiertas condicionan el diseño: dónde va el código (`A/dev/SoT/data/PLAN.md:45`) y la carrera de los cuatro programas dudosos (`PLAN.md:36`).

## Primer paso

**El cruce como función.** El cuerpo de `X/index.R:28-132` pasa a una función que recibe la carpeta de la base y devuelve las fichas y las tablas. El guion sigue escribiendo los ocho CSV y el resumen de `X/index.R:136-152`. Es un cambio a código que existe y va por la skill `sot`.

La prueba que lo acepta:

- Un manifiesto SHA-256 de los ocho archivos de `X/tables/` antes y después: iguales.
- La salida impresa del guion antes y después: igual.
- La misma comparación con un cambio roto a propósito en la función: tiene que fallar (`G.lecciones:26-27`).

Lo que sigue, cada paso con su prueba:

- El archivo de datos. Se relee y se compara: cada una de las 835 fichas igual a su JSON, y cada tabla igual a su CSV. Entran los tres casos que una escritura puede cambiar, que la ficha `X/courses/JHU.EN605633.json:5-9,13` reúne: `null`, lista vacía y lista de un valor. Además, una línea que termina en LF, y un fallo que deja el archivo anterior como estaba.
- La página. En un navegador: cada valor de cada ficha está en su vista; todo texto en pantalla que no es un valor es un nombre de tabla, de columna o de campo, o uno de los mensajes aprobados; y los siete defectos de `FINDINGS:7-13`, cada uno como un caso.

Lo primero que el owner ve es la página del tercer paso.
