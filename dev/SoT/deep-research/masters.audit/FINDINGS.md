## Dictamen

**La jerarquía de los tres masters de `e4fd54a` necesita corrección.** El problema principal está en el generador de los masters y en la organización editorial del registro. El HTML reproduce fielmente lo que ambos le indican.

Recomiendo eliminar las partes `Programs` y `Routes` de los libros por rama, conservar los capítulos de programas y de vías de inscripción como capítulos independientes y reservar las partes para agrupaciones temáticas reales.

## 1. Hallazgos por gravedad

### 1. El generador obliga a crear partes que el modelo NGR permite omitir

**Gravedad alta.** `scripts/setup/chapters.R:51–62` exige que cada capítulo tenga una parte, rechaza un master sin partes y reúne los capítulos por el nombre de su parte.

Esto produce cinco agrupaciones de un solo capítulo entre los tres libros.

| Libro | Parte | Único capítulo |
|---|---|---|
| Conjunto | Routes | Routes |
| BIO | Programs | Bio Programs |
| BIO | Routes | Routes |
| CS | Programs | CS Programs |
| CS | Routes | Routes |

La repetición `Routes → Routes` obliga al lector a desplegar una categoría para encontrar exactamente el mismo nombre.

Las partes entraron en `6606b97`, se trasladaron a las ramas en `eb20d80` y quedaron impuestas por el generador en `e4fd54a`.

El owner pidió un **capítulo** `Routes`. Los títulos de las partes fueron propuesta del coordinador, como reconoce `dev/SoT/deep-research/PLAN.md:77–85`.

### 2. Nueve capítulos tienen una sola sección, por tres motivos diferentes

**Gravedad alta.** La inspección de las fuentes y del HTML permite distinguir los siguientes casos.

| Capítulos | Registro | HTML | Causa |
|---|---|---|---|
| CS Programs | Computer Science | Computer Science | Jerarquía redundante desde `043f3e0` |
| Biomechanics, Biomaterials, Instrumentation, Signals and Imaging, Transport | Courses | Courses | Registro incompleto, heredado de `6606b97` |
| Theory of Computation, Security, Artificial Intelligence | Courses, Syllabus, Bibliography | Courses | Faltan bloques de las otras dos secciones desde `e4fd54a` |

Evidencia en `params.yml:108–116,225–269,342–354,407–432`, `scripts/setup/book.R:13–31` y los índices de `html/book.en/_book/*.html:374–378`.

En particular, `CS Programs → Computer Science` repite la identidad del capítulo. Sus seis universidades ya están organizadas en pestañas. El encabezado intermedio no aporta otra clasificación.

### 3. Las materias BIO incumplen la estructura común aprobada

**Gravedad alta.** El owner eligió expresamente `Courses`, `Syllabus` y `Bibliography` para cada materia.

De las 16 materias BIO, diez tienen dos secciones, cinco tienen una y `Physiology` tiene cinco. Ninguna presenta exactamente la estructura acordada.

`Physiology` conserva `Credit` y `Enrollment` desde `ecd6d6b`. Al incorporarse `Routes` en `006ad94`, quedaron reglas universitarias duplicadas. Por ejemplo, la admisión y el reconocimiento del crédito de Harvard aparecen tanto en `_chapters/routes.open.Harvard.md:3–15` como en `_chapters/physio.enrollment.Harvard.md:3–9` y `_chapters/physio.credit.Harvard.md:7–9`.

La corrección ya estaba decidida en `PLAN.md:128–129`. Las reglas institucionales pertenecen a `Routes` y las condiciones particulares del curso a `Courses`.

### 4. Una clasificación pendiente aparece resuelta en el índice

**Gravedad alta para la decisión de inscripción.** `Graduate` reúne las vías que requieren título previo. UF EDGE y Johns Hopkins Bloomberg aparecen allí desde `6606b97`, aunque sus fichas establecen el nivel de los cursos y dejan sin determinar ese requisito.

La discrepancia se encuentra en `kb/A1/uf.md:12`, `kb/A1/jhu.md:12`, `_chapters/routes.graduate.UF.md:5–8` y `_chapters/routes.graduate.JHU.md:17–21`. El propio `PLAN.md:259,283` reserva la clasificación al owner.

