## Objective
Hacer, sin web, la primera mitad de la tarea 2 del relevo `dev/handoff/HANDOFF-BOOKS-20261228.md`: decir qué obras distintas hay en los 144 renglones de las 23 bibliografías `_chapters/<clave>.bibliography.md`, separando obra, edición y formato, y qué renglones no son un libro. No se cambia ningún archivo del libro. El producto queda en `dev/SoT/deep-research/books.1/`: `works.tsv` y `FINDINGS.md`.

## Rulings
- Owner, 2026-12-28, textual, a la sesión coordinadora (`pipe2027-23`, en el estado común `pipe`): "los libros deberians er bibliografias por materia, no por cusrso. […] los libos sonniversales, si un curso las usdeclaraa, y otro no las declara, asumimos que las usa. las bibliografia la declaramos por materia" y "dejamos en blanco esa bibliografias y un handoff par aun agente que investigue los liros. los libros no son patrimonio de la universidad, ni del curso ni del proesor. son el estado del arte. otro research puede hidratar eso. deja un handoff para investigar e hdratar todas las bilografias y avancemos". Después: "lanzo un agente aqui para el relevo? tenemos dos agentes ahora: tu y pipe #2."; el coordinador le respondió que lanza él los agentes, primero las tareas sin web.
- Ejecutor: un subagente Claude Opus con esfuerzo máximo. Costo dicho al owner para las dos delegaciones sin web juntas: 300 a 600 mil tokens.
- Lectura, en este orden: este estado; el relevo entero; del estado común (`dev/SoT/deep-research/STATE.md`, de unos 400 KB: nunca entero) solo los rulings del 2026-12-28, ubicados con `grep -n` y leídos por rangos de líneas; las 23 bibliografías enteras (144 renglones). Los skills se traen con el comando del catálogo y se leen en su copia: `continuity` antes de escribir este estado; `code` con `references/cards.md` y `python` antes de escribir un guion; `maintenance` antes de un `DONE`.
- Qué se hace:
  1. `works.tsv`: una fila por renglón de bibliografía (144 filas y el encabezado), separada por tabuladores, sin comillas, con estas columnas: `subject` (la clave de la materia); `line` (el número del renglón en su archivo); `keys` (las claves de su cita, separadas por `;`); `kind` (`book`, o lo que es si no es un libro: `access code`, `kit`, `software`, `link` u `other`); `work` (un identificador que comparten los renglones de la misma obra, en cualquier materia: `w001`, `w002`…); `match` (por qué comparte obra con otro renglón: `isbn` o `title`; vacío si es el único de su obra); `author`; `title`; `edition`; `publisher`; `year`; `format` (papel, ebook, hojas sueltas, como lo imprima); `isbn` (todos los que imprime el renglón, sin guiones, separados por `;`); `text` (el renglón sin el `- ` inicial y sin la cita).
  2. Cada campo sale del texto del renglón. Lo que el renglón no imprime queda vacío. Nada se completa de memoria y nada se corrige: un título abreviado se copia abreviado y un autor que no está impreso no se escribe.
  3. Dos renglones son la misma obra si imprimen el mismo ISBN, o si imprimen el mismo título y el mismo primer autor. Si solo se parecen (un título abreviado contra uno entero, un autor ausente) no se unen: se listan en `FINDINGS.md` como posible misma obra. Dos ediciones de una obra comparten `work` y difieren en `edition`.
  4. Comprobaciones, por comando: 144 filas; cada par `subject` y `line` una sola vez; `text` igual al renglón de su archivo sin la cita; cada valor de `isbn` está en `text`; las filas por materia coinciden con la tabla del relevo.
  5. `FINDINGS.md`, en español, en 80 líneas como máximo y sin tablas con texto en las celdas: por materia, cuántos renglones, cuántas obras distintas y cuántos no son un libro; las obras que están en más de una materia; las posibles mismas obras que no se unieron, con sus renglones; los renglones cuyos campos no se pudieron separar; y lo que no se pudo comprobar. El mismo informe va en el mensaje final.
