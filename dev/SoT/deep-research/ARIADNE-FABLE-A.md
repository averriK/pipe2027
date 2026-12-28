# Ariadne | Auditoría de arquitectura (Fable A)

28 de diciembre de 2026. Sesión `pipe2027-23` de Claude Fable. Audita `dev/SoT/deep-research/ARIADNE-PLAN.md`.

**Alcance.** Por la corrección del usuario, esta auditoría mira solo la arquitectura: simplicidad, mantenimiento, estructura de datos, navegación y reutilización de los contenidos entre NGR y Ariadne. No rehace inventarios ni recuentos y no audita contenidos, citas, bibliografías ni fuentes, que se dan por auditados. Los ejemplos son puntuales.

**Qué leí.** El plan entero. `manifest.json`, `_master/book.bioengineering.en.qmd`, `scripts/setup/chapters.R` y `scripts/setup/book.R` enteros, `_book/routes.qmd`, `_book/bioengineering.qmd`, `checks/lines.py` (1-182 y 235-297), `scripts/lot/copies.py` entero, `README.md` entero y los tramos que cito. De las propuestas anteriores, `ariadne.1/FINDINGS.md` (161-236) y `ariadne.codex/FINDINGS.md` (15-47). De la maqueta, solo las líneas que el plan señala. Árbol de trabajo sobre el commit `28dfad5`; los archivos que cito no difieren de la revisión de referencia `ff333da` (`git diff ff333da` sobre ellos, sin diferencias).

**Qué no leí ni hice.** No abrí el informe del otro auditor. No rendericé nada ni ejecuté el motor sobre un árbol alterado: cada objeción dice si sale de la lectura del código o si pide un piloto.

## En corto

- La dirección es correcta: una sola edición en `pipe2027`, sin base de datos ni servidor, y dos salidas que se regeneran.
- El fallo principal es de reparto. El plan suma un exportador y un control, y cada uno vuelve a decidir lo que hoy ya decide el motor de los libros. Quedan tres lugares que eligen, ordenan y redactan. La corrección es un solo compositor que deja escrito el orden de lectura, y dos escritores que lo consumen.
- La lista de bloques de Programs y Enrollment no está escrita en ningún archivo: se calcula al renderizar. El control que el plan propone, que recorre másters e inclusiones, no la puede ver.
- El visor que arma el contenido en el navegador es el camino caro. Páginas ya armadas al generar, con herramientas de búsqueda y filtro encima, cumplen los requisitos con menos código y con una prueba de lectura completa que se hace sobre archivos.
- Tres simplificaciones más: citas sin número en Ariadne, la universidad como página y no como estado, y una detención en el motor en lugar de lógica de agrupación de cursos en el visor.
- Para el refresco por fuente falta una pieza de datos: un registro único de fuentes. Hoy una fuente se reconstruye juntando tres lugares.

## Arquitectura mínima

Cinco piezas. Las dos primeras ya existen.

1. **La base, como está.** `_chapters/`, los registros de la raíz, `bib/` y `params.yml`. Es lo único que se edita.
2. **Un compositor.** `scripts/setup/chapters.R`, que ya calcula todo lo que hace falta: bloques, cursos con su etiqueta, su dirección y su ancla, obras con su referencia, rankings y los capítulos de cada libro (`chapters.R:46-98, 152-163`). Le faltan dos cosas:
   - componer también los capítulos en bloques, que hoy compone `book.R` al renderizar;
   - dejar escrito lo que decidió, en una tabla de orden: una fila por pieza, en orden de lectura, con libro, capítulo, sección, universidad, curso, clase de pieza y archivo. El nombre de esa tabla lo fija la política de nombres; acá la llamo tabla de orden.
3. **Piezas en Markdown.** Una pieza es un fragmento o un bloque de `_chapters/`, o un texto que el compositor genera: la tabla de cursos de una materia, su bibliografía, la nota de la tabla, el renglón de universidad y dirección de cada curso, las tablas de portada. El compositor ya escribe así dos de ellas, `_book/summary.<alias>.md` y `_book/rankings.<alias>.md` (`chapters.R:184-189, 194-202`). Las demás hoy quedan pegadas dentro del caller.
4. **Dos escritores.** El de NGR escribe los callers `.qmd` con lo propio de Quarto: includes, pestañas, anchos de columna. El de Ariadne escribe páginas HTML convirtiendo las mismas piezas con Pandoc. Ninguno lee los registros para redactar.
5. **Un control sobre archivos.** Compara la tabla de orden con lo que hay en disco y con lo que salió en cada producto.

