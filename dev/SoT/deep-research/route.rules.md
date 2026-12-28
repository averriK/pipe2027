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
- En `_chapters/`, solo los bloques de la universidad del lote (`_chapters/*.<Clave>.md`; la clave es la de `params.yml` y es el prefijo de sus claves de cita). En `bib/<Clave>.bib`, solo con `grep`.
- No se leen `dev/SoT/deep-research/PLAN.md`, el estado del coordinador entero (el locator se valida con `grep` de la misión en ese archivo), otros capítulos, las carpetas de otros lotes ni los `FINDINGS.md`.

## Hosts

- Un intento por URL. Un rechazo no se rodea: respuesta 401 o 403, respuesta vacía a un cliente que se identifica como programa, página de CAPTCHA o pedido de login. No se cambia la identificación del cliente para pasar por navegador, no se usan proxies ni copias de terceros (archivos web, cachés de buscadores). Lo rechazado se anota en `PENDING.md` con su host.
- No se piden: `courses.dce.harvard.edu`, `ep.jhu.edu`, `apps.ep.jhu.edu`, `advanced.jhu.edu`, `publichealth.jhu.edu`, `nursing.jhu.edu`, `www.jhu.edu`, `online.stanford.edu`, `cgoe.stanford.edu`, `cvn.columbia.edu`, `www.engineering.columbia.edu`, `queensu.ca`, las páginas de la Open University, `www.brandeis.edu` (403) y `catalog.uth.edu` (202 sin contenido). Ya rechazaron la descarga y esperan la palabra del owner. La lista que usa el registro de fuentes es `ledgers/hosts.csv`.
- Páginas públicas armadas con JavaScript (`harvard.simplesyllabus.com`, `learning-asu.simplesyllabus.com`, `apps.uoc.edu/PlaDocent`, `classes.usc.edu`, `bulletin.stanford.edu/courses/`): si quien hace el lote tiene una herramienta de navegador, se leen con ella, varias páginas por llamada. Si no la tiene: un intento de la página con `curl` y, si el HTML llega sin el texto, un intento de la dirección pública de datos que el propio código de la página pide, sin login ni clave. Si eso pide login o rechaza, se anota y se sigue. Ya probado, no se repite sin navegador: `harvard.simplesyllabus.com` entrega a `curl` el mismo HTML sin texto para todo programa y su dirección `/api/syllabus/...` respondió 500.
- Los pedidos salen con `curl` y su identificación de fábrica, sin cookies, cuentas ni formularios. Dos segundos de pausa entre pedidos al mismo host. Otra sesión puede estar leyendo el mismo host: una demora no es un rechazo.
- La búsqueda web, si el hijo la tiene, sirve solo para ubicar una URL oficial; las consultas llevan el nombre de la universidad y del curso y nada más.

## Método

- **Copias.** Carpeta de la vía: `evidence/<vía>/`, fuera de Git, compartida por todos los lotes de la vía. `raw/` guarda cada respuesta como llegó; `text/` su texto plano (`pandoc --sandbox -f html -t plain --wrap=none`, o `jq` si es JSON; sin `--sandbox` pandoc pide por su cuenta los iframes de la página a otros hosts); `index.tsv` una línea por pedido, con tabuladores: fecha UTC, URL pedida, estado HTTP, URL final, archivo, bytes, SHA-256. Antes de pedir una URL se busca en `index.tsv`: lo que ya está no se baja otra vez.
- **La página tiene que ser la del curso.** Después de cada pedido se compara la URL final con la pedida: si difiere, el sitio redirigió a otra página y esa copia no se cita (caso visto: `asignatura-senales-sistemas` de UOC responde 200 con la portada de formación continua). Antes de aceptar una URL para un curso, su copia tiene que nombrar el código o el título de ese curso; una página de carrera, de catálogo o de preguntas frecuentes no es la página del curso.
- **Negrita y cursiva.** `pandoc -t plain` escribe la negrita en mayúsculas y la cursiva entre guiones bajos: antes de convertir se quitan las etiquetas `strong`, `b`, `em` e `i`, para que una cita tomada del texto sea la de la página.
- **Por lotes.** Se arma la lista de URL del lote en `urls.tsv` (curso, clase de página, URL) y se bajan todas en una sola llamada, con su conversión a texto. Después se consulta con `grep -n` y se leen solo los pasajes que hacen falta: ninguna página se vuelca entera al contexto. Los enlaces que aparecen (programa, librería) van en una segunda tanda. Tres tandas como máximo.
- **Tope.** 70 llamadas a herramientas para todo el lote de un subagente. Al llegar, el lote cierra con lo que tiene y dice qué faltó.
- **Por guion, cuando la plantilla es fija.** El primer lote de Harvard Extension, hecho por un subagente, costó 5,94 millones de tokens para ocho cursos; los trece siguientes salieron de un guion en 29 pedidos. Por eso una vía cuyas páginas de curso tienen una plantilla fija se hace sin subagente: un pedido de sonda a la página de un curso; un guion de descarga y extracción con el modelo de `scripts/lot/harvard.py` (un intento por URL, pausa, copia cruda, línea en `index.tsv`, texto con `pandoc --sandbox`, candidatos en la forma de abajo); después `scripts/check/lot.py` y `scripts/lot/join.py`. El guion solo copia lo que la página imprime en un lugar fijo; lo que no está, va a `PENDING.md`. Antes de escribir o cambiar un archivo de guion se traen y se leen `code` con `references/cards.md`, el skill del lenguaje y, si cambia código que ya existe, `sot`.
- **Sin archivos de guion en un lote de subagente.** Las descargas y conversiones van como comandos de shell.

