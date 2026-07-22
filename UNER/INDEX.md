# UNER — Licenciatura en Bioinformática (y Bioingeniería)

**Institución:** Universidad Nacional de Entre Ríos (UNER)
**Unidad académica:** Facultad de Ingeniería (FIUNER), Ruta Prov. 11 km 10, Oro Verde, Entre Ríos
**Host verificado:** `https://www.ingenieria.uner.edu.ar` (200 OK).
`fi.uner.edu.ar` y `bioingenieria.uner.edu.ar` **no resuelven** (DNS falla).
**Fecha de recolección:** 2026-07-21

---

## VEREDICTO: PARCIAL

- **Planes de estudio: SÍ.** Obtenidos completos y verificados, plan vigente 2025 y plan anterior 2013, más los esquemas de correlatividades y la disposición ministerial de validez nacional.
- **Programas analíticos por asignatura de Bioinformática: NO.** FIUNER **no publica** programas de asignatura de la Licenciatura en Bioinformática en ningún sitio público. Se verificó exhaustivamente (detalle en "Qué no está disponible").
- **Sustituto parcial conseguido:** el plan 2025 (Res. "C.S." 005/25) incluye una sección **CONTENIDOS MÍNIMOS** con los contenidos de **las 34 unidades curriculares** de la carrera. Son 2–6 líneas por asignatura: temario sintético, **sin objetivos, sin bibliografía, sin metodología, sin carga horaria detallada por unidad**.
- **Programas analíticos completos: SÍ, pero solo de Bioingeniería** y recuperados de archivo. Ver `bioingenieria/programas-catedras-archivo/`.

---

## Resumen cuantitativo

| | |
|---|---|
| Archivos descargados | **134** (9 PDF + 125 Markdown) |
| Tamaño total | **28 MB** |
| PDFs verificados con cabecera `%PDF` | 9 / 9 |
| PDFs que son **escaneos sin capa de texto** | **2** (ver abajo) |
| Páginas HTML convertidas a `.md` | 125 |
| Asignaturas con **Programa Analítico completo** | 20 (todas de Bioingeniería) |
| Tope de descargas (~80) | No alcanzado en PDFs; los 125 `.md` son páginas de texto de un mismo sitio archivado, recuperadas con pausa de 1,2 s entre solicitudes |

### Escaneos sin texto extraíble (2)

| Archivo | Detalle |
|---|---|
| `bioinformatica/plan/Plan-2013-Res-CS-323-12.pdf` | 15 pág., imágenes CCITT bitonales, `pdftotext` devuelve 15 caracteres. Productor: ABBYY FineReader 8.0 (se escaneó pero no se conservó capa de texto). |
| `bioingenieria/plan/Plan-2008-Res-CS-309-07.pdf` | 26 pág., `pdftotext` devuelve 26 caracteres. |

No se aplicó OCR: la única instalación de `tesseract` disponible en esta máquina tiene solo los datos de idioma `eng`/`osd`/`snum`, sin `spa`. Un OCR en inglés sobre texto en castellano produciría un plan de estudios con errores silenciosos. Para OCR fiable hace falta instalar el modelo español (`brew install tesseract-lang`) y luego `ocrmypdf -l spa`.

Los otros **7 PDFs tienen capa de texto correcta** (de 6.500 a 99.000 caracteres cada uno).

---

## 1. Bioinformática (objetivo prioritario)

### `bioinformatica/plan/`

| Archivo | Fuente (verificada, 200 + `application/pdf`) | Contenido real |
|---|---|---|
| `Plan-2025-Res-CS-5-25.pdf` | `https://digesto.uner.edu.ar/documento.view.php?cod=168549` | **Documento más valioso.** 35 pág., texto nativo. Res. "C.S." 005/25 (21-feb-2025). Fundamentación, perfil del egresado, alcances del título, estructura curricular 4 años, carga horaria, régimen de correlatividades y **sección "CONTENIDOS MÍNIMOS" con el temario sintético de cada unidad curricular** (trayecto estructurado + flexible). Sin bibliografía ni objetivos por asignatura. |
| `Plan-2013-Res-CS-323-12.pdf` | `https://www.ingenieria.uner.edu.ar/wp-content/uploads/2024/03/Plan-de-Estudios-2013-Resolucion-323-12-bioinformatica.pdf` | Plan anterior. Res. "C.S." 323/12. 15 pág. **ESCANEO sin capa de texto.** Contiene grilla curricular y contenidos mínimos del plan 2013, pero solo legible visualmente. |
| `Correlatividades-2025.pdf` | `https://digesto.uner.edu.ar/documento.view.php?cod=171473` | Res. "C.D." 104/25 (26-may-2025). Verificado por texto: aprueba el esquema de correlatividades del **plan 2025 de Licenciatura en Bioinformática**. Solo correlatividades, sin contenidos. |
| `Correlatividades-2013-mod2023.pdf` | `https://digesto.uner.edu.ar/documento.view.php?cod=145627` | Res. "C.D." 311/23 (27-sep-2023). Verificado por texto: "Aprobar el esquema de correlatividades del Plan de Estudios 2013 de la carrera Licenciatura en Bioinformática". Vigencia desde 2024. Solo correlatividades. |

