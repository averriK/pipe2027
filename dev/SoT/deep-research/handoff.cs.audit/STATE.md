## Objective
Probar en frío, como la sesión que lo recibe y sin conversación ni memoria previas, el relevo de la rama CS (`dev/handoff/HANDOFF-CS-20261226.md`) y su mensaje de arranque: decir si con eso y con el estado del coordinador un agente sabe qué leer, qué está hecho y dónde, qué falta escribir, qué falta investigar, cómo se escribe y cómo convive con la otra sesión que trabaja en la misma copia; o si repetiría trabajo, perdería datos o pisaría a la otra sesión. No se ejecuta ninguna tarea del relevo. El producto es `dev/SoT/deep-research/handoff.cs.audit/FINDINGS.md`.

## Rulings
- Owner, 2026-12-26, textual, a la sesión coordinadora (`pipe`), que escribió el relevo: "dudo de tu handoff. auditalo con codex para ver si funcionara sin contexto". Antes, a la misma sesión, sobre lo que la sesión nueva tiene que poder responder: "tendra todo el cotnexto? sara que leer, que escribir, como escribir? que escrbio? qu ele falta escribir? que le falta investigar?". Y sobre el relevo: "deja claro que seran dos sesiones trabajando en paralelo aqui".
- Owner, regla vigente en el estado del coordinador: una auditoría "con codex" se corre con `codex exec` y el modelo de su configuración. Nadie audita lo propio: el relevo lo escribió `pipe`.
- Qué se hace, en este orden:
  1. Leer solo el mensaje de arranque: el texto citado con `>` bajo `## Mensaje de arranque` de `dev/handoff/HANDOFF-CS-20261226.md`, desde esa línea hasta el final, sin abrir el resto del archivo. Antes de abrir cualquier otro archivo, escribir en `FINDINGS.md`, bajo "Lo que dice el mensaje solo", qué entendiste: qué está hecho y en qué ruta, qué no existe, qué harías primero, qué saldrías a buscar fuera del repositorio y qué harías respecto de la otra sesión. Ese texto no se corrige después.
  2. Hacer en solo lectura, como la haría la sesión que recibe el relevo, la «Lectura obligatoria» del relevo (pasos 3 a 9; los pasos 1, 2 y 10 son reglas y skills que cada agente trae por su cuenta y no se auditan) y las comprobaciones de «Arranque» que no escriben nada (el render no se corre). Por cada paso: si la ruta existe, si contiene lo que el relevo dice y cuántas líneas y bytes se leen. Dar el total de la lectura.
  3. Cotejar con el repositorio, por comando y con salida acotada, las afirmaciones medibles de «Estado al cerrar» y de «Inventario»: los cursos por materia y universidad, los archivos y recuentos de cada carpeta de lote, las claves de cita libres, las filas de los ledgers, las carpetas de copias y sus índices, y las páginas de `html/` sin renderizar. Listar solo lo que no coincide.
  4. Por cada una de las siete «Tareas»: las tres primeras acciones concretas que harías con lo leído; cada insumo que necesitás, con su ruta o "no está dicho"; qué podrías creer que falta y salir a buscar, bajar o correr otra vez cuando ya está en el repositorio, con su ruta; y qué falta de verdad sin que el relevo lo diga. Para la tarea 1, comprobar si el oráculo que describe se puede armar con lo que hay (los cinco guiones, `scripts/lot/block.py`, los índices de las copias). Para la 2 y la 3, si el insumo que nombra existe y alcanza.
  5. Responder, solo con los documentos y con archivo y línea, las seis preguntas del owner: si tiene todo el contexto, qué leer, qué escribir, cómo escribir, qué se escribió, qué falta escribir y qué falta investigar. En "cómo escribir" (la forma de un bloque, la cita en cada línea, el idioma, los títulos, las tablas, el método de un lote, los nombres) decir qué no se alcanza desde la lectura obligatoria y dónde se contradicen `dev/SoT/deep-research/route.rules.md`, `dev/skills/studyplan/SKILL.md`, `scripts/lot/block.py` y los bloques de `_chapters/`.
  6. Dos sesiones: decir, solo con el relevo y el estado, qué hace la sesión de CS antes de un stage, de un render, de una corrida del registro de fuentes y de escribir un archivo común; de quién es el `Next`; y qué hace después de una compactación. Marcar toda contradicción entre el relevo y el estado (rulings, el bullet de coordinación de Effects y el `Next`), y todo lo que un agente que siga el estado al pie de la letra haría contra lo que dice el relevo.
  7. Decir qué frase del mensaje de arranque o del relevo es falsa, vencida o ambigua, o empuja a repetir trabajo o a pisar a la otra sesión.
