## Objective
Armar, como prueba para la lectura del owner, las fichas de curso de la materia Fisiología que se pueden cursar a distancia CON crédito académico en universidades prestigiosas. Cada ficha trae la información básica del curso, cómo inscribirse, su programa tema por tema y su bibliografía, y cada dato lleva cita textual y URL.

## Rulings
- Owner, 2026-12-24, textual: "faltan los programas de cada curso. falta informacion de cada curso basica. por ejemplo si le dijera a oracle, que me dijera donde puedo cursar a distancia cursos relacionados con la disciplina X, con o sincreditos,. O si le proporcionaraa  oracle un programa de un curso mio, y le preguntara que cursos tienen programas con contenido que no incluya mi progama en materias o cursos simlares  a este curso Y , en universidas concursos a distancia?"
- Owner, 2026-12-24, textual: "no quiero perder odo lo que recopilaste. solo quenecsntamos cha mas informacion especifica para poder disponeer de este \"mapa\" interactivo que me permita ir seleccionando cursos, inscribiendome, tomando los cursos, ademas viene el research de bibiligrafia. sin los programas no podras definir la bibliografica lcave de caad curso (5 libros)". Efecto para esta misión: la ficha tiene que alcanzar para elegir el curso, inscribirse y cursarlo, y su programa y su bibliografía impresa son la base del research posterior de los cinco libros clave por curso, que no es parte de esta misión.
- Owner, 2026-12-24, textual: "ok. usa subagente opus 5.6 max,", en respuesta a la propuesta del coordinador: la ficha de curso como unidad (universidad, curso y materia; si se cursa a distancia y si da crédito; créditos y horas; programa con sus temas; bibliografía; cada dato con cita y URL) y una sola materia como prueba, Fisiología, con unas 10 a 15 fichas entre las dos misiones, mostradas al owner antes de escalar.
- Owner, 2026-12-23, textual: "la audiencia es de expertos, profesores de estos cursos. los agentes deben auditar alucinaciones para evitar inferencias, esta prohibido inferirencia. cada curso, cada nota, cada parrafo debe tener una cita."
- Owner, 2026-12-23, textual: "no queremos tablas en donde las celdas tengan texto. preferimos bullets, o parrafos."
- Alcance: cursos de fisiología humana, de anatomía y fisiología combinadas y de fisiología cuantitativa o de sistemas, de grado o de posgrado, que una universidad dicta a distancia y por los que otorga crédito académico. Fuera de alcance: fisiopatología, cursos sin crédito (tienen misión propia, `physiology-open`), cursos solo presenciales.
- Selección: primero las universidades que nombró el owner (Harvard, MIT, Stanford, UT Austin, Johns Hopkins) cuando tienen un curso en alcance; después las que tienen ficha en `kb/A1/`; después otras cuyo lugar en el campo conste en una fuente oficial leída. `kb/A1/options.md` y las fichas de `kb/A1/` son el localizador de las vías con crédito ya relevadas (por ejemplo Harvard Extension School, UCLA Extension, Berkeley Extension, UC San Diego Extended Studies, Oregon State Ecampus, Johns Hopkins Engineering for Professionals, Columbia Video Network, Queen's, UOC); no son fuente de la ficha de curso.
- Cantidad: 6 a 8 fichas. Se prefieren los cursos cuyo programa está publicado. Un curso en alcance sin programa publicado se registra igual, con el programa bajo `Not found`.
- Forma de cada ficha, en inglés, en este orden y con estos rótulos; sin tablas:
  - Título `### <University>: <code> <title>`, con código y título como los imprime la fuente.
  - `Unit`: escuela o unidad que lo dicta.
  - `Level`: grado, posgrado u otro, como lo imprime la fuente.
  - `Delivery`: en línea sincrónico o asincrónico; sesiones o exámenes presenciales o supervisados.
  - `Credit`: clase y cantidad de créditos, y si valen para un título, como lo imprime la fuente.
  - `Enrollment`: quién puede inscribirse sin estar admitido a un título, cómo y dónde (URL de la página de inscripción), períodos o fechas de inicio, y arancel si la fuente lo imprime.
  - `Length and hours`: semanas, horas de clase y carga de trabajo.
  - `Prerequisites`.
  - `Syllabus`: los temas, unidades o clases en el orden en que la fuente los imprime, copiados textualmente en el idioma de la fuente, como lista.
  - `Bibliography`: textos obligatorios y recomendados como los imprime la fuente (autor, título, edición).
  - `Evidence`: lista numerada; cada entrada trae la cita textual, la URL exacta y el nombre del archivo guardado que la contiene. Cada dato de los campos anteriores termina con el número de su evidencia entre corchetes.
  - `Not found`: los campos que las páginas leídas no imprimen.
- Fuente es la página o el documento oficial del curso o de la unidad que lo dicta, leído en esta sesión por descarga: catálogo, página del curso, programa en PDF, página de inscripción. No son fuente: resúmenes de buscadores, la memoria del modelo, Wikipedia, blogs, sitios de rankings o de reseñas. Un buscador sirve solo para encontrar la URL.
- Prohibido inferir. Un dato dice solo lo que dice su cita: no se compara, no se generaliza, no se califica y no se completa. La cita es un tramo contiguo, sin elipsis ni trozos unidos, copiado del texto guardado y no retipeado.
- Copias para el cotejo del coordinador: cada página o documento leído se guarda en `/private/tmp/claude-501/-Users-averrik-Cloud-github-var-pipe2027/50bb4939-4fd9-4735-a009-9900e1129ca7/scratchpad/physiology-credit/` tal como se descargó, junto con el texto del que salen las citas, y un `index.tsv` con una línea por archivo: nombre, URL, código HTTP y fecha. El coordinador busca cada cita en esos textos.
- Los PDF se leen con la skill de catálogo `pdf2md`.
- Sitios que rechazan la lectura automatizada: no se evaden. Sin User-Agent de navegador, sin navegador sin cabeza, sin copias de archivo. Se anotan como no leídos y se busca otra fuente oficial. El cliente se identifica con un nombre genérico y ningún pedido externo lleva el nombre, el email, el proyecto u otro dato personal del owner.
- Producto: las fichas van en el mensaje final, en inglés, con las citas en el idioma de la fuente; después de las fichas, una lista de las páginas que no se pudieron leer y de las dudas que quedaron. El harness rechaza que un subagente escriba archivos de informe: no se crea ningún archivo de producto. No se proponen nombres de archivo, claves ni slugs.
- Escritura solo en este `STATE.md` y en la carpeta del scratchpad indicada. Sin mutaciones de Git, sin tocar el selector `dev/SoT/ACTIVE.md` ni el estado del coordinador.
- El hijo no pregunta al owner: cierra cada duda con la lectura más estrecha que respeta estas reglas y la deja escrita al final de su mensaje.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Ocho fichas devueltas en el mensaje final del 2026-12-24 con la forma de Rulings; sus 256 tramos citados, listados en tools/quotes.tsv de la carpeta de copias, se encontraron con grep -F en el archivo guardado que nombra cada uno (256 de 256)","id":"research-physiology-credit"}
NEXT-CLOSED {"evidence":"2026-12-24: el coordinador volcó sin cambios a dev/SoT/deep-research/physiology-credit/FINDINGS.md el mensaje final del hijo (86792 bytes, sha256 1ee2a8563712ba291d8d769110ca28f7fdaca77540e0425450abf7fb2f351f1c, cmp sin diferencias) y cotejó las ocho fichas contra las copias de scratchpad/physiology-credit/ con index.tsv: las 238 entradas de Evidence tienen su URL igual a la del índice y sus 255 tramos citados en el archivo que nombran (236 entradas por el guion quotes.awk; las dos que el guion no pudo partir, el enlace de inscripción de E-163 y las 13 filas de la tabla semanal de GMS 6474, a mano); también están en su fuente los 13 temas semanales de GMS 6474, los 7 objetivos de GMS 6440 y los 6 ítems de UC San Diego","id":"await-coordinator-check"}
- `kb/A1/` tiene 29 fichas en el commit `13f611a`.
- Diez citas van partidas en tramos consecutivos porque la fuente separa sus palabras con U+00A0 o U+202F, que no se pueden reproducir en el mensaje; cada partición se comprobó contigua en la copia.
- Hosts que rechazaron la descarga automatizada el 2026-12-22 y el 2026-12-23 (un solo intento, sin eludir): `ep.jhu.edu`, `apps.ep.jhu.edu`, `advanced.jhu.edu`, `publichealth.jhu.edu`, `nursing.jhu.edu`, `summer.jhu.edu`, `www.jhu.edu`, `www.bme.jhu.edu`, `sis.jhu.edu`, `online.stanford.edu`, `cgoe.stanford.edu`, `cvn.columbia.edu`, `www.engineering.columbia.edu`, `queensu.ca/artsci`. `e-catalogue.jhu.edu` respondió HTTP 200.
- 2026-12-24, un solo intento cada uno, cliente `curl/8.7.1` sin cambiar el User-Agent: `courses.dce.harvard.edu` (detalle del curso) y `www.queensu.ca/academic-calendar/search` respondieron HTTP 202 con cuerpo vacío. Programas que solo se arman con JavaScript y cuyo HTML descargado no trae el texto: `harvard.simplesyllabus.com`, `learning-asu.simplesyllabus.com`, `apps.uoc.edu/PlaDocent`, `classes.usc.edu`, `extension.utexas.edu/courses`. No se reconstruyen sus API internas.
- Fuera de alcance verificado el 2026-12-24: Stanford Summer Session BIO 8S imprime "In Person, 8 Weeks"; la lista de University Extension de UT Austin no trae biología ni fisiología.
- Selección de fichas, decidida bajo las reglas de Selección y Cantidad: Harvard BIOS E-65C y BIOS E-163; Johns Hopkins EN.585.601; Florida GMS 6440 y GMS 6474; UC San Diego BIOL-X403.40; UCLA PHYSCI XL 3; Oregon State BI 254. Quedan como candidatos sin ficha: Arizona State BIO 160, UOC Fisiología, Queen's PHGY 215, USC BME 511, Johns Hopkins EN.585.602.

## Effects
- Copias en `/private/tmp/claude-501/-Users-averrik-Cloud-github-var-pipe2027/50bb4939-4fd9-4735-a009-9900e1129ca7/scratchpad/physiology-credit/`: 60 descargas, cada una con su línea en `index.tsv` (nombre, URL final tras redirecciones, código HTTP, fecha UTC); texto de cotejo `.txt` (pandoc `--sandbox`) para cada HTML y `.md` (pdf2md 2.3.9, `convert --no-ocr`) para cada PDF. Guion de descarga en `tools/fetch.sh`. Los `.txt` se regeneraron con `--sandbox` después de comprobar que pandoc sin esa opción bajaba el contenido de iframes embebidos.

- `dev/SoT/deep-research/physiology-credit/FINDINGS.md` escrito por el coordinador el 2026-12-24 con el mensaje final del hijo, sin cambios (86792 bytes, sha256 `1ee2a8563712ba291d8d769110ca28f7fdaca77540e0425450abf7fb2f351f1c`): ocho fichas de curso, las páginas no leídas, las dudas y los cursos en alcance sin ficha.

## Blocker
none

## Next
none

## Status
DONE