Ariadne, en esta arquitectura, es un directorio de páginas ya armadas: una por materia, una de Programs por carrera, Enrollment, una por universidad, una por curso y las referencias. Encima va un JavaScript chico que busca, filtra y compara, y un JSON generado de la misma tabla de orden que le da los datos. El JavaScript no arma contenido: muestra, oculta y enlaza.

**Qué cambiaría primero.** Dos cosas chicas, las dos dentro del motor actual y útiles aunque Ariadne no se haga:

- que el compositor escriba estáticos los capítulos en bloques y la tabla de orden, y se detenga ante cualquier archivo de `_chapters/` que no haya ubicado, comprobando que los cuatro libros renderizan igual que antes;
- que se detenga cuando un mismo curso figura en dos materias con datos o texto distintos (objeción 5).

**Costo y riesgo comparados.**

- *El plan.* Suma cuatro componentes que interpretan la base: exportador, control, visor y preparación de citas, más la lógica de agrupar cursos. El riesgo de pérdida queda repartido: en la selección del exportador, en cada pantalla del visor y en la tolerancia del cotejo a cambios de numeración. La prueba de lectura completa necesita manejar la interfaz.
- *`ariadne.1` (161-236).* Llega a un modelo de datos más limpio, con tablas de programa, vía, renglón de plan y relación curso-materia, y un archivo por programa y por vía. Es mucha migración antes de ver un visor. Además propone Quarto como sitio, que choca con el requisito de que el visor funcione sin Quarto (`ARIADNE-PLAN.md:16`).
- *`ariadne.codex` (15-47).* Es la más barata al empezar: portada, índice y filtros que llevan a las anclas de los libros ya renderizados. Depende del HTML de Quarto y repite cada capítulo en cada libro. Su `offerings.tsv` pide datos nuevos de período, crédito y fechas.
- *Esta propuesta.* Una extensión del compositor, un escritor de páginas y un JavaScript chico. Ninguna migración de datos antes del piloto. El riesgo de pérdida queda en un solo lugar, el compositor, y se controla con una igualdad de conjuntos.

## Objeciones

### 1. Tres dueños de la composición

Fallo del plan. Sale de la lectura del código.

- **Evidencia.** El motor no solo ordena: redacta texto que el lector ve. La marca y la nota de la tabla (`chapters.R:127, 131`), el formato de cada referencia (`chapters.R:72-75`), la frase "listed in" (`chapters.R:138`) y la nota de los rankings (`chapters.R:80`) viven en el código, no en los registros ni en `_chapters/`. El plan pide un exportador que "leería el registro, los textos y las tablas" y un control separado (`ARIADNE-PLAN.md:27`).
- **Cómo se reproduce.** Se cambia la redacción de la nota en `chapters.R:131` o el formato de la referencia. Los cuatro libros cambian. El exportador, que arma lo suyo desde los registros, sigue con el texto anterior hasta que alguien lo edite también.
- **Daño.** Libros y Ariadne dicen cosas distintas en texto visible. El usuario quiere auditar solo cambios editoriales (`ARIADNE-PLAN.md:15`) y pasaría a auditar dos generadores.
- **Corrección mínima.** Todo texto generado lo escribe el compositor, una vez, como pieza en Markdown. El exportador no lee registros para redactar: lee piezas y orden. La presentación se separa ahí mismo; hoy está mezclada en el compositor (`chapters.R:100-108, 130`; `book.R:29`).

### 2. La lista de bloques de Programs y Enrollment no está escrita

Fallo del plan. Sale de la lectura del código; el caso del nombre mal formado lo evalué sobre la expresión, no sobre el motor.