## Qué se verifica por curso

Solo lo que la fuente imprime, y cada dato con el período del que habla: modalidad; período y sección de la oferta vigente; página oficial del curso; requisitos previos; exámenes y laboratorios; créditos y nivel; duración; horas de clase y carga total cuando están impresas, distinguiendo clase, laboratorio y trabajo propio; destino del crédito cuando la página del curso lo imprime. Las condiciones de la vía (admisión, cursar desde el exterior, idioma, fechas de inscripción) son de la vía y no se repiten por curso.

Dónde se busca el programa, en este orden: el enlace del registro del curso; el sitio de programas de la unidad; el sitio del departamento que dicta el curso; la librería de la universidad para los libros. Un programa de un período pasado se dice como tal. Si el programa completo no es público, el curso va a `PENDING.md` con ese motivo y con la frase de la fuente que lo dice.

Cada dato se lee en el pasaje que respalda ese curso, esa vía, ese período y esa condición. Una página de un título puede mostrar la sección de otra escuela o de otro período: el dato se toma de la fila o del bloque de la sección que corresponde, no del encabezado de la página.

## Forma de los candidatos

Dentro de la carpeta del lote, cada candidato lleva el nombre de su bloque en el libro: `_chapters/<capítulo>.<sección>.<Clave>.md`, con la clave de la universidad en `params.yml`. Trae solo lo que esa universidad aporta a esa sección: sin línea de etiqueta, sin títulos, sin líneas `:::`, sin tablas y sin bullets anidados; las pestañas y los títulos los arma el render desde `params.yml`. Todo bullet y todo párrafo con una cita textual termina en su clave. Las ausencias no se imprimen, salvo cuando la fuente misma las imprime. Un archivo sin contenido no se crea. Los lotes `harvard.extension.1` a `harvard.extension.3` están en la forma anterior (un archivo `<capítulo>.<sección>.md` que empieza con `### Harvard`): son registro de lo hecho y no se rehacen.

- `_chapters/<capítulo>.courses.<Clave>.md`. Bajo el nombre de la vía en negrita, un bullet por curso del lote que ya está en ese capítulo; reemplaza al bullet del mismo código. Forma: `- <código> <título>, <créditos>, <nivel>, <modalidad>, <período> [@Clave]`, cada elemento como lo imprime la fuente; si salen de páginas distintas, `[@Clave1; @Clave2]`. Si la oferta vigente tiene más de una sección a distancia, el bullet las nombra por período. Un curso que la fuente muestra solo presencial o sin crédito no se publica: va a `PENDING.md`.
- `_chapters/<capítulo>.syllabus.<Clave>.md`. Por curso, una línea de rótulo `**<código> <título>**` y debajo sus datos sin rótulo ni período. Regla del owner del 2026-12-26: "los tituos no deben incluir metadata"; un rótulo con el período al comienzo de cada bullet lo era, y la forma que sigue es la que aprobó ese día ("aplica las formasa"). Cada dato suelto es un párrafo: el texto de la fuente, textual y entre comillas, y su clave, `"<texto>" [@Clave]`. Van en este orden y solo los que la fuente imprime: descripción, requisitos previos, reuniones, secciones y laboratorios, destino del crédito (el programa o certificado al que la página dice que el curso pertenece o aporta, y lo que se obtiene al aprobarlo), carga de trabajo y la frase con que la fuente dice que el programa completo es solo para inscriptos. Los datos que son una lista van después, cada clase bajo una línea con una sola palabra y un ítem por línea de la fuente, `- "<texto>" [@Clave]`: `Objectives`, `Examinations`, `Grading` y `Topics` (los temas y el calendario; la unidad que el programa usa, como la semana, queda dentro del texto citado). El período no va en el bloque: está una vez, en el bullet del curso en `Courses`. Solo cuando un curso tiene datos de más de un período, cada grupo lleva antes una línea con ese período y nada más. El bloque lo arma `composeCourse` de `scripts/lot/block.py`, que es el dueño de esta forma; un guion de lote le pasa los datos como clase, período y texto con su cita. El bullet de descripción que el volcado dejó para el curso se conserva dentro del bloque si la fuente nueva no imprime ese texto, como un párrafo más con su clave.
- `_chapters/<capítulo>.bibliography.<Clave>.md`. Por curso, la línea de rótulo y, por cada clase que la fuente distingue, una línea con una sola palabra (`Required`, `Recommended` o `Listed`, como lo diga la fuente) y debajo la lista, un ítem por libro que imprime el programa o la librería: `- "<línea de la fuente, textual: autor, título, edición, editorial, ISBN>" [@Clave]`. Sin período, como en `syllabus`.
- `_chapters/routes.<sección>.<Clave>.md`, solo si las páginas del lote imprimen una condición de la vía que la pestaña todavía no tiene (por ejemplo las fechas de inscripción de un período): bajo el nombre de la vía, `- <condición en pocas palabras, con su período>: "<cita textual>" [@Clave]`.
- `references.add.bib`, con esta forma exacta y una entrada por URL:

