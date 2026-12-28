# Relevo: investigar e hidratar la bibliografía de las materias

28 de diciembre de 2026. Lo escribe la sesión `pipe2027-23` (`eae33b12-2474-4518-a612-c3a3cd836ff7`), que lleva la rama CS y la arquitectura del libro. Es para el agente que investigue los libros de cada materia. No reemplaza al estado: el estado (`dev/SoT/deep-research/STATE.md`, seleccionado por `dev/SoT/ACTIVE.md`) es la autoridad. Este archivo es el mapa de esa tarea: qué pidió el owner, qué hay, dónde está, qué no se repite y qué falta decidir.

Probado en frío con Codex ese día (`dev/SoT/deep-research/handoff.books.audit/FINDINGS.md`, dictamen "funciona con estas correcciones"); esta versión lleva sus diez correcciones y, después, el cambio de ese mismo día a un libro por carrera.

## Quién lo toma y con qué estado

- El owner pidió "un handoff para un agente que investigue los libros". Se toma como una delegación: la sesión que el owner indique la coordina, registra al agente en la sección Delegations del estado con `maylaunch` (skill `continuity`, `references/coordination.md`) y le manda solo el localizador `DELEGATION {...}`.
- El agente trabaja con su propio estado, en su carpeta `dev/SoT/deep-research/books.<n>/`, y sigue el `Next` de ese estado, también después de una compactación. El estado común es su índice: no sigue el `Next` común, que es de la rama BIO, y no escribe en él.
- Sin un localizador que coincida con una entrada de Delegations no se empieza: se le pregunta al owner quién coordina. Una sesión suelta no toma esta tarea sobre el estado común.

## Sesiones en paralelo

- En esta copia trabajan dos sesiones, con una sola rama `dev`, un solo índice de Git y un solo estado. `pipe2027-23` (en el estado, `pipe`) lleva CS y la arquitectura: `params.yml`, `scripts/setup/`, los masters, las portadas, `bib/` en lo que es estructura, `checks/lines.py`, `ledgers/` y los archivos de las 12 materias de CS. `pipe2027-b6` lleva las tres carreras de bio: los archivos de sus 16 materias y el `Next`, el `Blocker` y el `Status` del estado. En el estado y en este relevo, "BIO" nombra esa rama de trabajo y esas 16 materias; ya no es un libro.
- El agente no escribe en el producto. No toca `_chapters/`, `bib/`, `params.yml`, los masters, `ledgers/` ni `_book/`, y no corre `Rscript scripts/setup/chapters.R`, un render ni `checks/lines.py` sobre `ledgers/lines.csv`: `chapters.R` reescribe las 28 páginas, los dos masters y los dos resúmenes, y el cotejo reescribe el ledger entero. Deja en su carpeta un archivo candidato por materia. Lo integra la sesión dueña de cada materia, y `chapters.R`, el cotejo y el render los corre `pipe2027-23`.
- Canal: `SendMessage` a `pipe2027-23` y a `pipe2027-b6`, con esos nombres (`ListAgents` los muestra). El coordinador es quien les avisa que hay candidatos para integrar. Si una sesión no responde, los candidatos quedan en la carpeta y no se integran.
- Subagentes: Claude Opus con esfuerzo máximo, nunca Fable, o Codex si el owner lo ordena. Antes de lanzar uno se le dice al owner el ejecutor y el costo esperado, y al cerrar, el medido. Un agente, una unidad chica: acá, una materia.
- El 28 de diciembre todo el trabajo de ese día y del anterior está en el árbol sin commitear (cerca de mil rutas de las dos sesiones). Commit y push, solo con la palabra del owner, cada vez.

## Qué es el proyecto

- **Para qué.** El owner cursa Computer Science en UNCUYO y quiere la base de las materias duras de una carrera de ingeniería biomédica con cursos universitarios a distancia con crédito. Los libros son su mapa para decidir qué estudiar antes que dónde, y la base de conocimiento que después consulta con oracle.
- **Qué se renderiza.** Cuatro libros HTML de NGR, en inglés, uno por carrera, que se renderizan por separado: `bioengineering` (Bioengineering), `biotechnology` (Biotechnology), `bioinformatics` (Bioinformatics) y `cs` (Computer Science). De cada alias, el master es `_master/book.<alias>.en.qmd` y la salida `html/book.<alias>.en/`; se renderiza con `ngr render --manifest manifest.json --only <alias>`. Los tres de bio llevan las mismas 16 materias, escritas una sola vez. El libro conjunto y el libro `bio` salieron el 28 de diciembre por orden del owner.
- **La materia es la unidad.** Cada materia es un capítulo. Su página tiene la tabla de sus cursos, la sección Bibliography y una sección por curso con su ficha. El `README.md` de la raíz describe los archivos y el motor.

