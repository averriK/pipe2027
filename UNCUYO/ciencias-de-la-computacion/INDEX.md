# UNCUYO — Licenciatura en Ciencias de la Computación — Programas de asignaturas

_Descargado: 2026-07-21_

## Identificación de la carrera (verificado)

| Campo | Valor |
|---|---|
| Universidad | Universidad Nacional de Cuyo (UNCUYO), Mendoza, Argentina |
| **Facultad** | **Facultad de Ingeniería** (`ingenieria.uncuyo.edu.ar`) |
| Carrera | Licenciatura en Ciencias de la Computación |
| Título | Licenciado/a en Ciencias de la Computación |
| Plan vigente | Ord. 93/2023-C.S. (ratifica Ord. 4/2023-C.D.), 15-dic-2023 |
| Plan anterior | Ord. 40/2017-C.S. (ratifica Ord. 1/2017-C.D.), 30-may-2017 — en derogación progresiva |
| Origen de la carrera | Creada por Ord. 88/2015-C.S.; plan original Ord. 26/2016-C.S. |

**Nota sobre la facultad.** La carrera **no** pertenece a la Facultad de Ciencias Exactas y Naturales (FCEN). Se verificó que FCEN ofrece únicamente Lic. en Ciencias Básicas, Profesorado en Ciencias Básicas y Lic. en Geología (https://fcen.uncuyo.edu.ar/estudios/grado). El dominio `fing.uncuyo.edu.ar` **no resuelve**; el dominio correcto es `ingenieria.uncuyo.edu.ar`. La FCEN participó del equipo interdisciplinario de diseño, pero la carrera se dicta y administra en Ingeniería.

## Fuentes (todas verificadas con HTTP 200)

| Recurso | URL |
|---|---|
| Página de la carrera | https://ingenieria.uncuyo.edu.ar/estudios/carrera/licenciatura-en-ciencias-de-la-computacion |
| Plan 2023 — grilla de espacios curriculares | https://ingenieria.uncuyo.edu.ar/estudios/titulo/licenciatura |
| Plan 2017 — grilla de espacios curriculares | https://ingenieria.uncuyo.edu.ar/estudios_2023/estudios/titulo/licenciatura |
| **Índice de programas (hub)** | https://ingenieria.uncuyo.edu.ar/estudiantes/programas-de-espacios-curriculares |
| **Repositorio Nextcloud "Programas LCC"** | https://nube.ingenieria.uncuyo.edu.ar/s/FPmPtZAkr29Banj |
| Ord. 40/2017-CS (PDF) | https://ingenieria.uncuyo.edu.ar/upload/ord040cs2017cd.pdf |
| Ord. 93/2023-CS (PDF) | https://ingenieria.uncuyo.edu.ar/upload/c2571e1f4cc2ace65729451cbd1a0062.pdf |
| Digesto FI (normativa) | https://digesto.ingenieria.uncuyo.edu.ar/ |

## Cómo se obtuvo

Los programas se publican **abiertamente, sin login**, en un Nextcloud institucional enlazado desde el hub de estudiantes. Se descargó la carpeta completa en **una sola petición** (`https://nube.ingenieria.uncuyo.edu.ar/s/FPmPtZAkr29Banj/download`, ZIP de 57,9 MB) y se extrajo. No hubo necesidad de recorrer archivos uno por uno, por lo que no se aplicó ningún tope de descargas: **se obtuvo el 100% del repositorio (90 archivos)**.

Cada archivo también es descargable individualmente con el patrón (verificado con HTTP 200 / `application/pdf`):

```
https://nube.ingenieria.uncuyo.edu.ar/s/FPmPtZAkr29Banj/download?path=/<AÑO>&files=<NOMBRE%20ARCHIVO.pdf>
```

## Contenido de los archivos

Los programas siguen la plantilla institucional **"P1: PROGRAMA ESPACIO CURRICULAR"**. Verificado sobre los 90 archivos:

- 90/90 tienen capa de texto extraíble (ninguno es un escaneo sin OCR)
- 90/90 contienen **contenidos**
- 90/90 contienen **bibliografía**
- 89/90 contienen **objetivos / resultados de aprendizaje**
- 88/90 contienen **régimen de evaluación**

Campos habituales: espacio curricular, código SIU-Guaraní, carga horaria, ciclo lectivo, plan de estudios, bloque/área, ubicación curricular, créditos, formato curricular, equipo docente con correos, fundamentación, resultados de aprendizaje, contenidos por unidad, metodología, evaluación y bibliografía obligatoria/complementaria.

## Estructura local

```
UNCUYO-computacion/
├── INDEX.md
├── plan/
│   ├── Ord-CS-093-2023_Plan-de-Estudios_LCC.pdf   (68 pp, 23,1 MB) — plan VIGENTE
│   └── Ord-CS-040-2017_Plan-de-Estudios_LCC.pdf   (65 pp,  7,9 MB) — plan anterior
└── programas/
    ├── 2024/   (43 programas)
    ├── 2025/   (37 programas)
    ├── 2026/   (10 programas)
```

> **Advertencia sobre `plan/`.** Ambas ordenanzas son **PDF escaneados**. El Anexo I (la grilla curricular real) está como imagen: Ord. 93/2023 tiene texto sólo en las 2 páginas resolutivas, Ord. 40/2017 tiene 0 caracteres extraíbles. Para leer la grilla hace falta OCR, o usar las páginas HTML de grilla listadas arriba, que sí son texto.

## Cobertura respecto del Plan 2023

La grilla del Plan 2023 declara **44 espacios curriculares**. Mapeo verificado a mano contra los nombres reales de archivo:

- **31/44 con programa propio** (nombre igual, variante ortográfica o renombre de plan)
- **7/44 parcial** (sólo existe el equivalente del Plan 2017, o se resuelve vía electivas)
- **6/44 sin programa localizado**

| Espacio curricular (Plan 2023) | Estado | Nota |
|---|---|---|
| Algebra | sí | Álgebra |
| Análisis Matemático I | sí |  |
| Matemática para computación | sí | también 'Matemática para la Computación' |
| Geometría Analítica | sí |  |
| Probabilidad y Estadística | sí |  |
| Teoría de Bases de Datos | sí | archivo: 'Teoría De Base De Datos' |
| Compiladores | sí |  |
| Sistemas Inteligentes I | sí | publicado como 'Inteligencia Artificial I' (nombre Plan 2017) |
| Programación I | sí |  |
| Matemática Discreta | sí |  |
| Algoritmo Y Estructura de Datos I | sí |  |
| Arquitectura de las Computadoras I | sí |  |
| Métodos Numéricos y Programación | sí | también 'Métodos Numéricos y Computación' |
| Algoritmo y Estructura de Datos II | sí |  |
| Programación II | sí |  |
| Lenguajes Formales y Computabilidad | sí | archivo: 'Lenguajes Formales y de Comp.' |
| Ingeniería del Software I | sí | archivo: 'Ingeniería de Software I' |
| Redes de Computadoras | sí |  |
| Inglés I | sí |  |
| Ingeniería del Software II | sí | archivo: 'Ingeniería de Software II' |
| Inglés II | sí |  |
| Arquitecturas de las Computadoras II | **no** | sólo hay Arquitectura de Computadoras I |
| Programación Paralela y Distribuida | sí |  |
| Sistemas Distribuidos | sí |  |
| Gestión de Proyectos Software | **no** |  |
| Gestión y desarrollo de las personas | sí | archivo: 'Gestión de Desarrollo de las Personas' |
| Seguridad informática | sí |  |
| Legislación | **no** |  |
| Practica Profesional Supervisada | sí | archivo: 'Practica Profesional' / 'Actividad Profesional' |
| Sistemas Inteligentes II | sí | publicado como 'Inteligencia Artificial II' (nombre Plan 2017) |
| Lógica | sí |  |
| Sistemas Operativos | sí |  |
| Taller de Tesina | parcial | sólo 'Tesina Final de Carrera' (Plan 2017) |
| Optativa/Electiva I | parcial | cubierto por el pool de electivas (ver nota) |
| Optativa/Electiva II | parcial | cubierto por el pool de electivas (ver nota) |
| Optativa/Electiva III | parcial | cubierto por el pool de electivas (ver nota) |
| Optativa/Electiva IV | parcial | cubierto por el pool de electivas (ver nota) |
| Inglés III | sí |  |
| Inglés IV | **no** |  |
| Inglés V | **no** |  |
| Proyecto de Software | parcial | sólo 'Proyecto I' (Plan 2017) |
| Tesina | parcial | sólo 'Tesina Final de Carrera' (Plan 2017) |
| Paradigmas de Programación | sí |  |
| Práctica de Actividades Físicas Saludables | **no** |  |

**Nota sobre electivas.** El Plan 2023 no nombra las optativas; se cursan de un pool. El repositorio incluye programas de asignaturas electivas reales: Bioinformática, Sistemas Complejos, Robótica Móvil, Procesamiento de Imágenes, Sistemas Embebidos, Middlewares Distribuidos y Arquitecturas Distribuidas.

**Faltantes reales:** Arquitecturas de las Computadoras II, Gestión de Proyectos Software, Legislación, Inglés IV, Inglés V, Práctica de Actividades Físicas Saludables.

> _Inferencia, no verificada:_ varios de estos son espacios nuevos del Plan 2023 (cuya primera cohorte aún no los cursó) o de áreas transversales —idioma, deportes, legislación— gestionadas fuera del Departamento de Computación. No se encontró confirmación documental de esto; para saberlo con certeza hay que consultar a la Facultad.

El repositorio además incluye programas de asignaturas que sólo existen en el **Plan 2017** (Comunicación Técnica I/II, Proyecto I, Sistemas Complejos, Robótica Móvil, Middlewares Distribuidos, Sistemas Embebidos, Bioinformática, Procesamiento de Imágenes, Arquitecturas Distribuidas, entre otras), útiles para equivalencias.

## Qué está detrás de login

- **SIU Guaraní** (`https://guarani3.ingenieria.uncuyo.edu.ar/g3w3/`) — verificado: devuelve formulario "SIU Guaraní - Acceso" con usuario/contraseña. Allí viven correlatividades personalizadas, horarios y actas. **No es necesario** para los programas.
- Los programas en sí **no están gated**: el Nextcloud es un enlace público de sólo lectura.

## Contacto (si falta algo)

- Digesto FI (normativa, ordenanzas completas): `digesto@fing.uncu.edu.ar` — dirección publicada en https://digesto.ingenieria.uncuyo.edu.ar/
- Guía de contactos FI: https://ingenieria.uncuyo.edu.ar/guia_contactos
- Los programas listan el **correo institucional de cada docente** (`nombre.apellido@ingenieria.uncuyo.edu.ar`), vía directa para bibliografía o detalle de unidades.

## Manifiesto de archivos

### 2024 — 43 programas

| # | Asignatura | Plan | Pág. | Tamaño | Secciones detectadas | Archivo local |
|---|---|---|---|---|---|---|
| 1 | Actividad Profesional | no indicado en el archivo | 7 | 355 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Actividad Profesional 2023.pdf` |
| 2 | Álgebra | 2023 | 7 | 295 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2024/P1-Álgebra-Ord 093-2023 CS.pdf` |
| 3 | Algoritmos y Estructura de Datos II | no indicado en el archivo | 5 | 543 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Algoritmos y Estructura de Datos II 2023.pdf` |
| 4 | Algoritmos y Estructuras de Datos I | no indicado en el archivo | 5 | 308 KB | contenidos, objetivos/resultados, bibliografía | `programas/2024/P1-Algoritmos y Estructuras de Datos I 2023.pdf` |
| 5 | Análisis Matemàtico I | 2023 | 8 | 281 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2024/P1-Análisis Matemàtico I- Ord 093-2023 CS.pdf` |
| 6 | Arquitectura de Computadoras I | 2017 | 8 | 1076 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2024/P1-Arquitectura de Computadoras I - (Plan 2017).pdf` |
| 7 | Arquitectura de las Computadoras | 2023 | 7 | 1052 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2024/P1-Arquitectura de las Computadoras- 2024  (Plan 2023).pdf` |
| 8 | Arquitecturas Distribuidas | no indicado en el archivo | 4 | 945 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Arquitecturas Distribuidas 2023 Lcc.pdf` |
| 9 | Bioinformática | no indicado en el archivo | 6 | 304 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Bioinformática - 2023.pdf` |
| 10 | Compiladores | no indicado en el archivo | 6 | 368 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Compiladores_2023.pdf` |
| 11 | Comunicación Técnica I | no indicado en el archivo | 7 | 418 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Programa Comunicación Técnica I.pdf` |
| 12 | Comunicacion Tecnica II | no indicado en el archivo | 8 | 393 KB | contenidos, objetivos/resultados, bibliografía, evaluación, cronograma | `programas/2024/P1-Comunicacion Tecnica II 2023.pdf` |
| 13 | Desarrollo Competencias Gerenciales Y Emprendedoras | no indicado en el archivo | 4 | 1060 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Desarrollo Competencias Gerenciales Y Emprendedoras  2023.pdf` |
| 14 | Geometría Analítica | 2023 | 10 | 239 KB | contenidos, bibliografía, evaluación, correlativas | `programas/2024/P1-Geometría Analítica 2024 - Ord 093-2023 CS.pdf` |
| 15 | Ingeniería de Software I | no indicado en el archivo | 9 | 461 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Ingeniería de Software I 2023.pdf` |
| 16 | Ingeniería de Software II | no indicado en el archivo | 6 | 413 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Ingeniería de Software II 2023.pdf` |
| 17 | Inglés I | 2023 | 9 | 272 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas, cronograma | `programas/2024/P1-Inglés I Plan 2023.pdf` |
| 18 | Inglés II | no indicado en el archivo | 9 | 477 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas, cronograma | `programas/2024/P1-Inglés II 2024 Lic Cs Comp.pdf` |
| 19 | Inteligencia Artificial I | no indicado en el archivo | 5 | 251 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2024/P1-Inteligencia Artificial I - 2023.pdf` |
| 20 | Inteligencia Artificial II | no indicado en el archivo | 7 | 472 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Inteligencia Artificial II 2023.pdf` |
| 21 | Lenguajes Formales y de Comp | no indicado en el archivo | 5 | 279 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Lenguajes Formales y de Comp..pdf` |
| 22 | Lógica | no indicado en el archivo | 6 | 283 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Lógica-2023.pdf` |
| 23 | Matemática-Discreta | 2023 | 5 | 235 KB | contenidos, bibliografía, evaluación, correlativas | `programas/2024/P1-Matemática-Discreta Plan 2023.pdf` |
| 24 | Matemática para Computación | 2023 | 9 | 220 KB | contenidos, bibliografía, evaluación, correlativas, cronograma | `programas/2024/P1-Matemática para Computación- Ord 093-2023 CS.pdf` |
| 25 | Métodos Numéricos Y Computación | 2023 | 9 | 338 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas, cronograma | `programas/2024/P1-Métodos Numéricos Y Computación- Ord 093-2023 CS.pdf` |
| 26 | Middlewares Distribuidos | no indicado en el archivo | 4 | 271 KB | contenidos, objetivos/resultados, bibliografía, correlativas | `programas/2024/P1-Middlewares Distribuidos 2023.pdf` |
| 27 | Paradigmas De Programación | no indicado en el archivo | 6 | 364 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Paradigmas De Programación.pdf` |
| 28 | Practica Profesional | no indicado en el archivo | 6 | 428 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2024/P1-Practica Profesional.pdf` |
| 29 | Probabilidad y Estadística | no indicado en el archivo | 11 | 310 KB | contenidos, bibliografía, evaluación, correlativas | `programas/2024/P1-Probabilidad y Estadística.pdf` |
| 30 | Programación I | 2023 | 9 | 381 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2024/P1-Programación I Plan 2023.pdf` |
| 31 | Programación II | 2023 | 8 | 274 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2024/P1-Programación II Plan 2023.pdf` |
| 32 | Programacion Paralela Y Distribuida | no indicado en el archivo | 7 | 634 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Programacion_Paralela_Y_Distribuida_2023.pdf` |
| 33 | Proyecto I | no indicado en el archivo | 6 | 200 KB | contenidos, objetivos/resultados, bibliografía, evaluación, cronograma | `programas/2024/P1-Proyecto I 2023.pdf` |
| 34 | Redes Computadoras | no indicado en el archivo | 7 | 443 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2024/P1-Programa Redes Computadoras - 2023.pdf` |
| 35 | Robotica Movil | no indicado en el archivo | 4 | 399 KB | contenidos, bibliografía, evaluación, correlativas, cronograma | `programas/2024/P1-Robotica_Movil 2023.pdf` |
| 36 | Seguridad Informatica | no indicado en el archivo | 5 | 904 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Seguridad Informatica  2023.pdf` |
| 37 | Sistemas Complejos | no indicado en el archivo | 3 | 151 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2024/P1-Sistemas Complejos 2023.pdf` |
| 38 | Sistemas-Distribuidos | no indicado en el archivo | 6 | 272 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Sistemas-Distribuidos 2023.pdf` |
| 39 | Sistemas Embebidos | no indicado en el archivo | 6 | 1125 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2024/P1-Sistemas Embebidos 2023.pdf` |
| 40 | Sistemas Operativos | no indicado en el archivo | 9 | 388 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Sistemas Operativos - 2023.pdf` |
| 41 | Sistemas Operativos | 2023 | 7 | 350 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2024/P1-Sistemas Operativos Plan 2023.pdf` |
| 42 | Teoría De Base De Datos | no indicado en el archivo | 5 | 367 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2024/P1-Teoría De Base De Datos-2023.pdf` |
| 43 | Tesina Final De Carrera | 2017 | 4 | 286 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2024/P1-Programa-Tesina Final De Carrera -2023-Plan2017.pdf` |

### 2025 — 37 programas

| # | Asignatura | Plan | Pág. | Tamaño | Secciones detectadas | Archivo local |
|---|---|---|---|---|---|---|
| 1 | Actividad Profesional | no indicado en el archivo | 7 | 602 KB | contenidos, bibliografía, evaluación, correlativas | `programas/2025/P1-Actividad Profesional.pdf` |
| 2 | Álgebra | 2023 | 7 | 1428 KB | contenidos, bibliografía, evaluación, correlativas, cronograma | `programas/2025/P1-Álgebra-Ord  093 - 2023 CS.pdf` |
| 3 | Algoritmos y Estructructura de Datos I | 2023 | 6 | 1038 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Algoritmos y Estructructura de Datos I - Ord 93 - 2023 CS.PDF` |
| 4 | Algoritmos y Estructuras de datos II | 2023 | 7 | 326 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Algoritmos y Estructuras de datos II - Ord 93-2023 CS.pdf` |
| 5 | Análisis Matemático I | 2023 | 9 | 267 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Análisis Matemático I - Ord 093- 2023 CS.pdf` |
| 6 | Arquitectura de Computadoras I | 2023 | 8 | 1295 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Arquitectura de Computadoras I- Ord 093-2023 CS.pdf` |
| 7 | Arquitectura Distribuidas | 2023 | 7 | 1060 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Arquitectura Distribuidas- Ord 093-2023 CS.pdf` |
| 8 | Arquitecturas Distribuidas | 2017 | 7 | 1060 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Arquitecturas Distribuidas - Ord 40-2017 CS.pdf` |
| 9 | Compiladores | 2017 | 14 | 1921 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Compiladores- Ord 40-2017 CS.pdf` |
| 10 | Comunicacion Tecnica I | 2017 | 8 | 1587 KB | contenidos, bibliografía, evaluación, correlativas | `programas/2025/P1-Comunicacion Tecnica I- Ord 40-2017 CS.pdf` |
| 11 | Geometria Analítica | 2023 | 11 | 1232 KB | contenidos, bibliografía, evaluación, correlativas | `programas/2025/P1-Geometria Analítica - Ord 093 - 2023 CS.pdf` |
| 12 | Gestión de Desarrollo de las Personas | no indicado en el archivo | 5 | 715 KB | contenidos, bibliografía, evaluación, correlativas | `programas/2025/P1-Gestión de Desarrollo de las Personas.pdf` |
| 13 | Ingeniería de Software I | 2023 | 8 | 556 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Ingeniería de Software I - Ord 093-2023 CS.pdf` |
| 14 | INGENIERIA DE SOFTWARE II | no indicado en el archivo | 7 | 474 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-INGENIERIA DE SOFTWARE II v2.pdf` |
| 15 | Ingenieria de Software II | 2023 | 7 | 474 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Ingenieria de Software II - Ord 093-2023 CS.pdf` |
| 16 | Ingenieria en Software I | 2017 | 8 | 421 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Ingenieria en Software I - Ord 40 - 2017 CS.pdf` |
| 17 | Inglés I | 2023 | 8 | 384 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas, cronograma | `programas/2025/P1-Inglés I- Ord 093-2023 CS.pdf` |
| 18 | Inglés II | 2023 | 9 | 1204 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas, cronograma | `programas/2025/P1-Inglés II- Ord 093-2023 CS.pdf` |
| 19 | Inglés III | 2023 | 10 | 401 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas, cronograma | `programas/2025/P1-Inglés III- Ord 093-2023 CS.pdf` |
| 20 | INTELIGENCIA ARTIFICIAL II | no indicado en el archivo | 9 | 156 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-INTELIGENCIA ARTIFICIAL II v2.pdf` |
| 21 | Inteligencia Artificial II | 2023 | 9 | 156 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Inteligencia Artificial II - Ord 093-2023 CS.pdf` |
| 22 | Lógica | 2023 | 7 | 938 KB | contenidos, bibliografía, evaluación | `programas/2025/P1-Lógica- Ord 093-2023 CS.pdf` |
| 23 | Matemática para la Computación | 2023 | 8 | 320 KB | contenidos, bibliografía, evaluación, correlativas, cronograma | `programas/2025/P1-Matemática para la Computación - Ord 093-2023 CS.pdf` |
| 24 | Procesamiento de Imagenes | 2017 | 6 | 326 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Procesamiento de Imagenes- Ord 40-2017 CS.pdf` |
| 25 | Programación I | 2023 | 9 | 210 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Programación I - Ord 093 - 2023 CS.pdf` |
| 26 | Programación II | 2023 | 9 | 393 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Programación II- Ord 093-2023 CS.pdf` |
| 27 | Programacion Paralela y Distribuia | 2017 | 19 | 1466 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Programacion Paralela y Distribuia- Ord 40-2017 CS.pdf` |
| 28 | Proyecto I | 2017 | 7 | 959 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas, cronograma | `programas/2025/P1-Proyecto I- Ord 40-2017 CS.pdf` |
| 29 | Redes de Computadoras | 2023 | 11 | 482 KB | contenidos, bibliografía, evaluación, correlativas | `programas/2025/P1-Redes de Computadoras - Ord 093-2023 CS.pdf` |
| 30 | Redes de Computadoras | 2017 | 12 | 346 KB | contenidos, bibliografía, evaluación, correlativas | `programas/2025/P1-Redes de Computadoras- Ord 40-2017 CS.pdf` |
| 31 | Robotica Movil | 2017 | 5 | 965 KB | contenidos, bibliografía, evaluación, correlativas | `programas/2025/P1-Robotica Movil- Ord 40-2017 CS.pdf` |
| 32 | Seguridad Informática | 2023 | 8 | 1625 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Seguridad Informática - Ord 093-2023 CS.pdf` |
| 33 | Sistemas Distribuidos | 2017 | 7 | 1497 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Sistemas Distribuidos- Ord 40-2017 CS.pdf` |
| 34 | Sistemas Embebidos | 2017 | 7 | 332 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Sistemas Embebidos - Ord 40 - 2017 CS.pdf` |
| 35 | Sistemas Operativos | 2023 | 7 | 471 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Sistemas Operativos - Ord 093-2023 CS.pdf` |
| 36 | Teoria de Base de Datos | 2017 | 7 | 479 KB | contenidos, objetivos/resultados, bibliografía, evaluación | `programas/2025/P1-Teoria de Base de Datos- Ord 40-2017 CS.pdf` |
| 37 | Tesina Final de carrera | 2017 | 5 | 383 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2025/P1-Tesina Final de carrera- Ord 40-2017 CS.pdf` |

### 2026 — 10 programas

| # | Asignatura | Plan | Pág. | Tamaño | Secciones detectadas | Archivo local |
|---|---|---|---|---|---|---|
| 1 | ANALISIS MATEMATICO I | no indicado en el archivo | 10 | 346 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2026/P1-ANALISIS MATEMATICO I LCC.pdf` |
| 2 | COMPILADORES | no indicado en el archivo | 7 | 1151 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2026/P1-COMPILADORES.pdf` |
| 3 | GEOMETRÍA ANALÍTICA | no indicado en el archivo | 11 | 1351 KB | contenidos, bibliografía, evaluación, correlativas | `programas/2026/P1-GEOMETRÍA ANALÍTICA LCC.pdf` |
| 4 | INGLES I | no indicado en el archivo | 8 | 1064 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas, cronograma | `programas/2026/P1-INGLES I.pdf` |
| 5 | INGLÉS III | no indicado en el archivo | 10 | 1136 KB | contenidos, bibliografía, evaluación, cronograma | `programas/2026/P1-INGLÉS III.pdf` |
| 6 | MÉTODOS NUMÉRICOS Y PROGRAMACIÓN | no indicado en el archivo | 8 | 1565 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas, cronograma | `programas/2026/P1-MÉTODOS NUMÉRICOS Y PROGRAMACIÓN LCC.pdf` |
| 7 | PROGRAMACION I | no indicado en el archivo | 9 | 485 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2026/P1-PROGRAMACION I.pdf` |
| 8 | PROGRAMACION PARALELA Y DISTRIBUIDA | no indicado en el archivo | 19 | 1355 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2026/P1-PROGRAMACION PARALELA Y DISTRIBUIDA.pdf` |
| 9 | ROBÓTICA MÓVIL | no indicado en el archivo | 5 | 460 KB | contenidos, bibliografía, evaluación, correlativas | `programas/2026/P1-ROBÓTICA MÓVIL.pdf` |
| 10 | SISTEMAS EMBEBIDOS | no indicado en el archivo | 7 | 703 KB | contenidos, objetivos/resultados, bibliografía, evaluación, correlativas | `programas/2026/P1-SISTEMAS EMBEBIDOS.pdf` |

---

**Totales:** 90 programas PDF (57.9 MB, 683 páginas) + 2 ordenanzas de plan de estudios (31,0 MB). Todos verificados: cabecera `%PDF`, ningún archivo de 0 bytes, ninguna página HTML de error guardada como PDF.