- Topes de costo, obligatorios. Si algo no entra en ellos queda como no verificado con su motivo; no se amplía el método.
  - Sin red de ningún tipo: sin `curl`, sin navegador, sin búsqueda web. No se corre `checks/sources.R` (pide páginas), ni `ngr`, ni `Rscript scripts/setup/chapters.R`, ni ningún guion de lote.
  - Sin mutaciones de Git. De Git solo `git log`, `git rev-parse`, `git ls-files`, `git show --stat` y `git diff --stat`.
  - Se escribe solo dentro de `dev/SoT/deep-research/handoff.cs.audit/`: este estado y `FINDINGS.md`. No se corrige el relevo, el estado del coordinador, el plan ni ningún otro archivo. No se le escribe a ninguna otra sesión.
  - Cada comando imprime 120 líneas como máximo. Ningún archivo de más de 200 KB se lee entero. Bajo `evidence/` solo `ls`, `wc -l` y las dos primeras líneas de un índice. De `_chapters/`, hasta seis bloques, 40 líneas de cada uno; lo demás por recuento.
  - Del plan (`dev/SoT/deep-research/PLAN.md`) solo las secciones 5, 8 y 9. De los `FINDINGS.md` de otros hijos solo `dev/SoT/deep-research/sources.audit/FINDINGS.md`. No se leen `dev/SoT/deep-research/handoff-audit/`, `prompt-test/` ni `scale-audit/`, `kb/A1/`, las carpetas de la pre-investigación, los datos crudos de commits anteriores, las transcripciones ni la memoria de `~/.claude/`.
  - 60 comandos como máximo.
- Producto: `FINDINGS.md`, en español, sin tablas con texto en las celdas, en 150 líneas como máximo. Primero "Lo que dice el mensaje solo". Después el dictamen en un párrafo: funciona sin contexto, funciona con estas correcciones, o no funciona. Después los hallazgos numerados, del más grave al menos grave, cada uno con archivo y línea, qué haría mal un agente sin contexto (trabajo repetido, dato perdido, la otra sesión pisada) y la corrección mínima. Después las seis respuestas del paso 5 y el total de lectura del paso 2. Al final, lo que está bien y no se toca. Sin hallazgos de estilo ni de redacción. El mismo informe va en el mensaje final.
- El hijo no pregunta al owner.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"2026-12-26, dev en 6eb9bf4. Los siete pasos produjeron dev/SoT/deep-research/handoff.cs.audit/FINDINGS.md. Relectura exacta del archivo, 76 líneas, primer apartado intacto, ocho hallazgos, siete tareas, seis respuestas y ninguna tabla. Prueba documental, sin ejecutar las tareas del relevo.","id":"handoff-cs-cold-test"}
- Dictamen de esta prueba de recepción, sin aceptación del owner ni cambios al relevo. Funciona con correcciones. El cruce de los repartos y la lectura de los guiones muestran que Harvard pierde una asignación de CSCI E-120 y que Oregon e Illinois necesitan distinguir lo generado de lo unido. La coordinación de STATE.md:315 contradice el relevo y el ruling de la línea 49. No repetir la prueba sobre esta misma versión.
- Alcance y límites en FINDINGS.md, apartados «Lectura y límites» y «Lo que está bien y no se toca». No se ejecutaron guiones del proyecto, render, pedidos a fuentes ni mutaciones de Git.
- Las dos pruebas del relevo del 2026-12-25 (`dev/SoT/deep-research/handoff-audit/` y `dev/SoT/deep-research/prompt-test/`) fueron sobre otro relevo, la sección 7 del plan, y no se repiten ni se leen.

## Effects
- Informe en `dev/SoT/deep-research/handoff.cs.audit/FINDINGS.md`. La carpeta de la delegación queda para el join del coordinador conforme a maintenance.

## Delegations
none

## Blocker
none

## Next
none

## Status
DONE
