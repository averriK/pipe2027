## Objective
Escribir, en inglés y en prosa profesional, borradores de secciones del capítulo de programas del libro, solo con filas ya auditadas contra su fuente, para que el owner lea y audite el formato y el contenido.

## Rulings
- Owner, 2026-12-23, textual: "nunca vi un solo capitulo de los propgramas ni de los cursos. tienes aluno para que pueda auditar?".
- Owner, 2026-12-23, textual: "los subagentes escriben la prosa lengaje profesional."
- Owner, 2026-12-23, textual: "la audiencia es de expertos, profesores de estos cursos. los agentes deben auditar alucinaciones para evitar inferencias, esta prohibido inferirencia. cada curso, cada nota, cada parrafo debe tener una cita."
- Owner, 2026-12-23, textual: "no queremos tablas en donde las celdas tengan texto. preferimos bullets, o parrafos. las talas son para numeros o referencias con texto muy breve, pocas palabas o simples palabras y no mas de una o dos columnas si llevan texto. evitalas".
- Owner, 2026-12-23: el propósito del capítulo es "entender que estudiar, antes que donde"; el libro va en inglés; los nombres de archivos son la etapa final, así que ningún agente crea archivos ni propone nombres de archivo o claves.
- Esta delegación es un workflow. Sus agentes leen este estado y no lo escriben; no escriben en el repositorio; devuelven el texto como mensaje final con el esquema que pide su etapa. La etapa y sus datos llegan en el mensaje de lanzamiento.
- Única fuente: el archivo de filas que indica el mensaje de lanzamiento. Cada fila es un curso o un grupo de optativas de un plan oficial, con su cita textual y la URL de la página, ya auditada. No se usa la memoria del modelo, ni la web, ni otra fuente.
- Prohibido inferir: sin comparaciones, sin cuantificadores que una fila no imprima, sin adjetivos de valor, sin afirmar lo que un plan no tiene, sin metanarración. Códigos, títulos y créditos van como los imprime la fila.
- Cada oración y cada viñeta termina con su fuente como enlace Markdown a la URL de la fila que la respalda. Las claves de BibLaTeX llegan después.
- Muestra de registro: `/Users/averrik/Cloud/github/reports/sha/_chapters/psha.model.md` (prosa declarativa en presente, sin adjetivos de valor); se lee antes de la primera oración.
- El texto es un borrador para la lectura del owner, no un texto listo.

## Evidence and no-repeat
- Las filas auditadas de planes de estudio salen de la corrida `wf_879791a8-e13` del 2026-12-23.

NEXT-CLOSED {"evidence":"La corrida wf_2af95ae0-0c1 devolvió el 2026-12-23 la sección de ingeniería biomédica; el coordinador la guardó en esta carpeta el 2026-12-24 (commit 1c4ce1f). El texto quedó superado: usa 69 de los 140 códigos de curso y el plan aprobado el 2026-12-24 organiza el libro por materia","id":"run-stage"}

## Effects
- Resultado de la corrida: `wf_2af95ae0-0c1.json` (borrador, texto cotejado y cambios). Está en esta carpeta en el commit `1c4ce1f` y fuera del árbol desde el 2026-12-24, con la lista que aprobó el owner; el estado del coordinador trae su SHA-256.

## Blocker
none

## Next
none

## Status
DONE
