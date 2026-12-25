## Objective
Producir, como archivos candidatos dentro de `dev/SoT/deep-research/a1.pilot/`, el primer lote del volcado de `kb/A1/` al libro: el capítulo `Routes` para Harvard y UCLA, y la sección `Courses` del capítulo `Biochemistry` con las diez filas de Bioquímica de `kb/A1/`. Es recopilación de datos ya investigados: no hay investigación nueva, ni descargas, ni prosa. El hijo no toca el libro; el coordinador integra los candidatos.

## Rulings
- Owner, 2026-12-25, opción elegida a "¿Lanzo ahora el paso 1 del plan?": "Primer lote y parar": "Un subagente Claude Fable hace las vías de Harvard y de UCLA y las diez filas de Bioquímica, y Codex audita ese lote. Te digo el costo medido y espero tu palabra."
- Owner, 2026-12-25, textual, después de esa elección: "si usas subagentes, que sean codex 5.6 max, no fable". El ejecutor de este lote es Codex, con el modelo y el esfuerzo de su configuración.
- Owner, 2026-12-25, estructura elegida: "Routes y tres secciones": "Las reglas de cada universidad (admisión, cursar desde el exterior, idioma, exámenes, topes, reconocimiento del crédito) van una sola vez en un capítulo Routes. Cada capítulo de materia lleva Courses, Syllabus y Bibliography."
- Owner, 2026-12-25, "Entran como borrador": los datos recopilados entran al libro como borrador, sin redactar. Por eso este lote son bullets de un hecho con su cita, y no se usa el skill `writing`.
- Reglas del owner que aplican (2026-12-23 y 2026-12-24): "esta prohibido inferirencia. cada curso, cada nota, cada parrafo debe tener una cita"; "no queremos tablas en donde las celdas tengan texto. preferimos bullets, o parrafos"; bullets solo para listas reales y de un solo nivel; títulos breves sin metadata; etiqueta de pestaña de una o dos palabras; solo cursos con crédito, "Coursera esta prohibido"; el libro va en inglés.
- Qué se lee: `kb/A1/harvard.md` y `kb/A1/ucla.md` enteros; `kb/A1/options.md` para ubicar cada vía; las ocho fichas restantes de Evidence, cada una entera (son de 40 a 140 líneas); `bib/references.bib` solo con `grep`. No se lee `dev/SoT/deep-research/PLAN.md`, ni el estado del coordinador entero (el locator se valida con `grep` de la misión en ese archivo), ni otros capítulos, ni otros `FINDINGS.md`. No se escriben guiones: el lote se escribe a mano.
- `Routes`. Tres fragmentos, uno por sección: `routes.open.md` (vías que no piden título previo), `routes.graduate.md` (vías que lo piden) y `routes.degrees.md` (títulos que se completan a distancia). La sección de cada vía es la que le da `kb/A1/options.md`; si `options.md` no la nombra, la que resulta de las columnas de la tabla `## Routes` de la ficha. Una universidad aparece solo en las secciones donde tiene una vía. Bajo el nombre de cada vía en negrita, un bullet por condición que decide si se puede cursar y usar el crédito, y solo esas: admisión, cursar desde el exterior, idioma, inscripción, exámenes, parte presencial, topes y reconocimiento del crédito. Salen de las tablas `## Evidence` y `## Limits` de la ficha. Forma del bullet: `- <la condición en pocas palabras>: "<cita textual de la ficha>" [@Clave]`. Cada fila se usa una sola vez, bajo la vía de la que habla. Las demás filas de `Evidence` no se imprimen.
- `Biochemistry`, sección `Courses`: fragmento `biochem.courses.md`. Una pestaña por universidad; bajo el nombre de la vía en negrita, un bullet por curso con lo que la ficha da y nada más: código, título, créditos, nivel, modalidad, y su cita. Bajo el rótulo `**Candidates**` van los cursos que la ficha cita pero cuya entrega a distancia, inscripción por esa vía o destino del crédito no está dicho en la ficha. No entran cursos solo presenciales. Si una ficha trae la descripción de catálogo de un curso de Bioquímica, va en `biochem.syllabus.md` con su cita; si ninguna la trae, ese archivo no se crea.
- Citas. La cita de un curso es la fuente que la ficha da para esa fila o, si la da para la tabla entera, esa. Antes de usar una cita se lee que respalda ese dato y no otro: en `kb/A1/jhu.md:25` el hecho habla de créditos y la cita de un arancel. Un curso para el que la tabla `## Sources` de la ficha no trae ninguna página que lo nombre no se publica: va a `PENDING.md`, una línea por curso con universidad, vía, código y título como los da la ficha, y qué le falta. Las ausencias no se imprimen ("No course found", "not read", "Not verified").
- Bibliografía. Entradas nuevas en `references.add.bib`, con esta forma exacta:
  ```
  @online{Harvard2026d,
    author  = {{Harvard University}},
    title   = {{Clinical Anatomy and Physiology I - Harvard Division of Continuing Education Course Browser}},
    url     = {https://coursebrowser.dce.harvard.edu/course/clinical-anatomy-and-physiology-i/},
    urldate = {2026-12-24}
  }
  ```
  La clave es `<Universidad><año><letra>`. Antes de crear una entrada se busca su URL en `bib/references.bib` con `grep`: si está, se usa esa clave. Si no está, la letra sigue a la última que ese prefijo tiene en `bib/references.bib` (se lista con `grep -o '^@online{[A-Za-z]*2026[a-z]*' bib/references.bib`). `title` es el nombre de la página en la tabla `## Sources`; `urldate` es la fecha de lectura que imprime la primera línea de la ficha.