- **Evidencia.** `_book/routes.qmd` tiene doce líneas y ningún include: llama a `.printChapter("routes", Book, root)`. La lista de archivos se arma al renderizar, por patrón de nombre (`book.R:17`), y se ordena por el registro (`book.R:23-24`). El README lo dice (`README.md:110-118`).
- **Cómo se reproduce.** Se recorre el máster, se llega a `_book/routes.qmd` y no hay lista que seguir. El control tendría que copiar la regla de `book.R` o ejecutar knitr: una tercera copia de la selección.
- **Caso más simple de omisión silenciosa.** Un bloque llamado `routes.open.JHU.x.md` o `routes.open.md` no cumple el patrón de `book.R:17` y no entra al capítulo. `chapters.R:46-49` no lo frena, porque su primer campo es un capítulo del registro, y la comprobación de `chapters.R:64-65` mira solo las materias. `book.R:21-22` frena solo lo que el patrón ya aceptó. Ni el libro ni un exportador que copie la regla lo mostrarían, y nadie avisaría. Es la omisión compartida que el plan teme.
- **Corrección mínima.** El compositor arma la lista una vez, la escribe en el caller y en la tabla de orden, y se detiene si un archivo de `_chapters/` no quedó ubicado. La cobertura pasa a ser una igualdad entre los archivos en disco y los de la tabla.
- **Pide piloto.** Que los capítulos en bloques, escritos estáticos, rendericen igual que hoy, pestañas incluidas.

### 3. El contenido armado en el navegador

Fallo del plan por lo que deja sin decidir. Tres de las evidencias son fallos de la maqueta.

- **Evidencia.** El plan entrega al visor un índice, bloques y referencias (`ARIADNE-PLAN.md:25`) y no dice dónde se produce el HTML. Después pide que el visor nunca omita un capítulo por carecer de una pantalla especial (`:27`) y que el cotejo se automatice desde la interfaz (`:63`). La maqueta muestra a dónde lleva ese camino: interpreta ella misma el marcado del texto con expresiones propias (línea 544), trata aparte a Transport Phenomena (854) y guarda la navegación en un objeto de estado (728-740). Esas tres son de la maqueta.
- **Daño.** Hay que mantener una aplicación escrita a mano: rutas, estado, teclado, pantalla angosta. Y la prueba de que se lee todo exige un robot que maneje el navegador.
- **Corrección mínima.** Decidirlo antes del piloto: el HTML del contenido se produce al generar, con Pandoc, una página por entrada. El JavaScript no interpreta texto. "Un capítulo sin pantalla" deja de poder ocurrir, porque cada pieza de la tabla de orden cae en una página por construcción.
- **Pide piloto.** Que buscar, filtrar y comparar sobre páginas ya armadas le resulte cómodo al usuario.

### 4. Dos modos de lectura

Simplificación propuesta; la decide el usuario, que pidió ver las dos modalidades en la maqueta.

- **Evidencia.** Explore y Full reading comparten contenido, y al alternar hay que conservar el lugar (`ARIADNE-PLAN.md:40`).
- **Daño.** Dos recorridos que verificar y una regla de sincronía entre ellos.
- **Corrección mínima.** Una sola presentación. La página completa es la lectura. Explore son herramientas sobre esa página: una búsqueda cuyos resultados llevan al pasaje en su página, y filtros visibles que se quitan con una acción. El orden del máster se sigue con enlaces de anterior y siguiente. No queda lugar que conservar, porque no se cambia de vista.

### 5. La identidad del curso resuelta al consultar

Fallo del plan. Sale de la lectura del código y de un ejemplo.

- **Evidencia.** La unicidad de un curso incluye la materia (`chapters.R:61`) y el nombre de su archivo también (`chapters.R:63`; `checks/lines.py:241`). Un curso de dos materias es dos filas y dos archivos: `courses.tsv:437-438` y los fragmentos de BMI 6331 en `signals` y en `imaging`, hoy idénticos byte a byte. El plan agrupa al consultar, verifica coincidencias y, si difieren, conserva las dos versiones (`ARIADNE-PLAN.md:48`).
- **Cómo se reproduce.** Se corrige solo `_chapters/signals.UTHealth.BMI6331.md`. Los libros muestran dos textos para el mismo curso y Ariadne tiene que ofrecer dos versiones.
- **Daño.** Un descuido de edición llega al lector, y el visor carga lógica de comparación para administrarlo.
- **Corrección mínima.** Una comprobación en el compositor: si dos filas comparten universidad y curso, su nombre, su página, su nivel, su modalidad y su fragmento tienen que ser iguales; si no, se detiene. Con eso el escritor de Ariadne agrupa por universidad y curso sin verificar nada. El cambio de claves y de archivos deja de ser condición del visor y se hace después, en un solo movimiento con el motor y el cotejo.

### 6. Los números de cita

Fallo del plan.

