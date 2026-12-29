# Relevo: investigar e hidratar la bibliografía de las materias

28 de diciembre de 2026. Lo escribe la sesión `pipe2027-23` (`eae33b12-2474-4518-a612-c3a3cd836ff7`), que lleva Computer Science y la arquitectura de los libros. Es para el agente que investigue en la web los libros de cada materia. No reemplaza al estado: el estado (`dev/SoT/deep-research/STATE.md`, seleccionado por `dev/SoT/ACTIVE.md`) es la autoridad. Este archivo es el mapa de esa tarea.

Esta es la tercera versión del día. La primera se probó en frío con Codex (`dev/SoT/deep-research/handoff.books.audit/FINDINGS.md`, "funciona con estas correcciones") y la segunda llevó sus diez correcciones. Esta suma lo que pasó después: el owner decidió las cinco cosas que estaban abiertas, las tareas sin web se hicieron y la bibliografía pasó a un registro, `_local/books.tsv`. La usó sin otro contexto el agente de Codex que hizo la lista de fuentes (`dev/SoT/deep-research/books.3/`), y lo que marcó está corregido acá. Ese mismo día, por orden del owner, los tres registros pasaron de la raíz a `_local/` y los cotejos de `checks/` a `scripts/check/`: las rutas de este relevo son las nuevas.

## Quién lo toma y con qué estado

- Se toma como una delegación. La sesión que coordina registra al agente en la sección Delegations del estado con `maylaunch` (skill `continuity`, `references/coordination.md`) y le manda solo el localizador `DELEGATION {...}`. Los roles de dos delegaciones vivas no se repiten.
- El agente trabaja con su propio estado, en su carpeta `dev/SoT/deep-research/books.<n>/`, y sigue el `Next` de ese estado, también después de una compactación. El estado común es su índice: no sigue su `Next`, que es de la otra sesión, y no escribe en él.
- Sin un localizador que coincida con una entrada de Delegations no se empieza.
- El informe (`FINDINGS.md`) va en la carpeta del agente y también en su mensaje final. Un agente de Codex lo escribe él; a un subagente de Claude el arnés se lo rechaza, y entonces lo guarda el coordinador desde el mensaje final. Los datos (`.tsv`) y el guion los escribe el agente en los dos casos.

## Sesiones en paralelo

- En esta copia trabajan dos sesiones, con una sola rama `dev`, un solo índice de Git y un solo estado. `pipe2027-23` (en el estado, `pipe`) lleva Computer Science y la arquitectura: `params.yml`, `scripts/setup/`, los masters, las portadas, los registros de `_local/` en lo que es estructura, `scripts/check/lines.py` y `ledgers/`. `pipe2027-b6` lleva las tres carreras de bio y sus 18 materias, y el `Next`, el `Blocker` y el `Status` del estado. En el estado, "BIO" nombra esa rama de trabajo; ya no es un libro.
- El agente no escribe en el producto: no toca `_local/books.tsv`, `_chapters/`, `bib/`, `params.yml`, los masters, `ledgers/` ni `_book/`, y no corre `Rscript scripts/setup/chapters.R`, un render ni `scripts/check/lines.py` sobre `ledgers/lines.csv`. Deja en su carpeta los renglones candidatos. Los integra `pipe2027-23`, que corre el motor, el cotejo y el render, con aviso a `pipe2027-b6` cuando son materias de bio.
- Subagentes: Claude Opus con esfuerzo máximo, nunca Fable, o Codex si el owner lo ordena. Antes de lanzar uno se le dice al owner el ejecutor y el costo esperado, y al cerrar, el medido. Un agente, una tanda chica. Las dos delegaciones sin web de Claude del 28 de diciembre costaron 396 y 407 mil tokens; la de Codex, 221 mil.
- Commit y push, solo con la palabra del owner, cada vez.

## Qué es el proyecto