- Topes, obligatorios. Lo que no entra queda como no hecho con su motivo; no se amplía el método.
  - Sin red de ningún tipo.
  - No se corre `Rscript scripts/setup/chapters.R`, `checks/lines.py`, `checks/sources.R`, `ngr` ni ningún guion de `scripts/lot/` o de `dev/SoT/deep-research/recut/`.
  - Sin mutaciones de Git.
  - Se escribe solo dentro de `dev/SoT/deep-research/books.1/`. No se toca `_chapters/`, `bib/`, `params.yml`, `courses.tsv`, los masters, `ledgers/`, `_book/`, el relevo ni el estado común. No se le escribe a ninguna otra sesión.
  - Un guion de un solo uso, si hace falta, vive en esta carpeta. Cada comando imprime 120 líneas como máximo. 40 comandos como máximo.
- El hijo no pregunta al owner: una duda queda en `FINDINGS.md`.

## Evidence and no-repeat
- Localizador validado contra la entrada de Delegations del estado común: misión y estado iguales, una sola entrada.
- Leídos en la sesión: este estado; el relevo entero; los rulings del 2026-12-28 del estado común (líneas 73 a 78); las 23 bibliografías enteras (144 renglones). Skills traídos con el comando del catálogo, todos `unchanged`, y leídos en su copia: `continuity` con `references/coordination.md`; `code` con `references/cards.md`; `python`; `writing` con `references/cases.md`, `references/ledgers.md` y `references/audit.md`; `maintenance`.
- Pasos 1 a 4: `python3 -I -B dev/SoT/deep-research/books.1/works.py . dev/SoT/deep-research/books.1/works.tsv` terminó con exit 0 y ocho comprobaciones en OK (144 filas de 14 columnas; cada par subject y line una vez; text y keys rehacen el renglón exacto de su archivo; cada isbn está en text; un valor de isbn por cada ISBN impreso; filas por materia iguales a la tabla del relevo; cada campo impreso sale de text, con un solo campo armado con palabras no contiguas, el título de orgchem:3; lead del autor donde dos títulos con autor son iguales). `works.tsv`: 145 líneas, 33111 bytes, SHA-256 afdae5491980eabb664692b147fff9974c4e46a8da8cc1ca5af911ec635f2732. La segunda corrida guardó `works.out` (72 líneas, SHA-256 d40bfebc24885888ec00ca958cfa0d1167764074abb6e6095f788ef5e9eb9e1a) y dejó el mismo SHA-256 de `works.tsv`. Resultado: 144 renglones, 124 obras distintas entre los libros, 4 renglones de otra clase, 13 obras con más de un renglón y 5 de ellas en más de una materia.
- Paso 5: el harness rechazó escribir `FINDINGS.md` desde el hijo ("Subagents should return findings as text, not write report files. Include this content in your final response instead."). El informe pasó los gates de `writing` con su copia de trabajo y su registro en el scratchpad de la sesión, `/private/tmp/claude-501/-Users-averrik-Cloud-github-var-pipe2027/eae33b12-2474-4518-a612-c3a3cd836ff7/scratchpad/books1/` (`candidate.md`, `baseline.md`, `contract.md`, `provenance.md`, `candidate.md.entities.txt`, `formal.txt`, `audit.json`, `verdict.txt`). `audit.py deliver` dio `status: ready`: candidato SHA-256 ae33d1e662900a2e8a195d93930504936e138a18d90e2679f2fc86eb7e018a9b (75 líneas), auditoría SHA-256 6c40dba6417cec79c50dce4f2c0cc023128c3b244bc33010a360351af61fff51, 11 unidades y 13 hallazgos resueltos. El autor fue también el auditor; no hubo revisión independiente. El texto va entero en el mensaje final; guardarlo como `FINDINGS.md` queda para el coordinador.
- NEXT-CLOSED {"evidence":"Pasos 1 a 4 hechos (works.tsv, ocho comprobaciones en OK); FINDINGS.md rechazado por el harness para un subagente; el informe pasa al mensaje final","id":"books-works-inventory"}
- NEXT-CLOSED {"evidence":"writing deliver ready, candidato ae33d1e6 y auditoria 6c40dba6; informe entregado en el mensaje final; maintenance leido: el hijo deja su carpeta en su lugar para el join y el cierre del coordinador","id":"findings-handback"}
- Comandos usados: 19 de 40.

## Effects
- Escritos en `dev/SoT/deep-research/books.1/`: `works.py` (guion de un solo uso), `works.tsv` y `works.out`; este `STATE.md`, reescrito. Fuera del repositorio, solo el registro de `writing` en el scratchpad de la sesión. Ningún otro archivo tocado y ninguna operación de Git.

## Delegations
none

## Blocker
none

## Next
none

## Status
DONE
