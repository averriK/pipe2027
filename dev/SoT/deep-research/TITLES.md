# Títulos del libro, para auditar

Leídos por `pipe` de `_master/`, `params.yml`, las portadas, `_book/`, `_chapters/`, `courses.tsv` y `scripts/setup/chapters.R`. Esta versión es del árbol del 2026-12-28 después de los cambios de ese día: salió el libro conjunto, la bibliografía pasó a la materia, salieron las carreras relacionadas y cada carrera pasó a ser un libro que se renderiza por separado. Cada título va como está escrito. Las marcas dicen solo lo que se ve en la forma del título. Qué imprime cada página y la corrección propuesta de cada uno están en `TITLES.audit.md`, de la sesión de BIO.

Marca: `[repetido]` el mismo título en dos lugares del mismo libro.

## Libros (4)

Escritos en `_master/book.<alias>.en.qmd` y repetidos en la portada de cada uno. El owner fijó un libro por carrera, con el nombre de la carrera como título.

- Bioengineering
- Biotechnology `[repetido]`
- Bioinformatics `[repetido]`
- Computer Science

## Parte (1)

Escrita en `params.yml`. Es la única parte de cada libro; Programs y Enrollment quedan fuera de toda parte.

- Subjects: 16 capítulos en cada libro de bio y 12 en Computer Science

## Capítulos (34)

Escritos en `params.yml`, salvo References (`_book/references.qmd`).

- Programs: un capítulo en cada libro, con ese mismo título (cuatro capítulos)
- Enrollment (clave `routes`)
- Materias de los tres libros de bio: Biology, Biochemistry, Genetics, Organic Chemistry, Anatomy, Physiology, Histology and Pathology, Biostatistics, Biomechanics, Biomaterials, Instrumentation, Signals and Imaging, Transport Phenomena, Bioinformatics `[repetido]`, Systems Biology, Biotechnology `[repetido]`
- Materias de Computer Science: Programming, Discrete Mathematics, Algorithms, Theory of Computation, Computer Architecture, Operating Systems, Networks, Databases, Software Engineering, Security, Data Science, Artificial Intelligence
- References

`[repetido]`: en los libros Biotechnology y Bioinformatics, el título del libro es también el de una de sus materias. El owner no aceptó "Degrees" para el capítulo de carreras; fijó "Programs".

## Secciones (3)

Escritas en `params.yml`. Los capítulos Programs tienen una sola sección, sin título.

- En Enrollment: Open Enrollment, Non-Degree Graduate Study, Degrees

## Pestañas de universidad (44)

Escritas en `params.yml`. Unas son siglas, otras el nombre de la universidad y otras el nombre de un lugar. "USC" es Southern California; la clave `USC` es Santiago.

- Siglas: MIT, NYU, UAB, UAM, UBA, UCLA, UIC, UIUC, UNER, UOC, UPC, UPM, USC, UC San Diego, UT Arlington, UT Austin, UTHealth Houston
- Nombre: Arizona State, Brandeis, Case Western, Columbia, Harvard, Johns Hopkins, Northeastern, Open University, Oregon State, Penn, Pompeu Fabra, Purdue, Queen's, Rutgers, Stanford, Complutense
- Lugar: Barcelona, Berkeley, Cantabria, Edinburgh, Florida, Granada, Litoral, Maryland, Quilmes, Santiago, Washington

Siete quedaron en el registro sin ningún archivo en `_chapters/`, porque solo tenían carreras relacionadas: Barcelona, Cantabria, Complutense, Pompeu Fabra, UAM, UBA y UIC.

## Títulos dentro de Enrollment (60)

Renglones en negrita de `_chapters/routes.<sección>.<Universidad>.md`. Cada uno encabeza una lista de frases citadas. Después de las correcciones que el owner aprobó el 2026-12-28, cada uno es el nombre de la unidad o del programa como lo imprime su página, salvo los dos de Brandeis y los dos de Open University, que no tienen copia legible para cotejar.

### Open Enrollment (21)

- Arizona State: ASU Online
- Arizona State: Universal Learner Courses
- Berkeley: UC Berkeley Extension
- Columbia: Online Prerequisites for Entry to Nursing (OPEN)
- Florida: College of Medicine
- Florida: Non-Degree Application
- Harvard: Harvard Extension School
- Harvard: Summer Courses for Adult and College Students
- Johns Hopkins: Online Prerequisites for Health Professions
- Johns Hopkins: Engineering for Professionals
- Open University: Single modules
- Oregon State: Ecampus
- Penn: Penn LPS Online
- Queen's: Online Bachelor of Health Sciences
- UC San Diego: Extended Studies
- UCLA: UCLA Extension
- UIUC: Grainger College of Engineering
- UIUC: Illinois Online
- UIUC: MCS Online
- UOC: Asignaturas libres
- UT Austin: University Extension

### Non-Degree Graduate Study (19)

- Brandeis: Take a Course
- Columbia: Columbia Video Network
- Edinburgh: Postgraduate Professional Development
- Florida: UF Medical Sciences Online
- Florida: UF EDGE
- Harvard: Graduate Certificates
- Johns Hopkins: Engineering for Professionals
- Johns Hopkins: Advanced Academic Programs
- Johns Hopkins: Bloomberg School of Public Health
- Northeastern: Special Student
- NYU: Visiting/Non-Degree Student
- Purdue: Non-Degree Applications: Course Only
- Stanford: Non-Degree Option (NDO)
- Stanford: Biomedical Data Science Certificate
- UT Austin: Texas Engineering Executive Education
- UTHealth Houston: McWilliams School of Biomedical Informatics
- Washington: Graduate Non-Matriculated
- Washington: Certificate in Basic Bioscience
- Washington: Certificate in Applied Biostatistics

