## Objective
Auditar el dashboard de Ariadne que armó Codex y entregar la lista de sus defectos en `dev/SoT/deep-research/reader.audit/FINDINGS.md`. El dashboard es el visor de `~/github/projects/ariadne`: `reader.html`, `reader.css`, `reader.js`, `build.R`, `check.R` y el HTML generado `site/index.html`. Es una auditoría de solo lectura: no se rediseña ni se corrige nada. El informe es para la sesión coordinadora (`pipe2027-23`) y para el agente que después diseñe el dashboard nuevo sobre la base de datos ariadneX.

## Rulings
- Owner, 2026-12-29, textual, a la sesión coordinadora: "ademas, necesito que coordines con otro agente la revision y ajuste del dashboard quearmo codex, que no me gusta. Tarea para otro agente : tiene muchos defectos. puedes poner a una gente a auditar? usa el estilo de programacioj robusto que implementamos en otros dashboards como el de newmark (~/github/libraries/newmark  o ~/github/libraries/gmdb) , que tienen codigo robusto en R y javascript. y estilos y cosas mc ompactas. aqui no se si aplican esas reglas pero quiero que inagente de este repo empiece a disenarlo uan vez que vos tengas la base de datos disanda". Efecto para este hijo: auditar el visor de Codex contra las reglas de la casa y contra el estilo de los dashboards de newmark y de gmdb, y decir cuáles de esas reglas aplican acá y cuáles no, con la razón. El diseño nuevo es de otro agente, después.
- Owner, 2026-12-29, textual, cuando la coordinadora lanzó esta auditoría con un subagente Opus: "no. opus no. es un idiota. lanza codex y lanza fable". Efecto: la coordinadora paró a ese subagente, que no había escrito nada, y esta auditoría la hace Codex. Fable empieza en paralelo el diseño del dashboard nuevo, en `dev/SoT/deep-research/dashboard.design/`; no se lo espera ni se le escribe.
- Owner, 2026-12-29, textual, sobre el mismo visor: "La aplicaicon que diceno codex no funciona bien. ademas no tiene formatos que usamos aqui".
- Owner, palabras suyas citadas en `~/github/projects/ariadne/dev/bugs/BUG-ARIADNE-INTERFAZ-SIN-RESPALDO-20261228.md` y en `~/github/projects/ariadne/dev/handoff/HANDOFF-ARIADNE-20261228.md`: «no inventes logos»; «Si cambias textos o contenidos, debo auditar millones de páginas»; «si, la materia es la unidad central. pero tambien quiero poder entrar por carrera, por universidad o por curso.». La audiencia es experta y la interfaz va en inglés.
- Reglas de trabajo del owner que rigen a este hijo: nada inferido, cada hallazgo cita el archivo y las líneas leídas en esta sesión; ningún pedido a la web; solo lectura fuera de `dev/SoT/deep-research/reader.audit/`; no se corre `build.R` ni nada que escriba en Ariadne; sin commit ni push; no se lanzan otros agentes; el informe va en castellano, breve, con palabras simples, sin tablas con texto en las celdas y con listas de un solo nivel.
- Skills que este hijo trae y lee antes de juzgar código, con el comando del catálogo: `continuity`, `code` con `references/cards.md` y `references/review.md`, y `r`. No hay skill aprobado de JavaScript: el JavaScript se juzga con `code` y con lo que hagan los dashboards de referencia.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"El informe dev/SoT/deep-research/reader.audit/FINDINGS.md identifica siete defectos, el contraste con newmark y gmdb, las reglas aplicables a ariadneX, los aciertos y los límites. Pandoc lo leyó sin advertencias. La entrega audit.py deliver coincidió con el archivo, SHA-256 37bac2e628fa260c15a993b18cad1e7dfdeb06284ce2ebf1dd5bafd50afc884a.","id":"reader-audit"}
- Delegación exacta verificada en `dev/SoT/deep-research/STATE.md:753-755`. Visor de Ariadne en `dev`, `157bdf69999bde3aee80c4e57d278edee8c71522`, edición `28dfad5`. Se leyó el HTML por tramos. Las pruebas locales de las funciones en Node están en `FORMAL.md`. Sin navegador, sin ejecutar build.R o check.R, sin cambios en los repositorios revisados.
- La evidencia de `writing` queda aquí en `CONTRACT.md`, `draft.md` (versión previa para el cotejo editorial), `PROVENANCE.md`, `FINDINGS.md.entities.txt` (avisos resueltos en PROVENANCE), `FORMAL.md`, `audit.json` y `verdict.json`. Se observó `ready` para 10 bloques, 4 ajustes de redacción resueltos, SHA-256 de la auditoría c6a45f4538d4d83b354a00a41fb8914fd686551d5c8f649cc11f234d132d0d18. Es un control de entrega del texto. La aceptación del titular y las correcciones del visor quedan fuera de la delegación.

## Effects
- Informe y comprobaciones en `dev/SoT/deep-research/reader.audit/`. Se deja la carpeta para el join de la coordinación según `maintenance`. Sin commit ni push.

## Delegations
none

## Blocker
none

## Next
none

## Status
DONE
