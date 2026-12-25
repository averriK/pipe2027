## Objective
Leer en frío el relevo de `dev/SoT/deep-research/PLAN.md` (sección 7) como lo haría la sesión que lo recibe, sin conversación ni memoria previas, y decir qué no se puede ejecutar como está escrito. No se ejecuta ninguna tarea del relevo. El producto es `dev/SoT/deep-research/handoff-audit/FINDINGS.md`.

## Rulings
- Owner, 2026-12-25, textual: "cuando terminen los nueve subagentes vamos a pasarle un handoff a otra sesion fable. esa sesion fable ser ad eotra organizacion y no se si tendra acceso a tu memoria. asegurate que el plan esta detalado, que preparas unhandoff que oblige a leer contextos que no tiene."
- Owner, regla vigente en el estado del coordinador: una auditoría "con codex" se corre con `codex exec` y el modelo de su configuración.
- Qué se hace, en este orden:
  1. Leer el mensaje de arranque (sección 7.6 del plan) y seguir la lectura obligatoria de 7.1 en su orden. Por cada ítem: si existe, si se puede leer y si da lo que el plan dice que da.
  2. Hacer las comprobaciones de 7.2 que son de solo lectura.
  3. Para cada tarea de 7.3 A y B, decir si un agente que solo leyó eso puede ejecutarla sin suponer nada: qué dato, regla, ruta, comando o decisión falta; qué es ambiguo; qué contradice a `dev/SoT/deep-research/STATE.md`, a `dev/SoT/deep-research/a1.rules.md`, a las carpetas `dev/SoT/deep-research/a1.*` o al libro. Para la unión de los lotes se miran los archivos reales de los nueve lotes (nombres de fragmento, etiquetas de pestaña, forma de los `PENDING.md` y `UNASSIGNED.md`, claves y URL de los `references.add.bib`) y se dice dónde el procedimiento escrito no alcanza o choca con lo que hay.
  4. Decir qué regla del owner que el estado registra aplica al relevo y no está en el plan.
- No se corrige nada, no se une nada, no se renderiza, no se toca el libro, ni Git, ni la red. Solo se escribe dentro de `dev/SoT/deep-research/handoff-audit/`. No se lee `dev/SoT/deep-research/scale-audit/` ni las demás carpetas cerradas.
- Producto: `FINDINGS.md`, en español, breve y sin tablas con texto en las celdas. Hallazgos numerados, del más grave al menos grave, cada uno con archivo y línea, qué falla al ejecutar y la corrección mínima. Al final, lo que está bien y no se toca. Sin hallazgos de estilo ni de redacción.
- El hijo no pregunta al owner.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Lectura en frío de PLAN.md:179-252 terminada. Comprobaciones locales de 7.2 y contraste de A y B con los nueve lotes. FINDINGS.md escrito y releído con 11 hallazgos y las comprobaciones favorables.","id":"handoff-cold-read"}
- Lectura de PLAN.md:242-252,183-203 y sus entradas. En dev, HEAD 043f3e0, el árbol contiene el trabajo sin commit. El validador de 7.2 dio ok y ACTIVE. Los nueve estados dicen DONE y constan en STATE.md:100-108 como DELEGATION-DONE. No se hizo join.
- El cierre de PLAN.md:106,216 omite el destino de a1.rules.md:45. Hay siete registros en los UNASSIGNED.md de a1.jhu:1-2, a1.columbia:1-3, a1.queens:1 y a1.oregon:1. Leídos los 117 fragmentos y los nueve references.add.bib. Las 103 entradas nuevas y las 175 de bib/references.bib no repiten claves ni URL literales.

## Effects
- `dev/SoT/deep-research/handoff-audit/FINDINGS.md` (SHA-256 `8f3200dfe475b3abdd67229b1210a6e6629b457bd48214fb006a0ab3f429307a`). El cierre literal omite los sin asignar y mezcla unidades de recuento. Sin integración, render, correcciones al plan ni mutaciones de Git. La carpeta queda para el join del coordinador.

## Blocker
none

## Next
none

## Status
DONE