### Degrees (20)

- Brandeis: MS in Bioinformatics and MS in Applied Biotechnology and Enterprise
- Case Western: Biomedical Engineering, MS
- Columbia: Biomedical Engineering
- Edinburgh: MSc Data Science for Health and Social Care
- Harvard: Graduate Degrees &amp; Master&rsquo;s Programs
- Johns Hopkins: Applied Biomedical Engineering
- Johns Hopkins: MS in Biotechnology
- Maryland: Bioengineering, Master of Engineering (M.Eng.)
- Northeastern: MS Bioinformatics
- NYU: Bioinformatics (MS)
- Open University: BSc (Hons) Biomedical Sciences and BSc (Hons) Biology
- Purdue: Online Master's in Biomedical Engineering
- Stanford: MS in Biomedical Data Science
- UIUC: M.Eng. in Bioengineering
- UOC: Grado en Ingeniería Biomédica
- UOC: Máster universitario en Bioinformática y Bioestadística
- USC: MS in Biomedical Engineering
- UT Arlington: MS in Biology
- UT Austin: Computer &amp; Data Science Online
- Washington: Master of Pharmaceutical Bioengineering

## Títulos dentro de los capítulos Programs

Renglones en negrita de `_chapters/<capítulo>.programs.<Universidad>.md`, con `bioengineering`, `biotechnology`, `bioinformatics` y `cs` como capítulo.

### Nombres de carrera (33)

Bioengineering (9):

- Harvard: Biomedical Engineering
- Johns Hopkins: Biomedical Engineering, Bachelor of Science
- MIT: Master of Engineering in Biomedical Engineering
- MIT: Bachelor of Science in Biological Engineering
- Stanford: Bachelor of Science in Bioengineering
- Florida: Bachelor of Science in Biological Engineering
- UOC: Grado en Ingeniería Biomédica
- UPC: Bachelor's degree in Biosystems Engineering
- UT Austin: Bachelor of Science in Biomedical Engineering (BSBiomedE)

Biotechnology (12):

- Edinburgh: Biological Sciences (Biotechnology) (BSc Hons)
- Harvard: Master of Liberal Arts (ALM) in Extension Studies, field: Biotechnology
- Johns Hopkins: Master of Science in Biotechnology
- Northeastern: Bachelor of Science in Biotechnology
- Rutgers: Biotechnology Major
- UAB: Grado en Biotecnología
- UC San Diego: BS in bioengineering: biotechnology
- Granada: Graduado o Graduada en Biotecnología
- Litoral: Licenciatura en Biotecnología
- Quilmes: Licenciatura en Biotecnología
- UPM: Grado en Biotecnología
- Santiago: Graduado o Graduada en Biotecnología

Bioinformatics (6):

- Johns Hopkins: MS in Bioinformatics
- Northeastern: Bioinformatics, MS (Online)
- NYU: Bioinformatics (MS)
- UC San Diego: Bioinformatics Specialization
- UNER: Licenciatura en Bioinformática
- UPC: Bachelor Degree in Bioinformatics

Computer Science (6):

- Edinburgh: Computer Science (BSc Hons)
- Harvard: Computer Science concentration
- Johns Hopkins: Computer Science, Bachelor of Science
- MIT: Computer Science and Engineering (Course 6-3)
- Stanford: Computer Science
- UT Austin: Bachelor of Science in Computer Science (BSCompSci)

### Rótulos de grupo (81)

Se repiten dentro de cada pestaña.

- Required Courses: 31 veces
- Electives: 30 veces
- Alternatives: 20 veces

Además, la pestaña Johns Hopkins del libro Bioengineering tiene encabezados propios en negrita terminados en punto (Design cornerstone, Writing and communication, Creative expression and engagement with society, Mathematics, Basic sciences y otros).

## Página de materia

Escritos por `scripts/setup/chapters.R`, iguales en las 28 materias.

- Título de la tabla: Courses in (materia)
- Columnas de la tabla: University, Course, Level, Format, Topics
- Nota de la tabla: † No current distance section confirmed in the pages read.
- Sección de libros de la materia: Bibliography
- Antes del enlace de un curso sin página propia: listed in

Rótulos dentro de las fichas de curso (`_chapters/<materia>.<Universidad>.<curso>.md`), con la cantidad de fichas que los llevan. Los rótulos de libros ya no existen.

- Requirements.: 299
- Objectives: 130
- Examinations: 90
- Topics: 80
- Grading: 42
- Resources: 12

## Portada

Escritos por `scripts/setup/chapters.R`, iguales en los cuatro libros.

- Título de la tabla: Subjects
- Columnas de la tabla: Subject, Universities, Courses, With topics, Books
- Última fila: All subjects

## Nombres de curso (503)

Columna `name` de `courses.tsv`. Cada uno es el título de la sección de su curso y el texto del enlace de la tabla.

## Otros

- Contents: título del índice de la izquierda (`_master/book.*.qmd`, `toc-title`)
