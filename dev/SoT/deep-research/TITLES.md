# Títulos del libro, para auditar

Leídos el 2026-12-28 por `pipe` de `_master/`, `params.yml`, las portadas, `_book/`, `_chapters/`, `courses.tsv` y `scripts/setup/chapters.R`, en el árbol de trabajo (sin commit). Cada título va como está escrito. Las marcas dicen solo lo que se ve en la forma del título; no dicen si la página de la universidad lo imprime así.

Marcas: `[coma]` nombre con una aclaración agregada después de una coma; `[varios]` dos o tres cosas en un solo título; `[frase]` frase armada, no un nombre; `[repetido]` el mismo título en dos niveles del mismo libro.

## Libros (3)

Escritos en `_master/book.*.qmd` y repetidos en la portada de cada uno.

- Bioengineering & BioTechnology (BIO)
- Computer Science (CS)
- Remote Study Plan

## Parte (1)

Escrita en `params.yml`. Es la única parte; los tres primeros capítulos quedan fuera de toda parte.

- Subjects: 16 capítulos en BIO, 12 en CS y los 28 seguidos en el conjunto

## Capítulos (32)

Escritos en `params.yml`, salvo References (`_book/references.qmd`).

- Bio Programs
- CS Programs
- Routes
- De BIO: Biology, Biochemistry, Genetics, Organic Chemistry, Anatomy, Physiology, Histology and Pathology, Biostatistics, Biomechanics, Biomaterials, Instrumentation, Signals and Imaging, Transport, Bioinformatics `[repetido]`, Systems Biology, Biotechnology `[repetido]`
- De CS: Programming, Discrete Mathematics, Algorithms, Theory of Computation, Computer Architecture, Operating Systems, Networks, Databases, Software Engineering, Security, Data Science, Artificial Intelligence
- References

## Secciones (7)

Escritas en `params.yml`. CS Programs tiene una sola sección, sin título.

- En Bio Programs: Bioengineering, Biotechnology `[repetido]`, Bioinformatics `[repetido]`, Related Programs
- En Routes: Open, Graduate, Degrees

## Pestañas de universidad (44)

Escritas en `params.yml`. Unas son siglas, otras el nombre de la universidad y otras el nombre de un lugar. "USC" es Southern California; la clave `USC` es Santiago.

- Siglas: MIT, NYU, UAB, UAM, UBA, UCLA, UIC, UIUC, UNER, UOC, UPC, UPM, USC, UC San Diego, UT Arlington, UT Austin, UTHealth Houston
- Nombre: Arizona State, Brandeis, Case Western, Columbia, Harvard, Johns Hopkins, Northeastern, Open University, Oregon State, Penn, Pompeu Fabra, Purdue, Queen's, Rutgers, Stanford, Complutense
- Lugar: Barcelona, Berkeley, Cantabria, Edinburgh, Florida, Granada, Litoral, Maryland, Quilmes, Santiago, Washington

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

## Títulos dentro de Bio Programs y CS Programs

Renglones en negrita de `_chapters/bio.<sección>.<Universidad>.md` y `_chapters/cs.programs.<Universidad>.md`.

### Nombres de carrera (48)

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

Related Programs (15):

- Edinburgh: Biological Sciences (Biochemistry) (BSc Hons)
- Harvard: Chemical and Physical Biology (CPB)
- Johns Hopkins: Master of Health Science in Biochemistry and Molecular Biology
- Oregon State: BS degree in Biochemistry and Molecular Biology
- UAB: Grado en Ciencias Biomédicas
- UAM: Graduado o Graduada en Bioquímica
- Barcelona: Graduado o Graduada en Ciencias Biomédicas
- UBA: Bioquímica/o
- Complutense: Grado en Bioquímica
- UC San Diego: BS, Biochemistry
- UIC: Graduado o Graduada en Ciencias Biomédicas
- Cantabria: Graduado o Graduada en Ciencias Biomédicas
- Pompeu Fabra: Graduado o Graduada en Ciencias Biomédicas
- Santiago: Graduado o Graduada en Bioquímica
- UT Austin: Bachelor of Science in Biochemistry (BSBioch)

CS Programs (6):

- Edinburgh: Computer Science (BSc Hons)
- Harvard: Computer Science concentration
- Johns Hopkins: Computer Science, Bachelor of Science
- MIT: Computer Science and Engineering (Course 6-3)
- Stanford: Computer Science
- UT Austin: Bachelor of Science in Computer Science (BSCompSci)

### Rótulos de grupo (113)

Se repiten dentro de cada pestaña.

- Required: 44 veces
- Elective groups: 44 veces
- Alternatives: 25 veces

Además, la pestaña Johns Hopkins de Bioengineering tiene 10 encabezados propios en negrita (Design cornerstone, Writing and communication, Creative expression and engagement with society, Mathematics, Basic sciences y otros).

## Página de materia

Escritos por `scripts/setup/chapters.R`, iguales en las 28 materias.

- Título de la tabla: Courses in (materia)
- Columnas de la tabla: University, Course, Level, Format, Topics, Books
- Nota de la tabla: † No current distance section confirmed in the pages read.
- Antes del enlace de un curso sin página propia: listed in

Rótulos dentro de las fichas de curso (`_chapters/<materia>.<Universidad>.<curso>.md`), con la cantidad de fichas que los llevan:

- Requirements.: 299
- Objectives: 130
- Examinations: 90
- Topics: 80
- Grading: 42
- Books: 35
- Optional books: 18
- Required books: 13
- Resources: 12
- Recommended books: 11
- Mandatory books: 6

## Nombres de curso (503)

Columna `name` de `courses.tsv`. Cada uno es el título de la sección de su curso y el texto del enlace de la tabla.

## Otros

- Contents: título del índice de la izquierda (`_master/book.*.qmd`, `toc-title`)
