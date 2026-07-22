# Programas de carreras — relevamiento

Planes de estudio y programas analíticos (syllabi) de carreras de grado y posgrado en
computación, bioingeniería y bioinformática. Relevado el 2026-07-21.
Todas las URLs citadas fueron verificadas con descarga real (HTTP 200 + content-type
correcto); no hay URLs inferidas.

## Organización

**Universidad arriba, carrera abajo.** Dentro de cada carrera, estructura plana:

```
<UNIVERSIDAD>/<carrera>/
  plan-de-estudios/   ordenanzas, mallas, correlatividades, contenidos mínimos
  programas/          UN archivo por materia
```

```
MIT/                biological-engineering · computational-biology · eecs-computer-science
Stanford/           bioengineering · biomedical-data-science · computer-science
UBA/                ciencias-de-la-computacion
UM/                 bioingenieria
UNCUYO/             ciencias-de-la-computacion
UNER/               bioinformatica · bioingenieria
```

**No hay carpetas por año.** Cuando una materia tenía programa en 2024, 2025 y 2026, se
conservó **el más reciente** en `programas/`; las versiones viejas quedaron en
`_versiones-anteriores/` (no se borró nada). Los nombres de archivo están normalizados
(`sistemas-operativos.pdf`), no con el nombre original del share.

En Stanford y MIT la "carrera" es el programa de maestría, y los syllabi de cada uno
viven dentro de su carpeta (`syllabi/`, `ocw-syllabi/`). El `INDEX.md` está en la carpeta
de la carrera cuando documenta una sola, y en la de la universidad cuando cubre varias.

## Resumen

### Argentina — grado

| Carrera | Programas | Estado |
|---|---|---|
| UNCUYO — Lic. en Ciencias de la Computación | **44** | 34/40 obligatorias + optativas |
| UBA Exactas — Lic. en Ciencias de la Computación | **58** | Completo pero desactualizado |
| UNER — Bioingeniería | **18** | De archivo (2016–2019) |
| UNER — Lic. en Bioinformática | **0** | Solo contenidos mínimos |
| UM — Bioingeniería | **0** | No publicado |

### EE.UU. — maestrías

| Programa | Qué hay |
|---|---|
| Stanford — MS Biomedical Data Science / Bioengineering / CS | requisitos + **953** descripciones de curso |
| MIT — SM Computational Science & Engineering | requisitos + **233** materias + **25** syllabi OCW |

Total: 439 archivos, 173 MB, 180 PDFs (todos válidos).

**Nota de método para EE.UU.:** las universidades norteamericanas no publican "programas
analíticos" al estilo argentino. Lo público y autoritativo son los *degree requirements*
(Bulletin / Catalog) y las *course descriptions*. El syllabus por curso vive en Canvas,
cerrado. La excepción real es **MIT OpenCourseWare**, que sí publica syllabus completo
con calendario y bibliografía.

---

## UNCUYO — Licenciatura en Ciencias de la Computación

**Facultad de Ingeniería** (no FCEN; en UNCUYO no existe Facultad de Informática).
Planes: Ord. 93/2023-CS (vigente) y Ord. 40/2017-CS (en extinción).

