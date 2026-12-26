# Reglas del paso 2: ficha, programa y libros, por vía

Estas reglas obligan a cada lote del paso 2 como su propio estado. Es investigación nueva sobre páginas públicas, con descargas. El hijo escribe candidatos en la carpeta de su lote y las copias de lo que leyó en la carpeta de la vía bajo `evidence/`; el coordinador integra los candidatos al libro, arma el zip de la vía y comprueba el render. El hijo no toca el libro.

## Reglas del owner

- 2026-12-24: "faltan los programas de cada curso. falta informacion de cada curso basica" y "sin los programas no podras definir la bibliografica lcave de caad curso (5 libros)". Lo que el lote busca por curso: sus datos de inscripción, su programa, sus horas y sus libros.
- 2026-12-23: "esta prohibido inferirencia. cada curso, cada nota, cada parrafo debe tener una cita". Un hecho es lo que una página imprime. Nada se deduce, se completa ni se traduce de memoria.
- 2026-12-24: "Coursera esta prohibido. se rquieren cursos concreditos para carreras de grado y posgrado o certificaciones oficoals". Solo cursos a distancia con crédito.
- 2026-12-23 y 2026-12-24: "no queremos tablas en donde las celdas tengan texto. preferimos bullets, o parrafos"; bullets solo para listas reales y de un solo nivel; títulos breves sin metadata; etiqueta de pestaña de una o dos palabras; el libro va en inglés.
- 2026-12-24, sobre leer con navegador las páginas públicas que se arman con JavaScript: "si, hazlo. estas autorizado. esta es una inestigacionacademica y no viola ninguna patente o licencia". Lectura del coordinador, sin confirmar: no alcanza a los hosts que rechazan la lectura automatizada.
- 2026-12-24: "que es la aluciancion overkill que hiciste de fisiologia??? coo es posiblq que te tomo tantos tokens?". Por eso el trabajo va por lotes y con tope de llamadas (abajo).
- 2026-12-22: "no leiste code ni r no datatal.e inventas nombres idiotas". Antes de escribir un archivo de guion se traen y se leen `code` (con `references/cards.md`) y el skill del lenguaje.
- Permanentes: ningún pedido externo lleva datos personales del owner (nombre, correo, proyecto); sin mutaciones de Git; el hijo no le pregunta al owner.

## Qué se lee

- Este archivo, el estado del lote y la ficha de la vía que el estado nombra, entera.
- En `_chapters/`, solo los bloques de la pestaña de la universidad del lote, con `grep` o `awk`. En `bib/references.bib`, solo con `grep`.
- No se leen `dev/SoT/deep-research/PLAN.md`, el estado del coordinador entero (el locator se valida con `grep` de la misión en ese archivo), otros capítulos, las carpetas de otros lotes ni los `FINDINGS.md`.

## Hosts

- Un intento por URL. Un rechazo no se rodea: respuesta 401 o 403, respuesta vacía a un cliente que se identifica como programa, página de CAPTCHA o pedido de login. No se cambia la identificación del cliente para pasar por navegador, no se usan proxies ni copias de terceros (archivos web, cachés de buscadores). Lo rechazado se anota en `PENDING.md` con su host.
- No se piden: `courses.dce.harvard.edu`, `ep.jhu.edu`, `apps.ep.jhu.edu`, `advanced.jhu.edu`, `publichealth.jhu.edu`, `nursing.jhu.edu`, `www.jhu.edu`, `online.stanford.edu`, `cgoe.stanford.edu`, `cvn.columbia.edu`, `www.engineering.columbia.edu`, `queensu.ca`, las páginas de la Open University. Ya rechazaron la descarga y esperan la palabra del owner.
- Páginas públicas armadas con JavaScript (`harvard.simplesyllabus.com`, `learning-asu.simplesyllabus.com`, `apps.uoc.edu/PlaDocent`, `classes.usc.edu`): si el hijo tiene una herramienta de navegador, se leen con ella, varias páginas por llamada. Si no la tiene: un intento de la página con `curl` y, si el HTML llega sin el texto, un intento de la dirección pública de datos que el propio código de la página pide, sin login ni clave. Si eso pide login o rechaza, se anota y se sigue.
- Los pedidos salen con `curl` y su identificación de fábrica, sin cookies, cuentas ni formularios. Dos segundos de pausa entre pedidos al mismo host. Otra sesión puede estar leyendo el mismo host: una demora no es un rechazo.
- La búsqueda web, si el hijo la tiene, sirve solo para ubicar una URL oficial; las consultas llevan el nombre de la universidad y del curso y nada más.

