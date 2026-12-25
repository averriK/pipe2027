# Plan a escala del libro

Pedido por el owner el 2026-12-25: "prepara el plan detalado. audita el plan con codex. deja le plan listo para ejecutar y un handoff por si se terminan los cereditos y debeo implementarlo con otro agente fable". Responde a su mensaje del 2026-12-24: "te faltan cientos de materias, decenas de universidades y programas,. tienes un plan?".

Reemplaza el orden de trabajo del plan del 2026-12-24 (queda en Git, commit `006ecd9`). No cambia el objetivo ni las reglas del owner, que están en `dev/SoT/deep-research/STATE.md`. Auditado con Codex el 2026-12-25: el dictamen está en `dev/SoT/deep-research/scale-audit/FINDINGS.md` y sus 14 hallazgos están aplicados acá. Las decisiones de la sección 3 esperan la palabra del owner. El plan no se ejecuta sin su orden.

## 1. Qué hay y qué falta

Lo que el owner pidió por materia: "que universidades ofrecen esos cursos, que cursos ofrece cada una, cuantas horas, que programa tienen esos cursos, y que bibliografia". Antes que eso, los programas de las carreras, "entender que estudiar, antes que donde". Y un mapa para "ir seleccionando cursos, inscribiendome, tomando los cursos".

| Material | Cantidad |
|:--|--:|
| Capítulos de materia en el libro | 1 |
| Cursos a distancia en el libro | 8 |
| Universidades con ficha en `kb/A1/` | 25 |
| Vías de inscripción en esas fichas | 60 |
| Filas materia-universidad con curso en `kb/A1/` | 171 |
| Descripciones de catálogo citadas en `kb/A1/` | 17 |
| Materias de la lista base | 19 |
| Planes de carrera en el libro, sin commitear | 48 |
| Programas de referencia en `main` | 54 |

- El libro tiene tres capítulos: `Bio Programs` y `CS Programs` (48 planes, listas de materias con cita) y `Physiology` (8 cursos de 6 universidades).
- `kb/A1/` nombra cursos de 25 universidades para las 19 materias, con código, título y créditos, y las reglas de cada vía con cita textual. Nada de eso está en los capítulos de materia.
- Un curso nombrado en `kb/A1/` no es todavía una opción que se pueda tomar. Las fichas traen cursos solo presenciales (Harvard BIOS E-207), cursos cuya entrega a distancia en cada período no se verificó (Columbia), secciones cerradas a externos (Illinois), materias cuya inscripción suelta no se leyó (UOC) y filas sin página propia del curso (UCLA, Berkeley, Penn).
- Programas: en Fisiología, leído el 2026-12-24, hay temas semana por semana en 1 curso de 10 (Florida GMS 6474), objetivos y fechas en 1 (GMS 6440), la parte pública en 3 (Harvard), nada en 3 (UCLA, UC San Diego, Oregon State) y 2 publicados por Johns Hopkins sin abrir (decisión D1).
- Los 54 programas de referencia son 24 de MIT OpenCourseWare, 12 de Stanford y 18 de Bioingeniería de UNER. Son desparejos: algunos son páginas parciales y los de UNER son de 2016 a 2019.
- El método anterior hizo ocho cursos de Fisiología en un solo contexto y sumó 39,9 millones de tokens. Este plan cambia la unidad de trabajo y mide antes de proyectar.

## 2. Forma del libro

Orden de capítulos en `_master/book.en.qmd`: `index.qmd`, `Bio Programs`, `CS Programs`, `Routes`, los capítulos de materia, `References`.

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
- **D2. Estructura.** Las reglas de cada vía una sola vez en `Routes` y las mismas secciones en todos los capítulos de materia. `Physiology` pasa a esa forma: sus secciones `Credit` y `Enrollment` se disuelven sin perder ningún dato propio de un curso ni sus condiciones, que pasan a `Courses`.
- **D3. Lista de capítulos,** después de ver las materias de las dos familias que quedan sin eje.
- **D4. Copias de las fuentes.** Un zip por unidad en `evidence/`, fuera de Git, como eligió para Fisiología; el estado cita ruta y SHA-256.
- **D5. Programas que solo se dan a inscriptos.** Armar la lista por universidad es parte del trabajo. Pedirlos lo decide el owner; el agente no envía mensajes ni usa sus datos.
- **D6. Recopilación y redacción.** El skill `writing` pide contrato, espécimen aceptado y auditoría antes de integrar prosa, y el candidato de `Credit` no fue aceptado. La propuesta: la recopilación entra a los fragmentos como datos (bullets de un hecho con su cita, temas y libros transcritos), el libro se renderiza identificado como borrador en su portada, y la redacción con el procedimiento de `writing` se hace por capítulo cuando su contenido esté completo. Si el owner no autoriza ese modo, la recopilación no entra al libro hasta pasar por el procedimiento editorial.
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
- **Hecho es:** `ngr render --manifest manifest.json --only book` termina con "manifest complete"; ninguna cita sin resolver en `html/book.en/`; ninguna línea de tabla (`^|`) ni bullet anidado en los fragmentos nuevos; cada curso de las 25 fichas, con o sin código, en tablas o en párrafos, está en un fragmento o en `PENDING.md`; cada clave citada existe en `bib/references.bib`.
- **Primer lote medido:** `Routes` de Harvard y de UCLA, y las diez filas de Bioquímica. Se dice el costo esperado antes de empezar, se mide al terminar y se espera la palabra del owner.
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

## 7. Handoff

- El handoff es `dev/SoT/deep-research/STATE.md`: trae las reglas del owner con sus palabras, lo que no se repite y el `Next`.
- Este plan, el estado, la auditoría y los capítulos de carreras entran a Git con el commit del 2026-12-25 en la rama `dev`, hecho con la palabra del owner. Las copias de `evidence/` quedan fuera de Git y solo en esta máquina: un agente que arranque en otra copia del repositorio no las recibe, y las páginas de Fisiología se bajan otra vez.
- La auditoría de Codex está cerrada y no se repite.

Mensaje de arranque:

> Leé `dev/SoT/deep-research/STATE.md` y `dev/SoT/deep-research/PLAN.md` de este repositorio. Ejecutá el paso que indica el `Next` del estado, empezando por su primer lote medido. Las decisiones D1 a D7 del plan siguen abiertas salvo las que el estado registre como respondidas: no las resuelvas por tu cuenta. Decime el costo esperado antes de empezar y el costo medido al terminar ese lote, y esperá mi palabra para seguir. No hagas commit ni push sin mi palabra.