```
@online{Harvard2026d,
  author  = {{Harvard University}},
  title   = {{Clinical Anatomy and Physiology I - Harvard Division of Continuing Education Course Browser}},
  url     = {https://coursebrowser.dce.harvard.edu/course/clinical-anatomy-and-physiology-i/},
  urldate = {2026-12-24}
}
```

  La clave es `<Clave de la universidad><año><letra>`. Antes de crear una entrada se busca su URL en `bib/<Clave>.bib` con `grep`: si está, se usa esa clave. Si no, la letra sigue a la última de ese archivo (`grep -o '^@online{[A-Za-z]*2026[a-z]*' bib/<Clave>.bib`); después de `z` siguen `aa`, `ab`, y después de `az`, `ba`. Otra sesión puede estar sumando claves de la misma universidad: se le avisa antes de armar el lote. `title` es el título de la página como llegó; `urldate` la fecha de la descarga.
- `PENDING.md`: una línea por curso y por dato que falta, `- <código> <título> — <qué falta> — <motivo> — <URL o archivo de la copia>`. Motivos: `not printed in the pages read`, `registered students only`, `host refused (<host>)`, `JavaScript page not read`, `not offered in <período>`.
- `urls.tsv`.

Los nombres de materia y archivo de los capítulos: Biology (`biology`), Biochemistry (`biochem`), Genetics (`genetics`), Organic Chemistry (`orgchem`), Anatomy (`anatomy`), Physiology (`physio`), Histology and Pathology (`histopath`), Biostatistics (`biostat`), Biomechanics (`biomech`), Biomaterials (`biomat`), Instrumentation (`instrum`), Signals and Imaging (`signals`), Transport (`transport`), Bioinformatics (`bioinf`), Systems Biology (`sysbio`), Biotechnology (`biotech`). Cada curso va al capítulo donde ya está.

## Límites

Sin mutaciones de Git. El hijo escribe solo en la carpeta de su lote y en `evidence/<vía>/`. Si el harness le rechaza escribir un archivo candidato, devuelve su contenido en el mensaje final, cada archivo entre una línea `=== <ruta> ===` y una línea `=== end ===`, y el coordinador lo escribe sin cambios. Cierra cada duda con la lectura más estrecha y la lista al final de su mensaje.

## Comprobación y producto

Antes de cerrar: cada cita textual se encuentra con `grep -F` en su copia de `text/` (el texto citado es una sola línea de la copia o un tramo de ella); cada clave citada tiene una sola entrada entre `bib/<Clave>.bib` y `references.add.bib`; ningún archivo candidato tiene títulos, líneas `:::`, líneas de tabla ni bullets anidados; todo bullet termina en su clave.

El coordinador lo comprueba y lo une desde la raíz del repositorio, con las rutas del lote y de las copias relativas a ella:

```
python3 -I -B scripts/check/lot.py . dev/SoT/deep-research/<lote> evidence/<vía>
python3 -I -B scripts/lot/join.py . dev/SoT/deep-research/<lote>
```

Todo guion que lee páginas bajadas corre con `-I`: son datos que no se controlan, y sin `-I` el intérprete carga código de la carpeta desde la que se lo llama. Los guiones de `scripts/lot/` suman su propia carpeta a la ruta de importación para usar `block.py`.

