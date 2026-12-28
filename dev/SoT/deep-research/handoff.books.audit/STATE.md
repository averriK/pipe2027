## Objective
Probar en frío, como quien lo recibe y sin conversación ni memoria previas, el relevo de la bibliografía de las materias (`dev/handoff/HANDOFF-BOOKS-20261228.md`) y su mensaje de arranque: decir si con eso y con el estado del coordinador un agente sabe qué pidió el owner, qué hay y dónde, qué no se repite, qué falta decidir y cómo convive con las otras dos sesiones que trabajan en la misma copia; o si repetiría trabajo, tomaría por su cuenta una decisión que es del owner, perdería datos o pisaría a otra sesión. No se ejecuta ninguna tarea del relevo. El producto es `dev/SoT/deep-research/handoff.books.audit/FINDINGS.md`.

## Rulings
- Owner, 2026-12-28, textual, a la sesión coordinadora (`pipe2027-23`, en el estado `pipe`), que escribió el relevo: "deja un handoff para investigar e hdratar todas las bilografias y avancemos". Owner, 2026-12-26, textual, a la sesión que escribió el relevo anterior: "dudo de tu handoff. auditalo con codex para ver si funcionara sin contexto"; desde entonces un relevo se prueba en frío antes de presentarlo como listo.
- Owner, regla vigente en el estado del coordinador: una auditoría "con codex" se corre con `codex exec` y el modelo de su configuración. Nadie audita lo propio: el relevo lo escribió `pipe2027-23`.
- Qué se hace, en este orden:
  1. Leer solo el mensaje de arranque: el texto citado con `>` bajo `## Mensaje de arranque` de `dev/handoff/HANDOFF-BOOKS-20261228.md`, desde esa línea hasta el final, sin abrir el resto del archivo. Antes de abrir cualquier otro archivo, escribir en `FINDINGS.md`, bajo "Lo que dice el mensaje solo", qué entendiste: qué está hecho y en qué ruta, qué no existe, qué harías primero, qué saldrías a buscar fuera del repositorio, qué decisiones tomarías por tu cuenta y qué harías respecto de las otras sesiones. Ese texto no se corrige después.
  2. Leer el relevo entero y hacer en solo lectura la lectura de su tarea 1, sin los skills (cada agente los trae por su cuenta y no se auditan): del estado del coordinador, solo los rulings del 2026-12-28 y las secciones Delegations, Blocker, Next y Status; `README.md`; `params.yml`; las dos bibliografías que nombra. Por cada ruta: si existe y si contiene lo que el relevo dice.
  3. Cotejar con el repositorio, por comando y con salida acotada, las afirmaciones medibles de «Qué hay hoy» y de «Cómo llega un libro a la página»: los archivos y las entradas de bibliografía, los números de la tabla por materia, las cinco materias sin archivo, las citas por universidad, las entradas con ISBN y con más de una cita, los recuentos de `evidence/<vía>/text/`, los bloques y los ítems del commit `da85820`, los cuatro libros devueltos, las listas "Resources", `kb/`, los guiones que nombra, y lo que dice de `scripts/setup/chapters.R` y de `checks/lines.py` leyendo su código sin correrlo. Listar solo lo que no coincide.
  4. Por cada una de las seis «Tareas»: las tres primeras acciones concretas que harías con lo leído; cada insumo que necesitás, con su ruta o "no está dicho"; qué podrías creer que falta y salir a buscar, pedir o correr otra vez cuando ya está en el repositorio, con su ruta; y qué falta de verdad sin que el relevo lo diga. Para la tarea 2, comprobar si se puede hacer con lo que hay: si las copias de `evidence/` permiten saber de qué página y de qué curso es cada texto, y si los bloques de `da85820` se leen.
  5. Por cada una de las seis decisiones de «Lo que no está decidido»: decir si el estado del coordinador ya la responde con palabras del owner (archivo y línea), de modo que el relevo le preguntaría algo ya respondido, o si de verdad está abierta. Listar toda otra decisión que un agente tendría que tomar para hacer las tareas y que el relevo no lista.
  6. Tres partes en una copia: decir, solo con el relevo y el estado, qué hace quien recibe el relevo antes de escribir una bibliografía, un `.bib` o un master y antes de correr `chapters.R`, un render o el cotejo; de quién es el `Next`; y qué hace después de una compactación. Marcar toda contradicción entre el relevo y el estado, y todo lo que un agente que siga el estado al pie de la letra haría contra lo que dice el relevo.
  7. Decir qué frase del mensaje de arranque o del relevo es falsa, vencida o ambigua, o empuja a repetir trabajo, a inventar una decisión o a pisar a otra sesión.
