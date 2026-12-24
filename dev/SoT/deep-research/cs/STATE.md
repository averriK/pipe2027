## Objective
Investigación con fuentes auditadas para el segundo capítulo del libro, el de los programas de Computer Science y su familia de carreras: qué carreras de computación existen, el plan de estudios de cada una en universidades prestigiosas, los formatos en que se enseña, a qué se orienta y sus campos de aplicación, y el BibLaTeX de las fuentes. Esta delegación no escribe la prosa del capítulo.

## Rulings
- Owner, 2026-12-23, textual: "piensa que vamos a repetir el proceso para la carrera de Computer Science. el capitulo 2 sera igual al 1 pero en CS. luego los capitulos sucesivos se formaran a partir de los ejes de ambas carreras o familias de carreras."
- Owner, 2026-12-23, sobre el capítulo 1, que este repite: "El proposito de este capitulo es entender que estudiar, antes que donde. cuales son mas teconologicas, cuales mas informaticas, cuales mas medicas, cuales mas biologicas, etc."
- Owner, 2026-12-23, textual: "la audiencia es de expertos, profesores de estos cursos. los agentes deben auditar alucinaciones para evitar inferencias, esta prohibido inferirencia. cada curso, cada nota, cada parrafo debe tener una cita. un subgente deb consruir el biblatex con las citas que seran en su enorme mayora sitios URL o bien libros de texto".
- Owner, 2026-12-23: el libro va en inglés; los nombres de archivos y claves son la etapa final ("el namng es la etapa final"), así que ningún agente propone claves, slugs ni nombres de archivo: cada carrera se nombra con el nombre que usa la fuente.
- Esta delegación es un workflow. Sus agentes leen este estado y no lo escriben; no escriben en el repositorio; devuelven su salida como mensaje final con el esquema que pide su etapa. La etapa y sus datos de entrada llegan en el mensaje de lanzamiento. Las descargas se guardan en la carpeta del scratchpad que indica ese mensaje.
- Idioma de toda salida: inglés. Las citas textuales van en el idioma de la fuente.
- Fuente es una página o documento oficial leído en esta sesión por descarga: universidad, organismo de acreditación, ministerio, sociedad profesional, oficina de estadística. No son fuente: resúmenes de buscadores, la memoria del modelo, Wikipedia, blogs, sitios comerciales de rankings o de orientación vocacional.
- Cada hecho lleva su afirmación, una cita textual contigua de la fuente (sin elipsis, sin unir trozos) y la URL exacta de la página que la contiene.
- Prohibido inferir. Una afirmación dice solo lo que dice su cita. No se compara, no se generaliza, no se cuenta, no se califica y no se completa. Lo que la fuente no dice se deja fuera; "no consta" no es un hallazgo negativo.
- Sitios que rechazan la lectura automatizada: no se evaden. Sin User-Agent de navegador, sin navegador sin cabeza, sin copias de archivo. Se anotan como no leídos y se busca otra fuente oficial. El cliente se identifica con un nombre genérico y ningún pedido externo lleva datos personales.
- Selección de universidades para una carrera: primero las que nombró el owner (Harvard, MIT, Stanford, UT Austin, Johns Hopkins) cuando ofrecen la carrera; después las que ya tienen ficha en `kb/A1/`; después otras cuyo lugar en el campo conste en una fuente oficial leída; y al menos un plan oficial de fuera de Estados Unidos si es legible (Argentina, España, Reino Unido).
- `kb/A1/*.md` son fichas cotejadas el 2026-12-22 contra copias de sus fuentes, escritas para las carreras bio; traen algunas vías de computación a distancia (por ejemplo las maestrías en línea de UT Austin y el programa de tiempo parcial de Stanford) y sirven de localizador.
- Los PDF se leen con la skill de catálogo `pdf2md`.

## Evidence and no-repeat
- `kb/A1/` tiene 29 fichas en el commit `13f611a`.

NEXT-CLOSED {"evidence":"La corrida wf_523ba034-767 terminó completa el 2026-12-23 (15 agentes, sin fallos); el coordinador guardó su resultado en esta carpeta el 2026-12-24 (commit 1c4ce1f)","id":"run-stage"}

## Effects
- Resultado de la corrida: `wf_523ba034-767.json` (seis planes de grado con 246 líneas, 110 hechos de formatos, 102 de campos y 95 entradas de BibLaTeX). Está en esta carpeta en el commit `1c4ce1f` y fuera del árbol desde el 2026-12-24, con la lista que aprobó el owner; el estado del coordinador trae su SHA-256.

## Blocker
none

## Next
none

## Status
DONE