## Qué pidió el owner

Textual, 28 de diciembre de 2026, a `pipe2027-23` (están en los Rulings del estado):

- "los libros deberians er bibliografias por materia, no por cusrso. Es lo que vamos aprendiendo de las universidads que si listan su bibliografia.los libos sonniversales, si un curso las usdeclaraa, y otro no las declara, asumimos que las usa. las bibliografia la declaramos por materia (matera: el tema: ejemplom hay 30 versiones de Softeware engineering pero la materia es Software engienering y debe tener UNA seccion de bilogracia."
- "ok. no problem. dejamos en blanco esa bibliografias y un handoff par aun agente que investigue los liros. los libros no son patrimonio de la universidad, ni del curso ni del proesor. son el estado del arte. otro research puede hidratar eso. deja un handoff para investigar e hdratar todas las bilografias y avancemos"

Lo que eso fija:

- La bibliografía es de la materia, una sola por materia, y no de un curso.
- El libro que declara un curso de la materia entra a la bibliografía de la materia: alcanza con un curso.
- Un libro no depende de la universidad, del curso ni del profesor que lo lista: la bibliografía de una materia es el estado del arte de esa materia.
- Las materias que hoy no tienen libros quedan en blanco hasta esta investigación.
- La investigación alcanza a todas las bibliografías, las 28, no solo a las vacías.

Lo que no fija, y no se asume, está en «Lo que no está decidido».

## Qué hay hoy

Medido en el árbol el 28 de diciembre de 2026.

### Los números

Cada materia tiene su bibliografía en `_chapters/<clave>.bibliography.md`, si tiene algún renglón. Son 23 archivos y 144 renglones.

| Clave | Cursos | Universidades | Renglones |
|:--|--:|--:|--:|
| programming | 25 | 5 | 4 |
| discrete | 5 | 4 | 3 |
| algorithms | 11 | 4 | 3 |
| theory | 5 | 3 | 3 |
| architecture | 9 | 3 | 0 |
| os | 5 | 3 | 0 |
| networks | 11 | 4 | 1 |
| databases | 13 | 6 | 3 |
| software | 22 | 5 | 1 |
| security | 27 | 6 | 6 |
| data | 29 | 6 | 3 |
| ai | 43 | 6 | 5 |
| biology | 35 | 16 | 8 |
| biochem | 11 | 10 | 5 |
| genetics | 14 | 11 | 6 |
| orgchem | 8 | 4 | 10 |
| anatomy | 19 | 12 | 7 |
| physio | 42 | 16 | 11 |
| histopath | 14 | 12 | 7 |
| biostat | 32 | 17 | 38 |
| biomech | 9 | 4 | 3 |
| biomat | 11 | 7 | 3 |
| instrum | 11 | 8 | 0 |
| signals | 25 | 12 | 7 |
| transport | 6 | 4 | 2 |
| bioinf | 35 | 11 | 5 |
| sysbio | 14 | 8 | 0 |
| biotech | 12 | 8 | 0 |

Las doce primeras filas son de CS (32 renglones) y las dieciséis siguientes de BIO (112). El título de cada clave está en `params.yml`. Sin ninguno: `architecture`, `os`, `instrum`, `sysbio` y `biotech`; esas cinco no tienen archivo.

Un renglón no es siempre un libro distinto. Cuántas obras distintas hay no está contado: es la tarea 2.

### De dónde salieron

Todos los renglones salieron de páginas de cursos del libro que imprimen su lista de libros. Ninguno salió de una búsqueda por materia.

- CS: 18 citas de UCLA Extension (la página del curso) y 15 de Oregon State (la página de la librería, por curso). Johns Hopkins (58 cursos de CS), Harvard (39), UOC (23) e Illinois (13) no aportan ninguna.
- BIO: Washington 25 citas, UCLA 21, Purdue 15, Berkeley 14, Oregon State 13, Florida 8, UC San Diego 8, UOC 5, UT Austin 4, Edinburgh 4 y Southern California 1.

### La forma de los renglones

Cada renglón es el libro como lo imprime la página, y al final la cita de las páginas que lo listan:

