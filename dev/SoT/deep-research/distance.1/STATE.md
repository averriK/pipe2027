## Objective
Averiguar, con pedidos a la web, si siete universidades del registro de `params.yml` que hoy no tienen contenido en ningún libro dictan cursos a distancia con crédito en materias que la base ya tiene: Barcelona (`UB`), Cantabria (`UNICAN`), Complutense (`UCM`), Pompeu Fabra (`UPF`), Autónoma de Madrid (`UAM`), Buenos Aires (`UBA`) y Universitat Internacional de Catalunya (`UIC`). No se cambia ningún archivo del libro. El producto queda en `dev/SoT/deep-research/distance.1/`: `FINDINGS.md`, `candidates.tsv`, `PENDING.md` y `urls.tsv`; las copias de lo leído, en `evidence/distance/`.

## Rulings
- Owner, 2026-12-28, textual, a la sesión coordinadora (`pipe2027-b6`): "porque no ienen conten idos? pregunta: estas universidadss, aportan cursos a distancia en materias que ya estan en esta base dedatos? si lo hacen, deberian volver" y "a pesar de que no tengan una carrera bio-eng". A la propuesta de un lote con web ejecutado por Codex: "si, avanza".
- Reglas permanentes del owner: solo cursos a distancia con crédito para una carrera de grado o posgrado o una certificación oficial (un curso sin crédito no entra); nada se infiere: un hecho es lo que una página imprime, con su cita textual y la dirección de esa página; ningún pedido lleva datos personales del owner (nombre, correo, proyecto); el hijo no le pregunta al owner.
- Ejecutor: Codex (`codex exec`, modelo `gpt-6.3-astra`).
- Lectura, en este orden: este estado; `dev/SoT/deep-research/route.rules.md`, solo las secciones "Hosts" y "Método" y la última regla de "Reglas de forma del 2026-12-27" (los pedidos con `fetch`); de `params.yml`, el registro de universidades y los capítulos sin `sections:`, que son las materias de la base, con su título; `ledgers/hosts.csv`. No se lee el estado común entero (el localizador se valida con `grep` de la misión en `dev/SoT/deep-research/STATE.md`), ni otros lotes. `continuity` se trae con el comando del catálogo y se lee antes de escribir este estado; `maintenance`, antes de un `DONE`.
- Qué se busca por universidad, en su sitio oficial:
  1. Si tiene una vía para cursar a distancia con crédito sin ser alumno de una carrera (asignaturas sueltas, estudiante visitante, formación continua con créditos oficiales, programas a distancia de ingreso) o una carrera oficial a distancia con matrícula por asignatura. Se anota el nombre de la vía como lo imprime la página, su dirección y la frase que dice la modalidad y la que dice el crédito.
  2. Si esa vía ofrece cursos de alguna materia de la base. Un curso entra como candidato solo si una página imprime su nombre, que se dicta a distancia y que da crédito; la materia se asigna por el título del curso, y si el título no alcanza se deja la materia vacía y se dice.
  3. Si las páginas leídas no muestran ninguna vía a distancia, se dice así, con las direcciones leídas: "no hallado en las páginas leídas" no es "no existe".
- Método y hosts, obligatorios: un intento por URL; un rechazo no se rodea (401, 403, respuesta vacía, CAPTCHA o pedido de login): se anota el host en `PENDING.md` y se sigue; sin cambiar la identificación del cliente, sin proxies, sin archivos web ni cachés de buscadores. Cada pedido se hace con `fetch` de `scripts/lot/copies.py` en un comando `python3 -I -B -c` corrido desde la raíz con `sys.path.insert(0, "scripts/lot")`, sobre la carpeta `evidence/distance/` (se crea antes con `raw/`, `text/` y un `index.tsv` vacío): guarda la copia, su texto y su línea de índice y no pide dos veces una URL. La búsqueda web, si el ejecutor la tiene, sirve solo para ubicar una dirección oficial; las consultas llevan el nombre de la universidad y lo que se busca y nada más. Las páginas se consultan con `grep -n` sobre `text/`; ninguna se vuelca entera.
- Producto:
  - `candidates.tsv`, separado por tabuladores y sin comillas, una fila por curso candidato: `university` (clave del registro), `subject` (clave del capítulo), `course` (nombre como lo imprime la página), `route` (nombre de la vía como lo imprime su página), `url` (página del curso), `distance` (frase textual), `credit` (frase textual), `copy` (archivo de `text/`). Cada frase es un renglón de la copia o un tramo de él.
  - `FINDINGS.md`, en inglés, 80 líneas como máximo, sin tablas con texto en las celdas: por universidad, las vías halladas con su dirección y sus dos frases, cuántos candidatos por materia, y lo no hallado con las direcciones leídas.
  - `PENDING.md`: una línea por lo que faltó, con su motivo y su dirección. `urls.tsv`: universidad, clase de página y URL de cada pedido.
