# Auditoría de títulos de los cuatro libros

Hecha el 2026-12-28 por la sesión de los libros de bio sobre el árbol de trabajo, después de separar un libro por carrera. Reemplaza la primera versión de ese día. Cubre los cuatro libros (Bioengineering, Biotechnology, Bioinformatics y Computer Science): títulos de libro, capítulos, secciones, pestañas, títulos de Routes, nombres de carrera y de curso, rótulos y tablas. Cada renglón da el título como está, el defecto y la corrección propuesta. Nada de la sección "Propuesto" está aplicado.

Un título se dio por bueno si es un nombre, breve, sin dato agregado y sin dos cosas, y si es de una página, como esa página lo imprime.

## Ya resuelto

- Libros: cada uno lleva el nombre de su carrera. Salieron "Bioengineering & BioTechnology (BIO)", "Computer Science (CS)", "Remote Study Plan" y "Bioscience".
- Capítulo de carreras: "Programs" en los cuatro libros. Salieron "Bio Programs" y "CS Programs".
- Sección "Related Programs": salió con sus 15 carreras.
- Nombres de archivo y alias de los libros: `bioengineering`, `biotechnology`, `bioinformatics`, por la objeción del owner a `engineering`, `technology` e `informatics`.

## Aplicado el 2026-12-28

Por la palabra del owner ("aplica"), con el guion `dev/SoT/deep-research/apply_titles.py`, que lleva la lista de cada título anterior y su nombre nuevo. Cada nombre nuevo de Routes se comprobó en la copia guardada de la página que cita su grupo.

- Capítulo "Routes" → "Enrollment"; secciones "Open" → "Open Enrollment" y "Graduate" → "Non-Degree Graduate Study"; "Transport" → "Transport Phenomena".
- Títulos de Routes: 43 renombrados con el nombre que imprime la página; los dos pares de Berkeley y de UCLA unidos en "UC Berkeley Extension" y "UCLA Extension"; el grupo de Washington partido en "Graduate Non-Matriculated", "Certificate in Basic Bioscience" y "Certificate in Applied Biostatistics".
- Tres títulos de dos cosas cuyos datos eran comunes tomaron el nombre de la unidad en lugar de partirse: Harvard, "Graduate Degrees & Master's Programs" y "Graduate Certificates"; UT Austin, "Computer & Data Science Online".
- Carreras: "Biomedical Engineering" (Harvard) y "Bachelor of Science in Biological Engineering" (Florida), con la especialización como dato debajo.
- Rótulos: "Required Courses" (31) y "Electives" (30), en los cuatro libros.

No aplicado:

- Cuatro títulos de Routes sin copia legible de su página: Brandeis ("MS in Bioinformatics and MS in Applied Biotechnology and Enterprise" y "Take a Course") y Open University ("BSc (Hons) Biomedical Sciences and BSc (Hons) Biology" y "Single modules").
- Lo que es estructura y no palabra: partir "Histology and Pathology" y "Signals and Imaging", sacar la parte "Subjects", unificar las etiquetas de las pestañas, sacar del registro las siete universidades sin contenido, y "UG" y "G" de la columna Level, que pide cambiar el motor.
- Dos propuestas de esta lista estaban mal y se retiran: los nueve encabezados de Johns Hopkins y "Requirements." de las fichas son rótulos en línea, seguidos de su texto en el mismo renglón, y su punto está bien.
- Los 15 nombres de curso que su página no imprime: no se corrigen de memoria.

Lo que sigue en esta lista es el estado anterior a aplicar, como registro.

## Cotejo contra las páginas

Cada título se buscó, entero, en la copia guardada de la página que cita.

