# Lo que no entró al borrador

26 de diciembre de 2026; segunda versión del 27 de diciembre. Acompaña a `SKILL.md` y a `PROCEDENCIA.md`, de esta carpeta. Reúne los nombres propuestos, lo que espera la palabra del propietario, lo que el borrador deja afuera y por qué, las contradicciones encontradas en las fuentes y lo que haría falta para aplicarlo a una rama nueva. Los alias de las fuentes son los de `PROCEDENCIA.md`.

El criterio fue este: al borrador entra una regla que el propietario dijo con sus palabras, o que está en un documento del repositorio, en el código del proyecto o en un skill aprobado, o que describe lo que las dos sesiones hicieron y el estado registra. `PROCEDENCIA.md` dice de cuál de las clases es cada una. Una propuesta de una sesión que todavía no se usó queda acá.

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
- **Si el agente escribe sus propuestas para una universidad nueva antes de su palabra.** «Add a university» dice que el agente propone la clave, la etiqueta, el lugar y las vías y dice que son propuestas (`DISEÑO`, punto 2); el primer párrafo de «Human validation of inputs» pide esperar antes de escribir entradas que se ejecutan, y una entrada de `params.yml` lo es. El borrador no decide si la propuesta se escribe marcada como tal o se presenta y espera.
- **La publicación de los libros.** No la ordenó (lectura de `pipe2027-23` en el ruling del owner del 2026-12-27, «me gustaria que ambos agentes», sin confirmar); el sitio, la cuenta y el modo los pide el skill `ngr` (`DEPLOY`).

## Lo que el borrador deja afuera