- Topes, obligatorios. Lo que no entra queda como no hecho con su motivo.
  - 90 llamadas a herramientas en total y 12 pedidos por universidad como máximo; tres tandas por universidad.
  - Sin mutaciones de Git. Se escribe solo en `dev/SoT/deep-research/distance.1/` y en `evidence/distance/`. No se toca `_chapters/`, `bib/`, `params.yml`, `courses.tsv`, `books.tsv`, `rankings.tsv`, los masters, `ledgers/`, `_book/`, `scripts/`, `checks/` ni el estado común. No se le escribe a ninguna otra sesión. No se corre `chapters.R`, `checks/lines.py` ni `ngr`.
  - No se piden los hosts de `ledgers/hosts.csv` con acceso `refused`.
- Cierre: el estado con el recuento y, después de traer y leer `maintenance`, `Status` `DONE`. El mensaje final, en español y breve: por universidad, qué vías y cuántos candidatos por materia; los hosts que rechazaron; lo no hallado; y la cantidad de llamadas usadas.

## Evidence and no-repeat
- Localizador único en dev/SoT/deep-research/STATE.md:675. Leídos route.rules.md:22–39,106, el registro y las 28 materias de params.yml:3–92,131–302 y ledgers/hosts.csv:1–21. 77 llamadas (68 functions.exec y 9 functions.wait). Pedidos de fetch por universidad y tandas respectivas: UB 10/3, UNICAN 7/2, UCM 12/3, UPF 5/2, UAM 10/3, UBA 12/3, UIC 8/3. No repetir las 64 URL de urls.tsv.
- HTTP 403 en web.ub.edu y www.upf.edu. Se omitió una dirección adicional de www.upf.edu. Ocho pedidos sin respuesta en 60 s (siete UNICAN y el de reconocimiento de UAM). Dos redirecciones de UBA excluidas. El HTML 21-UAM no se convirtió por codificación. PENDING.md registra las limitaciones con sus URL.
- De 14 candidaturas con ficha, distancia y créditos, UPF acredita una certificación oficial de IA (49-UPF.txt:209,249,261,320,370,475). Dos de Bioestadística de UIC pertenecen a un máster oficial, sin matrícula suelta confirmada y con semestres discordantes (54-UIC.txt:64,72,208,218, 64-UIC.txt:8–18,105 y 65-UIC.txt:8–18,85). UB, cuatro certificados propios (bioinf, ai, data, signals). UCM, siete de formación permanente (2 data, 2 ai, 2 security y 37-UCM sin materia inequívoca). No consta reconocimiento oficial de esos once. UAM, UBA y UNICAN sin candidatos verificados en esta consulta.
NEXT-CLOSED {"evidence":"Comprobación local de los cuatro productos contra el índice, las copias y params.yml. Las 14 filas corresponden a URL directas con HTTP 200, título, vía, modalidad y créditos literales. Las 48 citas distintas se encontraron en texto. Las 64 URL están documentadas y se comprobaron tamaño y SHA-256 de 56 respuestas.","id":"distance-seven-universities"}

## Effects
- En dev/SoT/deep-research/distance.1/ quedan FINDINGS.md (50 líneas), candidates.tsv (14 filas de datos), PENDING.md (49 líneas), urls.tsv (64 pedidos únicos) y este estado para el join. En evidence/distance/ quedan 56 respuestas, 55 textos e index.tsv (SHA-256 caa0a3d2d71e32eeb0c05b75416608fa0c415982a95329a5b427031685d44a24). Ninguna integración en los libros ni mutación de Git.

## Delegations
none

## Blocker
none

## Next
none

## Status
DONE
