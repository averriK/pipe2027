# Ledger de procedencia: candidate.md

Candidato: `candidate.md`, SHA-256 `bda9a5b2006bd37718c9a4a0467ac0117ad578ed2911dae33f37f9ae59cf4724`. Copias en `/private/tmp/claude-501/-Users-averrik-Cloud-github-var-pipe2027/50bb4939-4fd9-4735-a009-9900e1129ca7/scratchpad/physiology-credit/`, idénticas a sus miembros de `evidence/physiology-credit.zip` (ver `formal.md`). Una entrada por oración o rótulo, en el orden del candidato. "Línea base" es la línea de `baseline.md`. Tipos: factual, rótulo, estructura. Ninguna oración es evaluativa ni de composición.

## Harvard
- B1 `::: {.panel-tabset group="university"}`. Estructura. Sin proposición. Línea base 1, sin cambio.
- B2 `### Harvard`. Rótulo. La universidad que nombran las páginas citadas: `harvard-hes-take-a-course.txt:209` ("Harvard Extension courses"), `harvard-cb-program-tbs.txt:23`. Línea base 3, sin cambio.
- S1 "Harvard Extension courses are credit-bearing, ...". Factual, cita textual. `harvard-hes-take-a-course.txt:209`. Línea base 11, subida al comienzo de la pestaña; su repetición de la línea base 21 se quita (H2). Bandera: ninguna.
- S2 "Courses are offered at one or more credit levels: ...". Factual, cita textual. `harvard-hes-credit-level.txt:37`. Nueva: la política general admite también la modalidad sin crédito (H1).
- S3 "Undergraduate credit cannot be applied toward an Extension graduate degree". Factual, paráfrasis de `harvard-hes-credit-level.txt:59` ("Courses taken for undergraduate credit cannot be applied toward an Extension graduate degree.", con espacios duros normalizados). Línea base 13, subida; su repetición de la línea base 23 se quita (H2).
- L1 "**BIOS E-65C Clinical Anatomy and Physiology I**". Rótulo. `harvard-cb-e65c.txt:7` y `:9`. Línea base 5, sin cambio.
- S4 "Its course browser record lists programs the course may contribute to, among them ...". Factual. `harvard-cb-e65c.txt:74` ("This Course May Contribute to:"), `:78`, `:79`. Línea base 9; el sujeto "It" pasa a "Its course browser record" porque la oración de la línea base 7 queda detrás (H1).
- S5 "The record prints no number of credits and no credit level". Factual, ausencia documental acotada al registro citado. `harvard-cb-e65c.txt:1-90` (leídas 1-36 y 44-90; grep sin distinción de mayúsculas de "credit" sin ningún acierto en el .txt ni en `harvard-cb-e65c.html`). Afirmación contrapuesta: S4, en el mismo párrafo, dice lo que el registro sí imprime. Reemplaza la línea base 7 (H1). Bandera "no" resuelta con este pasaje.
- L2 "**BIOS E-163 Human Endocrine Physiology**". Rótulo. `harvard-cb-e163.txt:7` y `:9`. Línea base 15, sin cambio.
- S6 "\"Credits: 4\"". Factual, cita textual. `harvard-cb-e163.txt:19`. Línea base 17, sin cambio.
- S7 "Programs it may contribute to include ... and the \"Topics in Biomedical Science Graduate Certificate\"". Factual. `harvard-cb-e163.txt:114`, `:118`, `:119`, `:127`. Revisa la línea base 19: el resto "besides the certificate in" se reemplaza por el nombre que imprime la línea 127 (H3).
- S8 "The course browser prints the institution of that certificate as \"Harvard Extension School\"". Factual. `harvard-cb-program-tbs.txt:5-7` (nombre del certificado) y `:21-23` ("Institution", "Harvard Extension School"). Clave existente Harvard2026k. Nueva: conserva la reserva de que el registro de E-163 no nombra la escuela y la escuela llega por el certificado (H2).

## Johns Hopkins
- B3 `### Johns Hopkins`. Rótulo. `jhu-ep-admission.txt:3` ("Johns Hopkins Engineering for Professionals"). Sin cambio.
- L3 "**EN.585.601 Physiology for Applied Biomedical Engineering I**". Rótulo. `jhu-ep-abe-courses.txt:15`. Sin cambio.
- S9 "3 credits". Factual. `jhu-ep-abe-courses.txt:15` ("3 Credits."). Sin cambio.
- S10 "A special student's later credit: \"If you successfully complete ...\"". Factual, rótulo y cita textual. `jhu-ep-admission.txt:52` (espacios duros normalizados). Sin cambio. Banderas "you" y "will": dentro de la cita textual.

