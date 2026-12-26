## Objective
Auditoría independiente, en solo lectura y sin red, de los enlaces de las referencias del libro: para cada clave citada en los bloques de `_chapters/`, si la página de su URL es la materia (el curso), el programa (el plan de la carrera o el programa del curso) o la lista de bibliografía que dicen las líneas que la citan; y qué hay en la forma en que se generaron los URL que explique los que no lo son.

## Rulings
- Owner, 2026-12-26, textual, a la sesión coordinadora (`pipe`): "en paralelo debes poner un auditor codex con la tarea sencilla de validar los URL cuando entro a algnos me paceren paginas de la universidad pero no la pagina que deberia ser... ebes ser cuidadoso con el prompt para evitar que el agente queme millones de tokens haciendo OCR de una pagina. no quremoes eso. queremos verificarq eue l enlacen me manda a la materia, programa o lista re biliografia que se supone ebe ser. disparalo ahora o cuando termines. quiza ahora codex puede detetctar algo qu eeste haciendo mal a la hora de generar los URLs. creo que esa es la auditoria que mas importa en paralelo". El ejecutor es Codex, con el modelo y el esfuerzo de su configuración. No dijo qué enlaces abrió.
- Nadie audita lo propio. Los URL del libro los pusieron otros: las fichas de `kb/A1/` (subagentes de la pre-investigación), los planes de las carreras de los capítulos `bio` y `cs` (flujos de subagentes), los lotes de la otra sesión (Harvard Extension de BIO; `scripts/lot/harvard.py` arma el URL de la página desde el título del curso) y los lotes de `pipe` (Oregon State por subagente; Harvard Extension de CS desde el listado del catálogo).
- Topes de costo, obligatorios. Si algo no entra en ellos, la clave queda como no verificada con su motivo; no se amplía el método.
  - Sin red de ningún tipo: sin `curl`, sin navegador, sin búsqueda web. El objeto son las copias que el registro bajó hoy de cada URL.
  - Sin OCR, sin leer imágenes, sin capturas, sin renderizar páginas ni el libro (`ngr` no se usa).
  - Las copias de las páginas (85 MB), los 284 bloques y los `.bib` se procesan solo dentro de un guion. Al contexto entran solo los recuentos que el guion imprime y las filas de las claves sospechosas, con cada campo cortado a 160 caracteres. Ningún `cat`, `sed`, `head` ni lectura directa de un archivo bajo `evidence/`. Para aprender la forma se pueden leer hasta tres bloques, 40 líneas de cada uno.
  - Cada comando imprime 120 líneas como máximo. La tabla completa va a un archivo, no a la terminal.
  - Mirada de cerca solo a sospechosas: 40 claves como máximo, 400 caracteres de texto de página por clave, sacados por el guion.
  - Origen de un URL: 15 búsquedas como máximo, cada una `grep -n -m 3` de un URL o de su último tramo en `kb/A1/*.md`, `dev/SoT/deep-research/*/references.add.bib` y `scripts/lot/*.py`, con la salida cortada a 200 caracteres por línea.
  - No se leen: `html/`, los `FINDINGS.md` de otros hijos, `dev/SoT/deep-research/PLAN.md`, los datos crudos de commits anteriores, transcripciones, ni las fichas de `kb/A1/` enteras.
- Límites: solo lectura del proyecto; sin mutaciones de Git; se escribe solo dentro de `dev/SoT/deep-research/urls.audit/` (este estado, un guion y una tabla). No se corrige ningún bloque, `.bib` ni guion: la auditoría informa y propone. Antes de escribir el guion se traen y se leen `code` y `python`. El informe va en español en el mensaje final, con los hallazgos primero y en orden de gravedad, en 150 líneas como máximo.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"2026-12-26: ejecución local de urls.py y cotejo independiente del TSV contra los dos registros. 401 claves y URL únicas, 366 citadas y 35 sin cita. Se agotaron las 15 búsquedas de procedencia. Sin cambios al libro ni a Git.","id":"audit-urls"}
- Corte del árbol de trabajo sobre 57ceb16 con cambios, después de las incorporaciones de Harvard y OSU mientras corría la auditoría. El cotejo entre corridas conservó las 401 URL y las huellas de texto. Solo 15 claves de Harvard pasaron de sin cita a exact. No usar el recuento inicial de 351.
- Fuentes: ledgers/sources.csv SHA-256 256d20009c506abf2fd50dd8467934907f15a0ac016869d3de21bc63277d7a71 y ledgers/quotes.csv SHA-256 e3a363d159f82ee77f8f0bcf33f239ed2a7ffbdf1b037f5f9ab760f98fda17c3. La ejecución verificó 401 correspondencias bib/registro y fecha, URL, URL final y estado HTTP de las 382 copias contra evidence/sources/2026-12-26/index.csv. SHA-256 de bytes cotejado para los 10 unread: 9 PDF y 1 JSON. checks/sources.R:80-84 calcula la huella HTML sobre texto transformado; textHash del TSV identifica el texto de esta auditoría.
- Límite de método: al acumular dos consultas de texto de Columbia2026b y UMD2026c se superaron los 400 caracteres por clave. No se consultaron sitios ni se hizo OCR. Dictamen sobre identidad del destino en la copia, no sobre cada dato ni sobre la disponibilidad actual.

## Effects
- dev/SoT/deep-research/urls.audit/urls.py (SHA-256 08f80d886c176285981ae86b97efa122afc55036fb02018b02a5e68f2e25f1da) y dev/SoT/deep-research/urls.audit/urls.tsv (SHA-256 1503f6824ff794f35e06db4a23c3110bc379106f025cb4cbde8bf07676411bda). Comprobación local con Python aislado y sin caché: 31 capítulos, 288 bloques, 44 universidades, 2801 líneas, 2889 pares línea-clave, 2968 menciones, 910 frases. El cotejo de salida verificó claves, URL, recuentos, ubicaciones y presencia de dictamen y razón en las 401 filas.
- 287 exact, 44 list, 5 generic, 1 other, 9 empty, 20 unverified. La clase refleja el uso más débil en claves mixtas; consultar scope, reason, lines y origin antes de corregir. UIUC2026f es BIOE 432 donde se cita para HK 209; UIUC2026g no contiene ninguno. Columbia2026b omite BMCH E4500. UMD2026c omite BIOE658B/F/G y remite a 658W como anterior. UW2026a y UPM2026a sirven para contexto. Stanford2026e queda en carga. OSU2026t a z y aa tienen el mismo texto sin bibliografía. Sin verificación: 16 rechazos, 3 de navegador, UNQ2026b sin texto.
- Se conservan aquí el estado, el guion y la tabla para el join del coordinador. Sin cambios a los bloques, la bibliografía, los registros o el selector.

## Delegations
none

## Blocker
none

## Next
none

## Status
DONE
