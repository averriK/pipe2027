# Plan a escala del libro

Pedido por el owner el 2026-12-25: "prepara el plan detalado. audita el plan con codex. deja le plan listo para ejecutar y un handoff por si se terminan los cereditos y debeo implementarlo con otro agente fable". Responde a su mensaje del 2026-12-24: "te faltan cientos de materias, decenas de universidades y programas,. tienes un plan?".

Reemplaza el orden de trabajo del plan del 2026-12-24 (queda en Git, commit `006ecd9`). No cambia el objetivo ni las reglas del owner, que están en `dev/SoT/deep-research/STATE.md`. Auditado con Codex el 2026-12-25: el dictamen está en `dev/SoT/deep-research/scale-audit/FINDINGS.md` y sus 14 hallazgos están aplicados acá. Las decisiones de la sección 3 esperan la palabra del owner. El plan no se ejecuta sin su orden.

## 1. Inventario

Lo que el owner pidió por materia: "que universidades ofrecen esos cursos, que cursos ofrece cada una, cuantas horas, que programa tienen esos cursos, y que bibliografia". Antes que eso, los programas de las carreras, "entender que estudiar, antes que donde". Y un mapa para "ir seleccionando cursos, inscribiendome, tomando los cursos".

Esta sección dice qué se investigó y en qué ruta quedó, qué está en el libro, qué se investigó y no entró, y qué no existe. Medida en el repositorio el 2026-12-25 y probada en frío por Codex ese día (`dr/prompt-test/FINDINGS.md`, diez hallazgos ya aplicados). Regla para quien la lee: lo que figura como investigado no se investiga otra vez; un dato que parece faltar se busca primero en estas rutas y, si no está, se anota como faltante. Las rutas relativas parten de la raíz del repositorio; `dr/` abrevia `dev/SoT/deep-research/`.

### 1.1 Investigación hecha

- **Universidades y vías, 2026-12-22.** Diez agentes relevaron las fuentes oficiales y dejaron un `FINDINGS.md` cada uno: `dr/mit/`, `dr/jhu/`, `dr/harvard/`, `dr/utexas/`, `dr/stanford/`, `dr/us-bme/`, `dr/us-bioinfo-biotech/` (con doce notas parciales en `parts/`), `dr/us-life-sciences/`, `dr/non-us/` y `dr/bme-core/`. Son de 41 a 114 KB cada uno y terminan con la lista de sus fuentes, con URL. Las fichas de `kb/A1/` destilan de ahí las vías y los cursos, pero no todo.
- **Datos por curso que quedaron solo en esos `FINDINGS.md`.** Ejemplos comprobados: los seis cursos de Bioquímica pendientes por falta de fuente (`dr/PENDING.md:3-8`) están en `dr/us-life-sciences/FINDINGS.md:332`, con sus URL entre las líneas 464 y 587; ese archivo trae horas, requisitos y libro de un curso de Berkeley (línea 150) y libro y temas de uno de UC San Diego (216); `dr/us-bme/FINDINGS.md:115,118` trae temas y textos de dos cursos de Purdue y la página del horario de UF EDGE (219, 395); `dr/non-us/FINDINGS.md:130` trae las 126 horas de BCHM 270 de Queen's. Son localizadores, no fuentes: no se leen enteros, y antes de dar por faltante un dato de un curso se busca ahí su código con `grep`. Lo que traen no entra al libro sin pasar por la regla de fuente de `dr/a1.rules.md` (línea 61).
- **`kb/A1/`, la base de dónde cursar a distancia con crédito.** 29 archivos en inglés, con las páginas bajadas el 2026-12-22 y cada dato con su cita textual.
- **Fichas de universidad,** `kb/A1/<universidad>.md`, 25: `asu`, `berkeley`, `brandeis`, `case`, `columbia`, `edinburgh`, `harvard`, `jhu`, `northeastern`, `nyu`, `oregonstate`, `ou`, `penn`, `purdue`, `queens`, `stanford`, `ucla`, `ucsd`, `uf`, `uiuc`, `umd`, `uoc`, `usc`, `utexas`, `uw`. Suman 60 filas de vías de inscripción (`## Routes`), 218 filas de evidencia (`## Evidence`), 171 filas materia-universidad con curso, con código, título y créditos (`## Courses on the base list`), y 17 descripciones de catálogo. Una fila puede reunir más de una opción (`kb/A1/jhu.md:15`, dos maestrías) y una ficha más de una institución (`kb/A1/utexas.md:9-13`, tres). Las secciones de cada ficha están descritas en el paso 1 (sección 4).
- **Comparación,** `kb/A1/options.md`: las vías abiertas sin título previo (línea 5), las que piden título (26), los títulos que se completan a distancia (46), las materias del pedido (55), la cobertura de la lista base por universidad (67) y lo que quedó abierto (81). El orden de sus filas no es el orden de trabajo: el del paso 2 está en la sección 4.
- **Vías estudiadas y descartadas,** `kb/A1/out.md`, con el motivo de cada una y, en la mayoría, su cita: MIT (línea 5; no tiene ficha porque ninguna de sus vías entró), Harvard (38), Stanford (57), Johns Hopkins (76), posgrado de ingeniería biomédica en otras universidades de Estados Unidos (92), bioinformática y biotecnología (123), ciencias de la vida de grado (147) y universidades de fuera de Estados Unidos (171). Algunas filas no traen cita ni copia (102, 106, 182). Se descarta por vía y no por universidad: UF EDGE figura en `out.md:108` por no tener maestría en el campo y tiene vía por curso en `kb/A1/uf.md:12`.
- **Estudiado, sin ficha y fuera de `out.md`:** UT Arlington y el certificado de MD Anderson (`dr/utexas/FINDINGS.md:239-247,427-428`), Georgetown, leído solo en una noticia de 2021 (`dr/us-life-sciences/FINDINGS.md:440`), y Penn State, que rechazó la lectura (`dr/us-bioinfo-biotech/FINDINGS.md:389`). Es material investigado sin verificación suficiente, distinto de lo descartado con motivo. Que una universidad o una vía no tenga ficha no quiere decir que falte investigarla: primero se mira `out.md` y después se busca su nombre en los `FINDINGS.md`.
- **Currículo de referencia,** `kb/A1/core.md`: qué nombran los estándares (ABET y el estándar argentino), la lista base contra seis planes de Estados Unidos y qué deja afuera una carrera de computación. **Alcance y criterios,** `kb/A1/scope.md`.
- **Planes de carrera, 2026-12-23.** Los datos crudos no están en el árbol: están en el commit `1c4ce1f`, se leen con `git show 1c4ce1f:dev/SoT/deep-research/<ruta>` y se consultan con `jq`, porque pesan hasta 2,7 MB. `programs/wf_879791a8-e13.json` y `programs/wf_78ba4fc8-dbe.json`: 48 planes de carreras bio con 1.586 líneas que un auditor releyó en la fuente. `cs/wf_523ba034-767.json`: 6 planes de Computer Science con 246 líneas. `programs/wf_0b176086-b3e.verdicts.json`: las decisiones de esa auditoría por conjunto; su balance, en el estado de ese mismo commit, fue de 1.700 filas conservadas, 101 eliminadas y 744 sin veredicto. El SHA-256 de cada archivo está en el estado actual, bajo "Dónde están los datos crudos".
- **Prueba de Fisiología, 2026-12-24.** `dr/physiology-credit/FINDINGS.md`: ocho fichas de curso con crédito (Harvard BIOS E-65C y BIOS E-163, Johns Hopkins EN.585.601, Florida GMS 6440 y GMS 6474, UC San Diego BIOL-X403.40, UCLA PHYSCI XL 3, Oregon State BI 254), con 238 entradas de evidencia cotejadas contra las copias de sus fuentes. Los programas que se leyeron después con navegador están en `evidence/physiology-syllabus.zip` (la parte pública de BIOS E-65C, E-163 y E-65D de Harvard y la librería de Oregon State), y lo que publica cada universidad está resumido en el estado, bajo "Programas de Fisiología".
- **Copias de fuentes,** `evidence/physiology-credit.zip`: 138 archivos con un índice, `physiology-credit/index.tsv`, de 60 descargas con su URL y su fecha. No son solo de Fisiología: unas veinte de esas URL son también fuentes de las fichas de `kb/A1/` (reglas de inscripción de Harvard Extension, catálogo de Johns Hopkins, catálogo de Oregon State), y trae la página del grado de la UOC con su plan completo (`physiology-credit/uoc-grado-ibm.txt`). Antes de bajar una página se busca su URL en ese índice.
- **Rama `main`, 2026-07-21,** de otra sesión y sin releer (commit `087dec8`, con `git show main:<ruta>`). Programas de referencia: 24 de MIT OpenCourseWare en `MIT/<área>/ocw-syllabi/`, 12 de Stanford en `Stanford/<área>/syllabi/` y 18 de Bioingeniería de UNER en `UNER/bioingenieria/programas/`; son desparejos, algunos son páginas parciales y los de UNER son de 2016 a 2019. Además, catálogos y planes: descripciones de programas y tablas de títulos de MIT, los requisitos y el catálogo de cursos de dos maestrías de Stanford, el plan 2025 de UNER en PDF (Git LFS) y el plan de la UM, de la que el `README.md` registra que no publica programas por materia. Cada universidad tiene su `INDEX.md` (`MIT/INDEX.md`, `Stanford/INDEX.md`, `UNER/INDEX.md`): se mira antes de bajar un plan o un catálogo de esas universidades. En esa rama están también los planes y programas de UNCUYO y de UBA, que el owner no quiere cargar.
- **Auditorías de Codex,** cerradas y aplicadas, salvo donde 1.3 dice otra cosa: `dr/plan-audit/FINDINGS.md`, `dr/page-audit/FINDINGS.md`, `dr/scale-audit/FINDINGS.md`, `dr/handoff-audit/FINDINGS.md`, `dr/prompt-test/FINDINGS.md`.

### 1.2 En el libro

`_master/book.en.qmd` lista `index.qmd`, cinco capítulos y `_book/references.qmd`, todavía sin partes. `ngr render --manifest manifest.json --only book` deja el HTML en `html/book.en/`, fuera de Git.