- **La vigilancia de cursos.** La pidió el 26 de diciembre (`ESTADO:30`) y no está diseñada. Los guiones de lote guardan lo que haría falta para ella (una copia por página, con fecha y SHA-256 en `index.tsv`, y el registro de fuentes avisa cuando una página cambia de contenido), pero no hay una operación que vuelva a pedir un catálogo y diga qué cambió.
- **Los guiones por catálogo.** El 27 de diciembre `scripts/lot/` tiene once guiones de catálogo (`berkeley.py`, `columbia.py`, `harvard.py`, `illinois.py`, `jhu.py`, `oregon.py`, `ucla.py`, `ucsd.py`, `uoc.py`, `uoc_plan.py` y `uthealth.py`) y tres módulos (`copies.py`, `block.py` y `join.py`). `columbia.py` apareció mientras corría esta misión: según el coordinador, la sesión de BIO lo estaba escribiendo para la vía Columbia OPEN. Los once suman su carpeta a la ruta de importación e importan `composeCourse` y lo que usan de `copies.py`: la descarga, el índice y el cálculo de la clave siguiente ya están juntos en ese módulo. El borrador nombra como modelos los cinco de `BIO`, «Cómo se hace una vía», paso 2; una universidad nueva pide un guion nuevo por catálogo.
- **El lugar de los guiones de CS.** Su palabra fue que los guiones que se reúsan pasan al repositorio y los temporales se borran (`ESTADO:37`), y las carpetas de lote salen de `dev/` al cerrar la tarea. Un guion de catálogo se reúsa: es lo que la vigilancia va a correr otra vez. Los cinco de CS siguen en la carpeta de su lote, bajo `dev/SoT/deep-research/` (`harvard.extension.cs.1/harvard_blocks.py`, `illinois.online.cs.1/illinois_blocks.py`, `jhu.ep.cs.1/jhu_blocks.py`, `oregon.ecampus.cs.2/oregon_blocks.py` y `ucla.extension.cs.1/ucla_blocks.py`), y ninguno nombra `composeCourse` (cero apariciones el 27 de diciembre). `scripts/lot/` ya tiene `harvard.py`, `illinois.py`, `jhu.py`, `oregon.py` y `ucla.py`: moverlos pide otro nombre o juntarlos con esos.
- **La identidad del curso en `checks/lot.py` y `scripts/lot/join.py`.** Ya no son las dos primeras palabras del bullet: `course` de `join.py` toma como código el tramo que termina en la última de las cuatro primeras palabras que lleva un dígito, o el título entero si no hay dígito, y `checks/lot.py` prueba cortes de una a cuatro palabras entre código y título. `join.py` suma además un bullet nuevo a su grupo en un bloque que ya existe. Sigue abierto: el título de un curso sin código es el primer tramo del bullet antes de una coma, así que un bullet que nombra varias asignaturas sin código se reemplaza entero cuando la primera coincide con un curso del lote en el mismo grupo (`joinCourses`), que es el caso de UOC con «Teoría de circuitos, Electrónica aplicada and Biosensores» (`ESTADO:218`); y `join.py` no une un bloque de `routes`, que deja con `not joined:`. Corregirlo es cambio de código existente.
- **El `@` de una página en el cotejo y en los guiones.** `checks/sources.R` quita la barra invertida antes de un signo de puntuación al comparar una cita con su página (renglón 33); `checks/lot.py` compara la cita tal cual, con la barra, y ningún guion de `scripts/lot/` escribe `\@`. Un candidato con la barra no pasa `checks/lot.py` y uno sin ella rompe la cita en el render. Corregirlo es cambio de código existente.
- **`notes.tsv`.** La primera versión mandaba ahí lo que un guion no puede clasificar. `writeLot` no lo escribe y ningún guion de `scripts/lot/` lo nombra; el ruling del owner del 2026-12-26 que empieza «commit push y vamos cerrando esta sesion» cita uno, `dev/SoT/deep-research/jhu.ep.cs.1/notes.tsv`. Salió del borrador hasta que un guion lo escriba.
- **El primer `.bib` de una universidad nueva.** `readKeys` de `scripts/lot/copies.py` toma la última clave del año de `bib/<Clave>.bib` y falla si el archivo no tiene ninguna o no existe. El borrador pone las referencias de las vías antes del primer lote; ningún guion empieza un `.bib`.
- **El año de las claves.** `YEAR` de `scripts/lot/copies.py` vale `"2026"`. Desde el 1 de enero de 2027 un guion de lote escribe claves `<Clave>2026<letras>` con `urldate` de 2027 mientras no cambie; qué año lleva una clave no está decidido.
- **«Add a university» sin uso.** La sección sale del diseño del coordinador y de lo que hicieron las dos ramas; ninguna sesión sumó todavía una universidad con ella. La lista de nombres de vías de «What to search» es del diseño, sin palabras del owner.
- **Lo que el cotejo de todo el libro deja sin veredicto o no hallado.** `checks/lines.py` está hecho y corre sin red (el 27 de diciembre: 5220 de 5243 frases, 2075 de 2147 cabezas de bullet y 2990 de 3535 elementos hallados en una copia guardada). Falta: el plan de UNQ, que es un PDF escaneado y pide OCR con la palabra del owner; las páginas de Queen's, Brandeis, Open University y UTHealth, cuyos hosts rechazan o no dejaron copia legible; 72 líneas con cita que no son bullet ni llevan comillas, sin veredicto mecánico; los rótulos fuera de las comillas (el nombre de un plazo delante de una fecha citada), que no se comparan; y los elementos que juntan un número impreso con una palabra que la página imprime en otro lado (créditos, unidades, CRN, sección), que salen como no hallados hasta que el bullet los escriba como la página. La carpeta de la corrida del registro está escrita en el guion (`REGISTRY`): se cambia a mano cuando haya otra corrida.
- **El registro de fuentes, versión 2.** `checks/sources.R` tiene ocho hallazgos abiertos de la auditoría de Codex (`ESTADO:107`) y una pausa fija, hoy de seis segundos: con dos, un host dejó un pedido sin terminar (`ESTADO:195`). Esta misión no lo volvió a comprobar.
- **Las páginas de JavaScript.** Ya hay un modo común, `browse` de `scripts/lot/copies.py` (Chrome sin ventana con un perfil descartable), que usan `uoc_plan.py` y `uthealth.py`, y palabra suya para leer así los hosts que rechazan la descarga (owner, 2026-12-26, «comit push. lee los sitios con navegadores headless»). Siguen afuera los hosts que tampoco abren con el navegador (`BIO`, «Sitios») y `harvard.simplesyllabus.com`, que le devuelve una respuesta vacía: los programas de Harvard esperan eso.
- **Los cinco libros clave por curso, Zotero y oracle.** Los pidió (`ESTADO:8`, `13`) y nada de eso está hecho. La bibliografía del libro es solo la que una librería o una página imprime.
- **La pasada editorial.** Los bloques son recopilación en borrador (`ESTADO:27`, D6); el borrador no trae cómo se redacta ni cómo se audita la redacción.
- **Los capítulos de programas.** El borrador dice qué son y en qué orden van, pero el método con que se leyeron los planes de las carreras (los flujos del 23 de diciembre, `ESTADO:272-274`) no está destilado: esta sesión no lo releyó.
- **Las reglas de `route.rules.md` para un subagente** (qué lee, tope de llamadas, tandas): quedaron en ese archivo, que además lista los nombres de los capítulos de BIO.