- **Evidencia.** Los libros citan con estilo numérico (`yml/_quarto.yml:8`). El plan acepta que el número dependa del contexto de lectura y registra aparte los cambios de numeración (`ARIADNE-PLAN.md:50, 63`). La maqueta numera por carrera (línea 538).
- **Daño.** El mismo pasaje lleva un número en la página de la materia y otro en la de la universidad. El cotejo de citas tiene que tolerar diferencias, y un cotejo que tolera se debilita.
- **Corrección mínima.** En Ariadne una cita no lleva número: lleva una etiqueta estable y enlaza a su fuente, con título, dirección y fecha. Los libros conservan sus números. El dato que hace falta es clave, autor, título, dirección y fecha, que las entradas de `bib/` escritas por los guiones traen con una sola forma (`scripts/lot/copies.py:105-106`). No hace falta citeproc en Ariadne.
- **Pide piloto.** Confirmar que toda clave citada en `_chapters/` tiene esa forma; no lo recorrí.

### 7. La universidad como estado

Fallo de la maqueta; el plan ya nombra el síntoma.

- **Evidencia.** El plan pide conservar la universidad al pasar de Programs a Enrollment (`ARIADNE-PLAN.md:42`). En la maqueta, si la universidad elegida no tiene bloque se toma la primera (línea 617). En los libros las pestañas están agrupadas por universidad (`book.R:29`). MIT tiene plan y ningún bloque de Enrollment; el primero de Open Enrollment es Arizona State.
- **Daño.** Bajo el recorrido de MIT pueden aparecer condiciones de otra universidad.
- **Corrección mínima.** La selección vive en la dirección de la página, nunca en memoria. La entrada por universidad es una página que reúne sus planes, sus vías, sus cursos y sus rankings, y dice que no hay vía documentada cuando no la hay. Desde Programs, cada universidad enlaza a su página.
- **No comprobado.** Cómo se comportan hoy las pestañas agrupadas de los libros en ese caso.

### 8. Relaciones que la base no tiene como dato

Fallo del plan en una de sus pruebas.

- **Evidencia.** La base guarda como dato la materia de un curso (`courses.tsv`), los libros de cada capítulo (`params.yml:92-126`), la sección y la universidad de un bloque (su nombre) y la materia de una obra (`books.tsv`). El plan de una carrera es texto: los cursos de MIT son renglones de lista (`_chapters/bioengineering.programs.MIT.md:1-8`). La prueba de UOC pide distinguir una asignatura obligatoria de otra que cita la misma página (`ARIADNE-PLAN.md:75`).
- **Daño.** Para pasar esa prueba el visor tendría que deducir una relación del texto, que es lo que el propio plan prohíbe (`:44`).
- **Corrección mínima.** La primera versión no calcula enlaces entre un plan y los cursos. Los planes se leen enteros. Una tabla que ate renglones de plan con materias es un registro nuevo, con su propia revisión, y va después.

### 9. El refresco por fuente sin un registro de fuentes

Fallo del plan. No frena el piloto; frena su paso 3.

- **Evidencia.** Para hallar la copia de una clave, el cotejo junta tres lugares: el `.bib` de la universidad, el índice de cada vía y el índice del registro de fuentes (`checks/lines.py:116-166`). La dirección de una clave se saca del `.bib` con tres expresiones separadas (`checks/lines.py:45-46`; `chapters.R:83-87`; `copies.py:91`). Las copias están fuera de Git, en una máquina (`README.md:164-165`).
- **Cómo se reproduce.** El paso 3 simula una fuente que cambia y pide mostrar el pasaje anterior (`ARIADNE-PLAN.md:58, 64`). En otra máquina la copia anterior no existe.
- **Corrección mínima.** Una tabla de fuentes en Git: clave, dirección pedida y final, fecha, estado, huella y lugar de la copia. Al principio se genera de lo que hay; después pasa a ser la dueña. Dónde viven las copias lo decide el usuario.

### 10. La biblioteca y el skill

Riesgo de alcance; el plan ya la posterga y eso está bien.

- **Evidencia.** Hoy hay un guion por catálogo (`README.md:149-153`). El plan le encarga a la biblioteca "preparar candidatos a fichas, capítulos y referencias" (`ARIADNE-PLAN.md:56`), que es la parte que no se pudo generalizar.
- **Corrección mínima.** La biblioteca se queda con lo invariante: registro de fuentes y regla de un pedido, cotejo, compositor, escritor de Ariadne y diferencia por fuente. La extracción de cada sitio sigue siendo por fuente, bajo el skill, y entra solo por el cotejo.

