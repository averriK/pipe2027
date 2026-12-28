## Objective
Hacer, sin web, la segunda mitad de la tarea 2 del relevo `dev/handoff/HANDOFF-BOOKS-20261228.md`: hallar los libros que imprimen las páginas ya guardadas y los bloques viejos del commit `da85820` y que no llegaron a ninguna bibliografía `_chapters/<clave>.bibliography.md`. No se pide ninguna página y no se cambia ningún archivo del libro. El producto queda en `dev/SoT/deep-research/books.2/`: `missing.tsv` y `FINDINGS.md`.

## Rulings
- Owner, 2026-12-28, textual, a la sesión coordinadora (`pipe2027-23`, en el estado común `pipe`): "los libros deberians er bibliografias por materia, no por cusrso. […] los libos sonniversales, si un curso las usdeclaraa, y otro no las declara, asumimos que las usa. las bibliografia la declaramos por materia" y "dejamos en blanco esa bibliografias y un handoff par aun agente que investigue los liros. los libros no son patrimonio de la universidad, ni del curso ni del proesor. son el estado del arte. otro research puede hidratar eso. deja un handoff para investigar e hdratar todas las bilografias y avancemos". Después: "lanzo un agente aqui para el relevo? tenemos dos agentes ahora: tu y pipe #2."; el coordinador le respondió que lanza él los agentes, primero las tareas sin web.
- Ejecutor: un subagente Claude Opus con esfuerzo máximo. Costo dicho al owner para las dos delegaciones sin web juntas: 300 a 600 mil tokens.
- Lectura, en este orden: este estado; el relevo entero, con atención a «Lo que está guardado y hay que mirar antes de pedir nada»; del estado común (`dev/SoT/deep-research/STATE.md`, de unos 400 KB: nunca entero) solo los rulings del 2026-12-28, ubicados con `grep -n` y leídos por rangos de líneas; las 23 bibliografías. Los skills se traen con el comando del catálogo y se leen en su copia: `continuity` antes de escribir este estado; `code` con `references/cards.md` y `python` antes de escribir un guion; `maintenance` antes de un `DONE`.
- Qué se hace:
  1. Bloques viejos. Los 64 bloques `<materia>.bibliography.<Clave>.md` del commit `da85820` (`git ls-tree --name-only da85820 _chapters/`, `git show da85820:_chapters/<archivo>`) tienen 365 ítems, cada lista bajo el nombre de su curso en negrita y con un rótulo. Clasificar cada ítem en una de cuatro clases: está en la bibliografía de hoy de su materia (el mismo ISBN, o el mismo texto sin comillas ni espacios); es un aviso descartado (lo toma la constante `NOTICE` de `dev/SoT/deep-research/recut/cut.py` o la de `books.py`); está bajo el rótulo "Resources" de UOC, que queda fuera de este trabajo; o falta. Dar el recuento de las cuatro clases y listar los que faltan.
  2. Copias guardadas. En los textos `evidence/<vía>/text/*.txt` de las vías que nombra el relevo, y en las copias del registro `evidence/sources/2026-12-26/` si entra en los topes, ubicar los libros que imprime cada página: los renglones con ISBN y, donde no hay ISBN, los pasajes que siguen a `textbook`, `required text`, `required reading`, `reading list` o `bibliograf`. Por cada libro impreso: si está en alguna bibliografía de hoy (el mismo ISBN, o el mismo texto) o no.
  3. De cada libro que no está, decir de qué página es (la dirección, por el `index.tsv` de su vía o por el registro), su clave de cita si la página tiene una en `bib/<Clave>.bib`, y de qué curso y materia es, cruzando la dirección, la clave, los bloques viejos y `courses.tsv`. El vínculo con el curso se marca `sure`, `doubtful` o `unknown`; no se asigna por parecido.
  4. `missing.tsv`: una fila por libro impreso que no está en ninguna bibliografía, separada por tabuladores, sin comillas, con estas columnas: `source` (`block` o `copy`); `path` (el bloque de `da85820` o el archivo de texto); `line`; `url`; `key`; `university`; `course`; `subject`; `link`; `isbn`; `text` (como lo imprime la página).
  5. Nada se completa de memoria: un libro entra a `missing.tsv` solo con el texto que imprime la página y su ruta.
  6. `FINDINGS.md`, en español, en 80 líneas como máximo y sin tablas con texto en las celdas: el recuento del paso 1; por vía, cuántos textos se miraron, cuántos libros imprimen y cuántos no están en una bibliografía; por materia, cuántos libros faltan; los vínculos dudosos; y lo que no se pudo mirar, con su motivo. El mismo informe va en el mensaje final.
