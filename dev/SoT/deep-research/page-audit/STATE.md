## Objective
Auditar la primera página del libro HTML de NGR, la de Fisiología, y los archivos del libro que la sostienen, antes de mostrársela al owner para su aprobación. La auditoría dice qué está mal, con evidencia; no edita nada.

## Rulings
- Owner, 2026-12-24, textual: "retoma el handoff. el agente anterior todavia no arranca. avanza con las primeras etapas para dejar algo covnergido auditadop y aprobado y facilitar el trabajoal sigiene agente". El ejecutor de esta auditoría es Codex, con el modelo y el esfuerzo de su configuración.
- Owner, 2026-12-23, textual: "la audiencia es de expertos, profesores de estos cursos. los agentes deben auditar alucinaciones para evitar inferencias, esta prohibido inferirencia. cada curso, cada nota, cada parrafo debe tener una cita. un subgente deb consruir el biblatex con las citas que seran en su enorme mayora sitios URL o bien libros de texto".
- Owner, 2026-12-23, textual: "no queremos tablas en donde las celdas tengan texto. preferimos bullets, o parrafos."
- Owner, 2026-12-24, textual: "Coursera esta prohibido. se rquieren cursos concreditos para carreras de grado y posgrado o certificaciones oficoals, que luego permitan aspirar a un titulo."
- Owner, 2026-12-24, nombres (textual): "A2? yo invente cualquier nombre para que dejes de alucinar y ahora lo tomas textual? que s A2? bio o cs? poque me preguntas cosas asi? acaso no tienes una politica de namming de sha?". Los nombres del libro salen de la política de nombres de `sha`: `/Users/averrik/Cloud/github/reports/README.md` sección 4 y los nombres reales del proyecto `/Users/averrik/Cloud/github/reports/sha` (`_master/`, `_book/`, `_chapters/`, `bib/`, `manifest.json`). El coordinador los derivó sin preguntar; el owner rechazó dos lecturas anteriores del coordinador.
- Owner, 2026-12-24, textual: "que es la aluciancion overkill que hiciste de fisiologia??? [...] porque asumes que querriamos hacer lo mismo?". Lo que la página traiga sin que el plan lo pida es un hallazgo.
- El plan aprobado por el owner es `dev/SoT/deep-research/PLAN.md`; su sección 5, paso 1, define esta página: las ocho fichas resumidas, las opciones de inscripción, las condiciones del crédito, los programas disponibles y, a la vista, qué falta, sin investigación nueva.
- Qué se audita, en este orden:
  1. Fidelidad: cada afirmación, cada cita textual y cada clave de cita de `_chapters/physio.courses.md` contra `dev/SoT/deep-research/physiology-credit/FINDINGS.md`, que el coordinador ya cotejó contra las copias de las fuentes. Una clave de `bib/references.bib` tiene que ser la de la URL que la evidencia de la ficha nombra para ese dato. Se listan las afirmaciones sin respaldo, las citas cambiadas y las claves que apuntan a otra página.
  2. Inferencia y registro: oraciones del coordinador que digan más que su fuente, comparen, califiquen o cuenten sin respaldo, sobre todo en las dos secciones de apertura y en `index.qmd`; restos de proceso interno; afirmaciones de ausencia que no queden acotadas a las páginas leídas.
  3. Nombres: `index.qmd`, `_master/book.en.qmd`, `_book/physio.qmd`, `_chapters/physio.courses.md`, `bib/references.bib`, las claves de la bibliografía y la entrada `book` de `manifest.json`, contra la política de `sha`. Se dice qué nombre no la cumple y cuál la cumple.
  4. Forma del libro de NGR: la forma de libro de documentación que describe `.claude/skills/ngr/references/render.md` (portada, master, caller, manuscrito con su bloque de referencias).
  5. Exceso: lo que la página trae y ninguna consulta del owner pide.
