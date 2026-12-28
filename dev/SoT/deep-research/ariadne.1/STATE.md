## Objective
Responder, con un informe en Markdown, la consulta de arquitectura de Ariadne que el owner pegó el 2026-12-28 (textual en Rulings). El repositorio solo se lee. El informe queda en `dev/SoT/deep-research/ariadne.1/FINDINGS.md`, para que el owner se lo dé a la sesión de Codex con la que diseña Ariadne.

## Rulings
- Owner, 2026-12-28, textual, a la sesión coordinadora (`pipe2027-23`; en el estado común, `pipe`): "cuando termines o en paralelo, lanza un subagente fable con acceso a tu contexto que le responda a codex estas consultas:", y pegó este texto, que es la consulta:

  > # Ariadne — Propuesta independiente de arquitectura
  >
  > Quiero que aproveches tu conocimiento directo de este proyecto, su historia, sus contenidos y las dificultades que encontraste mientras trabajabas en él para proponer una arquitectura para su evolución.
  >
  > ## Contexto
  >
  > Estoy desarrollando una aplicación llamada Ariadne, especializada en conocimiento universitario.
  >
  > Actualmente tenemos cuatro libros NGR que contienen información sobre carreras universitarias, programas académicos, universidades, materias, cursos, bibliografías, requisitos, modalidades de estudio, inscripción y otros contenidos relacionados.
  >
  > Quiero aprovechar toda esta información para construir una aplicación web interactiva que publicaré en Netlify.
  >
  > Mi objetivo personal inicial es estudiar a distancia, identificando qué conocimientos necesito adquirir, qué universidades los enseñan, mediante qué cursos puedo adquirirlos y bajo qué condiciones.
  >
  > La aplicación debe poder crecer durante los próximos años.
  >
  > ## Objetivos
  >
  > 1. Mantener la capacidad de producir los libros NGR actuales y futuros utilizando los mismos contenidos que alimentan Ariadne.
  >
  > 2. Mantener y refrescar fácilmente la información mediante un skill y, posteriormente, herramientas desarrolladas en una librería R bajo el modelo AOM.
  >
  > 3. Poder incorporar nuevas universidades, carreras, materias, cursos, documentos, bibliografías y otros tipos de conocimiento sin rediseñar continuamente la aplicación.
  >
  > 4. Poder investigar fuentes universitarias, descargar documentos, procesar PDF mediante pdf2md y actualizar contenidos existentes.
  >
  > 5. Permitir la navegación por materia, carrera, universidad, curso y otras relaciones que consideres relevantes.
  >
  > 6. Preservar íntegramente la riqueza documental de los contenidos, incluyendo textos extensos, enlaces, citas, tablas, imágenes, bibliografías y cualquier otro elemento que resulte necesario.
  >
  > 7. Mantener una arquitectura sencilla, sostenible y proporcionada al problema.
  >
  > ## Principios de diseño
  >
  > La materia es una unidad central de navegación.
  >
  > La aplicación debe poder responder consultas relacionadas con la educación a distancia, conservando también información sobre otras modalidades.
  >
  > El diseño visual nunca debe condicionar la cantidad, extensión o riqueza de los contenidos.
  >
  > No quiero que los textos tengan que resumirse, convertirse en bullets o adaptarse artificialmente a una plantilla para poder incorporarlos a la aplicación.
  >
  > Me interesa especialmente conservar las ventajas del modelo documental NGR y su separación entre contenidos, referencias, estructura y presentación.
  >
  > No presupongas que el repositorio actual cumple completamente ese modelo. Auditalo.
  >
  > ## Tu misión
  >
  > Diseñá la arquitectura que consideres más adecuada para Ariadne.
  >
  > Tenés libertad para cuestionar la organización actual, conservarla, extenderla o proponer otra.
  >
  > No hay ninguna tecnología de almacenamiento, modelo de datos, framework web o arquitectura de aplicación decidida de antemano.
  >
  > Fundamentá tu propuesta en la inspección del repositorio real, los contratos NGR y tu experiencia trabajando con estos contenidos.
  >
  > ## 1. Diagnóstico de la situación actual
  >
  > - ¿Qué tenemos realmente?
  > - ¿Cómo están organizados los contenidos?
  > - ¿Qué relaciones existen explícitamente y cuáles están implícitas?
  > - ¿Qué decisiones actuales facilitarían la construcción de Ariadne?
  > - ¿Cuáles la dificultarían?
  > - ¿Qué problemas experimentaste durante la creación, actualización y mantenimiento de estos libros?
  > - ¿Qué cambiarías si supieras desde el comienzo que estos mismos contenidos deben alimentar una aplicación interactiva?
  >
  > ## 2. Arquitectura propuesta
  >
  > Explicá cómo organizarías y mantendrías el conocimiento.
  >
  > Describí dónde reside cada tipo de información, cómo se identifica, cómo se relaciona con otros contenidos y cómo se consume desde los diferentes productos.
  >
  > Considerá tanto los datos estructurados como los contenidos documentales libres.
  >
  > Explicá qué conservarías del modelo actual y qué modificarías.
  >
  > Justificá cada componente tecnológico que introduzcas.
  >
  > ## 3. Ejemplo concreto
  >
  > Elegí una materia real del repositorio que sea suficientemente representativa.
  >
  > Mostrá cómo quedaría organizada esa materia junto con sus cursos, universidades, programas, bibliografía, contenidos y referencias bajo tu arquitectura.
  >
  > Incluí ejemplos concretos de archivos, directorios, registros y contenidos cuando corresponda.
  >
  > Explicá cómo utilizarías exactamente esa misma información para:
  >
  > - Construir los libros NGR.
  > - Visualizarla en Ariadne.
  > - Navegar por sus relaciones.
  > - Actualizarla mediante un skill.
  > - Incorporar una nueva universidad o un nuevo curso.
  > - Resolver cambios en un programa académico existente.
  >
  > ## 4. Mantenimiento y actualización
  >
  > Diseñá el flujo de trabajo que debería seguir un agente encargado de investigar, incorporar y refrescar conocimiento.
  >
  > Considerá la trazabilidad de las fuentes, las actualizaciones parciales, los conflictos con contenido editorial existente, la desaparición de fuentes y los cambios de oferta académica.
  >
  > Explicá cómo evitarías la pérdida de información y la duplicación innecesaria de esfuerzos.
  >
  > ## 5. Aplicación interactiva
  >
  > Describí cómo imaginás el funcionamiento de la aplicación desde la perspectiva del usuario.
  >
  > Proponé formas de navegación, búsqueda, lectura y exploración del conocimiento.
  >
  > Explicá cómo se construiría y publicaría la aplicación en Netlify y qué infraestructura necesitaría.
  >
  > ## 6. Análisis crítico
  >
  > Identificá las debilidades de tu propia propuesta.
  >
  > Comparala con las alternativas que consideres razonables.
  >
  > Explicá qué decisiones serían difíciles de revertir, cuáles podemos postergar y qué riesgos de sobreingeniería identificás.
  >
  > Distinguí lo indispensable para comenzar de lo que podría incorporarse posteriormente.
  >
  > ## Entregable
  >
  > Respondé por escrito mediante un informe en Markdown con la extensión que consideres necesaria.
  >
  > Incluí diagramas y ejemplos cuando ayuden a comprender tu propuesta.
  >
  > Fundamentá las afirmaciones sobre el proyecto actual mediante referencias concretas a los archivos inspeccionados.
  >
  > Diferenciá claramente los hechos observados, tus inferencias, tus recomendaciones y las decisiones que requieren mi intervención.
  >
  > Quiero tu criterio profesional independiente.
  >
  > No implementes nada. No modifiques los contenidos existentes. No crees el repositorio Ariadne. Estamos en una etapa de diseño y discusión arquitectónica.

