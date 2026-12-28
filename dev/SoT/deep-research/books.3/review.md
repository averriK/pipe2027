# Fuentes por materia

## Producto y lectura
Informe interno en español, FINDINGS.md y el mismo mensaje para el coordinador y el owner, sin incorporación al producto. Decisión pendiente del owner sobre las fuentes de una investigación posterior. Un informe, máximo 90 líneas. Se mantienen los nombres y claves impresos. Sin traducción. Sin tablas con texto. El informe separa la lectura local, las guías propuestas y las diferencias del relevo. La sesión tiene prohibido preguntar al owner.
Antecedentes del género leídos completos, dev/SoT/deep-research/books.1/FINDINGS.md y books.2/FINDINGS.md, indicados en el relevo, líneas 55-59 y 89. No consta aprobación de su prosa. La instrucción particular es la del estado de esta delegación, líneas 2, 5 y 9-28. Ningún dato de un libro se escribe.

## Fuentes y unidad
Contrato de proyecto completo en STATE.md, y dev/handoff/HANDOFF-BOOKS-20261228.md completo, para comprobar diferencias con el encargo. Los cuatro _master/book.<alias>.en.qmd, _book/<alias>.qmd y scripts/setup/book.R:1-36 se leyeron completos para identificar los bloques. Texto completo de los 32 _chapters/<alias>.programs.<universidad>.md. SHA-256 concatenado en orden de ruta en sources.py:17. Una fila por curso y renglón, una materia del libro como máximo. Los nombres de las carreras se conservan por bloque. El mismo curso en dos renglones conserva dos filas. Una URL exacta cuenta una vez para dimensionar los pedidos.
Acceso dirigido a las fuentes externas locales de evidence/sources/2026-12-26/ por clave, tipo, enlace y pasajes de acreditación o sociedades. Búsqueda limitada a 200 coincidencias de texto por orden de clave para guías. Datos del proyecto en index.csv, evidence/*/index.tsv y ledgers/hosts.csv para URL y copias. Los nombres de memoria son hipótesis solicitadas y se separan de las menciones de páginas. No hay consulta de páginas externas.
Cálculos directos sobre los bloques, enlaces e índices con el alcance de STATE.md:12-20. En esta carpeta, sources.py conserva la lectura de cada bloque en líneas 19-173 y el desglose y cruce en 176-335. read.tsv:2-970 conserva los orígenes, sources.tsv:2-473 desglosa las filas con materia y guides.tsv:2-14 conserva los textos de las menciones y las propuestas.
SHA-256 de sources.py 00a852aca4f2b8e0f55553b348f10b13825f198c4d0cf225233780a5c7926e8a
SHA-256 de read.tsv 433b8a1c0cc6f10b43da72d89b796377768f662e558dc23538930dcaec3b948f
SHA-256 de sources.tsv eaced132e776534669b0653d752d6fcab6deaea43807a588726dbce5b696fce8
SHA-256 de guides.tsv b23eb3fb9745f7e9f05336fdcc611844b7decb754668fd5c7080aa9f3750c5c9

## Procedencia de FINDINGS.md
L1, 7, 11, 26, 47, 56 y 62. Composición. Títulos del encargo y nombres de disciplinas en STATE.md:9-19.
L3.1 Hecho. El conjunto de 20 claves de universidad se reduce a 12 al exigir enlace. 264 direcciones distintas en sources.tsv:2-473, tomadas de los enlaces de las copias por clave. L3.2 Hecho. 35 de esas direcciones tienen un archivo según los registros. L3.3 Hecho. 229 pendientes, clasificadas por el título, 125 seguras y 104 dudosas. L3.4 Método. Aprobación aún pendiente para acceder a la web según STATE.md:2,5 y relevo:43,90.
L5.1 Hecho. 1081 líneas con guion en los 32 bloques de Programs, 878 pares de ruta y línea con curso en read.tsv:2-970. L5.2 Método. 969 filas de lectura, una por curso de cada renglón (STATE.md:14 y sources.py:176-245). L5.3 Hecho. Quedaron 497 con subject vacío. L5.4 Hecho. 472 filas en sources.tsv:2-473, 261 sure y 211 doubtful. L5.5 Método. Un curso repetido en otro renglón vuelve a contar, por ejemplo _chapters/cs.programs.MIT.md:37-38 y sources.tsv:447,449.
L9.1 Hecho. 274 URL y 36 rutas de copia no vacías. L9.2 Hecho. Cruce completo con ledgers/hosts.csv:1-21, 0 refused y 0 browser. L9.3 a L9.5 Hechos. Ausencias del conjunto en L19 y L32, tres casos dudosos en L24 y ninguna dirección en L34 y L41. Las 30 claves proceden de STATE.md:10-11.
L13-24 y 28-45. Hechos. En orden, universidades distintas, asignaciones seguras, dudosas, con enlace y con copia. Cada fila remite al renglón de Programs indicado en read.tsv y a la clave de la página. Números de línea incluyendo encabezado.
- L13 programming. Recuento [5, 11, 0, 11, 0]. sources.tsv, filas 425,426,434,435,440,444,446,447,449,457,463.
- L14 discrete. Recuento [5, 5, 3, 8, 0]. sources.tsv, filas 423,436,437,438,442,456,464,465.
- L15 algorithms. Recuento [5, 7, 3, 10, 0]. sources.tsv, filas 419,427,429,443,451,459,466,467,468,469.
- L16 theory. Recuento [3, 2, 1, 3, 0]. sources.tsv, filas 418,439,450.
- L17 architecture. Recuento [5, 3, 4, 7, 0]. sources.tsv, filas 420,428,445,460,461,470,471.
- L18 os. Recuento [3, 2, 3, 5, 0]. sources.tsv, filas 452,453,458,472,473.
- L19 networks. Recuento [0, 0, 0, 0, 0]. sources.tsv, filas ninguna entre 2 y 473.
- L20 databases. Recuento [1, 1, 0, 1, 0]. sources.tsv, filas 454.
- L21 software. Recuento [2, 2, 0, 2, 0]. sources.tsv, filas 422,441.
- L22 security. Recuento [1, 1, 0, 1, 0]. sources.tsv, filas 424.
- L23 data. Recuento [3, 2, 3, 5, 0]. sources.tsv, filas 421,432,433,448,455.
- L24 ai. Recuento [2, 0, 3, 3, 0]. sources.tsv, filas 430,431,462.
- L28 biology. Recuento [17, 40, 29, 36, 6]. sources.tsv, filas 7,14,35,39,40,41,42,49,56,79,80,85,109,110,113,152,153,154,155,157,169,193,194,195,196,201,207,220,221,222,223,224,233,234,235,240,241,242,243,244,246,255,258,259,273,280,281,288,292,298,317,322,326,328,339,340,347,355,357,358,364,372,373,376,379,397,412,413,414.
- L29 biochem. Recuento [15, 23, 11, 14, 1]. sources.tsv, filas 15,16,24,25,34,43,44,55,83,108,163,164,165,166,170,203,238,239,249,250,251,290,323,325,336,341,342,343,350,360,369,377,406,415.
- L30 genetics. Recuento [16, 24, 20, 23, 3]. sources.tsv, filas 2,33,54,90,114,121,125,127,128,129,130,145,156,160,172,182,187,192,198,202,218,236,237,252,253,265,266,272,275,277,305,331,344,345,354,362,363,371,384,387,390,409,410,411.
- L31 orgchem. Recuento [10, 20, 5, 13, 0]. sources.tsv, filas 8,23,32,46,63,64,65,66,111,112,150,151,229,230,231,232,247,248,293,294,295,296,319,320,337.
- L32 anatomy. Recuento [0, 0, 0, 0, 0]. sources.tsv, filas ninguna entre 2 y 473.
- L33 physio. Recuento [12, 15, 2, 7, 1]. sources.tsv, filas 3,4,13,45,50,70,106,107,183,269,270,274,327,348,367,378,407.
- L34 histology. Recuento [2, 1, 1, 0, 0]. sources.tsv, filas 313,356.
- L35 pathology. Recuento [3, 3, 3, 2, 0]. sources.tsv, filas 73,213,216,381,392,396.
- L36 biostat. Recuento [15, 4, 27, 19, 1]. sources.tsv, filas 6,9,10,11,12,27,28,51,52,53,69,82,95,99,134,141,149,162,168,173,175,181,186,188,197,206,261,262,297,321,359.
- L37 biomech. Recuento [3, 3, 0, 2, 0]. sources.tsv, filas 29,72,101.
- L38 biomat. Recuento [6, 5, 2, 4, 0]. sources.tsv, filas 62,76,97,103,304,306,391.
- L39 instrum. Recuento [10, 4, 9, 9, 2]. sources.tsv, filas 22,36,60,61,77,87,98,102,276,291,315,338,361.
- L40 signals. Recuento [2, 2, 1, 3, 0]. sources.tsv, filas 19,20,100.
- L41 imaging. Recuento [1, 1, 0, 0, 0]. sources.tsv, filas 74.
- L42 transport. Recuento [7, 7, 10, 12, 0]. sources.tsv, filas 5,26,31,38,57,58,67,68,81,84,91,96,104,299,301,416,417.
- L43 bioinf. Recuento [13, 36, 16, 33, 13]. sources.tsv, filas 17,71,78,115,116,117,118,119,120,122,123,124,126,131,132,133,136,138,139,140,143,144,146,147,148,158,159,161,167,171,174,177,178,179,180,184,189,190,191,214,245,257,271,284,287,324,346,365,375,386,389,398.
- L44 sysbio. Recuento [10, 4, 12, 10, 1]. sources.tsv, filas 18,21,37,48,59,75,94,135,137,176,185,199,310,311,385,388.
- L45 biotech. Recuento [17, 33, 43, 31, 8]. sources.tsv, filas 30,47,86,88,89,92,93,105,142,200,204,205,208,209,210,211,212,215,217,219,225,226,227,228,254,256,260,263,264,267,268,278,279,282,283,285,286,289,300,302,303,307,308,309,312,314,316,318,329,330,332,333,334,335,349,351,352,353,366,368,370,374,380,382,383,393,394,395,399,400,401,402,403,404,405,408.
L49.1 Hecho. 9 filas page y 4 memory en guides.tsv:2-14. L49.2 Hecho. Las menciones identifican sociedades, acreditadores y criterios según los textos impresos. L49.3 Método. Selección de bibliografía fuera de esta tarea según STATE.md:2,20.
L51.1 Hecho. JHU2026l, párrafo sobre Computing Accreditation Commission of ABET, guides.tsv:4. L51.2 Propuesta por verificar, fila 11.
L52.1 Hecho. JHU2026h y UF2026i, párrafos de Engineering Accreditation Commission of ABET, filas 2 y 10. L52.2 Propuesta por verificar, fila 12.
L53.1 Hecho. UCSD2026d, párrafo de acreditación de los programas de bioengineering, fila 8. L53.2 Propuesta por verificar, fila 13.
L54.1 Hecho limitado a las coincidencias de Bioinformatics leídas, sin guía atribuida a sus planes entre las filas 2-10. L54.2 Propuesta por verificar, fila 14. Estas cuatro propuestas siguen la autorización de STATE.md:18, sin afirmar existencia.
L58.1 y L58.2 Hechos. 198 con dirección vacía según sources.tsv:2-473. Cruce por clave con index.csv del archivo de fuentes, 82 PDF y 116 HTML. L58.3 Hecho. Destinos con copia por universidad, 20 de UAB, 8 de JHU y 8 de NYU. L58.4 Hecho. URL de UCSD2026l en el enlace a BENG 158 (sources.tsv:306). L58.5 Hecho. En UCSD2026h faltan id y name BENG158. Comparación exacta, sin eliminar fragmento.
L60.1 Hecho. Tope de 200, sources.py:263-271 y último resultado UTAustin2026a. L60.2 Método. Exclusión de menciones bibliográficas de UAB2026ab, UAB2026o y UAB2026r por STATE.md:20. L60.3 Hecho. UNQ2026b figura como PDF en index.csv y falta en el directorio text del archivo de fuentes.
L64.1 Hecho. Relevo líneas 16, 24 y 102. L64.2 Hecho. 18 materias en los masters de bioengineering y bioinformatics, líneas 45-62, y biotechnology, líneas 50-67. Los 12 de cs más 18 dan 30. Histology, Pathology, Signals e Imaging en las líneas 51,52,57,58 de los dos primeros y 56,57,62,63 del tercero.
L66.1 Hecho. Relevo líneas 12 y 18. L66.2 Método. STATE.md:2,9-19. L66.3 Hecho. La línea 90 del relevo deja abierta la unidad. L66.4 Método. Para estimar pedidos, una página por URL según el relevo líneas 91 y 101. EN.553.413 aparece en _chapters/bioengineering.programs.JHU.md:26 y _chapters/cs.programs.JHU.md:36, con dos materias.
L68.1 Hecho. Archivos comprobados en la carpeta de esta delegación. L68.2 Método. Lectura de los archivos locales con sources.py:248-335. L68.3 Hecho. Ejecución de arranque y filtro en memoria documentados en STATE.md, Evidence. L68.4 Método. Restricción de STATE.md:7.

## Comprobaciones
FINDINGS.md SHA-256 854999b11a18f3d9530eb7e288a97c0426ce53c128827f7d5a4174c0da0102a4. Comprobaciones focalizadas con python3 -I -B, salida 0. Una fila por curso y renglón, citas, claves y correspondencia de las filas. Se resolvieron contra la URL final las anclas de la copia de cada página y se comprobó la pertenencia de cada enlace. Se comprobaron los archivos, ambas URL en los dos índices y el host exacto. Textos de guides.tsv hallados en su HTML, filas de memoria sin fecha, página ni texto. Cotejo independiente de las cinco cifras en cada una de las 30 líneas de materias, existencia de los tres registros enlazados y extensión de 68 líneas. Es un informe interno en español. No lleva ecuaciones, traducción, citas para Pandoc ni render de producto. Se revisó el guion limitado a las tres salidas y a la versión de los bloques leídos. Se corrigieron la pérdida del código 7.015 al separar créditos, el título común Computer Science y la asignación de copia a direcciones vacías antes de generar los registros.

## Entidades
El primer cotejo detectó los sustantivos de tres encabezados como nombres propios. Se conservan por su función en el informe. Cobertura (L7) agrupa el recuento exigido en STATE.md:19. Límites (L56) identifica los motivos de los casos pendientes según STATE.md:19-26. Observaciones sobre el relevo (L62) separa lo hallado en la lectura en frío de dev/handoff/HANDOFF-BOOKS-20261228.md, como pide STATE.md:19. Son composición, sin atribución a fuentes externas.