## Método

- **Copias.** Carpeta de la vía: `evidence/<vía>/`, fuera de Git, compartida por todos los lotes de la vía. `raw/` guarda cada respuesta como llegó; `text/` su texto plano (`pandoc -f html -t plain --wrap=none`, o `jq` si es JSON); `index.tsv` una línea por pedido, con tabuladores: fecha UTC, URL pedida, estado HTTP, URL final, archivo, bytes, SHA-256. Antes de pedir una URL se busca en `index.tsv`: lo que ya está no se baja otra vez.
- **Por lotes.** Se arma la lista de URL del lote en `urls.tsv` (curso, clase de página, URL) y se bajan todas en una sola llamada, con su conversión a texto. Después se consulta con `grep -n` y se leen solo los pasajes que hacen falta: ninguna página se vuelca entera al contexto. Los enlaces que aparecen (programa, librería) van en una segunda tanda. Tres tandas como máximo.
- **Tope.** 70 llamadas a herramientas para todo el lote. Al llegar, el lote cierra con lo que tiene y dice qué faltó.
- **Sin archivos de guion.** Las descargas y conversiones van como comandos de shell. Si hace falta un archivo de guion, antes se traen y se leen `code` con `references/cards.md` y el skill del lenguaje.

## Qué se verifica por curso

Solo lo que la fuente imprime, y cada dato con el período del que habla: modalidad; período y sección de la oferta vigente; página oficial del curso; requisitos previos; exámenes y laboratorios; créditos y nivel; duración; horas de clase y carga total cuando están impresas, distinguiendo clase, laboratorio y trabajo propio; destino del crédito cuando la página del curso lo imprime. Las condiciones de la vía (admisión, cursar desde el exterior, idioma, fechas de inscripción) son de la vía y no se repiten por curso.

Dónde se busca el programa, en este orden: el enlace del registro del curso; el sitio de programas de la unidad; el sitio del departamento que dicta el curso; la librería de la universidad para los libros. Un programa de un período pasado se dice como tal. Si el programa completo no es público, el curso va a `PENDING.md` con ese motivo y con la frase de la fuente que lo dice.

Cada dato se lee en el pasaje que respalda ese curso, esa vía, ese período y esa condición. Una página de un título puede mostrar la sección de otra escuela o de otro período: el dato se toma de la fila o del bloque de la sección que corresponde, no del encabezado de la página.

## Forma de los candidatos

Dentro de la carpeta del lote, con las mismas reglas de bloque del volcado: cada archivo trae solo el bloque de pestaña de la universidad, con `### <Etiqueta>` (la etiqueta exacta que la universidad ya tiene en `_chapters/`) y su contenido; sin la apertura `::: {.panel-tabset group="university"}` ni el cierre `:::`; sin títulos de sección, sin tablas y sin bullets anidados. Todo bullet termina en su clave. Las ausencias no se imprimen, salvo cuando la fuente misma las imprime. Un archivo sin contenido no se crea.