Los programas no están en la página de la carrera. Viven en un Nextcloud institucional
enlazado desde el [hub de estudiantes](https://ingenieria.uncuyo.edu.ar/estudiantes/programas-de-espacios-curriculares):
share `https://nube.ingenieria.uncuyo.edu.ar/s/FPmPtZAkr29Banj` (sufijo `/download` da el ZIP completo).

Formato: plantilla institucional **"P1: Programa Espacio Curricular"** — código
SIU-Guaraní, créditos, bloque, equipo docente con emails, fundamentación, contenidos por
unidad, metodología, evaluación y bibliografía. Todos con capa de texto.

### Cobertura (auditada archivo por archivo)

Se bajaron **90 PDFs = 100% del share** (verificado con diff contra el ZIP). Esos 90
archivos son **43 materias únicas**: muchas se repetían entre años y ordenanzas.

- **33 de las 40 obligatorias** con programa propio.
- **+1** Inglés IV, tomado del share de **Mecatrónica** (`ingles-iv__equivalente-mecatronica.pdf`).
  No es el programa de LCC: es el espacio equivalente de otra carrera, bajo otra ordenanza.
- **Optativas I–IV** cubiertas por 10 electivas (prefijo `opt-`): Bioinformática, Sistemas
  Complejos, Robótica Móvil, Procesamiento de Imágenes, Sistemas Embebidos, Middlewares
  Distribuidos, Arquitecturas Distribuidas, Comunicación Técnica I/II, Desarrollo de
  Competencias Gerenciales.
- **6 obligatorias sin programa en ningún lado**: Arquitecturas de las Computadoras II,
  Gestión de Proyectos Software, Legislación, Taller de Tesina, Inglés V, Práctica de
  Actividades Físicas Saludables. Se buscaron en los otros cinco shares de la facultad
  (629 PDFs) sin resultado.

`_versiones-anteriores/` guarda los 47 duplicados de años previos.

**Renombres a tener en cuenta:** *Sistemas Inteligentes I/II* se publican como
*Inteligencia Artificial I/II*; *Ingeniería del Software* como *Ingeniería de/en Software*;
*Métodos Numéricos y Programación* como *Métodos Numéricos y Computación*.

**Trampas de archivo:** un PDF venía con extensión en mayúsculas (`.PDF`), invisible a
cualquier glob `*.pdf` case-sensitive — ya normalizado. Y las ordenanzas del plan son
**escaneos sin texto**; la grilla del Anexo I no se lee sin OCR. Alternativa en texto real:
<https://ingenieria.uncuyo.edu.ar/estudios/titulo/licenciatura>

Otros shares de la facultad (mismo prefijo `https://nube.ingenieria.uncuyo.edu.ar/s/`):
Arquitectura `5amWi5jWpmAZ8A4` · Civil `w4YkTJzcryaD2Aq` · Industrial `Qj392wqarYsrQH3` ·
Petróleo `KLytdEMoeziQ4SS` · Mecatrónica `xWL4sdsd4EPjF3y`

---

## UBA — FCEyN, Licenciatura en Ciencias de la Computación

El sitio del Departamento de Computación (`dc.uba.ar`) **no** aloja programas. La fuente
es la **Biblioteca Digital de Exactas**, colección "Programas de las asignaturas": 10.626
syllabi, 1.127 del DC. Patrón verificado:
`https://bibliotecadigital.exactas.uba.ar/download/programa/<id>.pdf`

`programas/` — 58 PDFs, sin duplicados (el año va en el nombre del archivo):
48 programas históricos 1970–2015 y 10 optativas recientes 2024–2026.

`plan-de-estudios/` — Plan 2023 (v11/2025 y v07/2024), propuesta de reforma, grilla del
Plan 1993, más dos MD con los **contenidos mínimos oficiales** (Código UBA, Libro V,
Título 12, Cap. A, con la tabla de equivalencias Plan 2023 ↔ 1993) y la tabla "Temas del
Plan".

**La limitación importante:** las 19 obligatorias del Plan 2023 tienen contenidos mínimos
oficiales, y 17 tienen además programa detallado — pero es el de la materia equivalente
del **Plan 1993**. Los más nuevos son *Organización del Computador I* (2002) y
*Programación Concurrente* (2015). Hay **cero** programas bajo los nombres del Plan 2023.
Falta por completo *Seminario sobre Tecnología y Sociedad*.

**Calidad:** 36 de los 48 históricos tienen capa de texto; **12 son escaneos sin texto**
(los de 1988–1991 son los peores, tres con 0 caracteres). Las 10 recientes, todas con texto.

Los 10 PDFs recientes son formalmente **cursos de posgrado** aprobados por RESCD, con el
programa como anexo. Que sean acreditables como optativas de grado es inferencia.

Los syllabi actuales están en el Campus Virtual (`campus.exactas.uba.ar`), cerrado.

---

## UNER — Bioingeniería y Bioinformática

**Facultad de Ingeniería de UNER (FIUNER)**, Oro Verde. Host: `ingenieria.uner.edu.ar`
(`fi.uner.edu.ar` no resuelve). Son **dos carreras distintas** y se mantienen separadas.

### `bioinformatica/` — Licenciatura en Bioinformática

Solo `plan-de-estudios/`: Plan 2025 (Res. C.S. 005/25, 35 pp, texto limpio), Plan 2013
(Res. C.S. 323/12), ambos esquemas de correlatividades y la disposición de validez
nacional 2026.

**No hay programas por materia publicados.** El sitio departamental de cátedras
(`/academica/catedras/`) está caído (404 verificado). El mejor sustituto es la sección
**CONTENIDOS MÍNIMOS** del plan 2025: cubre 34/34 materias, pero con 2–6 líneas cada una,
sin objetivos ni bibliografía.

Los programas reales están en el **Campus Virtual** (`campus.ingenieria.uner.edu.ar`),
cerrado. El listado de cursos sí es público y confirma 28 espacios bajo el plan 2013 y 14
bajo el 2025.

### `bioingenieria/` — Bioingeniería

`programas/` — **18 cátedras con programa analítico real**, un `.md` por materia, con sus
secciones en orden (Descripción, Objetivos, Programa Analítico, Metodología, Bibliografía,
Cuerpo Docente). El programa analítico va de ~2.000 a ~6.400 caracteres, con contenidos
unidad por unidad y bibliografía con ediciones. Rescatados de la Wayback Machine
(snapshots 2016–2019) y fusionados desde 125 fragmentos sueltos; los fragmentos originales
quedan en `_fragmentos-originales/`.

`_fichas-sin-programa/` — **15 cátedras cuyo archivo NO contiene programa analítico.**
El sitio original solo había publicado una descripción de la materia, y en dos casos
(`biomateriales-y-biocompatibilidad`, `proyecto-final`) únicamente la lista de docentes.
`complementos-de-bioingenieria` tiene una sección titulada "Programa Analítico" que en el
sitio original era un stub vacío que solo repite el título. **No usar como programas.**

`plan-de-estudios/` — planes 2025 y 2008 + correlatividades.
`_departamentos/` — 8 páginas institucionales de departamento (no son programas).

**Advertencia:** estos programas son de **Bioingeniería**, no de Bioinformática, y son de
2016–2019. Mapearlos a materias de Bioinformática es inferencia: las fuentes nunca dicen a
qué carrera servía cada cátedra, y los snapshots son anteriores al plan 2025.

2 de los 9 PDFs de UNER son escaneos sin texto (`Plan-2013-Res-CS-323-12.pdf`,
`Plan-2008-Res-CS-309-07.pdf`). No se les hizo OCR: el `tesseract` local solo tiene datos
en inglés y OCR inglés sobre castellano corrompe en silencio. Arreglo:
`brew install tesseract-lang` y después `ocrmypdf -l spa`.

Contacto verificado: **`coordinacion_academica.ingenieria@uner.edu.ar`** — Coordinación de
Bioingeniería, Bioinformática y Transporte, int. 137, lun–vie 15–19 h.

**Gotcha del Digesto:** los links públicos apuntan a `documento.frame.php?cod=N`, que
devuelve un frameset HTML de 938 bytes, no el PDF. El archivo real está en
`documento.view.php?cod=N`.

---

## UM — Bioingeniería

**No hay programas por materia publicados en ningún lado.** Verificado contra el sitio
vivo, el Moodle (`virtual.um.edu.ar/course/index.php` redirige a login), el portal de
estudiantes, el repositorio RIDUM (42 comunidades / 102 colecciones, sin syllabi) y el
archivo histórico de la Wayback Machine, incluido el LMS viejo en Claroline
(`um.edu.ar/catedras/`, siempre detrás de login).

`plan-de-estudios/` es todo lo que existe:

- `Plan-de-estudios-BIO.pdf` — 1 pág., malla: código, materia, H.SEM, créditos.
- `Plan-de-correlatividades-y-creditos-BIO.pdf` — 2 págs., correlativas + créditos mínimos
  por año. Total 200 créditos, 51 materias. No está enlazado desde la página de la carrera.
- `FI-Creditos-de-la-carrera-Bioingenieria.pdf` — escaneo sin capa de texto.

Para conseguir los programas hay que pedirlos: `instituto.bioingenieria@um.edu.ar`, o
Secretaría Académica de FI (Ing. David Hernández, `david.hernandez@um.edu.ar`,
+54 261 348-1960). Si es para equivalencias, pedir explícitamente **"programas analíticos
sellados"** — trámite arancelado, distinto de cualquier cosa publicada en la web.

Referencia parcial: [Res. ME 1603/04](https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-1603-2004-102033/texto)
fija contenidos básicos de Bioingeniería por área (Ciencias Básicas 900 h, Tecnologías
Básicas 575 h, etc.), no por materia.

---

## Stanford — maestrías (año académico 2025-2026)

Fuentes: Stanford Bulletin (SPA sobre Coursedog; se usaron las dos APIs internas) y
ExploreCourses (`academicYear=20252026`). Receta de reproducción en `INDEX.md` §3.

**Ojo con el rename:** el MS in Biomedical Informatics ya no existe con ese nombre. Es el
**MS in Biomedical Data Science (`BMDS-MS`)** desde 2025-08-01, y el código de materia pasó
de `BIOMEDIN` a `BMDS` — una consulta por `BIOMEDIN` en 2025-26 devuelve cero cursos. Es
rename, no carrera nueva (mismo CIP 51.2706). Se guardó el registro legacy con banner
SUPERSEDED.

| | BMDS-MS | BIOE-MS | CS-MS |
|---|---|---|---|
| Unidades | 45 | 45 | 45 (≥36 con nota) |
| Core | 12 u: BMDS 202/212/214/215 | 2 u seminarios: BIOE 393 + MED 255 | Foundations: CS 103, probabilidad, CS 161, CS 107, CS 111 |
| Tracks | ninguno | ninguno | **9 especializaciones** |
| Tesis | track académico: paper aprobado por 2 docentes | no | coursework; opcional *MS with Distinction in Research* |

Especializaciones de CS-MS: AI, Computational Biology, Computer and Network Security, HCI,
Information Management and Analytics, Software Theory, Systems, Theoretical CS, Visual
Computing.

Bioengineering **no tiene tracks**: las "focus areas" del sitio son texto orientativo, no
subplanes del Bulletin.

Descripciones capturadas: 375 (BMDS), 255 (BIOE), 323 (CS), en `.md` y `.csv`. Más listados
de departamento con período y docente: BMDS 66, BIOE 107, CS 365.

No público: syllabi por curso (Canvas/SUNet; 12 sitios de cátedra públicos rescatados en
`syllabi/`), program sheets vigentes de CS (migrados a GIN autenticado — solo hay los
archivados 2021-22/2022-23), y el DBDS Student Handbook (visor Acrobat, no descargable).

---

## MIT — maestrías (MIT Bulletin 2025–2026)

**El hallazgo principal es negativo:**

- **Computer Science (EECS): no hay maestría independiente.** La admisión es solo al
  doctorado, el SM se obtiene *en route* dentro del PhD, y el MEng (6-P) está abierto
  únicamente a estudiantes de grado de MIT. La única vía externa es el doble título LGO.
- **Bioengineering (Course 20): no hay maestría independiente.** El MEBE es solo para
  estudiantes de grado de MIT; fuera de eso es PhD/ScD. BE tampoco está en LGO.
- **Computational and Systems Biology (CSB): solo PhD.**
- **La única maestría autónoma real es el SM in Computational Science and Engineering
  (CSE), 108 unidades, con tesis**, orientable a biología computacional vía electivas.

Sobre HST/IMES: aparece un código "SM Health Sciences and Technology" en el índice
interdisciplinario, pero la página de programas describe solo el MD y el MEMP PhD.
**Inferido**, no verificado: no hay vía de admisión ni cuadro de requisitos publicado.

Capturado: 45 MD + 4 CSV. 233 descripciones de materia con unidades en formato L-Lab-P y
correlativas (177 EECS de posgrado, 43 de Course 20, 7 CSB, 6 CSE), y **25 syllabi de OCW**
en `ocw-syllabi/`, enriquecidos con calendario, lecturas y apuntes.

Dos detalles: OCW publica los syllabi **solo en HTML, no hay PDFs** (verificado en las 25
páginas), y los archivos usan numeración de materia **anterior a 2022**, así que `INDEX.md`
mapea cada una a su número actual (6.047 → 6.8700[J], 6.867 → 6.7900, etc.).