- **Para qué.** El owner cursa Computer Science en UNCUYO y quiere la base de las materias duras de una carrera de ingeniería biomédica con cursos universitarios a distancia con crédito. Los libros son su mapa para decidir qué estudiar antes que dónde, y la base de conocimiento que después consulta con oracle.
- **Qué se renderiza.** Cuatro libros HTML de NGR, en inglés, uno por carrera, que se renderizan por separado: `bioengineering`, `biotechnology`, `bioinformatics` y `cs` (Computer Science). De cada alias, el master es `_master/book.<alias>.en.qmd` y la salida `html/book.<alias>.en/`. Los tres de bio llevan las mismas 18 materias, escritas una sola vez; Computer Science lleva 12.
- **La materia es la unidad.** Cada materia es un capítulo: la tabla de sus cursos, la sección Bibliography y una sección por curso con su ficha. El `README.md` de la raíz describe los archivos y el motor.

## Qué fijó el owner

Textual, 28 de diciembre de 2026, a `pipe2027-23` (están en los Rulings del estado):

- "los libros deberians er bibliografias por materia, no por cusrso. […] los libos sonniversales, si un curso las usdeclaraa, y otro no las declara, asumimos que las usa. las bibliografia la declaramos por materia"
- "dejamos en blanco esa bibliografias y un handoff par aun agente que investigue los liros. los libros no son patrimonio de la universidad, ni del curso ni del proesor. son el estado del arte. otro research puede hidratar eso."
- "si a las cinco", a la propuesta de las cinco decisiones que este relevo tenía abiertas.

Lo que eso fija:

1. La bibliografía es de la materia, una sola por materia, y es el estado del arte de esa materia.
2. El estado del arte sale de tres clases de fuente: lo que declaran los cursos del libro; los programas públicos de las carreras de referencia que cada libro ya tiene en su capítulo Programs (bloques `_chapters/<alias>.programs.*.md`); y las guías curriculares de las sociedades profesionales de cada disciplina.
3. Cada libro se escribe como una referencia corriente (autor, título, edición, editorial, año, ISBN) con la cita de cada página que lo lista.
4. Un libro que declara un curso del libro entra con esa sola página. Un libro que viene de otra fuente entra cuando lo listan dos o más fuentes.
5. Se escribe la edición más nueva que liste una fuente, un renglón por obra, sin Required ni Optional.

No dijo qué sociedades profesionales ni cuántas carreras de referencia por materia: la lista de fuentes de cada materia la propone quien investiga y se le lleva antes de pedir páginas.

## Qué hay hoy

Medido en el árbol el 28 de diciembre de 2026.

- `_local/books.tsv`: 185 renglones, 146 obras distintas, en 25 de las 30 materias. Sin ningún libro: `architecture`, `os`, `instrum`, `signals` y `sysbio`. Computer Science tiene 42 obras en 10 materias; las materias de bio, 110 en 15. Ese día la otra sesión partió dos materias: `histopath` en `histology` y `pathology`, y `signals` en `signals` e `imaging`.
- Salieron de páginas de cursos del libro que imprimen su lista de libros, salvo seis obras, que salieron de las guías de asignatura de la carrera de Biotecnología de la UAB, cada una listada por dos guías de su materia. Ninguno salió todavía de una guía curricular.
- Los datos de una referencia son los que imprime alguna página, tal cual. Por eso hay referencias pobres: la librería de Oregon State abrevia ("Cormen. *Intro To Algorithms*") y UCLA a veces no imprime autor. Una fuente nueva que imprima el dato entero permite completarlo.
- Pares que pueden ser la misma obra y no se unieron, porque ninguna página lo prueba: "Biology: How Life Works" de Morris (Oregon State) y el mismo título sin autor (UCLA, en `biology`, `genetics` y `physio`); "Molecular Biology of the Cell" con autores (Berkeley, 7th edition) y sin autor (UCLA, 2014); "Organic Chemistry" y "Organic Chemistry Digital Update" de Vollhardt y Schore, y sus dos guías de estudio; "Lehninger Biochemistry" de Cox (1st Edition, 2025) y "Lehninger Principles of Biochemistry" de Nelson y Cox (8th edition).
- En `theory` los tres libros son de criptografía, porque ahí está clasificado CS 529 de Oregon State. Mover un curso de materia no es parte de este relevo.