```text
- Intro To Algorithms by Cormen. Mit Press, 4th Edition, 2022. (ISBN: 9780262046305). [@OSU2026x]
- Book: Building Virtual Pentesting Labs for Advanced Penetration Testing - Second Edition by Kevin Cardwell ISBN 1785883496 [@UCLA2026u; @UCLA2026v]
```

- 102 de los 144 renglones imprimen la palabra ISBN; siete, de Berkeley, imprimen dos, que son el mismo número con 10 y con 13 cifras. 7 renglones tienen más de una cita.
- No hay una forma común: la librería de Oregon State abrevia título y autor ("Discrete Math & Its Appl (Loose-Leaf) by Rosen"), UCLA a veces no imprime el autor, Edinburgh y Washington escriben una referencia corriente sin ISBN.
- Hay renglones que no son un libro: en `biology`, un vale de un kit de laboratorio de Oregon State ("Bi 204 Lab Kit Voucher Access Code").
- La librería de Oregon State imprime el mismo libro en dos formatos como dos renglones (Rosen, en `discrete`), y en `algorithms` hay dos renglones del libro de Erickson (el enlace al ebook gratuito y la edición impresa).
- En `theory` los tres libros son de criptografía, porque ahí está clasificado CS 529 de Oregon State. Mover un curso de materia no es parte de este relevo: se le dice a `pipe2027-23`.

### Lo que ya se buscó y no hay

- Operating Systems y Software Engineering, 27 páginas de curso, leídas en sus copias guardadas: las 10 de Johns Hopkins no nombran libros ni programa; las de Oregon State dicen "Syllabus: available in Canvas to students enrolled in this course" y su librería imprime para CS 374 "See Canvas And/Or Instructor For Course Materials - No Cost"; las de UOC traen objetivos y temas, sin lista de libros; la de Illinois solo tiene "Textbooks" como enlace del menú.
- No está medido si Johns Hopkins, Harvard, Illinois o UOC publican el programa con sus libros en otra dirección abierta. Se propuso una prueba corta y el owner eligió este relevo en su lugar: esa prueba no se corre por cuenta propia.

### Lo que está guardado y hay que mirar antes de pedir nada

Hay dos registros de páginas ya pedidas, fuera de Git y solo en esta máquina. Una dirección se busca en los dos, por la dirección pedida y por la final, antes de pedirla.

- `evidence/<vía>/index.tsv`, uno por vía: fecha, dirección pedida, estado, dirección final, archivo en `raw/`, bytes y SHA-256, separados por tabulador. El texto de cada página está en `evidence/<vía>/text/<nombre>.txt`. El índice no dice de qué curso es una página.
- `evidence/sources/2026-12-26/index.csv`, el registro de fuentes (573 páginas): clave de cita, dirección, estado, dirección final y tipo. Cada copia lleva por nombre su clave. `ledgers/sources.csv` dice de cada fuente si se leyó.
- `ledgers/hosts.csv`: los hosts que rechazan pedidos automáticos (`refused`) o que piden navegador (`browser`). A un host `refused` no se le pide nada.
- Los tres PDF de Florida que nombra el ruling del 2026-12-28 a `pipe2027-b6` no se piden.

Textos `.txt` de cada vía que imprimen "ISBN": `oregon.ecampus` 35 de 106, `ucla.extension` 27 de 72, `berkeley.extension` 14 de 28, `ucsd.extended` 6 de 15, `purdue.online` 5 de 21, `uf.edge` 2 de 26, `uoc.libres` 1 de 46, `utaustin.nondegree` 1 de 20. Sin ISBN y con alguna de las palabras `textbook`, `required text`, `required reading`, `reading list` o `bibliograf`: `edinburgh.ppd` 11 de 22, `jhu.ep` 5 de 90, `uf.mso` 5 de 22, `harvard.extension.cs` 3 de 101, `uw.certificates` 2 de 32. No está cotejado si todo libro de esas copias llegó a una bibliografía: es la tarea 2.

Para saber de qué curso es una lista de libros hacen falta cuatro cosas juntas, porque la página que lista los libros de un curso no siempre es la que su renglón de `courses.tsv` enlaza (CS 325 enlaza `OSU2026o` y su librería es `OSU2026x`):