- **`Bio Programs`,** `_book/bio.qmd`: `_chapters/bio.engineering.md` (8 pestañas), `_chapters/bio.technology.md` (12), `_chapters/bio.informatics.md` (6) y `_chapters/bio.related.md` (15). **`CS Programs`,** `_book/cs.qmd`: `_chapters/cs.programs.md` (6). Son 48 planes (42 bio y 6 de Computer Science, de los 54 del archivo) y 1.663 bullets con su cita, armados por guion desde los datos del commit `1c4ce1f`. Listan las materias de cada plan; no están agrupadas por materia ni comparadas.
- **Cobertura despareja de esos planes.** Una pestaña puede traer dos planes (MIT, `_chapters/bio.engineering.md:81-139`). La de Johns Hopkins se condensó a mano. La de la UOC (`_chapters/bio.engineering.md:274-304`) no lista las diez materias de formación básica y agrupa las optativas en un solo bullet de 48 ECTS; las dos listas están en `physiology-credit/uoc-grado-ibm.txt:219-276` del zip. Para la decisión D3 se cuenta por título y se marca la cobertura parcial.
- **`Routes`,** `_book/routes.qmd`: `_chapters/routes.open.md`, `_chapters/routes.graduate.md` y `_chapters/routes.degrees.md`. Solo Harvard y UCLA.
- **`Biochemistry`,** `_book/biochem.qmd`: `_chapters/biochem.courses.md`, cinco cursos.
- **`Physiology`,** `_book/physio.qmd`: `_chapters/physio.courses.md`, `physio.credit.md`, `physio.enrollment.md`, `physio.syllabus.md` y `physio.bibliography.md`. Ocho cursos de seis universidades, con la forma anterior a la decisión D2.
- **Bibliografía,** `bib/references.bib`: 175 entradas `@online`.

### 1.3 Investigado y fuera del libro

- **El volcado de las 25 fichas,** compilado por Codex el 2026-12-25 y sin cotejar ni unir. Está en las nueve carpetas `dr/a1.jhu/`, `dr/a1.harvard/`, `dr/a1.utexas/`, `dr/a1.stanford/`, `dr/a1.columbia/`, `dr/a1.queens/`, `dr/a1.case/`, `dr/a1.brandeis/` y `dr/a1.oregon/`. Cada una trae su `STATE.md` con el recuento por ficha, sus fragmentos en `_chapters/`, `references.add.bib` y, donde hay, `PENDING.md` y `UNASSIGNED.md`. En total: 117 fragmentos con bloques de pestaña para los tres de `Routes` y para quince materias (`anatomy`, `bioinf`, `biology`, `biomat`, `biomech`, `biostat`, `biotech`, `genetics`, `histopath`, `instrum`, `orgchem`, `physio`, `signals`, `sysbio`, `transport`) y 103 entradas de bibliografía. Unirlo es la tarea A de 7.3; no se compila otra vez. `dr/a1.pilot/` es el primer lote y ya está en el libro. Las reglas con que se compiló: `dr/a1.rules.md`.
- **Cursos pendientes:** 88 líneas en los `PENDING.md` de los lotes y seis de Bioquímica en `dr/PENDING.md`. El motivo cambia de fila en fila: sin fuente propia en la ficha, o con cita y solo presencial (`dr/a1.utexas/PENDING.md:1-3`). Varios tienen su URL en los `FINDINGS.md` de 1.1.
- **Filas sin asignar:** siete, en los `UNASSIGNED.md` de `a1.jhu`, `a1.columbia`, `a1.queens` y `a1.oregon`. Solo las dos de `dr/a1.jhu/UNASSIGNED.md` traen motivo y cita; las otras cinco traen universidad, etiqueta y curso, y su motivo es la regla de etiquetas de `dr/a1.rules.md` (línea 45).
- **De las fichas, por regla del plan:** el capítulo `Routes` imprime solo las condiciones que deciden si se puede cursar. Quedan en la ficha el resto de `Evidence` y, donde las trae, `Limits`, `Cost` y `Not verified`. `kb/A1/out.md`, `kb/A1/core.md`, `kb/A1/scope.md` y las tablas de `kb/A1/options.md` no tienen capítulo.
- **De Fisiología.** La parte pública de los programas de Harvard leída el 2026-12-24 (`evidence/physiology-syllabus.zip`, que imprime el nivel y los cuatro créditos de BIOS E-65C; `_chapters/physio.syllabus.md:7` y `:15` todavía dicen "Not read"). Nueve cursos encontrados sin ficha, en `dr/physiology-credit/FINDINGS.md:588`, bajo "In-scope courses found without a ficha". El candidato corregido de la sección `Credit`, `dr/physio.credit/candidate.md`, que el owner no aceptó. Los ocho hallazgos de contenido abiertos de `dr/page-audit/FINDINGS.md`, que esperan la pasada de `Physiology` a la forma común.
- **De los planes de carrera,** en el commit `1c4ce1f`: no entraron al libro los cinco planes de Medical Informatics (esperan la palabra del owner), el de Bioquímica de la UNL y los planes sin líneas; los títulos Medical Informatics, Biomedicina y Biomedicina Básica y Experimental quedaron sin auditar y con pertenencia dudosa; 1.825 hechos de formatos y campos de aplicación, auditados y sin uso en el plan; y, poco fiables, `programs/subjects.md` (índice por palabra clave que mezcla materias) y `programs/wf_0b176086-b3e.rows.jsonl` (744 de 2.545 filas sin veredicto). Cinco planes con fuente PDF (209 líneas) no se cotejaron de nuevo al entrar al libro.
- **De la rama `main`:** los 54 programas de referencia son la entrada del paso 3; sus catálogos y planes sirven al paso 4.
- **Prohibido o superado:** `physiology-open/FINDINGS.md` (cursos sin crédito; dos de MIT OpenCourseWare valen solo como programas de referencia) y `prose/wf_2af95ae0-0c1.json`, los dos en el commit `1c4ce1f`.

### 1.4 Lo que no existe