Lo que ya se hizo sin web, y no se repite:

- `dev/SoT/deep-research/books.1/`: el inventario de los 144 renglones que había al empezar (`works.tsv`, una fila por renglón con sus campos copiados del texto) y su informe.
- `dev/SoT/deep-research/books.2/`: los libros que imprimen las páginas ya guardadas y que no estaban en ninguna bibliografía (`missing.tsv`, 71 filas) y su informe. Las 18 filas con curso seguro ya entraron a `_local/books.tsv`. Quedan 53 sin materia: 46 de once guías de asignatura de la carrera de Biotecnología de la UAB, que no son cursos de `_local/courses.tsv`, y 7 de páginas de Berkeley y UCLA cuya dirección no está en ningún `.bib`. De la sección Bibliografía de 61 guías de UAB (1506 renglones) ese inventario miró solo los renglones con ISBN; las 20 guías que tienen materia se leyeron enteras después (`books.4/`, abajo) y las otras 41 siguen sin mirar.
- `dev/SoT/deep-research/recut/registry.py`: el guion de un solo uso que escribió el registro de libros. No se corre otra vez. Los guiones de un solo uso de `dev/SoT/deep-research/` nombran las rutas de antes del movimiento del 28 de diciembre, con los registros en la raíz y los cotejos en `checks/`: son registro de corridas ya hechas y no se ajustan.
- `dev/SoT/deep-research/books.3/`: la lista de fuentes de la tarea 2, de los 32 bloques Programs. `read.tsv` tiene una fila por curso nombrado (969) con su materia o sin ella; `sources.tsv`, las 472 que son de una materia (261 seguras y 211 dudosas por el título), con la página que las imprime y, cuando la copia la trae, la dirección de la página del curso; `guides.tsv`, las guías curriculares. Son 264 direcciones distintas, 35 ya guardadas (las 20 guías de UAB entre ellas) y 229 sin pedir. La columna `course` es una ayuda de lectura: en 195 filas no es el texto literal del renglón, porque el agente separó renglones que nombran dos cursos juntos. Sin ningún curso de carrera: `networks` y `anatomy`.
- `dev/SoT/deep-research/books.4/`: la lectura de las listas de libros de las 20 guías de UAB que `books.3/` asigna a una materia. `read.tsv` tiene cada renglón que una guía imprime entre sus títulos Bibliografía y Software (444, con su materia, su página y el número del renglón en el texto de la página); lo escribe `guides.py`. `works.py`, de un solo uso, sumó a `_local/books.tsv` lo que cumple la regla: seis obras nuevas, cada una listada por dos guías de la misma materia (una en `biology`, cuatro en `biotech` y una en `biochem`), y una cita más para dos obras de `biology` que el registro ya tenía. Los demás renglones de `read.tsv` son candidatos con una sola fuente: uno entra cuando otra fuente de su materia liste el mismo libro. Las dos guías de Técnicas Instrumentales figuran en `books.3/` como `instrum`; son de laboratorio de bioquímica, y su libro común entró en `biochem`. Una traducción con otro título no se unió a su original (Griffiths y Pierce en `genetics`).

Lo que ya se buscó y no hay:

- Operating Systems y Software Engineering, 27 páginas de curso leídas en sus copias guardadas: las 10 de Johns Hopkins no nombran libros ni programa; las de Oregon State dicen "Syllabus: available in Canvas to students enrolled in this course"; las de UOC traen objetivos y temas, sin lista de libros.
- No está medido si Johns Hopkins, Harvard, Illinois o UOC publican el programa con sus libros en otra dirección abierta.

## Lo que está guardado y hay que mirar antes de pedir nada

Hay dos registros de páginas ya pedidas, fuera de Git y solo en esta máquina. Una dirección se busca en los dos, por la dirección pedida y por la final, antes de pedirla.