### `bioinformatica/otros/`

| Archivo | Fuente | Contenido real |
|---|---|---|
| `DISPO-29-26-LIC-EN-BIOINFORMATICA.pdf` | `https://www.ingenieria.uner.edu.ar/wp-content/uploads/2026/03/DISPO-29-26-LIC-EN-BIOINFORMATICA.pdf` | DI-2026-29-APN-SSPU#MCH (9-ene-2026). Disposición nacional que aprueba las modificaciones del plan (validez nacional del título). Confirma que el título ya tenía validez por Res. ME 847/05. Solo texto normativo, sin contenidos de asignaturas. |

### Cobertura frente al plan 2025

Plan 2025 = 4 años, 34 unidades curriculares:

- **Año 1:** Álgebra y Cálculo 1 · Química · Aspectos Legales del Uso de la Información · Fundamentos de Computación y Redes · Introducción a la Bioinformática · Álgebra y Cálculo 2 · Introducción a la Física · Fundamentos de Programación
- **Año 2:** Ecuaciones Diferenciales · Probabilidad y Estadística · Algoritmos y Estructuras de Datos · Biología Molecular y Celular · Inglés 1 · Biofísica y Bioquímica · Cálculo Vectorial · Bases de Datos · Bioinformática 1
- **Año 3:** Genética · Métodos Estadísticos · Aprendizaje Automático para la Extracción de Conocimiento · Bioinformática 2 · Inglés 2 · Exploración de Datos Multivariados · Programación Orientada a Objetos · Modelado de Sistemas Biológicos · Bioinformática 3
- **Año 4:** Taller de Bioinformática · Inmunoinformática · Modelado y Simulación de Estructuras Biomoleculares · Epistemología · Gestión de Proyectos de Bioinformática · Tesina · Ingeniería del Software · Bioética

**Cobertura:**
- Contenidos mínimos: **34/34 (100 %)** — dentro de `Plan-2025-Res-CS-5-25.pdf`.
- Programas analíticos completos (objetivos + contenidos por unidad + bibliografía): **0/34 (0 %)** para Bioinformática.

---

## 2. Bioingeniería (objetivo secundario)

### `bioingenieria/plan/`

| Archivo | Fuente | Contenido real |
|---|---|---|
| `Plan-2025-Bioing-Electromedicina-Res-CS-4-25.pdf` | `https://digesto.uner.edu.ar/documento.view.php?cod=168546` | 51 pág., texto nativo. Plan 2025 de Bioingeniería + Tecnicatura en Electromedicina, con contenidos mínimos por asignatura. |
| `Plan-2008-Res-CS-309-07.pdf` | `https://www.ingenieria.uner.edu.ar/wp-content/uploads/2024/03/res.cs309_07-Bioingenieria.pdf` | Res. "C.S." 309/07, plan 2008. 26 pág. **ESCANEO sin capa de texto.** |
| `Correlatividades-2025.pdf` | `https://digesto.uner.edu.ar/documento.view.php?cod=170407` | Esquema de correlatividades plan 2025. |
| `Correlatividades-2008-act2023.pdf` | `https://digesto.uner.edu.ar/documento.view.php?cod=141798` | Esquema de correlatividades plan 2008, actualización 2023. |

### `bioingenieria/programas-catedras-archivo/` — 125 archivos `.md`

**Origen y advertencia.** Provienen del sitio departamental `http://ingenieria.uner.edu.ar/academica/catedras/` (Joomla), que **hoy devuelve 404** (verificado en HTTP y HTTPS). Fueron recuperados de la Wayback Machine; los snapshots son de **2016–2019**. Cada `.md` lleva en su cabecera la URL original, la URL del snapshot y el timestamp exacto.

Son las cátedras de los **Departamentos Académicos de FIUNER** (Bioingeniería, Biología, Electrónica, Físico-Química, Humanidades e Idiomas, Informática, Macrosistemas, Matemática), que dictan para todas las carreras de la Facultad. Estos programas **no están rotulados por carrera**; corresponden mayoritariamente al plan de Bioingeniería.

**Estructura:** cada cátedra se publicaba dividida en páginas separadas — `-programa` (Programa Analítico, unidad por unidad), `-objetivos`, `-bibliografia`, `-metodologia`, `-docentes` (cuerpo docente), y una de descripción general. No todas las cátedras tenían las seis.

#### 20 asignaturas CON Programa Analítico completo