- `bib/<Clave>.bib`: de la clave de cita a la dirección.
- El índice de la vía o el registro de fuentes: de la dirección al archivo de texto.
- Los bloques viejos del commit `da85820`: `git ls-tree --name-only da85820 _chapters/ | grep bibliography` lista 64 bloques `<materia>.bibliography.<Clave>.md` con 365 ítems, cada lista bajo el nombre de su curso y con el rótulo que imprime la página (Required, Recommended, Optional). De esos 365, 159 son "Resources" de UOC. Se leen con `git show da85820:_chapters/<archivo>`.
- `courses.tsv`: materia, universidad y nombre de cada curso.

Un vínculo dudoso entre una lista y un curso se marca como dudoso; no se asigna por parecido.

Lo que ya se descartó y no se recupera como libro:

- 34 avisos de la librería de Oregon State: 20 "See Canvas And/Or Instructor For Course Materials - No Cost", los "ECAMPUS - …" (sin libro, curso cruzado, honores, software), "No Course Materials Required", la app Complete Anatomy y materiales de laboratorio. Los filtros están en `dev/SoT/deep-research/recut/cut.py` (constante `NOTICE`) y `books.py` (constante `NOTICE`).
- Cuatro libros reales cayeron por error con esos avisos y ya se devolvieron: Letaw en `software`, Erickson en `algorithms`, Dalton en `biology` y McMurry en `orgchem`.
- Las listas "Resources" de 12 fichas de UOC de BIO (159 ítems): son materiales del aula y no libros. Siguen dentro de sus fichas; no son parte de este relevo.

`kb/` está vacío. `dev/SoT/deep-research/rankings.1/` tiene los rankings de las universidades del registro (de `pipe2027-b6`); no trae libros y no es parte de esta tarea.

### Lo que no se corre otra vez

- `dev/SoT/deep-research/recut/books.py` y `cut.py` son guiones de un solo uso del recorte. No sirven para sumar libros.
- `dev/SoT/deep-research/recut/books.baseline.tgz` es la línea base de las fichas de CS de antes de mover los libros. No se toca.
- `checks/sources.R` pide páginas a la web: no se corre para completar el registro.
- El procedimiento de lotes del `README.md` (`scripts/lot/block.py`, `scripts/lot/join.py`) escribe la forma vieja de bloques: no se usa para la bibliografía.

## Cómo llega un libro a la página

- `_chapters/<clave>.bibliography.md`: un renglón por libro, `- <texto> [@clave]` o `[@clave1; @clave2]`, sin título adentro. Una materia sin archivo no muestra la sección.
- `Rscript scripts/setup/chapters.R`, desde la raíz: escribe la página de cada materia (`_book/<clave>.qmd`) con la sección Bibliography después de la tabla, y el resumen de la portada (`_book/summary.<alias>.md`), que cuenta los renglones. Se detiene con error ante un archivo de materia que no es una ficha de `courses.tsv` ni `<clave>.bibliography.md`.
- La cita es una clave de un archivo de `bib/`: el nombre del archivo, el año de la lectura y letras (`OSU2026x` está en `bib/OSU.bib`); desde el 1 de enero las claves nuevas llevan 2027. Cada master lista los `.bib` de las universidades que sus capítulos citan (lo hace `chapters.R`) y conserva los que no son de una universidad. `bib/verri.bib` lo administra NGR y no se edita.
- `python3 -I -B checks/lines.py . ledgers/lines.csv`: coteja, sin pedir nada, cada renglón contra la copia guardada de la página de su cita. Halla la copia así: de la clave saca el nombre del `.bib`, del `.bib` la dirección, y de la dirección el texto, por los dos registros de arriba. Busca el texto entero del renglón, tal cual, en esa copia. Hoy los 144 dan hallado.
- Dos límites de ese cotejo, que pesan en la forma de un renglón. Un renglón reescrito (otro orden, otra abreviatura) no se halla aunque cada dato sea cierto. Y un renglón con varias citas se da por hallado cuando una sola de sus páginas lo imprime: no prueba las demás.

Estructura para una fuente que no es una universidad del registro (definida por `pipe2027-23`, que lleva la arquitectura; no es decisión del owner):

- Sus referencias van en un `.bib` propio, con el nombre de quien publica la fuente, y sus claves empiezan con ese nombre (`bib/<Nombre>.bib`, clave `<Nombre>2027a`), para que el cotejo las encuentre. `pipe2027-23` lo suma a mano a los dos masters.
- Sus copias van en una carpeta nueva de `evidence/`, con un `index.tsv` de las mismas siete columnas que los de las vías, directamente bajo la carpeta, y el texto en `text/<nombre>.txt`.
- Una estructura distinta de esta no vale sin acordarla antes con `pipe2027-23`.