- Ejecutor: un fork de la sesión `pipe2027-23` (Claude Fable, hereda su contexto), por esa palabra del owner, que para este encargo reemplaza su regla de no usar Fable en subagentes. Costo dicho al owner: 300 a 600 mil tokens nuevos y entre 8 y 15 millones leídos de caché, porque el fork arrastra el contexto de la sesión en cada paso.
- Lo que el owner ya dijo de Ariadne está en dos rulings del estado común (`grep -n Ariadne dev/SoT/deep-research/STATE.md`): se monta en Netlify como `ariadne.<dominio>`; "la materia es la unidad central. pero tambien quiero poder entrar por carrera, por universidad o por curso"; "si no pierdo contenidos ni detalles esta bien"; no quiere que por seguir un layout se resuma o se pase a bullets lo que tiene detalle; y "el modelo NGR supuestamente separ acontenido de estructura. y todavia no audite si esos e cmple". El mismo día, a la otra sesión: "todo esto sera dstruido como estructura y convertido a aplicacion" y la próxima familia de carreras son las geoingenierías.
- Cómo se hace:
  1. El contexto heredado y su resumen son un localizador, no evidencia. Cada afirmación sobre lo que hay en el repositorio cita una lectura hecha en esta tarea (ruta y renglones). La experiencia de la sesión (qué falló, qué se rehízo) se cuenta como experiencia y se ata, donde se pueda, a un ruling del estado común o a un commit.
  2. Lectura mínima antes de escribir: los cuatro masters `_master/book.<alias>.en.qmd` y `manifest.json`; `params.yml`; una portada; `scripts/setup/chapters.R`; los callers de `_book/` de una materia, del capítulo Programs y de Enrollment; una materia entera (su caller y sus fragmentos de `_chapters/`), un bloque Programs y un bloque de Enrollment; `courses.tsv`, `books.tsv` y `rankings.tsv` (cabecera, recuentos y unas filas); un `.bib`; `checks/lines.py` y la cabecera de `ledgers/lines.csv`; los índices de `evidence/` (sin abrir copias); `README.md`; `dev/skills/studyplan/`; y los contratos de NGR en `.claude/skills/ngr/` (`SKILL.md` y las referencias sobre la forma de libro y el manifiesto). Para lo que el informe diga de AOM y de pdf2md, el `SKILL.md` de `aom` y de `pdf2md`.
  3. El repositorio cambia mientras corre esta tarea: la otra sesión parte dos materias (`histopath` en `histology` y `pathology`; `signals` en `signals` e `imaging`) y reescribe `courses.tsv`, `books.tsv`, `params.yml` y fragmentos; dos hijos de Codex escriben en `books.3/` y `distance.1/`. Un archivo que esté a medio cambiar se lee de `HEAD` (`git show HEAD:<ruta>`) y se dice.
  4. El informe sigue las seis secciones y el entregable de la consulta, en español y en palabras llanas, con la extensión que pida el contenido y sin relleno. Separa a la vista cuatro cosas: hecho observado, inferencia, recomendación y decisión que es del owner. Tablas solo para números o referencias muy breves. Antes de la primera frase del informe se lee el skill `writing`.
  5. `FINDINGS.md` se escribe con un solo Write. Si el arnés lo rechaza, no se busca otro modo: el informe entero va en el mensaje final y lo guarda el coordinador.