- `_chapters/<archivo>.courses.md`. Bajo el nombre de la vía en negrita, un bullet por curso del lote que ya está en ese capítulo; reemplaza al bullet del mismo código. Forma: `- <código> <título>, <créditos>, <nivel>, <modalidad>, <período> [@Clave]`, cada elemento como lo imprime la fuente; si salen de páginas distintas, `[@Clave1; @Clave2]`. Si la oferta vigente tiene más de una sección a distancia, el bullet las nombra por período. Un curso que la fuente muestra solo presencial o sin crédito no se publica: va a `PENDING.md`.
- `_chapters/<archivo>.syllabus.md`. Por curso, una línea de rótulo `**<código> <título>**` y debajo bullets de un nivel, uno por dato, con la forma `- <Clase> (<período>): "<texto de la fuente, textual>" [@Clave]`. Clases, en este orden y solo las que la fuente imprime: `Description`, `Prerequisites`, `Meetings`, `Sections and laboratories`, `Objectives`, `Examinations`, `Grading`, `Workload`, `Syllabus access` (la frase con que la fuente dice que el programa completo es solo para inscriptos). Los temas y el calendario van después, un bullet por línea del programa, con la unidad que el programa usa: `- Week 3 (<período>): "<texto>" [@Clave]`, o `- Topic (<período>): "<texto>" [@Clave]` si no numera. El bullet de descripción que el volcado dejó para el curso se conserva dentro del bloque si la fuente nueva no imprime ese texto, con la clase `Description (catalogue record read 2026-12-22)`.
- `_chapters/<archivo>.bibliography.md`. Por curso, la línea de rótulo y un bullet por libro que imprime el programa o la librería: `- <Required, Recommended o Listed, como lo diga la fuente> (<período>): "<línea de la fuente, textual: autor, título, edición, editorial, ISBN>" [@Clave]`.
- `_chapters/routes.<sección>.md`, solo si las páginas del lote imprimen una condición de la vía que la pestaña todavía no tiene (por ejemplo las fechas de inscripción de un período): bajo el nombre de la vía, `- <condición en pocas palabras, con su período>: "<cita textual>" [@Clave]`.
- `references.add.bib`, con esta forma exacta y una entrada por URL:

```
@online{Harvard2026d,
  author  = {{Harvard University}},
  title   = {{Clinical Anatomy and Physiology I - Harvard Division of Continuing Education Course Browser}},
  url     = {https://coursebrowser.dce.harvard.edu/course/clinical-anatomy-and-physiology-i/},
  urldate = {2026-12-24}
}
```

  La clave es `<Universidad><año><letra>`. Antes de crear una entrada se busca su URL en `bib/references.bib` con `grep`: si está, se usa esa clave. Si no, la letra sigue a la última de ese prefijo en `bib/references.bib` (`grep -o '^@online{[A-Za-z]*2026[a-z]*' bib/references.bib`); después de `z` siguen `aa`, `ab`. `title` es el título de la página como llegó; `urldate` la fecha de la descarga.
- `PENDING.md`: una línea por curso y por dato que falta, `- <código> <título> — <qué falta> — <motivo> — <URL o archivo de la copia>`. Motivos: `not printed in the pages read`, `registered students only`, `host refused (<host>)`, `JavaScript page not read`, `not offered in <período>`.
- `urls.tsv`.

Los nombres de materia y archivo de los capítulos: Biology (`biology`), Biochemistry (`biochem`), Genetics (`genetics`), Organic Chemistry (`orgchem`), Anatomy (`anatomy`), Physiology (`physio`), Histology and Pathology (`histopath`), Biostatistics (`biostat`), Biomechanics (`biomech`), Biomaterials (`biomat`), Instrumentation (`instrum`), Signals and Imaging (`signals`), Transport (`transport`), Bioinformatics (`bioinf`), Systems Biology (`sysbio`), Biotechnology (`biotech`). Cada curso va al capítulo donde ya está.

## Límites

Sin mutaciones de Git. El hijo escribe solo en la carpeta de su lote y en `evidence/<vía>/`. Si el harness le rechaza escribir un archivo candidato, devuelve su contenido en el mensaje final, cada archivo entre una línea `=== <ruta> ===` y una línea `=== end ===`, y el coordinador lo escribe sin cambios. Cierra cada duda con la lectura más estrecha y la lista al final de su mensaje.

## Comprobación y producto

Antes de cerrar: cada cita textual se encuentra con `grep -F` en su copia de `text/` (el texto citado es una sola línea de la copia o un tramo de ella); cada clave citada tiene una sola entrada entre `bib/references.bib` y `references.add.bib`; ningún archivo candidato tiene líneas de tabla ni bullets anidados; todo bullet termina en su clave.

El estado del lote queda con el recuento y, después de traer y leer `maintenance`, con `Status` `DONE`. El mensaje final, en español y breve, da por curso: qué se verificó y con qué período, qué clases de programa se recuperaron, cuántos libros; y además los archivos escritos, lo pendiente con su motivo, los hosts que rechazaron, las dudas y la cantidad de llamadas a herramientas.