## Para que sea un skill del catálogo

Propuesta de la sesión, sin decidir. Un skill de consumo opera un producto por su interfaz pública y no pide una copia del código (`GLOBAL`, Skills). Este borrador opera guiones que viven en el proyecto: `scripts/setup/book.R` y `chapters.R`, `scripts/lot/copies.py`, `block.py` y `join.py`, `checks/lot.py` y `checks/sources.R`. Dos caminos:

- que esos guiones lleguen al proyecto como recursos de una fuente de NGR, igual que las portadas y los estilos, y el skill los use desde ahí;
- que pasen a un módulo con su CLI (bajar, cotejar, unir, registrar), y el skill opere esa CLI.

En los dos casos antes hay que cerrar los límites de arriba (el título como identidad de un curso sin código, el `@` de una página, el primer `.bib`, el año de las claves, la pausa del registro) y validar los nombres.

## Contradicciones

- **Un libro o un libro por rama.** El 25 de diciembre eligió un libro con partes (`ESTADO:24`); el 26 pidió un libro por rama (`ESTADO:30`). El repositorio tiene los tres masters: el conjunto y uno por rama, sobre los mismos bloques. El borrador describe eso y no dice cuál sobra.
- **Coursera.** «Coursera esta prohibido» (`ESTADO:14`) y «illinois entra, tiene credito» (`ESTADO:46`). El borrador las junta con el crédito como criterio; es lectura de la sesión.
- **El destino del crédito.** `Counts toward` salió del libro, de las reglas y de los guiones (`ESTADO:45`), y las reglas siguen listando el destino del crédito entre los datos sueltos del bloque (`REGLAS:53`). En los bloques de UOC la frase quedó como párrafo; en los de UCLA, donde era solo el nombre de un certificado, salió.
- **`ledgers/hosts.csv` y «Sitios».** El registro marca `refused` a `courses.dce.harvard.edu` y a `catalog.uth.edu`, que según `BIO`, «Sitios», responden al navegador headless, y marca `browser` a `osubeaverstore.verbacompare.com`, que «Sitios» pone entre los que responden a `curl`. `README.md`, «Fuentes», dice que `refused` son los hosts que no se piden y `browser` los que piden navegador. El borrador no dice cuál vale.

## Aplicarlo a GEO

Él dio el ejemplo: «otro eje, por ejemplo "GEO" por Earthquake Engineering. Geotechical Engineering. Seismology/ Structural Dynamics» (`ESTADO:47`). No se empezó nada. Lo que el paso 1 de «Open a branch» necesita de él:

- el alias y el título del libro;
- si esas cuatro disciplinas son las familias de carreras del capítulo de programas, las materias de la rama, o las dos cosas;
- las universidades cuyos planes se leen primero y el criterio de prestigio para esta rama;
- si los cursos de una maestría de ingeniería sísmica que se dictan a distancia solo para admitidos entran como vía `Graduate`, como en BIO.

Con eso, en el repositorio: un artefacto más de perfil `book` en `manifest.json`, su master y su portada, un capítulo de programas y los capítulos de materia en `params.yml` con el libro conjunto y el de la rama, y `Routes` compartido, con una pestaña nueva por cada universidad que no esté. Ningún guion de `scripts/setup/` cambia. Cada universidad de la rama entra después por «Add a university»: las vías de las que ya están en `Routes` se reúsan, y sus catálogos de ingeniería civil y de ciencias de la Tierra son lotes nuevos, cada uno con su guion.
