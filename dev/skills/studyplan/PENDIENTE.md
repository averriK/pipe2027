# Lo que no entró al borrador

26 de diciembre de 2026. Acompaña a `SKILL.md` y a `PROCEDENCIA.md`, de esta carpeta. Reúne los nombres propuestos, lo que espera la palabra del propietario, lo que el borrador deja afuera y por qué, las contradicciones encontradas en las fuentes y lo que haría falta para aplicarlo a una rama nueva. Los alias de las fuentes son los de `PROCEDENCIA.md`.

El criterio fue este: al borrador entra una regla que el propietario dijo con sus palabras, o que está en un documento del repositorio o en un skill aprobado, o que describe lo que las dos sesiones hicieron y el estado registra. `PROCEDENCIA.md` dice de cuál de las tres clases es cada una. Una propuesta de una sesión que todavía no se usó queda acá.

## Nombres propuestos

Ninguno está validado. La carpeta `dev/skills/` sigue al borrador `dev/skills/documentation/` del repositorio AOM.

- **`studyplan`**, el que lleva el borrador. Es su palabra para el objeto: «un programa de estudios remoto» y «un plan de estudios de una o varias universidadass, a distancia» (`ESTADO:7`). Una sola palabra en minúsculas, como los skills de la casa. En contra: él rechazó «Remote CS Study Plan» como título de un libro, porque el título nombra la disciplina (`ESTADO:39`); eso habla del título de un libro y no del nombre del método, pero la palabra es la misma.
- **`coursemap`**. Es su palabra para el producto: «este "mapa" interactivo que me permita ir seleccionando cursos, inscribiendome, tomando los cursos» (`ESTADO:13`). En contra: el libro trae también los planes de las carreras, que no son cursos.
- **`branch`**. Es su palabra para la unidad que se agrega: «estructurarmos los libros por rama» (`ESTADO:30`). En contra: se confunde con una rama de Git.

## Lo que espera su palabra

- **El nombre del skill y su carpeta.**
- **Si esto pasa a ser un skill del catálogo.** Hoy es un borrador en `dev/`; ninguna sesión lo corrió como procedimiento.
- **D7, los cursos bajo `Candidates`** (`PLAN:134`). El borrador trae el rótulo porque el libro lo usa, pero la decisión sigue abierta.
- **Si una materia con una sola universidad cuenta como trabajo sin terminar.** Él lo dijo de una materia con una sola sección (`ESTADO:41`); lo de la universidad es lectura de la sesión.
- **La línea de período dentro del bloque de programa** cuando un curso tiene datos de más de un período. No estaba en la muestra que aprobó (`ESTADO:45`).
- **La lectura de «illinois entra, tiene credito»** como regla general: una sección con crédito de la universidad entra aunque sus clases vayan por una plataforma de cursos abiertos (`ESTADO:46`).
- **Los doce ejes de CS**, con sí condicional, y su auditoría con Codex antes de darlos por definitivos (`ESTADO:38`). El paso 3 de «Open a branch» repite ese mecanismo para toda rama nueva; él lo pidió para CS.
- **El título del libro conjunto** y las secciones de `Routes` para UF EDGE y Johns Hopkins Bloomberg (`ESTADO:130`).

## Lo que el borrador deja afuera

