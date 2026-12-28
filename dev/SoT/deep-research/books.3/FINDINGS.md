# Fuentes por materia

De las 20 universidades con cursos asignados a una materia, 12 aportan enlaces a **264 direcciones distintas**. Hay 35 con copia local. De las **229 pendientes de comprobar**, 125 corresponden a asignaciones seguras y 104 a dudosas. La selección para consultar en la web queda pendiente de aprobación.

De 1081 renglones de Programs, 878 nombran cursos. [La lectura](read.tsv) desglosa 969 filas, una por curso y renglón. Quedaron 497 fuera de las materias de su libro. [Las fuentes](sources.tsv) reúnen las otras 472, con 261 asignaciones seguras y 211 dudosas según el título. Un curso repetido en otro renglón cuenta de nuevo.

## Cobertura

Hay 274 filas con enlace y 36 con copia. En las 30 materias hay 0 enlaces a hosts marcados como `refused` o `browser`. **Networks y Anatomy** tienen 0 cursos identificados en los bloques. Artificial Intelligence tiene tres asignaciones dudosas. Histology e Imaging tienen cursos, pero faltan enlaces.

### Computer Science

- `programming` · 5 universidades · 11 seguras y 0 dudosas · 11 con enlace y 0 con copia
- `discrete` · 5 universidades · 5 seguras y 3 dudosas · 8 con enlace y 0 con copia
- `algorithms` · 5 universidades · 7 seguras y 3 dudosas · 10 con enlace y 0 con copia
- `theory` · 3 universidades · 2 seguras y 1 dudosa · 3 con enlace y 0 con copia
- `architecture` · 5 universidades · 3 seguras y 4 dudosas · 7 con enlace y 0 con copia
- `os` · 3 universidades · 2 seguras y 3 dudosas · 5 con enlace y 0 con copia
- `networks` · 0 universidades · 0 seguras y 0 dudosas · 0 con enlace y 0 con copia
- `databases` · 1 universidad · 1 segura y 0 dudosas · 1 con enlace y 0 con copia
- `software` · 2 universidades · 2 seguras y 0 dudosas · 2 con enlace y 0 con copia
- `security` · 1 universidad · 1 segura y 0 dudosas · 1 con enlace y 0 con copia
- `data` · 3 universidades · 2 seguras y 3 dudosas · 5 con enlace y 0 con copia
- `ai` · 2 universidades · 0 seguras y 3 dudosas · 3 con enlace y 0 con copia

### Bioengineering, Biotechnology y Bioinformatics

- `biology` · 17 universidades · 40 seguras y 29 dudosas · 36 con enlace y 6 con copia
- `biochem` · 15 universidades · 23 seguras y 11 dudosas · 14 con enlace y 1 con copia
- `genetics` · 16 universidades · 24 seguras y 20 dudosas · 23 con enlace y 3 con copia
- `orgchem` · 10 universidades · 20 seguras y 5 dudosas · 13 con enlace y 0 con copia
- `anatomy` · 0 universidades · 0 seguras y 0 dudosas · 0 con enlace y 0 con copia
- `physio` · 12 universidades · 15 seguras y 2 dudosas · 7 con enlace y 1 con copia
- `histology` · 2 universidades · 1 segura y 1 dudosa · 0 con enlace y 0 con copia
- `pathology` · 3 universidades · 3 seguras y 3 dudosas · 2 con enlace y 0 con copia
- `biostat` · 15 universidades · 4 seguras y 27 dudosas · 19 con enlace y 1 con copia
- `biomech` · 3 universidades · 3 seguras y 0 dudosas · 2 con enlace y 0 con copia
- `biomat` · 6 universidades · 5 seguras y 2 dudosas · 4 con enlace y 0 con copia
- `instrum` · 10 universidades · 4 seguras y 9 dudosas · 9 con enlace y 2 con copia
- `signals` · 2 universidades · 2 seguras y 1 dudosa · 3 con enlace y 0 con copia
- `imaging` · 1 universidad · 1 segura y 0 dudosas · 0 con enlace y 0 con copia
- `transport` · 7 universidades · 7 seguras y 10 dudosas · 12 con enlace y 0 con copia
- `bioinf` · 13 universidades · 36 seguras y 16 dudosas · 33 con enlace y 13 con copia
- `sysbio` · 10 universidades · 4 seguras y 12 dudosas · 10 con enlace y 1 con copia
- `biotech` · 17 universidades · 33 seguras y 43 dudosas · 31 con enlace y 8 con copia

## Guías curriculares

[Las guías](guides.tsv) separan 9 menciones en páginas de 4 propuestas de memoria pendientes de verificación. Las menciones identifican organismos y criterios de acreditación. La selección de bibliografía sigue pendiente.

- **Computer Science**. JHU cita criterios de ABET para Computer Science. Se propone verificar *Computer Science Curricula* de ACM, IEEE Computer Society y AAAI.
- **Bioengineering**. JHU y UF citan criterios de ABET para ingeniería biomédica y biológica, respectivamente. Se propone verificar *Criteria for Accrediting Engineering Programs* de ABET.
- **Biotechnology**. UCSD cita criterios de ABET para bioingeniería e ingeniería biomédica. Se propone verificar *Curriculum Guidelines for Undergraduate Microbiology* de American Society for Microbiology.
- **Bioinformatics**. En las páginas de esta disciplina queda pendiente identificar una guía. Se propone verificar *ISCB Competency Framework for Bioinformatics* de International Society for Computational Biology.

## Límites

En 198 filas falta la dirección del curso. De ellas, 82 citan un PDF y 116 citan un HTML que carece de enlace identificable por código o título. Las 36 filas con copia corresponden a UAB (20), JHU (8) y NYU (8). La URL de UCSD para BENG 158 lleva el fragmento `#BENG158`. La copia de la página general carece de esa ancla y queda fuera del recuento de copias.

La lectura de guías llegó al tope de 200 coincidencias en `UTAustin2026a`. Se omitieron menciones que formaban parte de referencias de libros. La copia de `UNQ2026b` carece de texto extraído en el registro.

## Observaciones sobre el relevo

En `dev/handoff/HANDOFF-BOOKS-20261228.md`, las líneas 16, 24 y 102 mantienen 16 materias de bio y 28 en total. Los tres masters de bio ya separan Histology de Pathology y Signals de Imaging, con 18 materias de bio y 30 en total.

Las líneas 12 y 18 prevén que el coordinador guarde el informe y que un agente cubra una materia. El estado de esta delegación pide guardar el informe aquí y cubrir las 30. La línea 90 deja abierta la unidad de recuento. Para estimar pedidos importan las direcciones distintas, pues una página puede corresponder a varios cursos o materias.

El informe, los tres registros y `sources.py` están en `dev/SoT/deep-research/books.3/`. La investigación usó copias locales. Antes de leer los topes de la delegación, el arranque ejecutó el instalador de `continuity` con resultado `unchanged` y procesó el estado común completo en memoria para localizar la entrada. La instrucción local limitaba esa lectura a la sección Delegations.