## Lo que no está decidido

Son decisiones del owner. Antes de escribir un solo libro nuevo se le llevan con una propuesta y un ejemplo armado, y se espera su palabra. Las recomendaciones son de `pipe2027-23` y no tienen su palabra.

1. **De qué otras fuentes sale el estado del arte.** Los libros que declaran los cursos del libro ya entran. Falta decir qué más cuenta y en qué orden. Recomendación: fuentes que se puedan leer y citar; primero los programas públicos de las carreras de referencia que cada libro ya tiene en su capítulo Programs (bloques `_chapters/<alias>.programs.*.md`, con `bioengineering`, `biotechnology`, `bioinformatics` y `cs`), después las guías curriculares de las sociedades profesionales de cada disciplina.
2. **Con qué forma se escribe un libro, y cómo se comprueba.** Hoy es el texto de la página, distinto en cada universidad. Recomendación: una referencia corriente (autor, título, edición, editorial, año, ISBN) con la cita de las fuentes que lo listan, y guardar aparte, por cada fuente, el texto que imprime, para que cada cita se pueda comprobar. Cambiar la forma pide cambiar antes el cotejo, que es de `pipe2027-23`: van juntas.
3. **Qué pasa con los 144 renglones que hay.** Recomendación: pasan a la forma nueva, se unen los repetidos (los dos formatos de Rosen) conservando sus citas, y salen los que no son un libro.
4. **Con qué criterio entra un libro nuevo, y cuántos.** No alcanza a los que declara un curso del libro, que entran con uno solo. Recomendación: un libro que viene de otra fuente entra cuando lo listan dos o más fuentes independientes.
5. **Ediciones, formatos y rótulos.** Qué edición se escribe cuando las fuentes listan distintas, si papel y ebook son un renglón, y si se conserva lo que cada página dice del libro (Required, Recommended, Optional). Recomendación: la edición más nueva que liste una fuente, un renglón por obra y sin rótulos.

Ya respondido, no se le pregunta: la cita de un libro lleva a la página que lo lista, no a una general (regla vigente del owner).

## Tareas

1. **Lectura.** Su propio estado; este relevo; del estado común, los rulings del 2026-12-28; `README.md`; `params.yml`; dos bibliografías (`_chapters/biostat.bibliography.md` y `_chapters/security.bibliography.md`) y sus páginas ya renderizadas (`html/book.bioengineering.en/_book/biostat.html` y `html/book.cs.en/_book/security.html`; no hace falta renderizar). Los skills, traídos con el comando del catálogo: `continuity`; `code` con `references/cards.md`, `python`, `r` y `sot` antes de un guion; `writing` antes de prosa.
2. **Sin web: qué obras distintas hay.** De los 144 renglones, la lista de obras distintas por materia, separando obra, edición y formato, con su ISBN cuando lo imprimen, y los que no son un libro. De las copias guardadas y de los bloques de `da85820`, los libros que una página imprime y que no llegaron a una bibliografía, con su ruta y su línea. No se pide ninguna página. Se entrega en la carpeta del agente.
3. **Propuesta al owner.** Las cinco decisiones de arriba, con un ejemplo armado en la carpeta del agente, sin tocar el producto. Sugerido: Biostatistics, que tiene 38 renglones en tres formas distintas, para mostrar la forma; y Operating Systems como la materia vacía, sin inventarle libros. Se espera su palabra. Para armar el ejemplo no se pide ninguna página.
4. **Con web: la investigación, una materia por agente.** Solo de las fuentes que el owner apruebe. Un intento por dirección; una fuente que sirve a varias materias la pide una sola vez el coordinador antes de la tanda y los agentes leen su copia. Cada página leída se guarda con su índice. Antes de cada tanda se le dice al owner el ejecutor y el costo esperado, y al cerrarla el medido.
5. **Entrega.** Un archivo candidato por materia en la carpeta del agente, con las referencias y la ruta de la copia de cada fuente. Las claves de cita nuevas las asigna quien integra. Integra la sesión dueña de cada materia; `pipe2027-23` corre `chapters.R`, el cotejo y el render de los cuatro libros. Si el cotejo no halla un renglón, ese renglón no entra.
6. **Cierre.** Por materia: cuántas obras, de qué fuentes, y qué se buscó y no se halló. Asentado en el estado propio. Un render sin errores no es el cierre: lo es que el owner haya mirado las páginas.