### Sin objeción

- No partir archivos de programas y vías antes de probar enlaces internos (`ARIADNE-PLAN.md:42`). Un bloque reúne varias vías, cada una abierta por un renglón en negrita (`_chapters/routes.degrees.JHU.md:1-8`); la dirección de la primera versión puede ser el bloque.
- Publicar el directorio como artefacto estático del manifiesto: el contrato lo admite, con origen y perfil nulos (`.claude/skills/ngr/references/resources-manifest.md:192-193`). No leí el contrato de publicación.
- Las pruebas de quitar un párrafo, cambiar una cita o desconectar un capítulo (`ARIADNE-PLAN.md:63`). Las correría contra los controles de la sección siguiente, no desde la interfaz.

## Tres decisiones

**Dónde separar el contenido común de la presentación.** En la pieza en Markdown. Común: fragmentos, bloques, las piezas que genera el compositor y la tabla de orden. Presentación: del lado de NGR, includes, pestañas, anchos y estilos; del lado de Ariadne, plantillas y JavaScript. Los fragmentos y bloques ya están de ese lado de la línea: ningún archivo de `_chapters/` trae shortcodes, celdas de código ni divisiones de Quarto, así que Pandoc solo los convierte.

**Cuándo cambiar la identidad.** Cursos: ahora no. Alcanza la detención de la objeción 5 y agrupar por universidad y curso; el cambio de clave y de archivo va después, junto con el motor y el cotejo. Programas y vías: no darles clave antes del piloto. Su dirección es el bloque, que ya es único por capítulo, sección y universidad.

**Cómo demostrar la fidelidad sin el HTML de Quarto.** Con tres comparaciones sobre archivos:

- *Lectura completa.* Los archivos de `_chapters/` y las filas de los registros son los mismos que nombra la tabla de orden, y cada pieza de la tabla aparece, con su identificador, en al menos una página de Ariadne.
- *Texto.* El texto de cada pieza convertida sola por Pandoc es igual al del elemento con su identificador en la página.
- *Citas.* La secuencia de claves de la pieza es igual a la de su elemento, y cada clave tiene dirección en la tabla de fuentes.

El cotejo contra las copias (`checks/lines.py`) sigue como está: ata el texto a su fuente y no depende de ningún producto. Pide piloto la normalización de tablas y listas al comparar textos.

## Cierre

**Conservaría.**

- La edición única en `pipe2027`, sin base de datos ni servidor.
- Claves, archivos y los cuatro libros como están durante el piloto.
- Mostrar una relación solo si un pasaje la respalda, y `confirmed` con su alcance.
- Las pruebas que alteran el contenido para ver si el control lo nota.
- Formalizar la biblioteca después de probar la actualización.

**Cambiaría antes del piloto.**

- Un solo compositor, con los capítulos en bloques escritos estáticos, la tabla de orden y la detención ante archivos sin ubicar.
- La detención por cursos repetidos que difieren.
- El HTML del contenido producido al generar, no en el navegador.
- Citas sin número en Ariadne.
- La selección de universidad en la dirección.

**Postergaría.**

- Registros nuevos de programas, vías, renglones de plan y ofertas.
- Cambios de claves y de nombres de archivo.
- La tabla de fuentes, hasta antes de la prueba de actualización.
- La vista de comparación, la biblioteca, el skill y la publicación.

**Decisiones del usuario.**

- Páginas ya armadas con herramientas encima, o una aplicación con dos modos.
- Citas con etiqueta y enlace en Ariadne, o con número.
- Dónde viven las copias de las fuentes.
- En qué lenguaje va la capa común: el motor es R y el cotejo y los guiones de lote son Python.
- Los nombres de la tabla de orden y de las piezas generadas.

**Qué me haría cambiar de opinión.**

- Que el piloto muestre vistas que no se pueden armar de antemano, como comparar conjuntos de cursos elegidos libremente con sus secciones alineadas. Ahí se justifica armar en el navegador.
- Que una pieza convertida sola por Pandoc difiera de como la muestra el libro. La línea de separación tendría que moverse.
- Que los capítulos en bloques no se puedan escribir estáticos sin cambiar lo que hoy se ve. Se dejaría `book.R` y la tabla de orden saldría de su misma función.
- Que dos fichas del mismo curso deban diferir a propósito según la materia. La identidad incluiría la materia y el plan tendría razón en conservar las dos.