| Asignatura | Páginas recuperadas |
|---|---|
| Álgebra Lineal y Geometría Analítica | programa, objetivos, docentes, descripción |
| Cálculo en una Variable | programa, objetivos, bibliografía, docentes, descripción |
| Ecuaciones Diferenciales | programa, objetivos, docentes, descripción |
| Funciones de Variable Compleja | programa, objetivos, bibliografía, metodología, docentes, descripción |
| Probabilidad y Estadística | programa, objetivos, bibliografía, metodología, docentes, descripción |
| Química General e Inorgánica | programa, objetivos, bibliografía, metodología, docentes, descripción |
| Física Mecánica | programa, objetivos, bibliografía, metodología, docentes, descripción |
| Electricidad y Magnetismo | programa, objetivos, bibliografía, metodología, docentes, descripción |
| Termodinámica | programa, objetivos, metodología, docentes, descripción |
| Señales y Sistemas | programa, objetivos, bibliografía, metodología, docentes |
| Sistemas de Adquisición y Procesamiento de Señales | programa, objetivos, docentes, descripción |
| Sistemas de Representación | programa, objetivos, docentes, descripción |
| Electrónica Digital | programa, objetivos, bibliografía, metodología, docentes, descripción |
| Electrónica Lineal | programa, objetivos, bibliografía, metodología, docentes, descripción |
| Electrotecnia | programa, objetivos, bibliografía, metodología, docentes, descripción |
| Instrumental y Dispositivos Electrónicos | programa, objetivos, bibliografía, metodología, docentes, descripción |
| Instrumental Biomédico para diagnóstico y monitoreo | programa, bibliografía, metodología, docentes, descripción, objetivos (en `senales-objetivos-2.md`) |
| Equipamiento para diagnóstico por imágenes | programa, objetivos, bibliografía, metodología, docentes, descripción |
| Complementos de Bioingeniería | programa, objetivos, docentes, descripción (páginas breves, ~700 b c/u) |
| Cálculo Vectorial *(ver nota)* | solo descripción — **sin** programa |

*(La fila "Cálculo Vectorial" se lista aquí por pertenencia al mismo sitio; no tiene programa analítico. Las 19 anteriores sí lo tienen.)*

#### Asignaturas con solo descripción / docentes (sin programa analítico)

Biomateriales y Biocompatibilidad · Control Avanzado y Automatismos · Control Básico · Cálculo Vectorial · Electrónica No Lineal · Electrónica Programable · Fisiología y Biofísica · Fundamentos de Programación · Histología y Anatomía (con bibliografía) · Instrumental de Laboratorio Clínico · Proyecto Final · Química Orgánica y Biológica · Robótica

#### Páginas institucionales de departamentos

`bioingenieria.md` · `biologia.md` · `electronica.md` · `fisico-quimica.md` · `humanidades.md` · `informatica.md` · `macrosistemas.md` · `matematica.md`

### Utilidad para Bioinformática (correspondencia INFERIDA, no declarada por la fuente)

Varias de estas cátedras del ciclo básico dictan también para Bioinformática. Correspondencias por nombre con el plan de Bioinformática:

| Cátedra archivada (con programa completo) | Asignatura del plan de Bioinformática | Tipo de correspondencia |
|---|---|---|
| Ecuaciones Diferenciales | Ecuaciones Diferenciales (planes 2013 y 2025) | Nombre idéntico |
| Probabilidad y Estadística | Probabilidad y Estadística (planes 2013 y 2025) | Nombre idéntico |
| Señales y Sistemas | Señales y Sistemas (plan 2013) | Nombre idéntico |
| Química General e Inorgánica | Química (plan 2025) | Aproximada |
| Cálculo en una Variable | Álgebra y Cálculo 1 / 2 (plan 2025) | Aproximada |
| Álgebra Lineal y Geometría Analítica | Álgebra Lineal (plan 2013) | Aproximada |
| Física Mecánica + Electricidad y Magnetismo | Introducción a la Física (plan 2025) | Aproximada |

**Advertencia:** esta tabla es una inferencia por coincidencia de nombre. Los documentos de origen no indican para qué carreras se dictaba cada cátedra, y los snapshots son de 2016–2019, anteriores al plan 2025. No deben tomarse como el programa oficial vigente de Bioinformática.

---

## Qué NO está disponible (todo verificado, no supuesto)

1. **Programas analíticos de las asignaturas de Bioinformática.** No existen en ningún recurso público de FIUNER. Comprobaciones realizadas:
   - Página oficial de la carrera (`/licenciatura-en-bioinformatica/`): HTML descargado y parseado íntegro. Solo enlaza los dos planes de estudio. Ningún enlace por asignatura.
   - Página `/planes-de-estudio/` y `/carreras/`: sin enlaces a programas.
   - **API de medios de WordPress** (`/wp-json/wp/v2/media`, 5 páginas, 163 archivos adjuntos del sitio): solo 3 archivos relacionados con Bioinformática, todos ya descargados. Ningún programa de asignatura.
   - **Buscador del sitio** (`/?s=programas+de+asignaturas`): sin resultados.