- **El programa, las horas y los libros de la mayoría de los cursos, leídos y verificados para el libro.** Las fichas citan descripciones de catálogo (`kb/A1/options.md:84`: "Syllabi week by week were not read for any course"). Lo ya recogido no se busca otra vez: los datos sueltos de 1.1 (Berkeley, UC San Diego, Purdue, Queen's) y, en `Physiology`, temas semana por semana en un curso, objetivos en tres (Florida, UC San Diego, UCLA) y libros en cuatro. En el libro ningún curso trae horas. Es el paso 2.
- **La comprobación de que cada curso se puede tomar hoy.** Un curso nombrado en `kb/A1/` es un candidato: las fichas traen cursos solo presenciales, cursos cuya entrega a distancia en cada período no se verificó, secciones cerradas a externos, filas sin página propia del curso y créditos sin leer (`kb/A1/uf.md:29`). Modalidad, período, inscripción desde el exterior y destino del crédito se verifican en el paso 2. La regla para quien vive fuera de Estados Unidos no se pudo leer en las vías por curso de Johns Hopkins, Columbia, Purdue, Illinois, NYU, Northeastern y Stanford (`kb/A1/options.md:83`).
- **En el libro:** los catorce capítulos de materia nuevos, las vías de las otras 23 fichas, las partes del master y los enlaces entre capítulos (hoy no hay ninguno). Es la tarea A.
- **Las listas** `dr/UNASSIGNED.md`, `dr/AXES.md` y `dr/QUEUE.md`. Es la tarea B.
- **Los ejes de Computer Science** y la lista de 40 a 80 materias (decisión D3); las secciones `Requirement` y la comparación de carreras. Es el paso 4.
- **`Bibliography`** fuera de `Physiology`, los cinco libros por curso y la colección BioPlan de Zotero (según el estado no existe; el skill `zot` está en el catálogo y no se trajo). Es el paso 6.
- **Ninguna corrida de oracle.**
- **Las copias de las fuentes** de la mayor parte de `kb/A1/` y de los planes de carrera: se borraron con los archivos temporales de la sesión que las bajó. Quedan las del zip de 1.1, en `evidence/`, que está fuera de Git y en una sola máquina. Para una página que no esté en su índice, cotejar una cita contra la fuente exige bajarla otra vez, y eso es del paso 2.
- **No se busca:** aranceles ("no pimporta si no sabmos los costos"), el plan local de UNCUYO, cursos sin crédito ni Coursera.

### 1.5 No repetir

La lista completa está en el estado, bajo "No repetir" y "Qué es basura o está superado". Lo que más cuesta si se repite:

- Investigar universidades, vías o cursos que ya tienen ficha en `kb/A1/`, motivo de descarte en `kb/A1/out.md` o una entrada en los `FINDINGS.md` de 1.1.
- Bajar una página que ya está en `evidence/physiology-credit.zip` o un plan que ya está en la rama `main`.
- Compilar otra vez las fichas: los nueve lotes están hechos.
- Leer enteros los `FINDINGS.md` crudos o los datos del commit `1c4ce1f`: se consultan por código, por nombre o con `jq`.
- Un agente con varios cursos en un solo contexto: ocho cursos de Fisiología sumaron 39,9 millones de tokens, casi todo relectura.
- Auditorías masivas de todo lo recopilado: se audita lo que cada página usa.
- Insistir con los hosts que rechazaron la descarga automática (lista en el estado; decisión D1).

## 2. Forma del libro

**Un solo libro, en partes.** Owner, 2026-12-25: "vamosc on un libro. conpartes, supongo porque se complicar ala division mas adelante", y "lo interesante es poder agregar en el futoro otros grupos, adeas de BIO y CS". La información tiene tres llaves, cada dato vive una sola vez bajo la suya, y cada llave es una parte del libro:

- `Programs` (qué estudiar): un capítulo por familia de carreras. Hoy son `Bio Programs` y `CS Programs`. Una familia nueva agrega su capítulo (`_book/<familia>.qmd` con sus fragmentos `_chapters/<familia>.<contenido>.md`) y nada más cambia de lugar.
- `Routes` (cómo se entra): por universidad. Sirve a todas las familias; una universidad nueva agrega su pestaña.
- `Subjects` (qué contiene cada materia y quién la dicta): un capítulo por materia. Una materia no pertenece a una familia: su sección `Requirement` dirá qué planes de cualquier familia la piden.

Una cuarta parte posible, el recorrido del owner (qué eligió, en qué se inscribió, qué cursó), está en su pedido de origen y no tiene forma todavía: se le pregunta antes de crearla. Es la primera candidata a libro aparte.

Orden en `_master/book.en.qmd`: `index.qmd`, la parte `Programs`, la parte `Routes`, la parte `Subjects`, `References`. Los títulos de las partes son propuesta del coordinador y el owner los ve en el render. El modelo es el master del libro `sha`, `/Users/averrik/Cloud/github/reports/sha/_master/book.en.qmd`, que declara cada parte dentro de `chapters` con `part:` y su propia lista `chapters:`: una entrada `- part: "<título>"` seguida, con más sangría, de `chapters:` y sus `- _book/<archivo>.qmd`, entre `- index.qmd` y `- _book/references.qmd`. Con eso alcanza si ese archivo no está en la máquina. Este repositorio no se renderizó todavía con partes: se comprueba en el primer render; si falla, los capítulos van en el orden de las partes sin declararlas y se le dice al owner.

Enlaces. El owner eligió la alternativa en que "los cursos de los programas etan hiperlinkeados como secciones a los otros capitulos". Dentro del libro se enlaza a las anclas `sec-<archivo>-<contenido>`. Hoy no hay ningún enlace entre capítulos y la forma exacta (referencia cruzada `@sec-...` o enlace `[texto](#sec-...)`) no está probada: se prueba con un enlace en el primer render y se usa la que el render resuelve y comprueba. Un enlace solo puede caer en una sección: las pestañas no tienen dirección propia (en el HTML son `tabset-1-1`). Enlazar cada curso de un plan con su materia exige asignarle materia, que es trabajo del paso 4. Para que dividir el libro más adelante cueste poco: cada dato bajo una sola llave, nombres de archivo por llave y ningún enlace escrito como ruta de archivo.

**Capítulo `Routes`:** cómo se entra a cursar en cada universidad. Secciones `Open` (vías que no piden título previo), `Graduate` (vías que lo piden) y `Degrees` (títulos que se completan a distancia). En cada sección, una pestaña por universidad y, bajo el nombre de cada vía en negrita, solo las condiciones que deciden si se puede cursar y usar el crédito: admisión, cursar desde el exterior, idioma, inscripción, exámenes, parte presencial, topes y reconocimiento del crédito. Salen de las tablas `Evidence` y `Limits` de la ficha, un bullet por condición con su cita textual y su clave. Lo demás de `Evidence` (218 filas en total) no se imprime. Estas reglas viven acá y no se repiten en los capítulos de materia.

**Capítulos de materia.** Todos con las mismas secciones:

- `Courses`: pestaña por universidad y, bajo el nombre de cada vía en negrita, un bullet por curso con código, título, créditos, nivel y modalidad, con su cita. Las opciones confirmadas van primero. Aparte, bajo el rótulo `Candidates`, los cursos cuya entrega a distancia, inscripción por esa vía o destino del crédito no está impreso en las páginas leídas. Un curso que pide admisión a una carrera va bajo esa vía. No entran los cursos solo presenciales, los sin crédito ni Coursera.
- `Syllabus`: pestaña por universidad; por curso, lo que haya, dicho por su clase: descripción de catálogo, objetivos, temas, calendario. Los temas van como los imprime el programa, en lista de un nivel, con el período y la fuente. Los programas de cursos de campus o abiertos (MIT, Stanford, UNER) van en su pestaña, identificados como referencia y con su año.
- `Bibliography`: pestaña por universidad; por curso, los libros que imprime el programa o la librería de la universidad (autor, título, edición, ISBN), con su cita.
- `Requirement` se agrega en el paso 4, desde los planes que ya están en el libro.

**Lista de capítulos de materia.** Los 16 que siguen son la primera cobertura, la de la lista biomédica, con las etiquetas de `kb/A1/` que caen en cada uno:

- Biology: General biology; Cell and molecular biology; Molecular biology; Immunology.
- Biochemistry: Biochemistry.
- Genetics: Genetics.
- Organic Chemistry: Organic chemistry.
- Anatomy: Human anatomy.
- Physiology (existe): Human physiology; Physiology; Quantitative physiology; Systems physiology.
- Histology and Pathology: Histology; Pathology.
- Biostatistics: Biostatistics.
- Biomechanics: Biomechanics.
- Biomaterials: Biomaterials.
- Instrumentation: Biomedical instrumentation.
- Signals and Imaging: Biomedical signals and imaging.
- Transport: Transport phenomena.
- Bioinformatics: Bioinformatics and genomics; Bioinformatics.
- Systems Biology: Computational and systems biology; Systems biology; Computational biology.
- Biotechnology: Biotechnology.

Una fila cuya etiqueta nombra dos materias va a los dos capítulos. Las etiquetas "Mathematics", "Clinical medicine" y "Human biology, anatomy and physiology" no se asignan: van en una lista para el owner. Faltan los ejes de la otra familia: programación, algoritmos, estructuras de datos, sistemas, bases de datos, matemática y física están en los planes de `_chapters/cs.programs.md` y no tienen capítulo. El paso 1 termina con la lista de las materias de las dos familias que quedan sin eje, agrupadas de forma compacta, para la decisión D3. El programa local de UNCUYO no se carga. Asignar un curso a un capítulo sirve para navegar y no afirma equivalencia ni cobertura.

Reglas de forma, ya fijadas por el owner: títulos breves sin metadata; pestañas con etiqueta de una o dos palabras; bullets solo para listas reales y de un nivel; ninguna tabla con texto en las celdas; cada dato con su cita; nada inferido. Las ausencias no se imprimen, salvo cuando la fuente misma las imprime (por ejemplo "Full syllabus displayed to registered students only").

Archivos, con la política de `/Users/averrik/Cloud/github/reports/README.md` sección 4, que el ejecutor lee y aplica sin preguntarle al owner lo que la política responde: caller `_book/<tema>.qmd` con el título del capítulo y los títulos de sección; un fragmento por sección `_chapters/<tema>.<contenido>.md`, sin títulos propios; anclas `sec-<tema>-<contenido>`. Un cambio de nombre toca tres lugares (caller, fragmento, include del master).

Bibliografía: `bib/references.bib`, entradas `@online` con clave `<Universidad><año><letra>` (por ejemplo `Harvard2026d`), `author` la universidad, `title` el título de la página, `url` y `urldate`. Antes de agregar una entrada se busca su URL en el archivo y, si está, se usa esa clave.

## 3. Decisiones que esperan la palabra del owner

- **D1. Navegador en los hosts que rechazaron la descarga automática.** El 2026-12-24 autorizó leer con navegador las páginas públicas que se arman con JavaScript. No dijo si eso alcanza a los hosts que rechazaron la descarga simple (`ep.jhu.edu`, `apps.ep.jhu.edu`, `advanced.jhu.edu`, `nursing.jhu.edu`, `online.stanford.edu`, `cvn.columbia.edu`, `courses.dce.harvard.edu`, `queensu.ca`, Open University). El modo automático de la sesión bloqueó `apps.ep.jhu.edu`. Sin su palabra se usan solo las fuentes que responden (`e-catalogue.jhu.edu`, `coursebrowser.dce.harvard.edu`, `bulletin.columbia.edu`) y esos programas quedan sin leer.
- **Respondidas el 2026-12-25:** D2 (sí: `Routes` y las mismas tres secciones en cada capítulo de materia, con `Physiology` llevado a esa forma) y D6 (los datos entran al libro como borrador identificado en la portada; el owner lee una muestra por tipo de texto, una sola vez, cuando el primer capítulo esté completo, y Codex audita el resto contra esas muestras). Su texto queda abajo como referencia.
- **D2. Estructura.** Las reglas de cada vía una sola vez en `Routes` y las mismas secciones en todos los capítulos de materia. `Physiology` pasa a esa forma: sus secciones `Credit` y `Enrollment` se disuelven sin perder ningún dato propio de un curso ni sus condiciones, que pasan a `Courses`.
- **D3. Lista de capítulos,** después de ver las materias de las dos familias que quedan sin eje.
- **D4. Copias de las fuentes.** Un zip por unidad en `evidence/`, fuera de Git, como eligió para Fisiología; el estado cita ruta y SHA-256.
- **D5. Programas que solo se dan a inscriptos.** Armar la lista por universidad es parte del trabajo. Pedirlos lo decide el owner; el agente no envía mensajes ni usa sus datos.
- **D6. Recopilación y redacción.** El owner fijó el 2026-12-25 quién hace cada cosa (sección 5). Queda por decidir: (a) si los datos recopilados (bullets de un hecho con su cita, temas y libros transcritos) entran a los fragmentos del libro como borrador identificado en la portada antes de la redacción, o quedan fuera del libro hasta redactarse; (b) si el owner lee y acepta un espécimen por tipo de texto, como pide el skill `writing`, o la auditoría de Codex reemplaza esa lectura.
- **D7. Cursos con crédito cuyo destino académico no está documentado.** La propuesta es conservarlos como `Candidates`, separados de las opciones confirmadas, y no descartarlos.
- Siguen pidiendo su palabra cada vez: commit, push, borrar `kb/A1/`, y Medical Informatics en los capítulos de carreras.

## 4. Pasos

Cada paso se hace en sesiones nuevas de contexto chico, termina con el libro renderizado y el estado validado, y mide su primer lote antes de seguir. El owner ve el libro después de cada paso; no se le pide aceptar secciones sueltas.

### Paso 1. Volcado de `kb/A1/`

Sin investigación nueva y sin descargas. Lo que entra queda marcado en el estado como trasladado de `kb/A1/` (leído el 2026-12-22) y no vuelto a comprobar: las copias con que se cotejó ya no existen, y la comprobación contra la fuente la hace el paso 2.

- **Entrada:** las 25 fichas `kb/A1/<universidad>.md` y `kb/A1/options.md`. Cada ficha trae `## Routes` (tabla de vías), `## Evidence` (hecho, cita textual, clave de fuente), `## Courses on the base list` (primera columna la materia, segunda los cursos; las demás columnas cambian de ficha en ficha: créditos, nivel, modalidad o fuente), a veces una segunda tabla con la descripción de catálogo de algunos cursos y cursos nombrados en un párrafo fuera de las tablas (Columbia Nursing), `## Limits`, `## Cost`, `## Not verified` y `## Sources` (clave, página y URL; en `jhu.md` la URL es una ruta bajo `https://e-catalogue.jhu.edu`). Una ficha puede reunir más de una institución (`utexas.md`).
- **Salida:** el capítulo `Routes`; los 16 capítulos de materia con `Courses`, y con la descripción de catálogo en `Syllabus` donde la ficha la trae; las entradas nuevas de `bib/references.bib` con `urldate` igual a la fecha de lectura que imprime la ficha; los callers en `_master/book.en.qmd`; la frase de capítulos de `index.qmd`. Las secciones sin contenido no se crean.
- **Método:** una ficha por vez. Un bullet por curso: la celda se parte por curso cuando cada parte trae su código; si no, la fila queda en un bullet. La cita de cada curso es la fuente que la ficha da para esa fila o, si la da para la tabla entera, esa; antes de usarla se lee que la cita respalda ese curso y no otro dato (en `jhu.md:25` el hecho habla de créditos y la cita de un arancel). Se publica solo lo que una fuente identificable respalda. Un guion puede armar el primer borrador; los fragmentos son después los manuscritos y se corrigen a mano.
- **Pendientes:** todo curso o fila que no se publica va a `dev/SoT/deep-research/PENDING.md`, una línea por curso con universidad, vía, código y título como los da la ficha, y qué le falta (fuente propia, modalidad, inscripción por esa vía, destino del crédito). El paso 2 recibe los publicados y los pendientes.
- **`Physiology`:** se le agregan en `Courses` las universidades y cursos de `kb/A1/` que todavía no tiene. Sus otras secciones no se tocan en este paso.
- **Cierre del paso:** cada curso y cada pendiente queda reconciliado con su institución y su vía. Las 27 vías de las dos primeras secciones de `options.md` son la primera prioridad del paso 2; se listan las demás (Southern California, Case Western Reserve, Maryland, UT Arlington, UF EDGE y las que pidan admisión a una carrera), cada una con su lugar en la cola o el motivo por el que se excluye. Y se entrega la lista de materias de las dos familias sin eje, para D3.
- **Hecho es:** `ngr render --manifest manifest.json --only book` termina con "manifest complete"; ninguna cita sin resolver en `html/book.en/`; ninguna línea de tabla (`^|`) ni bullet anidado en los fragmentos nuevos; cada curso de las 25 fichas, con o sin código, en tablas, en párrafos o en la tabla de descripciones, está en un fragmento, en `PENDING.md`, en `UNASSIGNED.md` o en la lista de los que la propia ficha descarta; cada clave citada existe en `bib/references.bib`.
- **Primer lote medido:** `Routes` de Harvard y de UCLA, y las diez filas de Bioquímica. Se dice el costo esperado antes de empezar, se mide al terminar y se espera la palabra del owner. Hecho el 2026-12-25: lo compiló un subagente de Codex por 81.813 tokens y el coordinador lo integró y lo renderizó; cinco de las diez filas entraron y seis cursos quedaron en `PENDING.md`. El detalle y lo que sigue están en el estado.
- **Costo:** hipótesis de 10 millones de tokens procesados para el paso. La única medición parecida es el pase por guion de los capítulos de carreras, 13,4 millones.

### Paso 2. Ficha, programa y libros, por vía

La unidad de trabajo es la vía de una universidad (Harvard Extension, UCLA Extension), no la materia: sus páginas y sus reglas se comparten entre todos sus cursos.

- **Orden:** primero las vías abiertas sin título previo: Harvard Extension, UOC, UCLA Extension, UC San Diego Extended Studies, Oregon State Ecampus, Berkeley Extension, Queen's, Open University, Johns Hopkins Nursing, Columbia Nursing, Illinois, Penn LPS, Arizona State, Florida (BCH 4024). Después las que piden título: Johns Hopkins EP, Johns Hopkins AAP, Columbia CVN, Purdue, Stanford, UTHealth Houston, NYU, Northeastern, Florida Medical Sciences, Edinburgh, Washington, Brandeis, UT Austin. Después las que agregó el cierre del paso 1.
- **Lotes:** hasta ocho cursos por sesión. Harvard Extension tiene 22 candidatos: son tres lotes. Las páginas comunes de la vía se bajan una vez y se comparten entre sus lotes.
- **Trabajo por lotes, no por curso:** se arma la lista de URL del lote y se bajan todas en una llamada; el texto de cada página se guarda en archivo y se consulta con búsquedas, sin volcar páginas enteras al contexto. Lo mismo con los programas y con la librería. Con el navegador, varias páginas por llamada.
- **Qué se verifica por curso,** solo lo que la fuente imprime: modalidad; período y sección de la oferta vigente; fechas de inscripción; página oficial del curso; si se puede cursar desde el exterior por esa vía; requisitos; exámenes y laboratorios; créditos y destino del crédito; duración; horas de clase y carga total cuando están impresas. Las clases de horas se distinguen (clase, laboratorio, trabajo propio). Una cuenta sobre números impresos se da como cuenta, con sus citas (UCLA PHYSCI XL 3: 16 reuniones de tres horas). Un programa de un período pasado se dice como tal.
- **Dónde se busca el programa,** en este orden: el enlace del registro del curso; el sitio de programas de la unidad; el sitio del departamento que dicta el curso; la librería de la universidad para los libros. Si no es público, el curso va a la lista de D5.
- **Verificación:** cada dato se lee en el pasaje que respalda ese curso, esa vía, ese período y esa condición. Comparar el texto entre comillas con la copia guardada detecta errores de transcripción y no reemplaza esa lectura. Se verifica solo lo que el libro usa.
- **Barrido del catálogo,** solo donde la vía tiene una página de listado por área: se agregan los cursos de los ejes del libro que `kb/A1/` no nombró, con código, título y créditos.
- **Lo ya leído** el 2026-12-24 entra con Harvard Extension: en `evidence/physiology-syllabus.zip`, la parte pública de los programas de BIOS E-65C, E-163 y E-65D; en `evidence/physiology-credit.zip`, la regla de trabajo fuera de clase (`harvard-hes-faq.txt:21`) y el calendario de UCLA (`ucla-physci-xl3.txt`).
- **Cierre de cada vía:** se le dice al owner qué cursos ya permiten decidir una inscripción y cuáles conservan una condición pendiente, cuántos programas se recuperaron y de qué clase, y el costo.
- **Hecho es:** lo mismo que el paso 1, más: los pendientes de la vía resueltos o con su motivo; el zip de la vía existe, pasa `unzip -tq` y el estado cita su ruta y SHA-256.
- **Primer lote medido:** ocho cursos de Harvard Extension.
- **Costo:** hipótesis de 2 a 3 millones por lote, sin medición comparable. La cantidad de lotes se conoce al cerrar el paso 1.

### Paso 3. Programas de referencia

- **Entrada:** en la rama `main` (commit `087dec8`), 24 programas de MIT OpenCourseWare (9 de EECS, 9 de Biological Engineering, 6 de Computational Biology), 12 de Stanford y 18 de Bioingeniería de UNER, con un `INDEX.md` por universidad. Se listan con `git ls-tree -r --name-only main` y se leen con `git show main:<ruta>`; los PDF se leen con el skill `pdf2md`.
- **Método:** cada archivo se clasifica por lo que trae (descripción, objetivos, temas, calendario, bibliografía) y por su período. Entran solo los que corresponden a un eje del libro.
- **Salida:** en `Syllabus` y `Bibliography` del capítulo que corresponde, una pestaña por universidad con los temas y los libros, y una primera línea citada que dice si es un curso de campus, abierto o de archivo, y de qué año.
- **Primer lote medido:** los 9 de MIT Biological Engineering.
- **Costo:** hipótesis de 5 a 8 millones.

### Paso 4. Carreras: requisito y comparación

El owner pidió comparar las carreras ("cuales son mas teconologicas, cuales mas informaticas, cuales mas medicas, cuales mas biologicas"). El método es del agente y se muestra en la página.

- **Entrada:** `_chapters/bio.*.md`, `_chapters/cs.programs.md`, las páginas de los planes que citan y, como localizador, los campos `area` y `requirement` de los datos crudos del commit `1c4ce1f` (se consultan con `jq`).
- **Agrupado:** primero se recuperan, plan por plan, los encabezados, las condiciones y las alternativas que imprime el catálogo, comprobando cada grupo en la fuente. Las pestañas armadas por guion quedan como la de Johns Hopkins de `Bioengineering`. Se cotejan los cinco planes con fuente PDF.
- **Comparación:** por plan, una tabla de números con el mínimo que el catálogo imprime para cada área que el propio plan identifica, en su unidad original (créditos, ECTS u horas). Las alternativas sin resolver no se suman. Cada número muestra las materias que lo sostienen.
- **`Requirement`** de cada capítulo de materia: qué planes del libro traen esa materia y si es obligatoria, alternativa u optativa según el requisito citado, con enlace a su pestaña. La tabla de `kb/A1/core.md` sirve solo para ubicar planes: mezcla obligatorias con alternativas y nombra un plan sin fuente.
- **Primer lote medido:** un plan.
- **Costo:** hipótesis de 8 a 12 millones.

### Paso 5. Cobertura y huecos

Con los pasos 1 y 2 hechos se cuenta, por materia, cuántas opciones confirmadas y cuántos candidatos hay, y cuántos programas con temas. Se responde la pregunta del pedido de origen: qué universidad cubre más materias que se pueden tomar durante la carrera de Computer Science. La búsqueda de universidades nuevas se hace solo para las materias que el owner marque, una materia por agente.

### Paso 6. Libros, consultas y oracle

- **Cinco libros.** Con los programas de un capítulo reunidos, se separa la bibliografía que cada programa imprime de la selección de cinco libros clave. Cada libro elegido lleva su fundamento (qué programas lo imprimen) y su edición verificada. Los aceptados por el owner entran a la colección BioPlan de Zotero con el skill `zot`, que hoy no está instalado.
- **Consultas.** Se comprueba que el libro permite, por materia, encontrar las opciones a distancia, llegar a su inscripción y leer sus programas, con enlaces entre materia, curso, vía, programa y bibliografía. Cuando el owner aporte el programa de un curso suyo, se comparan los temas impresos en los dos textos, con sus citas; una ausencia vale solo para el texto leído. El libro HTML es la primera interfaz: no se arma otra aplicación para esto.
- **Oracle.** La consulta se prepara sobre el material del libro; el ejecutor se le pregunta al owner antes de la primera corrida.
- Después: el borrado de `kb/A1/`, con su palabra.

## 5. Reglas de ejecución

- **Quién ejecuta** (owner, 2026-12-25: "los subagentes para redactar deben ser claude fable y auditados por codex, los de research pueden se codex y recopilados por claude"; después "si usas subagentes, que sean codex 5.6 max, no fable"; y, al aviso de que Codex no tiene un "5.6", "opus 5.6 max"). Los subagentes de Claude son Opus 5.6 con esfuerzo máximo (herramienta Agent, modelo `opus`, esfuerzo `max`), nunca Fable. Redactan la prosa y recopilan; Codex audita la redacción antes de integrarla y puede hacer investigación que Claude recopila. Codex corre con `codex exec` y el modelo y el esfuerzo de su configuración (`gpt-6.3-astra`, `max`). Nadie audita lo que él mismo produjo. Los subagentes dejan sus archivos candidatos en la carpeta de su delegación, y el coordinador los integra al libro y comprueba el render. Cada delegación pasa por `join` y `maylaunch`.
- **Una unidad chica por sesión o agente.** La sesión lee el estado, la sección de su paso en este plan y los archivos de su lote. No lee los `FINDINGS.md` de los hijos cerrados, ni los otros capítulos, ni los datos crudos del commit `1c4ce1f` salvo que su paso los nombre.
- **Costo.** Antes de empezar se le dice al owner el costo esperado. Al terminar el primer lote de cada paso se mide en la transcripción de la sesión y se le informa: llamadas, tokens de entrada, lecturas de caché, cursos trabajados y programas recuperados. Extracción, investigación y verificación se miden por separado. Si pasa del doble de lo esperado, se para y se le dice por qué. El total de la sección 6 se recalcula con cada medición.
- **Citas.** Un hecho es lo que una fuente imprime. Todo bullet lleva su clave. No se corren auditorías masivas.
- **Hosts.** Un intento por host; un rechazo no se rodea. No se resuelven CAPTCHA ni se usa login. Ningún pedido lleva datos personales del owner.
- **Skills.** `continuity` antes de leer o escribir el estado; `code` y el skill del lenguaje antes de cualquier guion, incluidos los del scratchpad; `ngr` antes de renderizar; `writing` antes de escribir prosa; `git` antes de un commit; `pdf2md` antes de leer un PDF; `maintenance` antes de escribir `DONE`.
- **Git.** Trabajo en `dev`. Commit y push solo con la palabra del owner cada vez, sin atribución a IA.
- **Idioma.** El libro y sus fragmentos en inglés; el estado y este plan en español; las respuestas al owner en español.

## 6. Costo

Son hipótesis sin calibrar, en millones de tokens procesados. Ninguna tiene una medición comparable salvo la del paso 1.

- Paso 1: 10 para el paso entero.
- Paso 2: 2 a 3 por lote de hasta ocho cursos. Si los cursos de `kb/A1/` son entre 250 y 350, son 35 a 45 lotes: 70 a 135.
- Paso 3: 5 a 8.
- Paso 4: 8 a 12.

Suma de las hipótesis: 95 a 165. Mediciones anteriores: ocho cursos de Fisiología en un contexto, 39,9 (98,8 % lectura de caché); pasada editorial de una sección, 11,97; 47 planes de carrera por guion, 13,4; primera carrera a mano, 4,84. Las tres estimaciones anteriores quedaron cortas entre 3 y 6 veces. Los tokens procesados no dan directamente el costo en dinero.

## 7. Relevo

Las secciones 7.1 a 7.6 son el relevo del 2026-12-25, que ya se tomó: las tareas A, B y C de 7.3 están hechas y el libro pasó después a bloques por universidad. El relevo vigente de la rama CS es la sección 9. Este plan y `dev/SoT/deep-research/STATE.md` son todo el relevo. Quien lo toma no tiene la conversación ni la memoria de la sesión anterior, y puede no tener sus archivos temporales. Lo que no está escrito en el repositorio no se supone: se le pregunta al owner. Codex hizo una lectura en frío de esta sección el 2026-12-25 (`dev/SoT/deep-research/handoff-audit/FINDINGS.md`, once hallazgos); lo que sigue ya los incorpora y esa lectura no se repite. Una segunda prueba de Codex, ese mismo día, leyó solo el mensaje de arranque y el inventario para ver si un agente sin contexto repetiría investigación (`dev/SoT/deep-research/prompt-test/FINDINGS.md`, diez hallazgos, aplicados a las secciones 1 y 7).

### 7.1 Lectura obligatoria, en este orden y antes de cualquier acción

1. Las reglas globales del owner: `/Users/averrik/.claude/CLAUDE.md`. Si el contexto de la sesión ya las trae (empiezan con "Operating rules"), valen esas. Si el archivo no existe, o el catálogo de skills no responde (`python3 -B ~/.claude/lifecycle/catalog.py --cwd .`, corrido desde el repositorio), se para y se le dice al owner: sin eso no hay forma aprobada de trabajar acá.
2. El skill `continuity`: se trae con el comando que imprime el catálogo y se leen su `SKILL.md` y su `references/coordination.md`.
3. `dev/SoT/deep-research/STATE.md`, entero. Manda sobre este plan en reglas, no-repetir y `Next`.
4. Este plan, entero. La sección 1 es el inventario: lo investigado y su ruta, lo que está en el libro, lo investigado que no entró y lo que no existe. La sección 8 reúne las reglas del owner que vivían en la memoria de la sesión anterior.
5. `dev/SoT/deep-research/a1.rules.md`, entero: las reglas y la forma del volcado.
6. La política de nombres, `/Users/averrik/Cloud/github/reports/README.md` sección 4, y el master con partes que sirve de modelo, `/Users/averrik/Cloud/github/reports/sha/_master/book.en.qmd`. Los dos están fuera de este repositorio: si no están en la máquina, se sigue con lo que la sección 2 transcribe de ellos (la forma de los nombres y la de las partes) y se le dice al owner.
7. El libro como está: `_master/book.en.qmd`, `index.qmd`, `_book/routes.qmd`, `_book/biochem.qmd`, `_chapters/routes.open.md` y `_chapters/biochem.courses.md` (la forma que siguen los capítulos nuevos), y una ficha de muestra, `kb/A1/harvard.md`, con `kb/A1/options.md`.
8. Los estados de los nueve lotes, `dev/SoT/deep-research/a1.<nombre>/STATE.md` (jhu, harvard, utexas, stanford, columbia, queens, case, brandeis, oregon): traen el recuento por ficha y las dudas de cada uno. Y `dev/SoT/deep-research/handoff-audit/FINDINGS.md`.
9. Antes de cada acción, el skill que la gobierna: `ngr` con su `references/render.md` antes de renderizar; `code` y `bash` antes de cualquier guion, incluidos los temporales; `git` antes de un commit; `writing` antes de escribir prosa; `maintenance` antes de escribir `DONE`.

No se lee, salvo que una tarea lo nombre: los `FINDINGS.md` de los otros hijos cerrados, las otras carpetas de `dev/SoT/deep-research/`, los datos crudos del commit `1c4ce1f`.

### 7.2 Comprobaciones de arranque

- `git status -sb` y `git log --oneline -3` en la rama `dev`. El commit del relevo, posterior a `043f3e0`, trae los capítulos `Routes` y `Biochemistry`, `dev/SoT/deep-research/a1.rules.md`, las carpetas `dev/SoT/deep-research/a1.*`, `dev/SoT/deep-research/PENDING.md`, `dev/SoT/deep-research/handoff-audit/`, este plan y el estado. La sección 1 de este plan se titula "Inventario" y existe `dev/SoT/deep-research/prompt-test/`: si no, la copia es anterior al relevo. Si esos archivos no están, la sesión no está en la copia correcta del repositorio: se para y se le dice al owner.
- El estado valida: `python3 -B ~/.claude/lifecycle/continuity.py --root . --state dev/SoT/deep-research/STATE.md`.
- Ninguna otra sesión trabaja en esta copia. Al 2026-12-25 el estado no lista delegaciones en curso y los nueve lotes y la lectura en frío están en `DONE` y cerrados con `join`. Si `Delegations` lista alguna, si algún estado hijo `a1.*` no dice `DONE`, o si corre un `codex exec` sobre este repositorio (`pgrep -fl 'codex exec'`), otra sesión sigue trabajando acá: la nueva no ejecuta nada y se lo dice al owner. Es regla del estado: "mientras esta sesión tenga una delegación en curso, una segunda sesión sobre la misma copia de trabajo no ejecuta nada".
- Una sola sesión escribe el estado y el libro. La sesión anterior no escribe más en el repositorio después del relevo.

### 7.3 Tareas, en orden

Las tareas A, B y C no usan la web: ni búsquedas, ni descargas, ni navegador. Su insumo está en el repositorio, en las rutas de la sección 1; los dos archivos de apoyo del ítem 6 de 7.1 son la única lectura de afuera. Antes de anotar que a un curso le falta la fuente se busca su código en los `FINDINGS.md` de 1.1: si aparece, el archivo y la línea se anotan junto al pendiente como localizador para el paso 2, y el curso no se publica desde ahí. Un dato que no esté en el repositorio se anota como faltante, en `PENDING.md` o en el informe, y no se sale a buscarlo: la investigación nueva es del paso 2 y espera la palabra del owner. La sesión se para solo si falta un insumo obligatorio: el estado, este plan, `a1.rules.md`, las fichas, los nueve lotes o el libro.

**A. Cierre del paso 1: unir los nueve lotes.** El `join` de los nueve ya está hecho y no se repite. Se unen solo las nueve carpetas de 7.1; `a1.pilot` ya está integrado en el libro.

1. Cotejo de cada lote contra sus fichas, antes de unir.
   - Unidad: por ficha, vía y código, o título cuando no hay código. Se cuentan por separado las filas de la ficha, los cursos y las apariciones: una fila puede traer varios cursos, un curso puede ir a dos capítulos, y un mismo código puede estar publicado por una vía y pendiente por otra (BIOE 432, por Illinois Online y por Grainger). UOC tiene 17 candidatos en 11 bullets y Harvard 21 entradas para 20 códigos. Cuentan los cursos nombrados en párrafos y los que solo aparecen en la tabla de descripciones (`kb/A1/jhu.md:82-83`).
   - Destinos admitidos de cada curso: un fragmento, como publicado o como candidato; `PENDING.md`; `UNASSIGNED.md`; ya presente en el libro (Bioquímica del primer lote, `Physiology`); o descartado por la propia ficha, que se lista aparte con su línea (por ejemplo ME 389M en `kb/A1/utexas.md:44`). Ningún curso queda sin destino ni con dos.
   - Citas: cada dato se comprueba con el pasaje y la clave que lo respaldan. Un bullet puede llevar más de una clave, por ejemplo una para el curso y otra para la modalidad (BIOL 5341, `kb/A1/utexas.md:37`), y la fuente puede ser la de la tabla o la de la vía: una clave no se rechaza por no coincidir con la URL de la fila. La lectura en frío ya comprobó que las 103 entradas nuevas y las 175 de `bib/references.bib` no repiten claves ni URL, y que las 121 claves citadas resuelven; queda el cotejo del contenido.
   - Sección de cada vía: `Graduate` es para las vías que piden título previo. Donde la ficha solo dice el nivel y no si pide título (UF EDGE en `kb/A1/uf.md:12`, Johns Hopkins Bloomberg en `kb/A1/jhu.md:12`), la clasificación queda pendiente: se lista para el owner y no se decide.
   - Los cursos bajo `Candidates` siguen como borrador hasta la decisión D7.
   - Sin líneas de tabla (`^|`) ni bullets anidados.
   - Se lee entero al menos un lote contra sus fichas, para lo que un `grep` no ve: condiciones mal rotuladas, candidato o confirmado, omisiones. Codex compiló los lotes y por eso no los audita. Lo que no cierre se corrige a mano en el candidato o va a `PENDING.md`, y se le informa al owner.
2. Unión. Cada lote trae en su `_chapters/` solo bloques de pestaña (`### <Etiqueta>` y su contenido); son 117 archivos. Por cada nombre de fragmento se juntan los bloques de los nueve lotes entre `::: {.panel-tabset group="university"}` y `:::`. Los de `routes.open.md`, `routes.graduate.md` y `routes.degrees.md` se suman a los de Harvard y UCLA que ya están en `_chapters/`. En `_chapters/physio.courses.md` ya tienen pestaña Harvard, Johns Hopkins, Florida, UC San Diego, UCLA y Oregon State: los bloques de vía nuevos de esas universidades entran dentro de su pestaña, sin reescribir los cursos que ya están; las demás universidades suman su pestaña. Los `physio.syllabus.md` de los lotes (jhu, columbia, queens, case) no se integran en este paso, porque las otras secciones de `Physiology` no se tocan. Una pestaña por institución en cada fragmento: se comprueba archivo por archivo, no en el total. La etiqueta que el libro ya usa prevalece aunque pase de dos palabras (`UC San Diego`). Orden de las pestañas: alfabético por etiqueta, propuesta de la sesión anterior que el owner ve en el render.
3. Callers. Catorce nuevos, `_book/<archivo>.qmd`, con la forma de `_book/biochem.qmd`: `# <Título>`, `## Courses {#sec-<archivo>-courses}` con su include y, si hay fragmento, `## Syllabus {#sec-<archivo>-syllabus}`. Títulos y nombres de archivo: la lista "Capítulos de materia" de `a1.rules.md`. `Biochemistry` y `Physiology` ya tienen caller.
4. Bibliografía y listas, antes de tocar el master. A `bib/references.bib` se le agregan los `references.add.bib` de los nueve lotes. `dev/SoT/deep-research/PENDING.md` se reordena con un encabezado por universidad: debajo, sus líneas con la vía, el código, el título, la fuente y el motivo como los da cada lote, aunque los lotes usen formatos distintos, y, donde el curso está en un `FINDINGS.md` de 1.1, ese archivo y su línea; las seis líneas del primer lote, hoy bajo `# Biochemistry`, pasan a su universidad; las líneas sin vía comprobada (`a1.utexas/PENDING.md:1-3`) lo dicen; y un encabezado aparte lista las cuatro descripciones de `Physiology` que quedan diferidas. Los `UNASSIGNED.md` (siete registros, en jhu, columbia, queens y oregon) se reúnen en `dev/SoT/deep-research/UNASSIGNED.md` con el motivo y las citas que traen. Cinco no traen motivo propio: llevan el de la regla de etiquetas de `a1.rules.md` (línea 45) y la línea de su ficha, sin investigar equivalencias.
5. Master con partes, como dice la sección 2 y con la forma del master de `sha`. Un enlace de prueba entre dos capítulos. `index.qmd` ya describe el borrador y el orden; se comprueba después del render.
6. Render con `ngr render --manifest manifest.json --only book` y las comprobaciones de "Hecho es" del paso 1 (sección 4). Aunque el render termine bien, se mira el producto: los capítulos presentes, el índice lateral con sus partes, las pestañas y el destino real del enlace de prueba.
7. Costo. Los tokens de Codex están en `Effects` del estado: 81.813 del primer lote, 627.030 de los nueve lotes, 165.025 de la lectura en frío y 350.247 de la prueba del mensaje de arranque. El costo propio de la sesión se mide en su transcripción, el archivo `.jsonl` más reciente de `~/.claude/projects/-Users-averrik-Cloud-github-var-pipe2027/`; si la sesión no lo encuentra, dice que esa parte quedó sin medir.

**B. Listas que cierran el paso 1, para las decisiones del owner.**

- Las filas sin asignar: `dev/SoT/deep-research/UNASSIGNED.md`.
- Las materias de las dos familias que quedan sin eje, para D3, en `dev/SoT/deep-research/AXES.md`. La regla es del owner (2026-12-23, en el estado): un capítulo es un eje temático que reúne uno o más cursos muy relacionados ("no queremos un capitulo de Biologia ing y otro capitulo de microbiologia"), y la unidad del libro es la materia, entre 40 y 80, no cada título de curso. Se agrupan por materia común los bullets de `_chapters/bio.*.md` y `_chapters/cs.programs.md` (1.663). Las alternativas y los cupos de optativas sin materia (`_chapters/bio.engineering.md:28-30`, `_chapters/cs.programs.md:50-66`) se cuentan aparte y no se fuerzan a una materia. Por cada materia propuesta: en cuántos planes aparece y dos o tres bullets de ejemplo con archivo y línea. Las dudas se conservan para D3. Los planes no están cubiertos por igual (1.2): se cuenta por título y no por pestaña, y la cobertura parcial se marca. Es clasificación y no prosa: antes de hacerla se le dice al owner quién la hace y cuánto cuesta.
- La cola de vías del paso 2, en `dev/SoT/deep-research/QUEUE.md`. Se cruzan las 60 filas de las tablas `## Routes` de las fichas con las prioridades de `kb/A1/options.md`, cuyas filas agrupan vías (Arizona State y Washington traen dos cada una): se conservan las subopciones, y cada una de las 60 queda con su lugar en la cola o con el motivo por el que se excluye. Criterios del owner (pedido de origen, 2026-12-22, en el estado): viajar a rendir exámenes no es un impedimento, y que no se sepa el arancel no excluye una vía. El orden de la cola es el del paso 2 (sección 4), no el de las filas de `options.md`. Lo descartado con motivo (`kb/A1/out.md`) se separa de lo investigado sin verificación suficiente (1.1), por vía y no por universidad.

**C. Informe al owner y espera.** Qué entró por capítulo, qué quedó pendiente y por qué, las vías con clasificación pendiente, el costo medido y el libro renderizado entero. No se le pide aceptar secciones sueltas. Se espera su palabra.

**D. Después, con su palabra y en este orden.** `Physiology` a la forma común (D2 está respondida: sus secciones `Credit` y `Enrollment` se disuelven, las reglas de vía pasan a `Routes` y los datos de cada curso a `Courses`, sin perder ninguno). El primer lote medido del paso 2, ocho cursos de Harvard Extension, que necesita D4 para las copias. El resto de este plan.

### 7.4 Lo que espera la palabra del owner

- D1, D3, D4, D5 y D7 (sección 3).
- La sección de las vías cuya ficha no dice si piden título previo (UF EDGE, Johns Hopkins Bloomberg).
- Los títulos de las partes y el orden de las pestañas, que ve en el render.
- La cuarta parte, con su recorrido.
- Cada commit y cada push. Medical Informatics en los capítulos de carreras. Borrar `kb/A1/` y las carpetas de los hijos cerrados.

### 7.5 Lo que no viaja con el repositorio

- `evidence/` está fuera de Git y solo en esta máquina.
- Las conversaciones de las sesiones anteriores están solo en esta máquina (`~/.claude/projects/-Users-averrik-Cloud-github-var-pipe2027/`, cuatro archivos `.jsonl`). Lo que hace falta de ellas está en el estado y en la sección 1; no se leen.
- Los registros de las corridas de Codex estaban en un directorio temporal de la sesión anterior; sus cifras de tokens están en el estado.
- La auditoría de Codex del plan (`dev/SoT/deep-research/scale-audit/`) , la lectura en frío del relevo (`dev/SoT/deep-research/handoff-audit/`) y la prueba del mensaje de arranque (`dev/SoT/deep-research/prompt-test/`) están cerradas y no se repiten.

### 7.6 Mensaje de arranque

> Tomás el relevo de un trabajo en el repositorio `/Users/averrik/Cloud/github/var/pipe2027`, rama `dev`. No tenés la conversación ni la memoria de la sesión anterior. Abajo va el contexto que necesitás para no repetir trabajo; el detalle, con todas las rutas, está en `dev/SoT/deep-research/PLAN.md`, sección 1 (inventario) y sección 7 (relevo). Si la sección 1 de ese archivo no se titula "Inventario", tenés una copia vieja: pará y avisame.
>
> **Qué es.** Un libro HTML de NGR, en inglés, "Remote Study Plan": el mapa de los cursos universitarios a distancia con crédito con los que quiero sumar una base de ingeniería biomédica mientras curso Computer Science. Va a tener tres partes: `Programs` (qué pide cada carrera), `Routes` (cómo se entra a cursar en cada universidad) y `Subjects` (un capítulo por materia, con cursos, programa y bibliografía). Hoy tiene cinco capítulos y todavía no tiene partes.
>
> **Qué ya está investigado. No se investiga otra vez.**
>
> - Universidades y vías: `kb/A1/`. Veinticinco fichas `kb/A1/<universidad>.md` con 60 filas de vías y 171 filas de cursos por materia; la comparación en `kb/A1/options.md`; las vías descartadas con su motivo, MIT incluido, en `kb/A1/out.md`; el currículo de referencia en `kb/A1/core.md`.
> - El material crudo de esa investigación: los `FINDINGS.md` de `dev/SoT/deep-research/{mit,jhu,harvard,utexas,stanford,us-bme,us-bioinfo-biotech,us-life-sciences,non-us,bme-core}/`. Traen datos por curso que las fichas no tienen (URL de la fuente, horas, libros, temas) y universidades estudiadas que no llegaron a ficha. No se leen enteros: antes de dar un dato por faltante, buscá ahí el código del curso o el nombre de la universidad.
> - Planes de carrera: 48 planes ya están en el libro (`_chapters/bio.*.md` y `_chapters/cs.programs.md`), de 54 que hay en los datos crudos del commit `1c4ce1f`.
> - Fisiología: ocho cursos en el libro (`_chapters/physio.*.md`) y sus fichas en `dev/SoT/deep-research/physiology-credit/FINDINGS.md`.
> - Copias de páginas ya bajadas: `evidence/physiology-credit.zip` y `evidence/physiology-syllabus.zip`, fuera de Git. El índice del primero cubre también unas veinte páginas que citan las fichas.
> - Programas de referencia, catálogos y planes de MIT, Stanford y UNER: rama `main`, con un `INDEX.md` por universidad.
>
> **Qué está compilado y todavía no está en el libro.** Del volcado de las fichas ya entraron `Routes` de Harvard y UCLA y cinco cursos de `Biochemistry`. El resto lo compiló Codex en `dev/SoT/deep-research/a1.{jhu,harvard,utexas,stanford,columbia,queens,case,brandeis,oregon}/`: 117 fragmentos, 103 entradas de bibliografía, 88 cursos pendientes (más seis en `dev/SoT/deep-research/PENDING.md`) y 7 filas sin asignar. No está cotejado ni unido. Tu trabajo empieza ahí; no se compila otra vez.
>
> **Qué no existe todavía y no es tu tarea ahora.** El programa, las horas y los libros de la mayoría de los cursos, verificados para el libro; la comprobación de que cada curso se puede tomar hoy; los ejes de Computer Science; la bibliografía de cada curso. Son los pasos 2 a 6 del plan y esperan mi palabra.
>
> **Qué hacés.**
>
> 1. Leé entero `dev/SoT/deep-research/PLAN.md` y hacé, en su orden, la lectura obligatoria de 7.1 y las comprobaciones de 7.2. No describas, planees ni cambies nada que no hayas leído en esta sesión.
> 2. Decime en pocas líneas qué leíste, qué encontraste distinto de lo que dice el plan y cuánto esperás que cueste la tarea A. Pará y avisame solo si falta un insumo obligatorio (el estado, el plan, `a1.rules.md`, las fichas, los nueve lotes o el libro) o si el estado lista delegaciones en curso.
> 3. Hacé las tareas de 7.3 en su orden: A (cotejar y unir los nueve lotes, callers, bibliografía, master con partes, render), B (las listas para mis decisiones) y C (el informe con el costo medido). Después esperá mi palabra.
> 4. Las tareas A, B y C no usan la web: ni búsquedas, ni descargas, ni navegador. Su insumo está en el repositorio. Si te falta un dato, buscalo en las rutas del inventario; si no está, anotalo como faltante y seguí.
> 5. Si usás subagentes, nunca Fable: Codex con `codex exec`, o Claude Opus 5.6 con esfuerzo máximo. Antes de lanzarlos decime cuál, para qué y cuánto esperás que cueste.
> 6. No resuelvas por tu cuenta las decisiones abiertas de 7.4. No hagas commit ni push sin mi palabra.
> 7. Respondeme en español, breve, sin tablas con texto en las celdas.

## 8. Reglas del owner que vivían en la memoria de la sesión anterior

Son correcciones suyas, con sus palabras y su fecha. Lo marcado como lectura es interpretación de la sesión anterior, no palabra suya.

- **Para qué es el libro** (2026-12-22 a 2026-12-24). Lo va a usar varios años, mientras estudia Computer Science en UNCUYO, como base de conocimiento para consultar con oracle y como mapa para decidir qué estudiar antes que dónde. "la clave es estudiar localmetne computer science, y mientras tomo esa carrera, tomar cursos que aporten a una maestria/grado de ingenieria biomedica, biotecnologia, bioinformatica". "entender que estudiar, antes que donde. cuales son mas teconologicas, cuales mas informaticas, cuales mas medicas, cuales mas biologicas". Un "mapa interactivo que me permita ir seleccionando cursos, inscribiendome, tomando los cursos", el programa de cada curso y los cinco libros clave de cada curso en una colección de Zotero llamada BioPlan. Cada trabajo se juzga por si le deja elegir, inscribirse y comparar cursos a distancia con crédito. Su plan local de UNCUYO no se investiga: lo aporta él.
- **Solo cursos con crédito** (2026-12-24): "Coursera esta prohibido. se rquieren cursos concreditos para carreras de grado y posgrado o certificaciones oficoals, que luego permitan aspirar a un titulo. las unversidades ofrecen cursos a distancia en regimentes full o parcial. si incluiste coursera esta mal". Lectura: edX, los certificados HMX y OpenCourseWare caen en la misma prohibición como opción para cursar. No se amplía el alcance por una frase de un ejemplo: se pregunta.
- **Nada inferido** (2026-12-23): "esta prohibido inferirencia. cada curso, cada nota, cada parrafo debe tener una cita".
- **Contenido antes que revisión** (2026-12-24): "no puedo opinar. te falta el 90% de las cosas que te pedi", y antes "faltan los programas de cada curso. falta informacion de cada curso basica". No se le pide leer, aceptar o elegir sobre una página mientras le falte lo que pidió: se junta el contenido o se dice qué no se puede conseguir y por qué. Se le muestran páginas enteras.
- **Sin sobretrabajo, contextos chicos, costo dicho antes** (2026-12-23 a 2026-12-25): "como se que lo que estas armando no es un masivo overkill?"; "que es la aluciancion overkill que hiciste de fisiologia??? coo es posiblq que te tomo tantos tokens?"; "nohagas overkill". Antes de lanzar un subagente se le dice el costo esperado. Un agente, una unidad chica, con un encargo corto. Se mide la primera unidad antes de escalar. El producto se dimensiona a lo que pidió, no a lo que se puede juntar.
- **Quién ejecuta** (2026-12-25): está en la sección 5. Ningún subagente es Fable.
- **Títulos breves** (2026-12-24): "debes auditar los titulos del documento. tienen metadata. estas explciando ene l titulo el contenido. los titulos llevan otras estrucutras . otros tiempos verbles. son mas breves. mucha prosa en el titulo esta prohibido". Un título es una frase nominal breve que nombra su objeto, como en el libro `sha` (`/Users/averrik/Cloud/github/reports/sha/_book/`): sin metadata, sin explicar el contenido, sin verbos. El caller de `_book/` lleva el título del capítulo y los `##`; los fragmentos de `_chapters/` no llevan títulos.
- **Nombres cortos** (2026-12-22 a 2026-12-24): "porque usas metdata en los nombres ridiculos de folders? porque no A1 o bio?"; "A2? yo invente cualquier nombre para que dejes de alucinar y ahora lo tomas textual? ... acaso no tienes una politica de namming de sha?". Los nombres de carpetas, archivos y claves salen de la política de `/Users/averrik/Cloud/github/reports/README.md`, sección 4: una o dos palabras cortas que dicen qué es la cosa (`bio`, `cs`). `A1` fue un nombre arbitrario: no se extiende en serie. No se le pregunta lo que la política responde.
- **Sin tablas con texto** (2026-12-23): "no queremos tablas en donde las celdas tengan texto. preferimos bullets, o parrafos. las talas son para numeros o referencias con texto muy breve, pocas palabas o simples palabras y no mas de una o dos columnas si llevan texto. evitalas". Lectura: vale también para las respuestas en el chat. Bullets solo para listas reales y de un nivel.
- **Skills de código antes de cualquier guion o nombre** (2026-12-22): "no leiste code ni r no datatal.e inventas nombres idiotas". Antes de escribir un guion, también los temporales, o de proponer un nombre, se traen y se leen `code` y el skill del lenguaje. Si un cambio de texto exacto alcanza, se edita el archivo y no se escribe un guion.
- **Auditar "con codex"** quiere decir correr la CLI de Codex con el modelo de su configuración.
- **Datos personales:** ningún pedido a un servicio externo lleva su nombre, su correo ni datos del proyecto.

## 9. Relevo de la rama CS

Pedido por el owner el 2026-12-26 a la sesión `pipe`: "commit push y vamos cerrando esta sesion para retomar con otra sesion. deja un handoff par ael proximo agente. recuerda que hay otro agente en este repo". Esta sección y `dev/SoT/deep-research/STATE.md` son el relevo de la rama CS. Quien lo toma no tiene la conversación de la sesión anterior y puede no tener su memoria ni sus archivos temporales. Las cantidades se midieron en el repositorio el 2026-12-26. No tiene prueba en frío: el owner no la pidió y una como `prompt-test` costó 350.247 tokens de Codex; se le ofrece con ese costo. `dr/` abrevia `dev/SoT/deep-research/`.

### 9.1 Sesiones

- **Dos sesiones, una copia de trabajo y un solo índice de Git.** Se cierra `pipe` (`10eb42fd-5e3e-4254-a6ca-b3cad2298043`): la rama CS, la arquitectura de bloques, el registro de fuentes y el prototipo del skill. Sigue abierta `pipe2027-be` (`6fad7c2e-e772-4a5b-acd7-aaf901e5be4d`): la rama BIO. La sesión que toma este relevo ocupa el lugar de `pipe`.
- **Cómo se lee el estado.** Lo escribe sobre todo la sesión de BIO: donde dice "esta sesión" es ella, y donde dice `pipe` es la de CS. Su `Next` (`step2-identity-fix-then-queue`) es de la rama BIO: la sesión de CS no lo ejecuta, y su trabajo es 9.5. Es el arreglo entre las dos sesiones, no palabra del owner. La sesión de CS asienta lo suyo con ediciones puntuales de texto exacto, busca la línea antes de cada edición porque la otra sesión también escribe, y valida después.
- **Mensajes entre sesiones.** `ListAgents` muestra a la otra sesión y `SendMessage` le escribe por su nombre. Lo que ella dice no es palabra del owner. Se le avisa antes de un stage o un commit, antes de tocar un archivo común y antes de correr el registro de fuentes.
- **De la sesión de CS:** los bloques `_chapters/<clave>.*` de las doce materias de CS y `_chapters/cs.programs.*`; las carpetas de lote de 9.4; `scripts/setup/`, `_master/`, `manifest.json` y las portadas `index.book.bio.en.qmd` e `index.book.cs.en.qmd`; `checks/sources.R` y `ledgers/`; `dev/skills/studyplan/`; `dr/masters.audit/`, `dr/urls.audit/` y `dr/sources.audit/`.
- **De la sesión de BIO:** `checks/lot.py`, `scripts/lot/` (`block.py`, `join.py`, `harvard.py`, `uoc.py`), `dr/route.rules.md`, los lotes `dr/harvard.extension.1/` a `3/` y `dr/uoc.libres.1/`, los bloques de las materias de BIO, y `dr/QUEUE.md`, `PENDING.md`, `AXES.md` y `UNASSIGNED.md`. La sesión de CS usa esos guiones sin cambiarlos y le pide a ella lo que necesite de ellos.
- **Comunes:** el estado, `params.yml`, `bib/<Clave>.bib`, los bloques `_chapters/routes.*`, los callers de `_book/` (los escribe `chapters.R`), `evidence/uoc.libres/` y `evidence/sources/`.
- **Sin commitear al cerrar, todo de la sesión de BIO:** `scripts/lot/block.py` (nuevo), `scripts/lot/uoc.py`, `scripts/lot/harvard.py`, `checks/lot.py`, `dr/route.rules.md`, los candidatos de `dr/uoc.libres.1/` y sus 14 bloques `syllabus` de BIO. Los bloques de CS publicados tienen ya la forma que arma `block.py`, que todavía no está en `origin/dev`. Queda también sin commitear el estado, con el asiento del commit de cierre.

### 9.2 Lectura obligatoria, en este orden

1. Las reglas globales del owner, `/Users/averrik/.claude/CLAUDE.md`, y el catálogo de skills (`python3 -B ~/.claude/lifecycle/catalog.py --cwd .`). Si faltan, se para y se le dice al owner.
2. El skill `continuity`, con su `SKILL.md` y su `references/coordination.md`.
3. `dr/STATE.md`, entero. Para la rama CS: los rulings del 2026-12-26 dichos "a la sesión `pipe`", los bullets de Evidence "de `pipe`" (los seis catálogos de CS, la migración a bloques, las jerarquías, la auditoría de enlaces, la forma del bloque), "No repetir" y Effects.
4. De este plan, las secciones 5, 8 y 9. Las secciones 1 a 4, 6 y 7 son del 2026-12-25: 1.1, 1.3, 1.4 y 1.5 siguen valiendo como inventario de la pre-investigación, que es de BIO; 1.2, 2 y 7.3 describen el libro anterior a los bloques.
5. `dr/route.rules.md`, entero: las reglas de los lotes y la forma de los candidatos.
6. `dev/skills/studyplan/SKILL.md`, `PROCEDENCIA.md` y `PENDIENTE.md`: el método escrito, de dónde sale cada regla y lo que falta. Es un prototipo: no es un skill del catálogo ni un procedimiento aprobado.
7. El libro como está: `params.yml`, `scripts/setup/book.R`, `scripts/setup/chapters.R`, `_master/book.cs.en.qmd`, `manifest.json` y los bloques de una materia, por ejemplo `_chapters/theory.*`.
8. La política de nombres, `/Users/averrik/Cloud/github/reports/README.md`, sección 4.
9. Antes de cada acción, el skill que la gobierna, traído otra vez después de cada compactación: `code` con `references/cards.md` y el skill del lenguaje (`python`, `r`) antes de un guion, incluidos los temporales; `sot` antes de cambiar código que ya existe; `ngr` con `references/render.md` antes de renderizar; `git` antes de un stage; `writing` antes de prosa; `pdf2md` antes de leer un PDF; `maintenance` antes de un `DONE`.

No se lee, salvo que una tarea lo nombre: los `FINDINGS.md` de los hijos cerrados, `kb/A1/`, las carpetas de la pre-investigación, los datos crudos del commit `1c4ce1f` y las transcripciones.

### 9.3 Comprobaciones de arranque

- `git status -sb`, `git log --oneline -3` y `git rev-parse HEAD @{u}` en `dev`: el commit de arriba es posterior a `9c45453` y trae `dev/skills/studyplan/` y esta sección; `HEAD` y `origin/dev` coinciden, salvo que la otra sesión haya commiteado después. Lo que `git status` muestre modificado es lo de 9.1 más lo que la otra sesión haya hecho desde entonces: se le pregunta a ella, no se supone.
- El estado valida: `python3 -B ~/.claude/lifecycle/continuity.py --root . --state dev/SoT/deep-research/STATE.md`. `Delegations` dice `none`.
- `ListAgents`: si la otra sesión está, se le avisa que la rama CS cambió de sesión antes de escribir nada.
- El libro renderiza: `ngr render --manifest manifest.json --only book,cs` termina con exit 0 y "manifest complete"; `find html/book.en -name '*.html' | wc -l` da 34 y `find html/book.cs.en -name '*.html' | wc -l` da 18. `html/` está fuera de Git. Nadie miró el libro con estilos en un navegador.

### 9.4 Inventario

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
- Bibliografía de citas en `bib/<Clave>.bib`. Próxima clave libre: `Harvard2026dv`, `JHU2026cd`, `OSU2026cd`, `UCLA2026am`, `UIUC2026am`, `UOC2026af`.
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

### 9.5 Tareas

Ninguna está ordenada por el owner con esas palabras, salvo terminar la rama ("si tu trabajo no esta terminado bes terminarlo"). El orden es propuesta de la sesión que cierra. Las tres primeras no usan la web.

1. **Guiones de lote de CS a la forma nueva, sin web.** `harvard_blocks.py`, `oregon_blocks.py`, `ucla_blocks.py`, `illinois_blocks.py` y `jhu_blocks.py` componen todavía el bloque de programa anterior en una línea propia; pasan a `composeCourse` de `scripts/lot/block.py` y a `scripts/lot/`, con un nombre que no choque con `harvard.py`. Es cambio de código existente, con `sot`. Oráculo: cada guion, sobre las copias guardadas y sin ningún pedido, regenera candidatos iguales a los bloques del libro, salvo las 35 líneas de certificado de UCLA y los 8 requisitos de Oregon State que cambiaron de período a mano. `block.py` es de la otra sesión: se coordina con ella.
2. **Nota de los ejes para el owner, sin web.** Juntar del estado lo que cada catálogo deja fuera de los doce ejes, decirle qué se repite y proponerle los ejes que falten. La auditoría de Codex de la lista va con su costo dicho antes.
3. **Guion del registro, sin web.** Los ocho hallazgos de `dr/sources.audit/FINDINGS.md`, con `sot`.
4. **Más universidades por materia, con web.** `theory`, `architecture` y `os` tienen tres. Ninguna vía nueva de CS está elegida: antes de buscar universidades se miran `dr/QUEUE.md` y `kb/A1/`, pensados para BIO. Un catálogo por vez, con el costo dicho antes y por guion.
5. **Programas y libros, con navegador.** Los localizadores de Harvard de `dr/harvard.extension.cs.1/PENDING.md`, las páginas de la librería de Oregon State, y el PDF y el plan docente de cada asignatura de UOC. El owner habilitó leer con navegador los programas públicos (ruling del 2026-12-26, "lo habilito"); la otra sesión leyó UOC con Chrome headless y perfil descartable.
6. **Vigilancia de cursos.** El owner la pidió como skill que audite periódicamente los cambios y los cursos nuevos; falta diseñarla.
7. **GEO.** Espera lo que lista `dev/skills/studyplan/PENDIENTE.md` bajo "Aplicarlo a GEO".

### 9.6 Lo que espera la palabra del owner

- Los doce ejes, con sí condicional, y el reparto de cada curso por título (`courses.tsv` de cada lote; los dudosos están en el estado). Las familias de carreras de computación.
- Si entran los cursos fuera del alcance de `list.tsv`, las series vecinas de Johns Hopkins y las secciones de ECE de Illinois.
- Del prototipo: su nombre y su carpeta, si pasa a ser un skill del catálogo, y para GEO el alias, el título, si sus cuatro disciplinas son carreras o materias y con qué universidades empezar.
- Elecciones de la sesión que cierra, sin validar: la pausa de seis segundos del registro; las 35 líneas de certificado de UCLA fuera del libro; los 8 requisitos de Oregon State pasados al período de su curso; leer "illinois entra, tiene credito" como regla general; contar una sola universidad como trabajo sin terminar.
- El título del libro conjunto; D1, D3, D5 y D7; la sección de UF EDGE y de Johns Hopkins Bloomberg en `Routes`; quién ejecuta oracle; borrar `kb/A1/` y las carpetas de los hijos cerrados.
- Cada delegación, con su costo y su ejecutor dichos antes; cada commit y cada push; `main`.

### 9.7 Lo que no viaja con el repositorio

- `evidence/`: fuera de Git y solo en esta máquina.
- Los archivos temporales de la sesión que cierra, en `/private/tmp/claude-501/s/921306552286/scratchpad/`: un reinicio puede borrarlos y no hacen falta. Los cinco guiones de lote están copiados en sus carpetas y el piloto de bloques (`run/`) quedó superado por la migración.
- La memoria de la sesión, `~/.claude/projects/-Users-averrik-Cloud-github-var-pipe2027/memory/` (14 notas). Las reglas que guarda están en los rulings del estado y en la sección 8; las posteriores a esa sección: los enlaces llevan a la página del curso, del programa o de la lista de libros citada; sin partes de un solo capítulo ni capítulos de una sola sección; el owner no compacta a mano; los doce ejes con sí condicional; el criterio es el crédito y no la plataforma.
- La transcripción de la sesión que cierra, `~/.claude/projects/-Users-averrik-Cloud-github-var-pipe2027/10eb42fd-5e3e-4254-a6ca-b3cad2298043.jsonl`: no se lee.

### 9.8 Mensaje de arranque

> Tomás la rama CS de un trabajo en el repositorio `/Users/averrik/Cloud/github/var/pipe2027`, rama `dev`. No tenés la conversación de la sesión anterior. El relevo, con todas las rutas, es la sección 9 de `dev/SoT/deep-research/PLAN.md` más `dev/SoT/deep-research/STATE.md`. Si el plan no tiene una sección 9 titulada "Relevo de la rama CS", tenés una copia vieja: pará y avisame.
>
> **Qué es.** Libros HTML de NGR, en inglés, uno por rama: el mapa de los cursos universitarios a distancia con crédito que puedo tomar mientras curso Computer Science. Vos seguís el de Computer Science. Otra sesión, `pipe2027-be`, trabaja el de BIO en esta misma copia y con el mismo índice de Git.
>
> **Qué ya está hecho. No se hace otra vez.**
>
> - El libro de CS renderiza con doce materias (`programming`, `discrete`, `algorithms`, `theory`, `architecture`, `os`, `networks`, `databases`, `software`, `security`, `data`, `ai`) y seis catálogos: Oregon State, Harvard Extension, UCLA Extension, Illinois, UOC y Johns Hopkins. Cada materia tiene entre tres y seis universidades.
> - Cada catálogo es una carpeta `dev/SoT/deep-research/<lote>/` con su guion, su reparto (`courses.tsv`), el listado completo (`list.tsv`), lo que cada página no imprime (`PENDING.md`) y los cursos leídos que no entraron a ninguna materia (`courses.md`). Las páginas bajadas están en `evidence/`, fuera de Git. Ninguna página con copia se pide otra vez y ningún lote se compila otra vez.
> - El método está escrito en `dev/skills/studyplan/`, como prototipo.
>
> **Qué no existe.** El programa, la evaluación y el temario de casi todos los cursos; la bibliografía fuera de Oregon State y UCLA; la vigilancia de cursos; la rama GEO. El detalle está en 9.4.
>
> **Qué hacés.**
>
> 1. Hacé la lectura obligatoria de 9.2 en su orden y las comprobaciones de 9.3. No describas, planees ni cambies nada que no hayas leído en esta sesión.
> 2. El `Next` del estado es de la otra sesión: no lo ejecutes. En el estado, "esta sesión" es ella y `pipe` sos vos. Avisale que tomaste la rama CS antes de escribir, y antes de cada stage.
> 3. Decime en pocas líneas qué leíste, qué encontraste distinto de lo que dice el relevo y cuánto esperás que cueste la primera tarea de 9.5.
> 4. Seguí con las tareas de 9.5 en su orden, salvo que yo te diga otra cosa. Las tres primeras no usan la web: su insumo está en el repositorio y en `evidence/`. Si te falta un dato de un curso, buscalo primero en el `PENDING.md` y en las copias de su lote; si no está, anotalo y seguí.
> 5. Antes de cualquier pedido a la web, de cualquier subagente y de cualquier corrida de Codex, decime para qué, con qué ejecutor y cuánto esperás que cueste, y esperá mi palabra. Los subagentes de Claude son Opus 5.6 con esfuerzo máximo, nunca Fable.
> 6. No resuelvas por tu cuenta lo que lista 9.6. No hagas commit ni push sin mi palabra.
> 7. Respondeme en español, breve, sin tablas con texto en las celdas.
