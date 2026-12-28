# Títulos del libro, para auditar

Leídos por `pipe` de `_master/`, `params.yml`, las portadas, `_book/`, `_chapters/`, `courses.tsv` y `scripts/setup/chapters.R`. Esta versión es del árbol del 2026-12-28 después de los cambios de ese día: salió el libro conjunto, la bibliografía pasó a la materia, salieron las carreras relacionadas y cada carrera pasó a ser un libro que se renderiza por separado. Cada título va como está escrito. Las marcas dicen solo lo que se ve en la forma del título. Qué imprime cada página y la corrección propuesta de cada uno están en `TITLES.audit.md`, de la sesión de BIO.

Marcas: `[coma]` nombre con una aclaración agregada después de una coma; `[varios]` dos o tres cosas en un solo título; `[frase]` frase armada, no un nombre; `[repetido]` el mismo título en dos lugares del mismo libro.

## Libros (4)

Escritos en `_master/book.<alias>.en.qmd` y repetidos en la portada de cada uno. El owner fijó un libro por carrera, con el nombre de la carrera como título.

- Bioengineering
- Biotechnology `[repetido]`
- Bioinformatics `[repetido]`
- Computer Science

## Parte (1)

Escrita en `params.yml`. Es la única parte de cada libro; Programs y Routes quedan fuera de toda parte.

- Subjects: 16 capítulos en cada libro de bio y 12 en Computer Science

## Capítulos (34)

Escritos en `params.yml`, salvo References (`_book/references.qmd`).

- Programs: un capítulo en cada libro, con ese mismo título (cuatro capítulos)
- Routes
- Materias de los tres libros de bio: Biology, Biochemistry, Genetics, Organic Chemistry, Anatomy, Physiology, Histology and Pathology, Biostatistics, Biomechanics, Biomaterials, Instrumentation, Signals and Imaging, Transport, Bioinformatics `[repetido]`, Systems Biology, Biotechnology `[repetido]`
- Materias de Computer Science: Programming, Discrete Mathematics, Algorithms, Theory of Computation, Computer Architecture, Operating Systems, Networks, Databases, Software Engineering, Security, Data Science, Artificial Intelligence
- References

`[repetido]`: en los libros Biotechnology y Bioinformatics, el título del libro es también el de una de sus materias. El owner no aceptó "Degrees" para el capítulo de carreras; fijó "Programs".

## Secciones (3)

Escritas en `params.yml`. Los capítulos Programs tienen una sola sección, sin título.

- En Routes: Open, Graduate, Degrees

## Pestañas de universidad (44)

Escritas en `params.yml`. Unas son siglas, otras el nombre de la universidad y otras el nombre de un lugar. "USC" es Southern California; la clave `USC` es Santiago.

- Siglas: MIT, NYU, UAB, UAM, UBA, UCLA, UIC, UIUC, UNER, UOC, UPC, UPM, USC, UC San Diego, UT Arlington, UT Austin, UTHealth Houston
- Nombre: Arizona State, Brandeis, Case Western, Columbia, Harvard, Johns Hopkins, Northeastern, Open University, Oregon State, Penn, Pompeu Fabra, Purdue, Queen's, Rutgers, Stanford, Complutense
- Lugar: Barcelona, Berkeley, Cantabria, Edinburgh, Florida, Granada, Litoral, Maryland, Quilmes, Santiago, Washington

Siete quedaron en el registro sin ningún archivo en `_chapters/`, porque solo tenían carreras relacionadas: Barcelona, Cantabria, Complutense, Pompeu Fabra, UAM, UBA y UIC.

## Títulos dentro de Routes (60)

Renglones en negrita de `_chapters/routes.<sección>.<Universidad>.md`. Cada uno encabeza una lista de frases citadas.

### Open (23)