### 5. Los títulos de los libros describen el instrumento de planificación

**Gravedad media.** `Remote Study Plan`, `Remote Bio Study Plan` y `Remote CS Study Plan` identifican la modalidad y el propósito administrativo del libro. La disciplina queda subordinada.

El título conjunto apareció en `ecd6d6b` y los dos títulos por rama en `eb20d80`. No encontré una instrucción del owner que dictara esos textos. Sí existe su instrucción expresa de titular el libro de CS **Computer Science (CS)**.

Además, las tres barras laterales repiten el título del libro como primera entrada de navegación. En CS se comprueba en `html/book.cs.en/index.book.cs.en.html:147,160`.

### 6. Hay pestañas sin alternativa y bibliografías sin contenido bibliográfico

**Gravedad media.** De las 62 secciones del libro conjunto, 31 presentan una sola pestaña universitaria. Siete corresponden a Harvard y 24 a Oregon State.

La composición automática de `e4fd54a` conserva el control de pestañas incluso cuando el lector no tiene otra universidad para elegir.

También encontré cuatro apariciones de `Not found.` en la bibliografía de `Physiology`, heredadas de `ecd6d6b`, y bloques de bibliografía de CS que únicamente remiten a Canvas o informan que no se requieren materiales.

Conviene separar la cobertura pendiente de la bibliografía efectivamente identificada. Una sección con nombre de bibliografía no acredita por sí misma que se hayan recuperado los libros.

## 2. Jerarquía efectivamente renderizada

Las tres ediciones tienen portada y `References` sin numeración, fuera de las partes.

| Libro | Título | Programs | Routes | Subjects |
|---|---|---|---|---|
| Conjunto | Remote Study Plan | Bio Programs, CS Programs | Routes | 26 materias |
| BIO | Remote Bio Study Plan | Bio Programs | Routes | 16 materias |
| CS | Remote CS Study Plan | CS Programs | Routes | 10 materias |

Fuentes en `_master/book.en.qmd:52–89`, `_master/book.bio.en.qmd:52–78` y `_master/book.cs.en.qmd:36–56`. Las barras correspondientes se comprobaron en las portadas HTML, líneas 147–344, 147–289 y 147–259, respectivamente.

### Capítulos iniciales

| Capítulo | Secciones visibles |
|---|---|
| Bio Programs | Bioengineering, Biotechnology, Bioinformatics, Related Programs |
| CS Programs | Computer Science |
| Routes | Open, Graduate, Degrees |

### Materias BIO

En el orden del master, estas son las secciones que muestra cada página.

| Capítulo | Secciones |
|---|---|
| Biology | Courses, Syllabus |
| Biochemistry | Courses, Syllabus |
| Genetics | Courses, Syllabus |
| Organic Chemistry | Courses, Syllabus |
| Anatomy | Courses, Syllabus |
| Physiology | Courses, Credit, Enrollment, Syllabus, Bibliography |
| Histology and Pathology | Courses, Syllabus |
| Biostatistics | Courses, Syllabus |
| Biomechanics | Courses |
| Biomaterials | Courses |
| Instrumentation | Courses |
| Signals and Imaging | Courses |
| Transport | Courses |
| Bioinformatics | Courses, Syllabus |
| Systems Biology | Courses, Syllabus |
| Biotechnology | Courses, Syllabus |

### Materias CS

| Capítulo | Secciones |
|---|---|
| Programming | Courses, Syllabus, Bibliography |
| Discrete Mathematics | Courses, Syllabus, Bibliography |
| Algorithms | Courses, Syllabus, Bibliography |
| Theory of Computation | Courses |
| Computer Architecture | Courses, Syllabus, Bibliography |
| Operating Systems | Courses, Syllabus, Bibliography |
| Databases | Courses, Syllabus, Bibliography |
| Software Engineering | Courses, Syllabus, Bibliography |
| Security | Courses |
| Artificial Intelligence | Courses |

