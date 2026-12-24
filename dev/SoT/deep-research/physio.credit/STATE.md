## Objective
Producir un candidato corregido de `_chapters/physio.credit.md`, la sección Credit del capítulo Physiology del libro HTML de NGR, con cada oración atada a la copia de su fuente y con los hallazgos de la auditoría que tocan esa sección cerrados. Es un solo texto en inglés para la lectura del owner; si lo acepta, es el espécimen de los otros cinco fragmentos. El hijo no escribe en el producto.

## Rulings
- Owner, 2026-12-24, textual de la opción que eligió, "Un fragmento como espécimen": "Un subagente (Opus, esfuerzo max) corrige solo `physio.credit.md` (73 líneas) contra las copias y cierra sus hallazgos de auditoría. Lo leés y, si lo aceptás, es el espécimen de los otros cinco. Costo esperado: 1 a 2 millones de tokens procesados." No existe un espécimen aceptado de este tipo de texto: el owner ordenó escribir este para que lo sea.
- Owner, 2026-12-24, textual de la opción que eligió, "Solo inglés": "La entrega es el fragmento en inglés tal como queda en el libro, sin traducción ni ledger de términos."
- Owner, 2026-12-24, textual: "nohagas overkill. avajza". Un solo contexto chico: lecturas por `grep -n` y rangos de líneas, nunca una copia ni un `FINDINGS.md` entero; el estado del coordinador se abre una vez, para validar el localizador. Se corrige lo que la auditoría señala y nada más.
- Owner, 2026-12-23, textual: "la audiencia es de expertos, profesores de estos cursos. los agentes deben auditar alucinaciones para evitar inferencias, esta prohibido inferirencia. cada curso, cada nota, cada parrafo debe tener una cita."
- Owner, 2026-12-23, textual: "no queremos tablas en donde las celdas tengan texto. preferimos bullets, o parrafos." Y el 2026-12-24: "hay un abuso de bullets. la idea de un bullet es una lista. cuando dentro de un bulet pones sub bullets la cagas".
- Contrato de escritura del skill `writing`. Producto: `_chapters/physio.credit.md`, que `_book/physio.qmd` incluye bajo `## Credit {#sec-physio-credit}`; libro HTML de NGR; inglés en ASCII con entidades HTML. Lector: profesores expertos de estos cursos. Propósito: "Qué créditos suman. Lo que cada unidad imprime sobre acumular créditos hacia un certificado o un título" (`dev/SoT/deep-research/PLAN.md` línea 12, plan aprobado por el owner). Unidad de análisis: el curso, como lo imprime su página; una regla de la escuela es de la escuela y se dice una vez por pestaña de universidad (`PLAN.md` línea 21), sin atribuirla al curso. Estructura: la del fragmento actual (pestañas por universidad, nombre del curso en negrita, párrafos, sin títulos propios, bullets solo para listas reales y de un nivel); es propuesta del coordinador pendiente de aprobación y aquí no se cambia. Aceptor: el owner; lo entrega el coordinador.
- Hallazgos a cerrar. `dev/SoT/deep-research/page-audit/FINDINGS.md` los describe con números de línea de un manuscrito anterior; su ubicación actual en `_chapters/physio.credit.md`:
  - línea 7: ausencia sin cita ni página acotada; a BIOS E-65C le faltan nivel y créditos y la política general admite también la modalidad sin crédito (hallazgos 2 y 6);
  - líneas 11 a 13 y 21 a 23: la misma regla de Harvard Extension School repetida en los dos cursos; el registro de BIOS E-163 no nombra la escuela (hallazgos 2 y 7);
  - línea 19: "besides the certificate in" seguido de una clave, resto de transcripción (hallazgo 8);
  - líneas 39 a 41 y 47: la regla de Florida repetida; los topes de 4 y 6 créditos en condición non-degree y la condición de nota B (hallazgos 3 y 7). Los topes están hoy en `_chapters/physio.enrollment.md` líneas 61 y 77;
  - línea 61: la exclusión de PHYSCI XL 3 para Physiological Science (hallazgo 3), a comprobar contra la fuente.
- Límites. Solo este fragmento: lo que vea mal en otros lo anota en la entrega y no lo corrige, y no mueve contenido entre fragmentos. Sin investigación nueva y sin pedidos a la red. Sin claves nuevas en `bib/references.bib`. Solo lectura en el repositorio fuera de su `write_root`. Sin Git y sin render. Sin guiones propios: usa los del skill `writing` como están. No pregunta al owner: cierra cada duda con la lectura más estrecha y la deja escrita.
- Entrega, como mensaje final, en español salvo el candidato y en este orden: las dudas, cada una como pregunta cerrada con la lectura adoptada y su recomendación; el candidato exacto que emite `audit.py deliver`; por cada cambio, la línea del fragmento actual, el hallazgo que cierra y el pasaje de la copia con archivo y líneas; las rutas del ledger, del informe de entidades y del veredicto; lo que vio mal en otros fragmentos. Los archivos de trabajo van en su `write_root`; si el harness rechaza escribir alguno, su contenido va en el mensaje final.

## Evidence and no-repeat
- Fragmento actual: `_chapters/physio.credit.md`, 73 líneas, SHA-256 `b39fb3513c805f0f3df8fd4d3fd9a103324d30b6c5e3cbb0b4ed8f3f021913d5`.
- Copias de las fuentes: `/private/tmp/claude-501/-Users-averrik-Cloud-github-var-pipe2027/50bb4939-4fd9-4735-a009-9900e1129ca7/scratchpad/physiology-credit/`. `index.tsv` tiene una línea por descarga: nombre, URL final, código HTTP y fecha UTC. El texto del que salen las citas es `NOMBRE.txt` para cada HTML y `NOMBRE.md` para cada PDF. La URL de cada clave está en `bib/references.bib`. Si esa carpeta ya no existe, la misma está en `evidence/physiology-credit.zip` (SHA-256 `7aa14aa975a0689cc75965174a667396fa4226a2c45f0aea76a1bcb424d75128`).
- Claves que cita hoy el fragmento: Harvard2026c, Harvard2026d, Harvard2026f, Harvard2026j, JHU2026b, JHU2026e, UF2026c, UF2026d, UF2026h, UCSD2026a, UCSD2026b, UCLA2026c, OSU2026a, OSU2026c, OSU2026d.
- Localizadores, no fuentes: `dev/SoT/deep-research/page-audit/FINDINGS.md` (71 líneas) y `dev/SoT/deep-research/physiology-credit/FINDINGS.md` (603 líneas, las ocho fichas con sus citas numeradas; se lee por rangos).

## Effects
none

## Blocker
none

## Next
NEXT-ID {"action":"Traer y leer continuity y writing; registrar el contrato; abrir en las copias el pasaje de cada oración; escribir el candidato en el write_root; pasar check_entities.py y audit.py deliver; entregar como mensaje final; antes de escribir DONE, traer y leer maintenance","id":"credit-candidate"}

## Status
ACTIVE