`scripts/check/lot.py` lee `bib/<Clave>.bib` de cada clave que el lote cita y `references.add.bib`, y marca: `FORM` (título, `:::`, tabla o bullet anidado), `NO-KEY`, una clave con otra cantidad de definiciones que una, `NO-COPY` (la URL de la clave no está en `index.tsv`), una frase entre comillas que no está en la copia de cada clave de su línea y un elemento de un bullet de curso que no está en ninguna. `scripts/lot/join.py` copia como bloque el candidato que todavía no tiene uno; si lo tiene, en `courses` reemplaza el bullet del mismo curso bajo la misma vía o lo suma a esa vía (una vía nueva va primera en el bloque), y se detiene si ese curso está bajo los `Candidates` de esa vía, para decidirlo a mano; en `syllabus` y `bibliography` reemplaza lo que el bloque tiene de los mismos cursos. Un curso se identifica por su código, que termina en la última de sus cuatro primeras palabras que lleva un dígito (`BIOS E-65c`, `PHYSCI XL 3`, `81.679`), o por su título entero si no tiene código; suma cada entrada a `bib/<Clave>.bib` y se niega si una clave o una URL ya está ahí; los candidatos de otra sección quedan para unir a mano. Después de un bloque nuevo se corre `Rscript scripts/setup/chapters.R` desde la raíz, y antes, si la sección o la universidad no está en `params.yml`, se agrega su entrada: un bloque fuera del registro detiene el render con su nombre. Se avisa a la otra sesión antes de tocar `_chapters/` y `bib/`.

El estado del lote queda con el recuento y, después de traer y leer `maintenance`, con `Status` `DONE`. El mensaje final, en español y breve, da por curso: qué se verificó y con qué período, qué clases de programa se recuperaron, cuántos libros; y además los archivos escritos, lo pendiente con su motivo, los hosts que rechazaron, las dudas y la cantidad de llamadas a herramientas.

## Reglas de forma del 2026-12-27

Las comunicó la sesión que lleva la estructura de los libros (`pipe2027-23`, por la palabra del owner de ese día) después de cotejar los lotes de Columbia, Penn y Purdue. Obligan a todo lote, lo compile un guion o un hijo, y valen sobre lo que diga más arriba este archivo.

- Lo que una página de la vía dice de todos sus cursos va una vez, en el candidato `_chapters/routes.<sección>.<Clave>.md`, y no bajo cada curso. Un dato de un solo curso va en el bloque de ese curso y no en `Routes`. `Routes` no lleva aranceles.
- Una cita es un renglón de la copia en `text/` o un tramo de él: no cruza renglones, aunque `scripts/check/lot.py` lo acepte. Dos renglones de la página que van juntos son dos citas en el mismo ítem: `- "<renglón>" and "<renglón>" [@Clave]`.
- Una cita no lleva lo que agrega el conversor: barras y relleno de una tabla, guiones o números de una lista.
- De un calendario que la página imprime como tabla se cita la celda del tema, en el orden de la página; la semana o la fecha no van dentro de la cita.
- Un ítem de una lista de la página no se cita solo como párrafo suelto: va con su lista, bajo la clase que corresponde, o no va. Un título o un rótulo de la página no se cita como dato.
- Cada componente de la evaluación va con su peso bajo `Grading`; los exámenes, bajo `Examinations`.
- Un curso cuya página imprime crédito y una sección o un período vigente a distancia va verificado, bajo el nombre de su vía. Si su página existe pero no imprime ninguna sección ni período vigente a distancia, su bullet va bajo una línea `**Candidates**` (después del nombre de la vía y de los bullets verificados), con lo que la página imprime, y el motivo va a `PENDING.md`. Un curso solo presencial, sin crédito o sin página propia no se publica.
- Una frase que trae comillas rectas o un `@` no se copia: va a `PENDING.md` con ese motivo.
- En un lote de un hijo, cada pedido se hace con `fetch` de `scripts/lot/copies.py` (o con `browse`, solo si el estado del lote lo dice), en un comando `python3 -I -B -c` corrido desde la raíz con `sys.path.insert(0, "scripts/lot")`: espera dos segundos, guarda la respuesta en `raw/`, su texto en `text/` y su línea en `index.tsv`, y no pide dos veces una URL del índice. La carpeta `evidence/<vía>/` se crea antes con `raw/`, `text/` y un `index.tsv` vacío si no existe. Un hijo no escribe ni cambia archivos en `scripts/`.
- El cotejo de un lote lo corre la sesión que lo une, sin tomar el recuento de quien lo compiló, y esa sesión lee los candidatos contra las copias antes de unir.