El libro conjunto reproduce ambas listas consecutivamente. Los índices locales corresponden a `html/book.bio.en/_book/*.html:319–323` y `html/book.cs.en/_book/*.html:289–291`.

## 3. Qué establece realmente el modelo NGR

Distingo el contrato escrito de NGR, los precedentes de los libros existentes y las decisiones editoriales del owner.

| Elemento | Evidencia del modelo |
|---|---|
| Título | El título visible identifica el contenido en el idioma del documento. `reports/README.md:131–142`. SHA utiliza `Seismic Hazard Study` en `reports/sha/_master/book.en.qmd:2`. |
| Parte | SHA agrupa capítulos relacionados en tres partes de cinco, tres y tres capítulos. `reports/sha/_master/book.en.qmd:11–27`. |
| Capítulo independiente | SHA coloca `Executive Summary` e `Introduction` antes de sus partes y `References` después. `reports/sha/_master/book.en.qmd:7–10,28`. |
| Libro sin partes | BLAST declara todos sus capítulos directamente en `reports/blast/_master/book.en.qmd:7–14`. También lo hacen los masters de portfolio. |
| Portada | La forma documental de NGR prescribe una primera página con `title: "# <title> {.unnumbered}"` y sin H1 en el cuerpo. `.agents/skills/ngr/references/render.md:164–183`. |
| Secciones | Los encabezados organizan el razonamiento y conservan las agrupaciones técnicas. `reports/README.md:146–152`. SHA muestra dos secciones en `_book/psha.qmd:9–25` y una sección principal en `_book/gmm.qmd:7–17`. |
| Referencias | SHA tiene un capítulo final independiente, `reports/sha/_book/references.qmd:1–4`. La forma documental de NGR contempla referencias por manuscrito en `render.md:164–175`. |

Las rutas `reports/` corresponden a `/Users/averrik/Cloud/github/reports/`.

**NGR no establece un mínimo universal de capítulos por parte ni de secciones por capítulo.** Una sección única puede tener una función técnica legítima. La redundancia de `Routes → Routes` y `CS Programs → Computer Science` se determina por el contenido, la navegación y las instrucciones del owner.

Las portadas actuales cumplen la sintaxis documental. El problema es la elección y repetición de sus títulos.

## 4. Jerarquía corregida propuesta

### Libro CS

```text
Computer Science (CS)
├── Programs
│   └── Pestañas de las seis universidades
├── Routes
│   ├── Open
│   ├── Graduate
│   └── Degrees
├── Subjects
│   ├── Programming
│   ├── Discrete Mathematics
│   ├── Algorithms
│   ├── Theory of Computation
│   ├── Computer Architecture
│   ├── Operating Systems
│   ├── Databases
│   ├── Software Engineering
│   ├── Security
│   └── Artificial Intelligence
└── References
```

`Programs` y `Routes` serían capítulos independientes. `Subjects` sería la única parte. Las seis pestañas de programas quedarían directamente dentro del capítulo, sin el encabezado `Computer Science`.

### Libro BIO

```text
BIO
├── Programs
│   ├── Bioengineering
│   ├── Biotechnology
│   ├── Bioinformatics
│   └── Related Programs
├── Routes
│   ├── Open
│   ├── Graduate
│   └── Degrees
├── Subjects
│   └── Las 16 materias BIO, en el orden actual
└── References
```

Las cuatro secciones de programas distinguen familias de carreras y responden al pedido original del owner. Su conservación tiene fundamento. `BIO` queda como título provisional sujeto a su decisión.

### Libro conjunto

```text
BIO and CS
├── Bio Programs
│   ├── Bioengineering
│   ├── Biotechnology
│   ├── Bioinformatics
│   └── Related Programs
├── CS Programs
│   └── Pestañas de las seis universidades
├── Routes
│   ├── Open
│   ├── Graduate
│   └── Degrees
├── Subjects
│   ├── Las 16 materias BIO
│   └── Las 10 materias CS
└── References
```

Los dos grupos de materias de este esquema representan la secuencia de capítulos. No propongo introducir dos niveles adicionales de encabezados.

