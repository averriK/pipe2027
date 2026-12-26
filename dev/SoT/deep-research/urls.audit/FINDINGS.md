## Dictamen

**Encontré un enlace que lleva a otra materia, cinco destinos generales o insuficientes y nueve páginas que no muestran el contenido citado.**

El problema más grave está en Illinois. La referencia de *Introduction to Biostatistics* abre la ficha de *Systems Biology*.

Audité las copias del 26 de diciembre de 2026, incluyendo los cuatro bloques incorporados durante la auditoría.

| Resultado | Claves |
|---|---:|
| Página específica | 287 |
| Listado oficial pertinente | 44 |
| Página general o insuficiente | 5 |
| Otra materia | 1 |
| Sin contenido útil | 9 |
| Sin verificar | 20 |
| **Total citado** | **366** |

El 90,4 % de las claves citadas tiene un destino pertinente. Otras 35 referencias todavía no están citadas.

## Los 15 enlaces problemáticos

Ordenados por cantidad de líneas que los citan. En las referencias compartidas indico qué usos fallan.

- **Columbia2026b · 14 líneas.** El [catálogo de Biomedical Engineering](https://bulletin.columbia.edu/columbia-engineering/academic-departments-programs/biomedical-engineering/) contiene 13 de los 14 códigos. Falta BMCH E4500, *Biological Transport and Rate Processes*. BMEN E4500 corresponde a otra materia.
- **Stanford2026e · 7 líneas.** El [Bulletin](https://bulletin.stanford.edu/courses/) queda en la pantalla de carga. No aparecen BMDS 210, 214, 224 ni 260. Tampoco las descripciones citadas.
- **UMD2026c · 5 líneas.** El [catálogo BIOE](https://academiccatalog.umd.edu/graduate/courses/bioe/) omite BIOE658B, F y G. BIOE658W figura como código anterior. La referencia complementaria `UMD2026b` contiene las cinco materias.
- **UW2026a · 4 líneas.** Las [preguntas frecuentes de PharBE](https://bioe.uw.edu/academic-programs/masters/pharmaceutical-bioengineering/pharbe-faq/) respaldan la modalidad y las condiciones de admisión. No identifican PHARBE 500 ni 505. `UW2026c` sí las identifica.
- **OSU2026u · 3 líneas.** [CS 225](https://osubeaverstore.verbacompare.com/comparison?id=2027-Winter__CS__225__400). No aparece la bibliografía de Rosen y Epp.
- **OSU2026x · 3 líneas.** [CS 325](https://osubeaverstore.verbacompare.com/comparison?id=2027-Winter__CS__325__400). No aparecen Erickson, Cormen ni el enlace al libro electrónico.
- **UIUC2026f · 2 líneas.** La [sección 120271-77246](https://online.illinois.edu/online-courses/section/120271-77246/) corresponde a BIOE 432. Es incorrecta para HK 209 en `biostat.courses.UIUC.md:3`.
- **UIUC2026g · 2 líneas.** El [servicio de búsqueda](https://api.citl.illinois.edu/catalog/api/course-search/sections) devuelve 100 registros JSON. Ninguno corresponde a HK 209 ni BIOE 432.
- **OSU2026aa · 1 línea.** [CS 374](https://osubeaverstore.verbacompare.com/comparison?id=2027-Winter__CS__374__400). Sin materiales identificables.
- **OSU2026t · 1 línea.** [CS 161](https://osubeaverstore.verbacompare.com/comparison?id=2027-Winter__CS__161__400). Sin materiales identificables.
- **OSU2026v · 1 línea.** [CS 261](https://osubeaverstore.verbacompare.com/comparison?id=2027-Winter__CS__261__400). Sin materiales identificables.
- **OSU2026w · 1 línea.** [CS 271](https://osubeaverstore.verbacompare.com/comparison?id=2027-Winter__CS__271__400). Sin materiales identificables.
- **OSU2026y · 1 línea.** [CS 340](https://osubeaverstore.verbacompare.com/comparison?id=2027-Winter__CS__340__400). La copia no permite atribuir la ausencia de materiales a esa sección.
- **OSU2026z · 1 línea.** [CS 361](https://osubeaverstore.verbacompare.com/comparison?id=2027-Winter__CS__361__400). No aparece el libro de Letaw.
- **UPM2026a · 1 línea.** La [presentación de Biotecnología](https://www.etsiaab.upm.es/Docencia/Grados/Biotecnologia2019) identifica la carrera. El plan detallado está en `UPM2026b`.

Las ocho páginas de la tienda de Oregon State producen **exactamente el mismo texto visible**, aunque sus URL identifican secciones diferentes. Las doce citas bibliográficas quedan sin corroborar en esas copias.

## De dónde vienen los errores

- **Illinois.** `kb/A1/uiuc.md:82-83` registra una sola ficha de sección bajo el título plural *section pages* y un servicio de búsqueda. Se reutilizaron para dos materias.
- **Stanford.** `kb/A1/stanford.md:95` registra la raíz del catálogo como referencia de páginas individuales.
- **Columbia y Maryland.** `kb/A1/columbia.md:67` y `kb/A1/umd.md:46` registran catálogos departamentales cuya cobertura es parcial.
- **Washington.** `kb/A1/uw.md:48` identifica correctamente unas preguntas frecuentes. Conviene separar su función de la referencia específica de cada materia.
- **Oregon State.** `dev/SoT/deep-research/oregon.ecampus.cs.1/references.add.bib`, líneas 81, 88, 95, 102, 109, 116, 123 y 130. Los identificadores de sección están presentes en las URL, pero las copias no recuperan las listas correspondientes.

**Harvard no presenta un patrón general de URL equivocadas en las copias disponibles.** Las 69 fichas citadas del Course Browser corresponden a los cursos identificados. `Harvard2026aq` redirige a una dirección más larga y conserva el código y el título de BIOT E-206.

## Resultado por universidad

Cada fila indica los recuentos **por universidad**. Agrupé las que tienen resultados idénticos.

`E` específica · `L` listado · `G` general · `O` otra materia · `V` vacía · `?` sin verificar.

```text
Universidad                    E   L   G   O   V   ?
Harvard                       88   0   0   0   0   4
UAB                           63   0   0   0   0   0
OSU                           16   4   0   0   8   0
JHU                           15   8   0   0   0   0
UTAustin                      12   3   0   0   0   0
UF                            11   1   0   0   0   0
Stanford                       6   1   0   0   1   0
Edinburgh                      6   0   0   0   0   0
UCSD                           5  10   0   0   0   0
UIUC                           5   0   1   1   0   0
UCLA                           5   0   0   0   0   0
Northeastern                   4   2   0   0   0   0
UW                             4   1   1   0   0   0
Berkeley, Penn                 4   0   0   0   0   0
NYU                            3   2   0   0   0   0
UMD                            3   1   1   0   0   0
Purdue, UPC                    3   0   0   0   0   0
MIT                            2   3   0   0   0   0
CWRU, SouthernCalifornia, UOC  2   1   0   0   0   0
ASU, UCM, UNER, USC            2   0   0   0   0   0
Columbia                       1   1   1   0   0   0
UPM                            1   0   1   0   0   0
UNQ                            1   0   0   0   0   1
Rutgers, UAM, UB, UBA          1   0   0   0   0   0
UGR, UIC, UNICAN, UNL          1   0   0   0   0   0
UTArlington                    0   3   0   0   0   0
UPF                            0   1   0   0   0   0
Brandeis, Queens, UTHealth     0   0   0   0   0   4
OU                             0   0   0   0   0   3
```

## Qué quedó sin verificar

Hay 20 claves que afectan a 195 líneas.

- **16 rechazos de acceso.** Brandeis, Queen's, UTHealth, Open University y `Harvard2026t`.
- **3 páginas que requieren navegador.** `Harvard2026ar`, `Harvard2026as` y `Harvard2026at`. Concentran 102 líneas.
- **1 PDF sin texto extraíble.** `UNQ2026b`, con 39 líneas.

## Qué cambiaría en el método

1. Exigir la coincidencia del código y el título de cada materia antes de aceptar su URL.
2. Cuando se reutiliza un catálogo, comprobar individualmente todos los cursos que lo citan.
3. Guardar la URL específica de la sección y comprobar su destino después de las redirecciones.
4. Detectar automáticamente URL diferentes que devuelven contenido idéntico.
5. Separar las referencias de modalidad, admisión y crédito de las referencias del curso y su bibliografía.
6. Mantener pendientes los programas y listas dinámicas hasta poder comprobar su contenido.

## Entrega

- [Tabla completa de 401 referencias](dev/SoT/deep-research/urls.audit/urls.tsv)
- [Guion de auditoría](dev/SoT/deep-research/urls.audit/urls.py)
- [Estado de la delegación](dev/SoT/deep-research/urls.audit/STATE.md)

La comprobación abarcó 288 bloques y 2.801 líneas con citas. Evalúa la identidad de los destinos sobre las copias locales, sin certificar cada afirmación académica ni la disponibilidad actual de las páginas.

No consulté sitios universitarios, hice OCR ni modifiqué el libro. En dos claves, Columbia2026b y UMD2026c, superé el límite acumulado de 400 caracteres de inspección de texto al realizar comprobaciones sucesivas.

**Delegación cerrada y estado validado como `DONE`.**