- Forma de los archivos, dentro de `dev/SoT/deep-research/a1.pilot/`:
  - `_chapters/routes.open.md`, `_chapters/routes.graduate.md`, `_chapters/routes.degrees.md`, `_chapters/biochem.courses.md`: sin títulos de sección; empiezan con `::: {.panel-tabset group="university"}`, una pestaña por universidad con `### Harvard`, y cierran con `:::`. Sin tablas y sin bullets anidados.
  - `_book/routes.qmd` y `_book/biochem.qmd`, con esta forma exacta (título del capítulo, título breve de cada sección con su ancla, y el include):
    ```
    # Routes

    ## Open {#sec-routes-open}

    {{< include /_chapters/routes.open.md >}}
    ```
    Los títulos: `Routes` con `Open`, `Graduate` y `Degrees`; `Biochemistry` con `Courses` (ancla `sec-biochem-courses`). Una sección sin fragmento no se pone.
  - `references.add.bib` y `PENDING.md`.
- Sin red, sin descargas, sin mutaciones de Git, sin tocar archivos fuera de `dev/SoT/deep-research/a1.pilot/`.
- El hijo no pregunta al owner: cierra cada duda con la lectura más estrecha y la lista al final de su mensaje.
- Producto, en el mensaje final, en español y breve: los archivos escritos; cuántas vías y cuántos bullets tiene `Routes` por universidad; por cada una de las diez filas de Bioquímica, si quedó publicada, como candidato o pendiente, y por qué; las dudas.

## Evidence and no-repeat
- Fichas de `Routes`: `kb/A1/harvard.md`, `kb/A1/ucla.md`. Ubicación de las vías: `kb/A1/options.md`.
- Las diez filas de Bioquímica: `kb/A1/berkeley.md:30`, `kb/A1/harvard.md:53`, `kb/A1/jhu.md:58`, `kb/A1/oregonstate.md:28`, `kb/A1/penn.md:28`, `kb/A1/queens.md:32`, `kb/A1/ucla.md:30`, `kb/A1/ucsd.md:31`, `kb/A1/uf.md:29`, `kb/A1/uoc.md:33`. La vía de cada curso está en la tabla `## Routes` de su ficha y su fuente en `## Sources`.
- Lectura de las diez fichas de `kb/A1/` según las reglas de este lote. Tienen fuente para el curso y vía con crédito de grado Harvard (S24), Queen's (N46) y Florida (L109, sin cifra de créditos). Son candidatos Johns Hopkins (S34, sin destino del crédito) y UOC (N61, materia del grado sin constancia de oferta libre en N63). Pendientes por falta de fuente que identifique el curso en la ficha, Berkeley, Oregon State (BB 450 y BB 451 por separado), Pennsylvania, UCLA y UC San Diego (L57 se cita para aranceles). Ninguna de las diez fichas transcribe la descripción de catálogo de un curso de Bioquímica.
- Una vía por fila de `kb/A1/harvard.md:9-12` y `kb/A1/ucla.md:9-10`. Las condiciones de ambos niveles de crédito de Extension quedaron juntas en Open. X 400 figura en Open por `kb/A1/options.md:13`. Se acotaron las condiciones de UCLA de visa y arancel a Online International Programs, y las de los cuatro cursos de Harvard a Bioinformatics. La cita S19 de `kb/A1/harvard.md:22` queda fuera porque se corta antes de nombrar los títulos.
- Se cotejaron con grep y comm las 25 citas textuales de Routes, distintas y completas en las fichas. Los cuatro includes corresponden a los cuatro fragmentos. Pandoc 3.15 leyó 30 citas en 11 listas de un nivel sin tablas y 11 entradas BibLaTeX nuevas. Las 21 claves citadas tienen una sola entrada entre `bib/references.bib` y `references.add.bib`, sin claves nuevas ociosas ni URL repetidas.
NEXT-CLOSED {"evidence":"Ocho archivos candidatos verificados en dev/SoT/deep-research/a1.pilot/. Harvard tiene 4 vías y 20 condiciones, UCLA 2 vías y 5 condiciones. De las 10 filas de Bioquímica hay 3 en Courses sin reserva, 2 en Candidates y 5 en PENDING.md (6 cursos).","id":"a1-pilot-batch"}

## Effects
En la carpeta de este estado se escribieron y releyeron ocho candidatos locales. Los dos capítulos son `_book/routes.qmd` y `_book/biochem.qmd`. Incluyen `_chapters/routes.open.md`, `_chapters/routes.graduate.md`, `_chapters/routes.degrees.md` y `_chapters/biochem.courses.md`. Los completan `references.add.bib` y `PENDING.md`. No integrados en el libro.

## Blocker
none

## Next
none

## Status
DONE