En la edición conjunta también es defendible mantener la parte `Programs` con sus dos capítulos. Tiene una agrupación real. Otra alternativa válida para los tres libros es el índice completamente plano de BLAST.

Prefiero los capítulos iniciales independientes, siguiendo el precedente de SHA. Permiten acceder directamente a los programas y a las vías de inscripción.

### Estructura común de cada materia

```text
Nombre de la materia
├── Courses
├── Syllabus
└── Bibliography
```

Cada sección mostraría la información de las universidades que tengan bloques pertinentes. Cuando solo haya contenido de `Courses`, recomiendo presentar ese contenido directamente mientras se completa la materia, conservando su identidad y su ancla. La cobertura faltante debe permanecer identificada en el registro de trabajo.

La futura sección `Requirement` corresponde al paso posterior previsto en `PLAN.md:96`.

## 5. Cambios necesarios en la implementación

| Archivo | Corrección propuesta |
|---|---|
| `params.yml:92–432` | Admitir capítulos sin parte. Declarar las tres secciones previstas para todas las materias. Separar la estructura prevista de la disponibilidad de bloques. |
| `scripts/setup/chapters.R:47–62` | Generar capítulos independientes y grupos en el orden del registro. Eliminar la obligación de que exista una parte y conservar explícitamente portada y referencias. |
| `scripts/setup/chapters.R:30–37` | Resolver el título del capítulo de programas según la edición, manteniendo los mismos bloques académicos. |
| `scripts/setup/book.R:13–31` | Emitir únicamente secciones con contenido. Permitir presentar directamente el contenido de una sección redundante y evitar pestañas sin alternativa cuando corresponda. Conservar las anclas existentes. |
| Masters y portadas | Coordinar el título del libro y la etiqueta de acceso a la portada para evitar su repetición en la barra lateral. Mantener la portada sin numerar. |
| Bloques de `Physiology` | Distribuir las reglas universitarias en `Routes` y las condiciones particulares en `Courses`, conservando sus fuentes. |

Hay una restricción de implementación importante. Actualmente los tres masters comparten `_book/bio.qmd` y `_book/cs.qmd`, cuyos H1 son estáticos. Para utilizar `Programs` en las ramas y títulos diferenciados en la edición conjunta se necesitan callers específicos por edición que reutilicen los mismos bloques.

La alternativa de menor intervención conserva `Bio Programs` y `CS Programs` como títulos compartidos y elimina únicamente las partes redundantes y la sección `Computer Science`.

## 6. Decisiones que corresponden al owner

1. **Título BIO y título conjunto.** Propongo provisionalmente `BIO` y `BIO and CS`. El título `Computer Science (CS)` ya fue indicado expresamente.
2. **Partes.** Recomiendo conservar únicamente `Subjects` en cada rama y decidir si el conjunto mantiene también `Programs`.
3. **Título del capítulo inicial.** Recomiendo `Programs` en cada rama y títulos diferenciados en el conjunto.
4. **Presentación de materias incompletas.** Recomiendo omitir encabezados vacíos y controles sin alternativas, conservando el registro completo de cobertura.
5. **UF EDGE y Bloomberg.** Su clasificación requiere la decisión pendiente sobre el requisito de título previo.
6. **Diez materias CS.** Conservarlas provisionalmente conforme a la aceptación condicional, hasta contrastarlas con más universidades.

## Verificación y cierre

Cotejé los tres masters, las tres portadas, los 30 callers distintos, los 272 bloques y las 65 páginas HTML. La correspondencia entre barras laterales, destinos, índices de página, encabezados y paneles de pestañas fue completa. La comprobación fue estructural, sin interacción gráfica ni nuevo render.

Durante la auditoría observé un cambio concurrente en `_master/book.cs.en.qmd:2` e `index.book.cs.en.qmd:2` que ya establece `Computer Science (CS)`. El HTML inspeccionado todavía mostraba el título anterior.

**No modifiqué el libro ni ejecuté mutaciones de Git.** La auditoría quedó registrada en `dev/SoT/deep-research/masters.audit/STATE.md`, validada por `continuity` con estado `DONE`.