- Títulos de Routes (60): 8 impresos por la página, 50 armados por la sesión y 2 sin copia legible (Open University y Queen's).
- Nombres de carrera: todos impresos por su página en Biotechnology (12), Bioinformatics (6) y Computer Science (6). En Bioengineering, 2 armados (abajo) y los demás impresos.
- Nombres de curso (503, son el título de cada ficha): 471 impresos por la página enlazada, 15 no y 17 sin copia legible.

## Propuesto

### Capítulos, secciones y parte

- "Routes": no es palabra de ninguna universidad y no dice qué agrupa. Propuesta: "Enrollment".
- Secciones de Routes, "Open" y "Graduate": adjetivos sueltos. Propuesta: "Open Enrollment" y "Non-Degree Graduate Study". "Degrees" es un nombre y queda.
- "Transport": nombre cortado. La disciplina se llama "Transport Phenomena".
- "Histology and Pathology" y "Signals and Imaging": dos cosas en un título. No hay corrección de palabra: o se parte el capítulo o se acepta el par. Decisión de estructura.
- "Biotechnology" y "Bioinformatics" nombran un libro y, dentro de ese libro, un capítulo de materia. Son objetos distintos (la carrera y la materia); se arregla solo cambiando el nombre de la materia.
- Parte "Subjects": nombra la clase de capítulo y no un objeto, y es la única parte de cada libro. Propuesta: sacar la parte y dejar los capítulos de materia directos.
- Sin defecto: las otras 12 materias de bio; las 12 de Computer Science (Programming, Discrete Mathematics, Algorithms, Theory of Computation, Computer Architecture, Operating Systems, Networks, Databases, Software Engineering, Security, Data Science, Artificial Intelligence); "Programs"; "References".

### Pestañas de universidad

Las etiquetas siguen tres criterios distintos: sigla, nombre y lugar.

- Ambiguas: "Washington" (hay otra universidad con ese nombre), "Santiago" (de Compostela, no de Chile) y "USC", que es Southern California mientras la clave `USC` del registro es Santiago.
- Lugar usado como nombre: Berkeley, Edinburgh, Florida, Granada, Litoral, Maryland, Quilmes, Santiago, Washington.
- Propuesta: un solo criterio, el nombre corto que la universidad usa para sí misma. Cambia el registro, que comparten los cuatro libros.
- Siete universidades siguen en el registro sin contenido en ningún libro: Barcelona, Cantabria, Complutense, Pompeu Fabra, UAM, UBA y UIC.

### Títulos de Routes

Tres defectos, todos de la sesión. Regla propuesta para los tres: el título es el nombre de la unidad o del programa como lo imprime su página; la condición del alumno, la modalidad y la serie de cursos son datos y bajan a la lista.

Unidad más una aclaración después de una coma (21). Queda la parte que la página imprime:

- "ASU Online, nondegree admission" → "ASU Online"
- "Universal Learner Courses, per course" → "Universal Learner Courses"
- "School of Nursing, Online Prerequisites for Health Professions" → "Online Prerequisites for Health Professions"
- "Engineering for Professionals, Visiting Special Student" y "Engineering for Professionals, Special Student" → "Engineering for Professionals" en cada sección
- "Advanced Academic Programs, non-degree student" → "Advanced Academic Programs"
- "Bloomberg School of Public Health, certificate as a non-degree student" → "Bloomberg School of Public Health"
- "Penn LPS Online, individual online courses" → "Penn LPS Online"
- "Online Bachelor of Health Sciences, non-degree interest student" → "Online Bachelor of Health Sciences" (sin copia para cotejar)
- "Extended Studies, open enrollment in online 400-series courses" → "Extended Studies"
- "College of Medicine, nondegree enrollment" → "College of Medicine"
- "Illinois Online, campus-wide non-degree registration" → "Illinois Online"
- "Online MCS courses, non-degree enrollment" → "Online MCS"
- "Grainger Engineering Online, non-degree registration" → ninguna de las dos partes está en la página: hay que tomar el nombre de la copia
- "University Extension, open enrollment" → "University Extension"
- "Online non-degree, course only" (Purdue) → "Online non-degree"
- "UF Medical Sciences Online, non-degree" → "UF Medical Sciences Online"
- "Texas Engineering Executive Education, single graduate courses as a non-degree student" → "Texas Engineering Executive Education"
- "McWilliams School of Biomedical Informatics, non-degree graduate courses" → "McWilliams School of Biomedical Informatics"
- "MS in Biomedical Data Science, Honors Cooperative Program (HCP)" → "MS in Biomedical Data Science"
- "MS in Biology, non-thesis" → "MS in Biology"

Frase armada en lugar de un nombre (13):

- "UC Berkeley Extension open enrollment in online X courses" y "… XB courses" → un solo título, "UC Berkeley Extension"; X y XB son series de cursos
- "UCLA Extension open enrollment in XL courses" y "… X 400 courses" → un solo título, "UCLA Extension"
- "Harvard Extension School course registration" → "Harvard Extension School"
- "Harvard Summer School courses for adult and college students" → "Harvard Summer School"
- "Nondegree enrollment in Ecampus courses" → "Ecampus"
- "Nondegree courses of Columbia Video Network (CVN)" → "Columbia Video Network"
- "Single courses of UF EDGE" → "UF EDGE"
- "Non-degree application for semester courses" (Florida), "Visiting or non-degree registration" (NYU), "Special student (nondegree)" (Northeastern) y "Take a Course" (Brandeis) → no están en la página leída: hay que tomar el nombre de la copia

Dos o tres cosas en un título (6). Se parten en un título por cosa, con el nombre de la página:

- "MS in Bioinformatics and MS in Applied Biotechnology and Enterprise" (Brandeis)
- "Harvard Extension School graduate certificates in Bioinformatics and Topics in Biomedical Science"
- "Harvard Extension School Master of Liberal Arts in Biology or Biotechnology"
- "BSc (Hons) Biomedical Sciences and BSc (Hons) Biology" (Open University)
- "MS in Computer Science, Data Science or Artificial Intelligence" (UT Austin)
- "Certificates in Basic Bioscience and Applied Biostatistics" (Washington)

Además, en Degrees:

- El grado está escrito de cuatro maneras (MS, M.S., M.Eng., master's) y ninguna de las 16 formas armadas está en su página. Propuesta: el nombre del título como lo imprime la página.
- La modalidad va pegada al nombre en siete: "(Online)" en Case Western y Northeastern, "Online" delante en Purdue, UIUC y Edinburgh, "through CVN" en Columbia y "through DEN@Viterbi" en USC. Es un dato, no parte del nombre.

### Carreras

- "Biomedical Engineering (A.B.)" (Harvard): la sigla del título agregada entre paréntesis. Propuesta: "Biomedical Engineering".
- "Bachelor of Science in Biological Engineering; specialization: Biosystems Engineering" (Florida): dos cosas. Propuesta: "Bachelor of Science in Biological Engineering", y la especialización como dato.
- Johns Hopkins, Bioengineering: nueve encabezados en negrita terminados en punto ("Design cornerstone.", "Basic sciences.", "Focus area."), que ninguna otra pestaña tiene y que la página no imprime así. Propuesta: sin punto y con las palabras de la página, o bajo los rótulos comunes.
- Los demás nombres son los de la página, cada uno en su forma y en su idioma ("BS, Biochemistry", "Bioinformatics (MS)", "Graduado o Graduada en Biotecnología"). Unificarlos sería escribir un nombre que ninguna página imprime. No propongo cambio.

### Cursos

Quince nombres de curso no están en la página que su ficha enlaza. No se corrigen de memoria: o se enlaza la página que sí lo imprime o se toma el nombre de la copia.

- Queen's (10): BCHM 218, MICR 270, BCHM 270, BCHM 370, ANAT 100, PHGY 170, PHGY 215, PHGY 216, PATH 310 y ANAT 309.
- Berkeley (2): MCELLBI X121 Molecular Cell Biology y MCELLBI X475 Pathophysiology.
- Case Western: EPOM 405 Applied Engineering Statistics. UT Austin: DSC395T Data Science for Health Discovery and Innovation. Washington: BIOST 513 Medical Biometry III.

Otros 17 no se pudieron cotejar porque su página no tiene copia legible (Brandeis, Open University y Harvard BIOS E-40).

### Rótulos y tablas

- "Required" (31 veces): adjetivo suelto. Propuesta: "Required Courses".
- "Elective groups" (30) y "Alternatives" (20): son nombres; "Elective groups" va en minúscula donde los títulos del libro llevan mayúscula inicial en cada palabra. Propuesta: "Electives" y "Alternatives".
- En las fichas: "Requirements." lleva punto y los demás rótulos (Objectives, Topics, Examinations, Grading, Resources) no. Propuesta: sin punto.
- En la tabla de cursos de cada materia, la columna Level usa "UG" y "G", siglas que el libro no explica. Propuesta: "Undergraduate" y "Graduate".
- En la portada: "Subjects" y "Rankings" son nombres. Las siglas THE y ARWU de la tabla de rankings se explican en la nota de abajo.
- Sin defecto: "Bibliography", el título "Courses in <materia>" de la tabla y el pie "† No current distance section confirmed in the pages read.", que es una oración y está bien como nota.

## Restos de los libros anteriores

- En el producto no queda nada del libro conjunto ni del libro "Bio": masters, portadas, manifiesto y registro salieron en los commits `1b13427` y `d0962bd`.
- Las salidas renderizadas `html/book.bio.en/` y `html/book.en/` se borraron el 2026-12-28 por orden del owner. Quedan `html/pilot/` y `html/prototype/`, muestras de formas anteriores.
- En documentos de trabajo, que son registro de lo hecho y no producto: `dev/handoff/HANDOFF-BIO-20261226.md` y `HANDOFF-CS-20261226.md`, `dev/SoT/deep-research/PLAN.md`, `dev/skills/studyplan/PENDIENTE.md` y `PROCEDENCIA.md`, y los informes de lotes cerrados. Nombran el libro conjunto o los títulos anteriores. Propuesta: no reescribirlos.