- Forma del producto, en el mensaje final y en español: hallazgos del más grave al menos grave; cada uno con el archivo y la línea, qué dice, la evidencia y la corrección que propone. Después, una lista corta de lo que comprobó y está bien. Viñetas o párrafos, sin tablas con texto, sin elogios.
- Solo lectura: no se edita ningún archivo del repositorio salvo este `STATE.md`. Sin mutaciones de Git. Sin pedidos a servicios externos.
- El hijo no pregunta al owner: cierra cada duda con la lectura más estrecha y la deja escrita al final.

## Evidence and no-repeat
- Se cotejó la versión con título `Remote Study Plan` y secciones `Degree Credit`, `Syllabi and Bibliography` y `Courses`. La fuente de control es `dev/SoT/deep-research/physiology-credit/FINDINGS.md` y sus copias locales. El alcance es la revisión de la página, sin entrega de redacción sustitutiva ni aprobación del producto.
- Cotejo local del manuscrito (SHA-256 `91782c5b94ba786156ce4c117079325f50887a4dfba6081ee814d06e9631b704`) y `bib/references.bib` (`6d1a084fd764e19074d952ce9dcf5a7b72074ffd26e3e594d61beaaf6b17d606`) con `FINDINGS.md` (`1ee2a8563712ba291d8d769110ca28f7fdaca77540e0425450abf7fb2f351f1c`) y las copias allí indicadas en 5–7. Las 245 menciones de clave de las fichas conservan la URL de la evidencia numerada. Los únicos cambios de texto en sus 276 líneas de contenido están en 50, 82, 92, 126 y 132 del manuscrito. Los 231 fragmentos entre comillas de la página se encuentran en las copias al normalizar espacios y saltos.
- Corregir antes de aprobar. `index.qmd` 5 generaliza la oferta a distancia, pese a la reserva para EN.585.601 en el manuscrito 111–115 y 140. La línea 123 saca de contexto el pasaje de visados y la 5 atribuye E-163 a la escuela que solo identifica el certificado. Ver `FINDINGS.md` 577–578 y `jhu-ep-admission.txt` 50–65, 77–94. Condiciones de crédito, inscripción, precios y fechas en 7, 9, 43, 81, 125, 160–168, 202–209, 252–253 y 285. Notas sin cita en las ocho fichas, repeticiones frente a `PLAN.md` 20–21 y 56, restos de transcripción en 76, 173, 178–179, 208 y 227. Las URL de inscripción en 38, 82, 163, 203, 284 y 319 se ven como texto en el HTML.
- Forma conforme a `.claude/skills/ngr/references/render.md` 142–183. `_master/book.en.qmd` 1–12 incluye la portada y `_book/physio.qmd` 1–3 que incluye el manuscrito, con referencias en 342–345. `reports/README.md` 101–131 y `reports/sha/_book/ts.qmd` 8–12 avalan la estructura temática sin fijar el vocabulario. `manifest.json` 15–22 usa alias `book`, en SHA es `report` (129–135), sin regla de igualdad. Las claves llevan 2026 y la bibliografía solo declara fecha de consulta.
- `html/book.en/index.html` (SHA-256 `4e2c348c88c6d408d9d4d76f58050770119c88b4afe03a7659536611eec37b55`) y `html/book.en/_book/physio.html` (`f8e0d1ed6f82b2b1281c9c6b21453f557dfcf948900ff058e309beb9a48d0348`) leídos como archivos. Ocho pestañas con destinos, 262 grupos de citas con 263 menciones y 37 URL de referencia coincidentes, sin tablas. Pandoc 3.15 con `--sandbox --citeproc --fail-if-warnings`, ambas bibliografías y `bib/apa.csl` terminó en 0. No se volvió a renderizar ni se navegó a servicios externos.
NEXT-CLOSED {"evidence":"Cotejo de las ocho fichas, archivos y HTML con las evidencias, PLAN, política de SHA y forma de NGR. Hallazgos abiertos sobre la versión identificada, sin correcciones ni aprobación.","id":"audit-page"}

## Effects
- Auditoría de solo lectura. La única escritura del hijo es su propio estado.

## Blocker
none

## Next
none

## Status
DONE
