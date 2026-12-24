## Objective
Producir un candidato corregido de `_chapters/physio.credit.md`, la sección Credit del capítulo Physiology del libro HTML de NGR, con cada oración atada a la copia de su fuente y con los hallazgos de la auditoría que tocan esa sección cerrados. Es un solo texto en inglés para la lectura del owner; si lo acepta, es el espécimen de los otros cinco fragmentos. El hijo no escribe en el producto.

## Rulings
- Owner, 2026-12-24, textual de la opción que eligió, "Un fragmento como espécimen": "Un subagente (Opus, esfuerzo max) corrige solo `physio.credit.md` (73 líneas) contra las copias y cierra sus hallazgos de auditoría. Lo leés y, si lo aceptás, es el espécimen de los otros cinco. Costo esperado: 1 a 2 millones de tokens procesados." No existe un espécimen aceptado de este tipo de texto: el owner ordenó escribir este para que lo sea.
- Owner, 2026-12-24, textual de la opción que eligió, "Solo inglés": "La entrega es el fragmento en inglés tal como queda en el libro, sin traducción ni ledger de términos."
- Owner, 2026-12-24, textual: "nohagas overkill. avajza". Se corrige lo que la auditoría señala y nada más.
- Owner, 2026-12-23, textual: "la audiencia es de expertos, profesores de estos cursos. los agentes deben auditar alucinaciones para evitar inferencias, esta prohibido inferirencia. cada curso, cada nota, cada parrafo debe tener una cita."
- Owner, 2026-12-23, textual: "no queremos tablas en donde las celdas tengan texto. preferimos bullets, o parrafos." Y el 2026-12-24: "hay un abuso de bullets. la idea de un bullet es una lista. cuando dentro de un bulet pones sub bullets la cagas".
- Contrato de escritura del skill `writing`: `dev/SoT/deep-research/physio.credit/contract.md`.

## Evidence and no-repeat
- NEXT-CLOSED {"evidence":"candidate.md SHA-256 bda9a5b2006bd37718c9a4a0467ac0117ad578ed2911dae33f37f9ae59cf4724; audit.py deliver status ready (audit SHA-256 3097f7ec814e7d34e72b23879f4199689d2e0f6490e765f217336cfb4504731a, 32 unidades, 16 hallazgos resueltos), re-observado antes de escribir DONE; entregado al coordinador como mensaje final; maintenance traído (unchanged) y leído","id":"credit-candidate"}
- Candidato: `dev/SoT/deep-research/physio.credit/candidate.md`, 63 líneas, 3637 bytes, SHA-256 `bda9a5b2006bd37718c9a4a0467ac0117ad578ed2911dae33f37f9ae59cf4724`; `delivered.md` es la salida de `audit.py deliver`, idéntica byte a byte.
- Evidencia junto al candidato: `contract.md`, `provenance.md`, `candidate.entities.txt` (0 siglas, nombres o números sin fuente; 7 banderas de registro resueltas), `formal.md`, `audit.json`, `verdict.txt`, `baseline.md` (igual al producto).
- Producto sin tocar: `_chapters/physio.credit.md` SHA-256 `b39fb3513c805f0f3df8fd4d3fd9a103324d30b6c5e3cbb0b4ed8f3f021913d5`, re-observado.
- Copias de las fuentes: `/private/tmp/claude-501/-Users-averrik-Cloud-github-var-pipe2027/50bb4939-4fd9-4735-a009-9900e1129ca7/scratchpad/physiology-credit/`; las 16 citadas son idénticas a sus miembros de `evidence/physiology-credit.zip` (SHA-256 `7aa14aa975a0689cc75965174a667396fa4226a2c45f0aea76a1bcb424d75128`), con sus hashes en `formal.md`.
- Dudas entregadas al coordinador, cada una con lectura adoptada y recomendación: (1) regla de la unidad al comienzo de las pestañas con dos cursos; (2) cadena de BIOS E-163 hacia Harvard Extension School con Harvard2026k; (3) certificado de Medical Anatomy and Physiology nombrado sin su vínculo con los cursos (UF2026b); (4) estado de crédito de BIOS E-163; (5) certificados que también lista el registro de BIOS E-65C.

## Effects
none

## Blocker
none

## Next
none

## Status
DONE