- `evidence/<vía>/index.tsv`, uno por vía: fecha, dirección pedida, estado, dirección final, archivo en `raw/`, bytes y SHA-256, separados por tabulador. El texto de cada página está en `evidence/<vía>/text/<nombre>.txt`.
- `evidence/sources/2026-12-26/index.csv`, el registro de fuentes (573 páginas): clave de cita, dirección, estado, dirección final y tipo. Ahí están las páginas de los planes de carrera que citan los capítulos Programs. `ledgers/sources.csv` dice de cada fuente si se leyó.
- `ledgers/hosts.csv`: los hosts que rechazan pedidos automáticos (`refused`) o que piden navegador (`browser`). A un host `refused` no se le pide nada.
- `scripts/check/sources.R` pide páginas a la web: no se corre.

## Cómo llega un libro a la página

- `_local/books.tsv`: un renglón por libro de una materia y página que lo lista, separado por tabuladores, con estas columnas: `subject` (la clave de la materia); `work` (la clave de la obra, la misma en cada renglón del mismo libro); `author`, `title`, `edition`, `publisher`, `year`, `isbn` (la referencia, igual en todos los renglones de la obra); `page` (la clave de cita de la página); `text` (el libro como lo imprime esa página).
- La página de la materia muestra cada obra una vez, en el orden del registro: autor, título en cursiva, edición, editorial y año, ISBN, y la cita de cada página. La escribe `Rscript scripts/setup/chapters.R`, que también cuenta las obras en la tabla de la portada y se detiene si una obra tiene dos referencias distintas.
- `python3 -I -B scripts/check/lines.py . ledgers/lines.csv` comprueba dos cosas, sin pedir nada. El `text` de cada renglón tiene que estar, entero, en la copia guardada de la página de su `page`. Y cada campo de la referencia de una obra, reducido a sus letras y números, tiene que estar en el `text` de alguno de sus renglones: ningún dato de una referencia viene de fuera de las páginas. Hoy los 185 textos y todos los campos dan hallado.
- La clave de cita es una clave de un archivo de `bib/`: el nombre del archivo, el año de la lectura y letras (`OSU2026x` está en `bib/OSU.bib`); desde el 1 de enero las claves nuevas llevan 2027. El cotejo halla la copia así: de la clave saca el `.bib`, del `.bib` la dirección, y de la dirección el texto, por los dos registros de arriba.

Para una fuente que no es una universidad del registro (definido por `pipe2027-23`):

- Sus referencias van en un `.bib` propio, con el nombre de quien publica la fuente, y sus claves empiezan con ese nombre (`bib/<Nombre>.bib`, clave `<Nombre>2027a`). `bib/THE.bib` y `bib/ARWU.bib`, de los rankings, ya tienen esa forma. `pipe2027-23` lo suma a mano a los masters.
- Sus copias van en una carpeta nueva de `evidence/`, con un `index.tsv` de las mismas siete columnas que los de las vías y el texto en `text/<nombre>.txt`.

## Tareas que quedan

1. **Lectura.** Su propio estado; este relevo; del estado común, los rulings del 2026-12-28; `README.md`; `_local/books.tsv`; los informes de `books.1/` y `books.2/`. Los skills, traídos con el comando del catálogo: `continuity`; `code` con `references/cards.md` y `python` antes de un guion; `writing` antes de prosa; `maintenance` antes de un `DONE`.
2. **Lista de fuentes, sin web.** Hecha: `dev/SoT/deep-research/books.3/` (arriba). Falta que el owner apruebe qué se pide.
3. **Con web, por universidad.** Solo de las fuentes aprobadas. La unidad para contar pedidos es la dirección, no la materia: una página sirve a varios cursos y materias, y cada dirección se pide una vez. Antes de pedir las páginas de un sitio se pide una sola, para saber si ese sitio imprime libros en la página del curso; los catálogos suelen imprimir solo la descripción. Un intento por dirección. Cada página leída se guarda con su índice.
4. **Entrega.** En la carpeta del agente, los renglones candidatos con las columnas de `_local/books.tsv`, las referencias de las páginas nuevas y la ruta de cada copia. Un libro de una fuente que no es un curso del libro entra solo si lo listan dos o más fuentes. Las claves de cita nuevas las asigna quien integra.
5. **Integración.** `pipe2027-23` suma los renglones a `_local/books.tsv`, corre `chapters.R`, el cotejo y el render de los cuatro libros. Un renglón que el cotejo no halla no entra.
6. **Cierre.** Por materia: cuántas obras, de qué fuentes, y qué se buscó y no se halló. Un render sin errores no es el cierre: lo es que el owner haya mirado las páginas.