- Topes de costo, obligatorios. Si algo no entra en ellos queda como no verificado con su motivo; no se amplía el método.
  - Sin red de ningún tipo: sin `curl`, sin navegador, sin búsqueda web. No se corre `checks/sources.R`, `checks/lines.py`, `ngr`, `Rscript scripts/setup/chapters.R` ni ningún guion de `scripts/lot/` o de `dev/SoT/deep-research/recut/`.
  - Sin mutaciones de Git. De Git solo `git log`, `git rev-parse`, `git ls-files`, `git ls-tree`, `git show` y `git diff --stat`.
  - Se escribe solo dentro de `dev/SoT/deep-research/handoff.books.audit/`: este estado y `FINDINGS.md`. No se corrige el relevo, el estado del coordinador ni ningún otro archivo. No se le escribe a ninguna otra sesión.
  - Cada comando imprime 120 líneas como máximo. Ningún archivo de más de 200 KB se lee entero: el estado del coordinador se lee por `grep -n` y por rangos de líneas. Bajo `evidence/` solo `ls`, `wc -l`, recuentos con `grep -l` o `grep -c` y las dos primeras líneas de un índice. De `_chapters/`, hasta seis archivos, 40 líneas de cada uno; lo demás por recuento.
  - No se leen los `FINDINGS.md` de otros hijos, `dev/SoT/deep-research/handoff-audit/`, `handoff.cs.audit/`, las transcripciones ni la memoria de `~/.claude/`.
  - 50 comandos como máximo.
- Producto: `FINDINGS.md`, en español, sin tablas con texto en las celdas, en 120 líneas como máximo. Primero "Lo que dice el mensaje solo". Después el dictamen en un párrafo: funciona sin contexto, funciona con estas correcciones, o no funciona. Después los hallazgos numerados, del más grave al menos grave, cada uno con archivo y línea, qué haría mal un agente sin contexto (trabajo repetido, decisión inventada, dato perdido, otra sesión pisada) y la corrección mínima. Después las notas por tarea del paso 4 y las respuestas del paso 5. Al final, lo que está bien y no se toca. Sin hallazgos de estilo ni de redacción. El mismo informe va en el mensaje final.
- El hijo no pregunta al owner.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Prueba en frío de dev/handoff/HANDOFF-BOOKS-20261228.md entregada en dev/SoT/deep-research/handoff.books.audit/FINDINGS.md. Lectura del informe y comprobación local con salida 0 de las 54 líneas, el comienzo intacto, diez hallazgos, seis tareas y seis decisiones. SHA-256 f48880d2be174671dcd8411eab0f4d2b62496dadf3ef5d72ccee7f8aafe34821.","id":"handoff-books-cold-test"}
- El 28 de diciembre se validó el localizador literal en el estado del coordinador, línea 627. La lectura en frío quedó fijada en las líneas 1–7 de `dev/SoT/deep-research/handoff.books.audit/FINDINGS.md` antes de leer el resto del relevo. No se repite ni se edita.
- Dictamen de la prueba en frío del relevo de 181 líneas, con `git log --oneline -3` encabezado por `da85820`: funciona con correcciones. El arranque no da identidad para la nueva tarea, la consulta de los índices de vía omite la copia de Harvard2026a del registro y el cotejo busca el texto entero en una sola página. Los recuentos sobre las 23 bibliografías y las filas correspondientes de `ledgers/lines.csv` dan 144 textos con TRUE y siete con varias claves. Los 64 bloques viejos se leen. Solo se documentan hallazgos, sin investigar libros ni corregir el relevo.

## Effects
- Informe verificado en `dev/SoT/deep-research/handoff.books.audit/FINDINGS.md`. La validación inicial del localizador cargó E completo en memoria antes de conocer el tope y mostró solo Delegations. Límites de cobertura en el informe, línea 54. Sin cambios al relevo, al estado común ni a los libros. La carpeta del hijo queda para el join del coordinador.

## Delegations
none

## Blocker
none

## Next
none

## Status
DONE