- Arizona State: ASU Online, nondegree admission `[coma]`
- Arizona State: Universal Learner Courses, per course `[coma]`
- Berkeley: UC Berkeley Extension open enrollment in online X courses `[frase]`
- Berkeley: UC Berkeley Extension open enrollment in online XB courses `[frase]`
- Columbia: Online Prerequisites for Entry to Nursing (OPEN)
- Harvard: Harvard Extension School course registration `[frase]`
- Harvard: Harvard Summer School courses for adult and college students `[frase]`
- Johns Hopkins: School of Nursing, Online Prerequisites for Health Professions `[coma]`
- Johns Hopkins: Engineering for Professionals, Visiting Special Student `[coma]`
- Oregon State: Nondegree enrollment in Ecampus courses `[frase]`
- Open University: Single modules
- Penn: Penn LPS Online, individual online courses `[coma]`
- Queen's: Online Bachelor of Health Sciences, non-degree interest student `[coma]`
- UCLA: UCLA Extension open enrollment in XL courses `[frase]`
- UCLA: UCLA Extension open enrollment in X 400 courses `[frase]`
- UC San Diego: Extended Studies, open enrollment in online 400-series courses `[coma]`
- Florida: College of Medicine, nondegree enrollment `[coma]`
- Florida: Non-degree application for semester courses `[frase]`
- UIUC: Grainger Engineering Online, non-degree registration `[coma]`
- UIUC: Illinois Online, campus-wide non-degree registration `[coma]`
- UIUC: Online MCS courses, non-degree enrollment `[coma]`
- UOC: Asignaturas libres
- UT Austin: University Extension, open enrollment `[coma]`

### Graduate (17)

- Brandeis: Take a Course
- Columbia: Nondegree courses of Columbia Video Network (CVN) `[frase]`
- Edinburgh: Postgraduate Professional Development
- Harvard: Harvard Extension School graduate certificates in Bioinformatics and Topics in Biomedical Science `[varios]`
- Johns Hopkins: Engineering for Professionals, Special Student `[coma]`
- Johns Hopkins: Advanced Academic Programs, non-degree student `[coma]`
- Johns Hopkins: Bloomberg School of Public Health, certificate as a non-degree student `[coma]`
- Northeastern: Special student (nondegree)
- NYU: Visiting or non-degree registration `[frase]`
- Purdue: Online non-degree, course only `[coma]`
- Stanford: Non-Degree Option (NDO)
- Stanford: Graduate Certificate in Biomedical Data Science
- Florida: UF Medical Sciences Online, non-degree `[coma]`
- Florida: Single courses of UF EDGE `[frase]`
- UT Austin: Texas Engineering Executive Education, single graduate courses as a non-degree student `[coma]`
- UTHealth Houston: McWilliams School of Biomedical Informatics, non-degree graduate courses `[coma]`
- Washington: Certificates in Basic Bioscience and Applied Biostatistics `[varios]`

### Degrees (20)

El título de grado está escrito de cuatro maneras: MS, M.S., M.Eng. y "master's".

- Brandeis: MS in Bioinformatics and MS in Applied Biotechnology and Enterprise `[varios]`
- Columbia: M.S. in Biomedical Engineering through CVN
- Case Western: MS in Biomedical Engineering (Online)
- Edinburgh: Online master's in Data Science for Health and Social Care
- Harvard: Harvard Extension School Master of Liberal Arts in Biology or Biotechnology `[varios]`
- Johns Hopkins: MS in Applied Biomedical Engineering
- Johns Hopkins: MS in Biotechnology
- Northeastern: MS in Bioinformatics (Online)
- NYU: MS in Bioinformatics
- Open University: BSc (Hons) Biomedical Sciences and BSc (Hons) Biology `[varios]`
- Purdue: Online MS in Biomedical Engineering
- USC: MS in Biomedical Engineering through DEN@Viterbi
- Stanford: MS in Biomedical Data Science, Honors Cooperative Program (HCP) `[coma]`
- UIUC: Online M.Eng. in Bioengineering
- Maryland: M.Eng. in Bioengineering
- UOC: Grado en Ingeniería Biomédica
- UOC: Máster universitario en Bioinformática y Bioestadística
- UT Arlington: MS in Biology, non-thesis `[coma]`
- UT Austin: MS in Computer Science, Data Science or Artificial Intelligence `[varios]`
- Washington: Master of Pharmaceutical Bioengineering

## Títulos dentro de los capítulos Programs

Renglones en negrita de `_chapters/<capítulo>.programs.<Universidad>.md`, con `bioengineering`, `biotechnology`, `bioinformatics` y `cs` como capítulo.

### Nombres de carrera (33)

Bioengineering (9):

- Harvard: Biomedical Engineering (A.B.)
- Johns Hopkins: Biomedical Engineering, Bachelor of Science
- MIT: Master of Engineering in Biomedical Engineering
- MIT: Bachelor of Science in Biological Engineering
- Stanford: Bachelor of Science in Bioengineering
- Florida: Bachelor of Science in Biological Engineering; specialization: Biosystems Engineering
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

- Required: 31 veces
- Elective groups: 30 veces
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