## Florida
- B4 `### Florida`. Rótulo. `uf-msol-nondegree.txt:3` ("University of Florida"). Sin cambio.
- S11 "\"All courses taken as a non-degree seeking student are credit-bearing.\"". Factual, cita textual. `uf-msol-nondegree.txt:379`. Línea base 39, subida al comienzo de la pestaña; la paráfrasis repetida de la línea base 47 se quita (H4). Bandera "All": dentro de la cita textual.
- S12 "\"Your official transcript will list coursework, ...\"". Factual, cita textual. `uf-msol-nondegree.txt:379`. Línea base 39, subida (H4). Banderas "Your" y "will": dentro de la cita textual.
- S13 "\"Students taking non-degree coursework in the Graduate Certificate in Medical Physiology program may take up to 4 credit hours in non-degree status.\"". Factual, cita textual. `uf-msol-nondegree.txt:357` (también `:423`). Nueva: tope de 4 (H4).
- S14 "Students taking non-degree coursework in the programs of a list that includes the Graduate Certificate in Medical Anatomy and Physiology \"may take up to 6 credit hours in non-degree status\"". Factual, paráfrasis y cita. `uf-msol-nondegree.txt:359` y `:368` (también `:424` y `:431`). Nueva: tope de 6 (H4). La lista tiene más programas; la oración nombra uno con "includes".
- S15 "\"These credits will transfer if the student is admitted to the respective graduate program and if a grade of &ldquo;B&rdquo; or higher is earned.\"". Factual, cita textual. `uf-msol-nondegree.txt:372`; en la fuente, "These credits" son las horas de crédito que se transfieren a los programas con tope, que S13 y S14 ahora dan. Línea base 41, subida; la paráfrasis repetida de la línea base 47 se quita (H4). Bandera "will": dentro de la cita textual.
- L4 "**GMS 6440 Fundamentals of Medical Physiology**". Rótulo. `uf-gms6440-syllabus.md:1`. Sin cambio.
- S16 "\"Credit Hours: 1\"". Factual, cita textual. `uf-gms6440-syllabus.md:13`. Sin cambio.
- L5 "**GMS 6474 Medical Cardiovascular and Muscle Physiology**". Rótulo. `uf-gms6474-syllabus.md:1`. Sin cambio.
- S17 "\"Credit Hours: 3\"". Factual, cita textual. `uf-gms6474-syllabus.md:13`. Sin cambio.

## UC San Diego
- B5 `### UC San Diego`. Rótulo. `ucsd-academic-information.txt:21` ("UC San Diego Division of Extended Studies"). Sin cambio.
- L6 "**BIOL-X403.40 Human Physiology**". Rótulo. `ucsd-biol-x40340.txt:7` y `:9`. Sin cambio.
- S18 "\"4.50 units\"". Factual, cita textual. `ucsd-biol-x40340.txt:61`. Sin cambio.
- S19 "\"Credit transfer is determined by the receiving institution.\"". Factual, cita textual. `ucsd-biol-x40340.txt:35`. Sin cambio.
- S20 "Extended Studies credit \"may lead to the award of a formal certificate ...\"". Factual, sujeto parafraseado y cita textual. `ucsd-academic-information.txt:21` ("Credit earned in Extended Studies courses may lead to ..."). Sin cambio.

## UCLA
- B6 `### UCLA`. Rótulo. `ucla-physci-xl3.txt:89` ("UCLA"). Sin cambio.
- L7 "**PHYSCI XL 3 Introduction to Human Physiology**". Rótulo. `ucla-physci-xl3.txt:1` y `:3`. Sin cambio.
- S21 "Units \"5.0\"". Factual. `ucla-physci-xl3.txt:23-25`. Sin cambio.
- S22 "\"Transferable for UC credit.\"". Factual, cita textual. `ucla-physci-xl3.txt:49`. Sin cambio.
- S23 "\"Fulfills in part the UCLA General Education requirement for Life Sciences. Not open for credit to Physiological Science majors.\"". Factual, cita textual. `ucla-physci-xl3.txt:89`. Sin cambio; comprobada contra la fuente (H5): la excepción queda junto a la regla de S22. Bandera "Not": dentro de la cita textual, contrapuesta a S22.

## Oregon State
- B7 `### Oregon State`. Rótulo. `osu-ecampus-ap-micro.txt:119` ("Oregon State"). Sin cambio.
- L8 "**BI 254 Principles of Human Anatomy and Physiology**". Rótulo. `osu-ecampus-bi254.txt:134`. Sin cambio.
- S24 "5 credits: \"BI 254 &ndash; Principles of Human Anatomy and Physiology (5)\"". Factual. `osu-ecampus-bi254.txt:134`; `osu-ecampus-ap-micro.txt:29` ("Coursework (15 credits)") y `:33-35` (tres cursos con "(5)"). Sin cambio.
- S25 "\"Once you complete the microcredential ...\"". Factual, cita textual. `osu-ecampus-ap-micro.txt:119`. Sin cambio. Bandera "you": dentro de la cita textual.
- S26 "As a nondegree student \"you can earn college credit without pursuing an OSU degree\"". Factual, marco y cita textual. `osu-ecampus-nondegree.txt:126` (sección "Nondegree students") y `:128`. Sin cambio. Bandera "without": dentro de la cita textual.
- B8 `:::`. Estructura. Cierra B1. Línea base 73, sin cambio.