- **La vigilancia de cursos.** La pidió el 26 de diciembre (`ESTADO:30`) y no está diseñada. Los guiones de lote guardan lo que haría falta para ella (una copia por página, con fecha y SHA-256 en `index.tsv`, y el registro de fuentes avisa cuando una página cambia de contenido), pero no hay una operación que vuelva a pedir un catálogo y diga qué cambió.
- **Los guiones por catálogo.** Cada vía tiene su guion (`scripts/lot/harvard.py` y `uoc.py` de la sesión de BIO; `harvard_blocks.py`, `oregon_blocks.py`, `ucla_blocks.py`, `illinois_blocks.py` y `jhu_blocks.py` en la carpeta de su lote, `ESTADO:319`). El borrador dice qué hace un guion de lote y no trae ninguno: una universidad nueva pide uno nuevo. Los siete repiten la descarga, el índice y el cálculo de la clave siguiente; la sesión de BIO dejó dicho que eso se junta en un módulo (`ESTADO:217`). Los cinco de CS todavía escriben la forma anterior del bloque de programa y no llaman a `composeCourse`; cuando lo hagan y corran con `python3 -I`, tienen que sumar su carpeta a la ruta de importación, como ya hacen `uoc.py` y `harvard.py`. `scripts/lot/block.py` entró en el commit `6245237`.
- **El lugar de los guiones de CS.** Su palabra fue que los guiones que se reúsan pasan al repositorio y los temporales se borran (`ESTADO:37`), y las carpetas de lote salen de `dev/` al cerrar la tarea. Un guion de catálogo se reúsa: es lo que la vigilancia va a correr otra vez. Los de BIO están en `scripts/lot/<universidad>.py`; los cinco de CS siguen en la carpeta de su lote y falta moverlos, con un nombre que no choque con `scripts/lot/harvard.py`, que ya existe.
- **La identidad del curso en `checks/lot.py` y `scripts/lot/join.py`.** Los dos toman como código las dos primeras palabras del bullet: falla con códigos de una, tres o cuatro palabras y con asignaturas sin código (`ESTADO:160`, `184`, y el `Next` del estado). Con asignaturas sin código `join.py` reemplaza el bullet de otro curso sin avisar: pasó en UOC con «Teoría de circuitos, Electrónica aplicada and Biosensores» (`ESTADO:218`). Tampoco une un bloque de `routes` ni suma un bullet a un bloque de cursos que ya existe. El paso 7 del borrador dice esos límites, que hoy se salvan a mano; la corrección es cambio de código existente y está en el `Next` del estado.
- **El registro de fuentes, versión 2.** `checks/sources.R` tiene ocho hallazgos abiertos de la auditoría de Codex (`ESTADO:107`) y una pausa fija, hoy de seis segundos: con dos, un host dejó un pedido sin terminar (`ESTADO:195`).
- **Las páginas de JavaScript.** Hay palabra suya para leerlas con navegador (`ESTADO:15`) y un modo que funcionó en una vía (Chrome sin ventana con perfil descartable, `ESTADO:214`), pero no un procedimiento común ni un guion. Los programas de Harvard y los planes docentes de UOC esperan eso.
- **Los cinco libros clave por curso, Zotero y oracle.** Los pidió (`ESTADO:8`, `13`) y nada de eso está hecho. La bibliografía del libro es solo la que una librería o una página imprime.
- **La pasada editorial.** Los bloques son recopilación en borrador (`ESTADO:27`, D6); el borrador no trae cómo se redacta ni cómo se audita la redacción.
- **Los capítulos de programas.** El borrador dice qué son y en qué orden van, pero el método con que se leyeron los planes de las carreras (los flujos del 23 de diciembre, `ESTADO:272-274`) no está destilado: esta sesión no lo releyó.
- **Las reglas de `route.rules.md` para un subagente** (qué lee, tope de llamadas, tandas): quedaron en ese archivo, que además lista los nombres de los capítulos de BIO.

## Para que sea un skill del catálogo

Propuesta de la sesión, sin decidir. Un skill de consumo opera un producto por su interfaz pública y no pide una copia del código (`GLOBAL`, Skills). Este borrador opera guiones que viven en el proyecto: `scripts/setup/book.R` y `chapters.R`, `scripts/lot/block.py` y `join.py`, `checks/lot.py` y `checks/sources.R`. Dos caminos:

- que esos guiones lleguen al proyecto como recursos de una fuente de NGR, igual que las portadas y los estilos, y el skill los use desde ahí;
- que pasen a un módulo con su CLI (bajar, cotejar, unir, registrar), y el skill opere esa CLI.

En los dos casos antes hay que cerrar los límites de arriba (identidad del curso, módulo común de descarga, pausa) y validar los nombres.

## Contradicciones

- **Un libro o un libro por rama.** El 25 de diciembre eligió un libro con partes (`ESTADO:24`); el 26 pidió un libro por rama (`ESTADO:30`). El repositorio tiene los tres masters: el conjunto y uno por rama, sobre los mismos bloques. El borrador describe eso y no dice cuál sobra.
- **Coursera.** «Coursera esta prohibido» (`ESTADO:14`) y «illinois entra, tiene credito» (`ESTADO:46`). El borrador las junta con el crédito como criterio; es lectura de la sesión.
- **El destino del crédito.** `Counts toward` salió del libro, de las reglas y de los guiones (`ESTADO:45`), y las reglas siguen listando el destino del crédito entre los datos sueltos del bloque (`REGLAS:53`). En los bloques de UOC la frase quedó como párrafo; en los de UCLA, donde era solo el nombre de un certificado, salió.

## Aplicarlo a GEO

Él dio el ejemplo: «otro eje, por ejemplo "GEO" por Earthquake Engineering. Geotechical Engineering. Seismology/ Structural Dynamics» (`ESTADO:47`). No se empezó nada. Lo que el paso 1 de «Open a branch» necesita de él:

- el alias y el título del libro;
- si esas cuatro disciplinas son las familias de carreras del capítulo de programas, las materias de la rama, o las dos cosas;
- las universidades cuyos planes se leen primero y el criterio de prestigio para esta rama;
- si los cursos de una maestría de ingeniería sísmica que se dictan a distancia solo para admitidos entran como vía `Graduate`, como en BIO.

Con eso, en el repositorio: un artefacto más de perfil `book` en `manifest.json`, su master y su portada, un capítulo de programas y los capítulos de materia en `params.yml` con el libro conjunto y el de la rama, y `Routes` compartido, con una pestaña nueva por cada universidad que no esté. Ningún guion de `scripts/setup/` cambia. Las vías de las universidades que ya están en `Routes` se reúsan; sus catálogos de ingeniería civil y de ciencias de la Tierra son lotes nuevos, cada uno con su guion.