- Topes, obligatorios. Lo que no entra queda como no hecho con su motivo; no se amplía el método.
  - Sin red de ningún tipo.
  - No se corre `Rscript scripts/setup/chapters.R`, `checks/lines.py` sobre `ledgers/lines.csv`, `checks/sources.R`, `ngr` ni ningún guion de `scripts/lot/` o de `dev/SoT/deep-research/recut/`. Leer su código y sus constantes sí.
  - Sin mutaciones de Git. De Git solo `git ls-tree`, `git show` y `git log`.
  - Se escribe solo dentro de `dev/SoT/deep-research/books.2/`. No se toca `_chapters/`, `bib/`, `params.yml`, `courses.tsv`, los masters, `ledgers/`, `_book/`, `evidence/`, el relevo ni el estado común. No se le escribe a ninguna otra sesión.
  - Un guion de un solo uso, si hace falta, vive en esta carpeta y solo lee. Ningún archivo de más de 200 KB se imprime entero. Cada comando imprime 120 líneas como máximo. 60 comandos como máximo.
- El hijo no pregunta al owner: una duda queda en `FINDINGS.md`.

## Evidence and no-repeat
- Localizador `DELEGATION {"mission":"Hallar los libros de las copias guardadas que no llegaron a una bibliografia","state":"dev/SoT/deep-research/books.2/STATE.md"}` validado contra la línea 636 del estado común. Leídos: este estado, el relevo entero, los rulings del 2026-12-28 del estado común (líneas 73-79), las 23 bibliografías, `checks/lines.py`, `recut/cut.py`, `recut/books.py`. Skills traídos con el comando del catálogo (`unchanged`) y leídos en su copia: `continuity` con `references/coordination.md`, `code` con `references/cards.md`, `python`, `writing` y `maintenance`.
- Corrida final de `python3 -I -B dev/SoT/deep-research/books.2/missing.py . > dev/SoT/deep-research/books.2/missing.tsv` (exit 0; la salida de error fue a un archivo del scratchpad). `missing.tsv`: 71 filas de 11 columnas, todas `copy` (UCLA 7, Berkeley 11, UOC 7, registro 46, todas de 11 guías de UAB); vínculo `sure` 18, `doubtful` 0, `unknown` 53.
- Paso 1: 365 ítems = 155 en la bibliografía de su materia, 38 avisos de `NOTICE` (todos de la librería de Oregon State), 159 "Resources" de UOC, 13 faltan por la prueba (9 el aviso de UCSD "All course materials are included unless otherwise stated." y 4 libros que la bibliografía tiene con otro texto y la misma cita: Tortora ×3 de UF, van Belle de UW). Los 13 tienen veredicto en `read.tsv`; ninguno entra a `missing.tsv`.
- Paso 2: 13 vías (751 pasajes leídos por grupo); registro: 573 copias, 274 saltadas por estar en una vía, 10 sin texto (Brandeis2026a-d, UTHealth2026a-d, UIUC2026g, UNQ2026b), 289 leídas. No hecho, fuera de los topes: los renglones sin ISBN de las secciones "Bibliografía" de 61 guías de UAB (1506 renglones no vacíos).
- El arnés rechazó escribir `FINDINGS.md` desde el subagente ("Subagents should return findings as text, not write report files"); no se buscó otro modo de escribirlo. El informe entero va en el mensaje final al coordinador.
- NEXT-CLOSED {"evidence":"missing.tsv escrito por la corrida final (exit 0, 71 filas); FINDINGS.md rechazado por el arnés, informe en el mensaje final","id":"books-missing-from-copies"}
- Comandos de shell usados: 32 de 60.
- NEXT-CLOSED {"evidence":"2026-12-28: el coordinador (pipe2027-23) guardo el informe del mensaje final como dev/SoT/deep-research/books.2/FINDINGS.md; observado en la carpeta junto a missing.tsv (71 filas), missing.py y read.tsv.","id":"books-findings-file"}

## Effects
- En esta carpeta, sin seguir en Git: `missing.py` (guion de un solo uso que solo lee; la salida va por la redirección del shell), `read.tsv` (39 veredictos de lectura: 13 de bloques, 26 libros de pasajes y 4 que la bibliografía tiene con otro texto, UT Austin) y `missing.tsv`. Nada fuera de esta carpeta.

## Delegations
none

## Blocker
none

## Next
none

## Status
DONE