2. **Campus Virtual FIUNER — con login.** `https://campus.ingenieria.uner.edu.ar`. El **listado** de cursos es público y confirma que los espacios existen: categoría 6 = "Licenciatura en Bioinformática (plan 2013)" con 28 asignaturas; categoría 31 = "plan 2025" con 14 asignaturas (Bioinformática 1/2/3, Genética, Métodos Estadísticos, Modelado de Sistemas Biológicos, Gestión de Proyectos de Bioinformática, Epistemología, Biofísica y Bioquímica, Química, Introducción a la Física, Minería de Datos, Biología Molecular y Celular, Modelado y Simulación de Estructuras Biomoleculares). **El contenido de todos ellos está cerrado:** `course/view.php?id=…` redirige a `login/index.php` (verificado en 3 cursos distintos). Es la vía por la que probablemente circulan los programas reales, y requiere credenciales de estudiante/docente.

3. **Digesto Electrónico UNER** (`https://digesto.uner.edu.ar`). Su búsqueda avanzada (`busqueda.avanzada.php`, POST, campo `consulta`) fue consultada con "programas de asignaturas", "programa analítico", "aprueba programa" y "Bioinformática 1": **cero resultados** en todos los casos. El digesto publica planes y correlatividades, no programas de cátedra.

4. **Sitio de cátedras `/academica/catedras/`: dado de baja.** Devuelve 404 en `https://www.ingenieria.uner.edu.ar` y en `http://ingenieria.uner.edu.ar` (verificado sobre 3 rutas). De ahí que el material de la sección 2 provenga de archivo.

5. **Hosts inexistentes** (DNS no resuelve): `fi.uner.edu.ar`, `bioingenieria.uner.edu.ar`, `catedras.ingenieria.uner.edu.ar`, `nube.ingenieria.uner.edu.ar`, `cloud.ingenieria.uner.edu.ar`, `sitios.ingenieria.uner.edu.ar`, `guarani.uner.edu.ar`. No se detectó ningún Nextcloud ni carpeta de Drive con programas. Los únicos recursos en Google Drive publicados por la Facultad son planillas de **horarios de cursada** y **oferta académica**, no programas.

6. **`estudia.uner.edu.ar`** (portal de carreras de UNER): ficha descriptiva de la carrera, sin documentos descargables.

---

## Vía de contacto verificada

Obtenidos de `https://www.ingenieria.uner.edu.ar/guia-de-contactos/` (página recuperada, 200 OK). Conmutador: **(0343) 497-5100 / 5101 / 5077 / 5078**.

| Área | Correo | Interno / horario |
|---|---|---|
| **Coordinación de Bioingeniería, Bioinformática y Transporte** — vía más directa para pedir los programas analíticos de la carrera | `coordinacion_academica.ingenieria@uner.edu.ar` | int. 137, lun–vie 15:00–19:00 |
| Dirección / Secretaría Académica | `direccionacademica.ingenieria@uner.edu.ar` | int. 139, lun–vie 9:00–12:00 |
| Alumnado | `alumnado.ingenieria@uner.edu.ar` | int. 103, lun–vie 8:30–11:00 y 15:30–18:00 |

**Recomendación:** pedir a la Coordinación Académica los "programas analíticos vigentes de las asignaturas de la Licenciatura en Bioinformática, plan 2025 (Res. C.S. 005/25)". Los programas por asignatura en las universidades nacionales argentinas se aprueban por resolución de Consejo Directivo y son de acceso público a pedido, aunque FIUNER no los publique en el sitio web.

---

## Método y trazabilidad

- Toda descarga se hizo con `curl -sL` y se verificó código HTTP 200, `content-type` y tamaño distinto de cero.
- Los 9 PDFs se validaron por cabecera mágica `%PDF` y se les midió la capa de texto con `pdftotext file.pdf - | wc -c`. Ninguno resultó ser una página HTML de error renombrada.
- Nota técnica sobre el Digesto: los enlaces públicos apuntan a `documento.frame.php?cod=N`, que devuelve un *frameset* HTML, no el PDF. El archivo real se obtiene de **`documento.view.php?cod=N`**, que responde `application/pdf`. Descargar la URL `frame` produce un archivo de ~938 bytes de XHTML — error en el que es fácil caer.
- Las 125 páginas de archivo se recuperaron con snapshots concretos de la Wayback Machine, con pausa de 1,2 s entre solicitudes; los fallos transitorios de red se reintentaron hasta completar 125/125 sin fallos ni páginas vacías.