- Topes, obligatorios:
  - Sin red. Sin subagentes. No se le escribe a ninguna otra sesión ni al owner: una duda queda en el informe como decisión suya.
  - No se corre `Rscript scripts/setup/chapters.R`, `checks/lines.py`, `checks/sources.R`, un render de `ngr` ni ningún guion del repositorio. Leer su código sí.
  - Sin mutaciones de Git. De Git solo `git log`, `git show` y `git ls-tree`.
  - Se escribe solo dentro de `dev/SoT/deep-research/ariadne.1/`. No se toca el producto, el estado común ni los relevos, y no se crea ningún repositorio.
  - Ningún archivo de más de 200 KB se imprime entero; el estado común nunca se lee entero.
- Skills, traídos con el comando del catálogo y leídos en su copia: `continuity` antes de escribir este estado; `ngr`; `writing`; `maintenance` antes de un `DONE`.
- Al terminar: `Status` `DONE` con `Next: none` en este estado, después de leer `maintenance`.

## Evidence and no-repeat
- Localizador validado contra la tercera entrada de `## Delegations` del estado común (2026-12-28). Skills traídos con el comando del catálogo (`unchanged`) y leídos en su copia: `continuity` con `references/coordination.md`, `ngr` (`SKILL.md`, `references/render.md`, `references/resources-manifest.md`, `references/deploy.md`), `writing` (`SKILL.md`, `references/cases.md`, `references/ledgers.md`), `pdf2md` (`SKILL.md`) y `aom` (`SKILL.md`, líneas 1-110).
- Leído en esta tarea, del árbol de trabajo (con la partición de dos materias de la otra sesión sin commitear): `_master/book.bioengineering.en.qmd` entero y la cabecera de `_master/book.cs.en.qmd`; `manifest.json` (claves, los cuatro artefactos y el resumen de `scaffolds`); `index.book.bioengineering.en.qmd`; `params.yml` 1-70 y 104-150; `scripts/setup/chapters.R` y `scripts/setup/book.R` enteros; `_book/biostat.qmd` (1-22, 56-59, 260-264), `_book/routes.qmd` y `_book/references.qmd`; `_chapters/biostat.Berkeley.STATX471.md`, `_chapters/biostat.UW.BIOST511.md` 1-14, `_chapters/bioengineering.programs.JHU.md` (1-9, 30-44 y sus renglones en negrita), `_chapters/routes.open.Berkeley.md` y los renglones en negrita de `routes.graduate.UW.md`; cabecera y recuentos de `courses.tsv`, `books.tsv` y `rankings.tsv`, con las filas de `biostat`; la entrada `UW2026l` de `bib/UW.bib` y los recuentos de `bib/`; el docstring de `checks/lines.py` y las cabeceras de `ledgers/`; los índices de `evidence/` sin abrir copias; `README.md` 61-128; la cabecera de `dev/skills/studyplan/SKILL.md`; `dev/SoT/deep-research/PLAN.md` 1-30 y su índice.
- Contrato de escritura. Producto: informe de diseño `FINDINGS.md`, en español, para el owner y para la sesión de Codex con la que diseña Ariadne; sirve para decidir la arquitectura. Fuentes: los archivos de arriba (verdad del proyecto, lectura dirigida salvo donde dice entero) y los rulings del estado común leídos por la sesión (líneas 1-96). Espécimen del género leído antes de la primera frase: `dev/SoT/deep-research/PLAN.md` 1-30, aprobado por el owner el 2026-12-24 ("el plan esta aprobsdo"). Unidad: el repositorio; los recuentos salen de comandos corridos en esta tarea. Las frases de valoración y de comparación están pedidas por escrito en la consulta ("Identificá las debilidades de tu propia propuesta", "Comparala con las alternativas", "Quiero tu criterio profesional independiente"). Los pasajes van en el texto como `ruta:renglones`; no hay ledger por frase. No se corrieron `check_entities.py` ni `audit.py deliver`: el informe no se declara `ready` en el sentido de ese skill, y es un localizador para el coordinador como los demás `FINDINGS.md`.
- Informe escrito el 2026-12-28 con las seis secciones de la consulta, la lista de decisiones del owner y lo que no se miró. Un solo intento de Write sobre `FINDINGS.md`, rechazado por el arnés; no se buscó otro modo. Recuentos que cita el informe, corridos en esta tarea sobre el árbol de trabajo: 504 renglones de curso y 487 cursos distintos, 17 en dos materias (7 pares de fichas comparados, idénticos); 534 archivos en `_chapters/` (456 fichas, 32 bloques de carreras, 46 de inscripción); 165 renglones y 137 obras en `books.tsv`; 866 entradas en `bib/` (857 `@online`); 33 carpetas de `evidence/` con `index.tsv`; `ledgers/quotes.csv` nombra 168 archivos y 122 no existen; `biostat`: 32 renglones, 17 universidades, 30 fichas, 39 renglones de libros, 31 obras, 8 páginas.
- NEXT-CLOSED {"evidence":"2026-12-28: informe escrito; el arnes rechazo el Write de FINDINGS.md en un solo intento; el informe entero va en el mensaje final del hijo, como preveia la accion","id":"ariadne-architecture-proposal"}

- NEXT-CLOSED {"evidence":"2026-12-28: el coordinador (pipe2027-23) guardo el informe del mensaje final del hijo, sin cambios, como dev/SoT/deep-research/ariadne.1/FINDINGS.md (427 renglones, 40310 bytes, nueve secciones); observado en la carpeta. Leyo maintenance antes de cerrar.","id":"ariadne-findings-file"}

## Effects
- `dev/SoT/deep-research/ariadne.1/FINDINGS.md`, el informe, guardado por el coordinador desde el mensaje final del hijo; sin seguir en Git. Nada del producto, del estado común ni de los relevos se tocó; no se corrió ningún guion del repositorio ni se pidió ninguna página.

## Delegations
none

## Blocker
none

## Next
none

## Status
DONE
