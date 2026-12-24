# Plan para organizar la base de conocimiento

Aprobado por el owner el 2026-12-24 y recortado el mismo día con la auditoría de exceso hecha con Codex (`dev/SoT/deep-research/plan-audit/FINDINGS.md`). El recorte espera la lectura del owner. Los nombres de archivos y de claves quedan para el final.

## 1. Qué tiene que responder

Siempre sobre cursos universitarios a distancia con crédito para un título o una certificación oficial. Coursera y los cursos sin crédito quedan fuera.

1. **Qué puedo tomar a distancia de una materia.** Los cursos, con sus requisitos, créditos, para qué valen, fechas y arancel.
2. **Qué exige cada carrera.** Las materias de ingeniería biomédica, biotecnología, bioinformática y Computer Science, según sus planes.
3. **Qué temas trae un curso y el mío no.** Se responde al momento de la consulta: el owner aporta el programa de su curso y se compara con los programas guardados, citando los dos.
4. **Qué créditos suman.** Lo que cada unidad imprime sobre acumular créditos hacia un certificado o un título.
5. **Qué leer.** La bibliografía que imprime cada programa. Los cinco libros clave por curso son una etapa posterior.

El plan y los programas de la universidad local (UNCUYO, Licenciatura en Ciencias de la Computación) no se cargan ni se investigan: el owner ya los conoce.

## 2. Cómo se organiza

- **Carreras y materias.** Un índice navegable con los planes que ya hay. Los planes se conservan como están, con sus requisitos, sus alternativas y sus grupos de optativas. La materia es la entrada del índice.
- **Curso a distancia.** Una ficha por curso identificado, con universidad, unidad, nivel, modalidad, créditos y para qué valen, requisitos, duración, horas, inscripción, fechas, arancel si está, programa y bibliografía. Cada dato conserva su fuente.
- **Unidad.** Las reglas comunes de inscripción, admisión, exámenes y crédito de una unidad (por ejemplo Harvard Extension) se guardan una sola vez y no se repiten en cada curso.
- **Programa.** Uno por curso, con los temas que publica. Los programas de cursos de campus sirven de referencia y van identificados como tales.

Reglas:

- Un hecho es lo que una fuente imprime, con su cita.
- Una clasificación (este curso va en esta materia) sirve solo para navegar. No acredita equivalencias, cumplimiento de requisitos, reconocimiento de créditos ni cobertura de contenidos.
- No se asigna cada línea de programa a un tema general. Una brecha se ve comparando dos programas. Lo que el texto disponible no trae queda como "no documentado".
- Que una fuente no imprima un requisito no prueba que no exista.

## 3. Formato

Libro HTML de NGR (decisión del owner del 2026-12-24). Es la primera y por ahora única vista. El mapa interactivo y la preparación para oracle se arman después, con los mismos datos.

## 4. Qué hay hoy

| Material | Cantidad |
|:--|--:|
| Planes de carrera auditados | 54 |
| Líneas de esos planes | 1832 |
| Hechos de formatos y campos de aplicación | 1825 |
| Universidades con vías a distancia con crédito | 25 |
| Fichas de curso a distancia | 8 |
| Programas de referencia de MIT | 24 |
| Programas de referencia de Stanford | 12 |
| Programas de UNER (bioingeniería) | 18 |

- De las ocho fichas, todas de Fisiología, una trae los temas semana por semana, otra los objetivos y seis solo la descripción del catálogo. Cuatro traen bibliografía.
- Las líneas de planes incluyen alternativas y grupos de optativas: no son 1832 cursos.
- Los programas de referencia están en la rama `main`, commit `087dec8`, y esta sesión no los releyó.

## 5. Orden de trabajo

Cada paso termina en algo que el owner lee antes de seguir.

1. **Página de Fisiología del libro**, con lo que ya hay: las ocho fichas resumidas, las opciones de inscripción, las condiciones del crédito, los programas disponibles y, a la vista, qué falta. Sin investigación nueva.
2. **Programas que faltan de esos cursos**, leyendo con navegador las páginas públicas que se arman con JavaScript (autorizado por el owner el 2026-12-24).
3. **Índice de carreras y materias** con los planes que hay, con agrupación provisional hasta que el owner la revise.
4. **Materia por materia**, en el orden que el owner indique: fichas de los cursos a distancia y sus programas. Se muestra cada materia antes de empezar la siguiente.
5. **Después:** los cinco libros por curso y Zotero; el mapa interactivo; la preparación para oracle; los nombres de archivos; el borrado de `kb/A1/` con la palabra del owner.

## 6. Costo

- La investigación sigue en Opus con esfuerzo máximo, como fijó el owner, con encargos acotados: un curso o una página por agente, evidencia compartida por unidad y resultados parciales.
- La misión de Fisiología con crédito hizo los ocho cursos en un solo contexto: 144 llamadas que releyeron un contexto que creció de 35 mil a 478 mil tokens. Los 39,9 millones que sumó son esa relectura, no trabajo nuevo.
- Antes de cada encargo se le dice al owner cuánto se espera que cueste.