Las tareas 1 y 2 no usan web ni esperan a nadie. La 3 espera al owner. La 4 es la única que pide páginas.

## Reglas del owner que pesan

Están textuales en los Rulings del estado.

- Nada inferido: un hecho es lo que una página imprime, con su cita. La cita lleva a la página que lo imprime, no a una general.
- Un intento por dirección. Un rechazo no se rodea: sin CAPTCHA, sin login, sin cambiar la identificación del cliente, sin proxies. Ningún pedido lleva datos personales del owner.
- El alcance del libro está cerrado desde el 27 de diciembre: no se abren universidades, vías, cursos ni materias. Este relevo suma libros a las 28 materias que hay y nada más.
- Sin tablas con texto en las celdas. Títulos breves, que nombran algo, sin metadata. El libro en inglés; el estado, los relevos y las respuestas al owner en español, breves y en palabras llanas.
- No se le pregunta lo que sus rulings ya responden. No se dice "cerrado" ni "versión final" de algo que él no miró.
- OCR, solo con su autorización y con `pdf2md --accept-ocr`.

## Qué no hacer

- No pedir una página que ya está guardada: primero se busca en los dos registros.
- No escribir en el producto: el agente entrega candidatos en su carpeta.
- No tocar las fichas de curso, `courses.tsv`, los títulos ni los capítulos de carreras y de Routes.
- No escribir un libro de memoria: sin una fuente leída en la sesión, con su ruta, no entra.
- No reescribir ni unir los 144 renglones antes de la palabra del owner sobre la forma.
- No correr la prueba corta de Johns Hopkins y Harvard que el owner dejó de lado, ni lanzar una tanda de agentes sin decir antes el costo.

## Criterio de terminado

- Cada una de las 28 materias tiene su bibliografía en la forma que el owner apruebe, o el estado dice qué fuentes aprobadas se leyeron sin hallar libros para ella.
- Cada libro tiene la cita de una fuente guardada, y el cotejo que quede vigente para las bibliografías no deja ninguno sin hallar.
- `chapters.R` termina sin error, los cuatro libros renderizan con exit 0 y sin avisos, y el owner miró las páginas.

## Mensaje de arranque

Es para el agente delegado; el coordinador lo manda junto con el localizador `DELEGATION {...}` que da `maylaunch`.

> Tomás, como agente delegado, la investigación de la bibliografía de las materias de este repositorio. Tu estado es el que nombra tu localizador `DELEGATION`: abrilo primero y seguí su `Next`, no el del estado común. Sin localizador no empieces: preguntale al owner quién coordina. Después leé `dev/handoff/HANDOFF-BOOKS-20261228.md` entero.
>
> El owner fijó el 28 de diciembre que la bibliografía es de la materia y no del curso, que el libro que declara un curso entra a la de su materia, y que los libros son el estado del arte de la materia, no de una universidad ni de un profesor. Hoy hay 144 renglones en 23 archivos `_chapters/<clave>.bibliography.md` (32 de CS, 112 de BIO); cinco materias no tienen ninguno: `architecture`, `os`, `instrum`, `sysbio` y `biotech`. Todos salieron de páginas de cursos que imprimen su lista de libros (Oregon State y UCLA en CS; once universidades en BIO), escritos como los imprime cada página. Nada salió de una búsqueda por materia, y no está contado cuántas obras distintas son.
>
> Sin web y sin esperar a nadie: la lectura y la lista de obras distintas que ya hay, más los libros que imprimen las páginas ya guardadas y que no llegaron a una bibliografía. Las páginas guardadas están en dos registros, `evidence/<vía>/index.tsv` y `evidence/sources/2026-12-26/index.csv`, y los bloques viejos en el commit `da85820`. No pidas ninguna página para eso.
>
> Antes de escribir un libro nuevo hay cinco decisiones que son del owner (de qué otras fuentes sale el estado del arte, la forma de un renglón y cómo se comprueba, qué pasa con los 144 que hay, el criterio de entrada, y ediciones y rótulos): llevale una propuesta con Biostatistics como ejemplo y esperá su palabra. La investigación con web va después, una materia por agente, con el ejecutor y el costo dichos antes.
>
> No escribís en el producto: dejás un archivo candidato por materia en tu carpeta. Lo integran las sesiones `pipe2027-23` (CS y arquitectura) y `pipe2027-b6` (BIO), y `pipe2027-23` corre `chapters.R`, el cotejo y el render. Nada se commitea sin la palabra del owner.
