# writing-physio-credit-candidate-20261224

## Product and surfaces
- Producto: `_chapters/physio.credit.md` (73 líneas, SHA-256 `b39fb3513c805f0f3df8fd4d3fd9a103324d30b6c5e3cbb0b4ed8f3f021913d5`), sección Credit del capítulo Physiology.
- Llamador: `_book/physio.qmd` línea 7 `## Credit {#sec-physio-credit}` y línea 9 `{{< include /_chapters/physio.credit.md >}}`.
- Formato: libro HTML de NGR. Idioma: inglés en ASCII con entidades HTML. Sin gemelo en español (owner, "Solo inglés").
- Línea de base preservada para la auditoría: `baseline.md` en esta carpeta, copia byte a byte del producto.

## Reader and purpose
- Lector: profesores expertos de estos cursos (owner, 2026-12-23).
- Propósito: "Qué créditos suman. Lo que cada unidad imprime sobre acumular créditos hacia un certificado o un título" (`dev/SoT/deep-research/PLAN.md:12`).

## Sources
Clase de todas: fuente externa con autoridad sobre su propia oferta, leída en la copia que el owner nombró ("Zip en el repo, fuera de Git", estado del coordinador línea 21). Ubicación leída: `/private/tmp/claude-501/-Users-averrik-Cloud-github-var-pipe2027/50bb4939-4fd9-4735-a009-9900e1129ca7/scratchpad/physiology-credit/`. Cada archivo citado tiene el mismo SHA-256 que su miembro `physiology-credit/<nombre>` de `evidence/physiology-credit.zip` (zip SHA-256 `7aa14aa975a0689cc75965174a667396fa4226a2c45f0aea76a1bcb424d75128`), comprobado en esta sesión con `unzip -p`. Nivel de acceso: lectura dirigida (grep -n y rangos de líneas) del texto extraído.
- Harvard2026d, `harvard-cb-e65c.txt`: líneas 1-36 y 44-90; grep de "credit" sin aciertos en el .txt y en `harvard-cb-e65c.html`.
- Harvard2026j, `harvard-cb-e163.txt`: líneas 19, 35-37 y 104-129.
- Harvard2026k, `harvard-cb-program-tbs.txt`: líneas 1-30 (clave existente; nueva en este fragmento).
- Harvard2026f, `harvard-hes-take-a-course.txt`: línea 209.
- Harvard2026c, `harvard-hes-credit-level.txt`: líneas 37, 41, 45-47, 55 y 59.
- JHU2026b, `jhu-ep-abe-courses.txt`: línea 15.
- JHU2026e, `jhu-ep-admission.txt`: línea 52.
- UF2026c, `uf-msol-nondegree.txt`: líneas 348-382 y 414-433.
- UF2026d, `uf-gms6440-syllabus.md`: línea 13.
- UF2026h, `uf-gms6474-syllabus.md`: línea 13.
- UCSD2026a, `ucsd-biol-x40340.txt`: líneas 35 y 55-64.
- UCSD2026b, `ucsd-academic-information.txt`: línea 21.
- UCLA2026c, `ucla-physci-xl3.txt`: líneas 23-25, 49 y 89.
- OSU2026a, `osu-ecampus-bi254.txt`: línea 134.
- OSU2026c, `osu-ecampus-ap-micro.txt`: líneas 27-46 y 119.
- OSU2026d, `osu-ecampus-nondegree.txt`: línea 128.
- Leídas como contexto, no citadas: `harvard-pll-e65c.txt` (Harvard2026a) línea 5; `uf-msol-cert-map.txt` (UF2026b) líneas 410-439; `uf-msol-gms6440.txt` (UF2026a) líneas 343-382.
- Localizadores, no fuentes: `dev/SoT/deep-research/page-audit/FINDINGS.md` líneas 13-22 y 37-56; `dev/SoT/deep-research/physiology-credit/FINDINGS.md` líneas 48, 52, 73, 81-83, 114-115, 273, 358-359, 473, 479, 577 y 580; `_chapters/physio.enrollment.md` líneas 57-88.

## Accepted specimen
- Ninguno. Estado del hijo, regla del owner del 2026-12-24: "No existe un espécimen aceptado de este tipo de texto: el owner ordenó escribir este para que lo sea."

## Unit of analysis
- El curso, como lo imprime su página. Una regla de la escuela es de la escuela y se dice una vez por pestaña de universidad (`PLAN.md:21`), sin atribuirla al curso.

## Language direction
- Inglés, escrito directamente desde las copias en inglés; sin ledger de términos (owner, "Solo inglés").

## Length and structure
- Largo de revisor; se corrige lo que la auditoría señala y nada más (owner, "nohagas overkill. avajza").
- Estructura del fragmento actual: pestañas por universidad, nombre del curso en negrita, párrafos, sin títulos propios, bullets solo para listas reales y de un nivel. Es propuesta del coordinador pendiente de aprobación y no se cambia.
- Ubicación adoptada para la regla de la escuela en las pestañas con dos cursos (Harvard, Florida): un párrafo al comienzo de la pestaña, antes del primer curso. Queda como duda para el owner.

## Acceptor and delivery order
- Acepta el owner; entrega el coordinador. Un solo texto; si lo acepta, es el espécimen de los otros cinco fragmentos.

## Exclusions
- "La entrega es el fragmento en inglés tal como queda en el libro, sin traducción ni ledger de términos."
- "no queremos tablas en donde las celdas tengan texto. preferimos bullets, o parrafos."; "hay un abuso de bullets. la idea de un bullet es una lista. cuando dentro de un bulet pones sub bullets la cagas".
- "esta prohibido inferirencia. cada curso, cada nota, cada parrafo debe tener una cita."
- Límites del estado: solo este fragmento; sin investigación nueva ni red; sin claves nuevas en `bib/references.bib`; solo lectura fuera del write_root; sin Git y sin render; sin guiones propios.

## Findings to close (from the child state)
- H1, línea 7: ausencia sin cita ni página acotada; a BIOS E-65C le faltan nivel y créditos y la política general admite también la modalidad sin crédito (hallazgos 2 y 6).
- H2, líneas 11-13 y 21-23: la misma regla de Harvard Extension School repetida; el registro de BIOS E-163 no nombra la escuela (hallazgos 2 y 7).
- H3, línea 19: "besides the certificate in" seguido de una clave (hallazgo 8).
- H4, líneas 39-41 y 47: la regla de Florida repetida; topes de 4 y 6 créditos en condición non-degree y la condición de nota B (hallazgos 3 y 7).
- H5, línea 61: exclusión de PHYSCI XL 3 para Physiological Science (hallazgo 3), a comprobar contra la fuente.