## Reglas del owner que pesan

Están textuales en los Rulings del estado.

- Nada inferido: un hecho es lo que una página imprime, con su cita. La cita lleva a la página que lo imprime, no a una general. Ningún dato de un libro se escribe de memoria.
- Un intento por dirección. Un rechazo no se rodea: sin CAPTCHA, sin login, sin cambiar la identificación del cliente, sin proxies. Ningún pedido lleva datos personales del owner.
- El alcance del libro está cerrado desde el 27 de diciembre: no se abren universidades, vías, cursos ni materias. Este relevo suma libros a las 30 materias que hay y nada más.
- Sin tablas con texto en las celdas. Títulos breves, que nombran algo, sin metadata. El libro en inglés; el estado, los relevos y las respuestas al owner en español, breves y en palabras llanas.
- No se le pregunta lo que sus rulings ya responden. No se dice "cerrado" ni "versión final" de algo que él no miró.
- OCR, solo con su autorización y con `pdf2md --accept-ocr`.

## Criterio de terminado

- Cada una de las 30 materias tiene su bibliografía, o el estado dice qué fuentes aprobadas se leyeron sin hallar libros para ella.
- Cada renglón de `_local/books.tsv` y cada campo de cada referencia dan hallado en el cotejo.
- `chapters.R` termina sin error, los cuatro libros renderizan con exit 0 y sin avisos, y el owner miró las páginas.

## Mensaje de arranque

Es para el agente delegado; el coordinador lo manda junto con el localizador `DELEGATION {...}` que da `maylaunch`.

> Tomás, como agente delegado, la investigación de los libros de una materia de este repositorio. Tu estado es el que nombra tu localizador `DELEGATION`: abrilo primero y seguí su `Next`, no el del estado común. Sin localizador no empieces. Después leé `dev/handoff/HANDOFF-BOOKS-20261228.md` entero.
>
> El owner fijó el 28 de diciembre que la bibliografía es de la materia y es su estado del arte; que sale de lo que declaran los cursos del libro, de los programas públicos de las carreras de referencia de los capítulos Programs y de las guías curriculares de las sociedades profesionales; que cada libro es una referencia corriente con la cita de cada página que lo lista; que un libro de una fuente que no es un curso del libro entra con dos o más fuentes; y que va la edición más nueva, un renglón por obra.
>
> Hoy `_local/books.tsv` tiene 185 renglones y 146 obras en 25 de las 30 materias: 140 de páginas de cursos y 6 de las guías de UAB. Cinco materias no tienen ninguno: `architecture`, `os`, `instrum`, `signals` y `sysbio`. El inventario de lo que hay, de lo que imprimen las páginas ya guardadas, de los cursos de las carreras de referencia con sus direcciones y de las listas de libros de las 20 guías de UAB está hecho en `dev/SoT/deep-research/books.1/`, `books.2/`, `books.3/` y `books.4/`: no lo repitas.
>
> Antes de pedir una página buscá su dirección en los dos registros de copias, `evidence/<vía>/index.tsv` y `evidence/sources/2026-12-26/index.csv`. Ningún dato de un libro se escribe de memoria: cada campo de una referencia tiene que estar impreso en alguna de sus páginas, y el cotejo lo comprueba.
>
> No escribís en el producto: dejás en tu carpeta los renglones candidatos con las columnas de `_local/books.tsv`. Los integra `pipe2027-23`. Nada se commitea sin la palabra del owner.
