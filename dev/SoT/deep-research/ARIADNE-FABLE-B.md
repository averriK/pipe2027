# Auditoría del plan de Ariadne

Revisión independiente del plan de Codex (`dev/SoT/deep-research/ARIADNE-PLAN.md`), hecha en una sesión de Claude Fable el 2026-12-28.

## Alcance

- Audito solo la arquitectura: simplicidad, mantenibilidad, estructura de datos, navegación y reutilización de contenidos entre NGR y Ariadne. Los contenidos se toman como auditados.
- No leí el informe del otro auditor ni crucé conclusiones con él.
- No leí las propuestas históricas (`ariadne.1/` y `ariadne.codex/`). La corrección de alcance limita la auditoría al plan, así que la comparación con ellas queda sin hacer.
- De la maqueta leí solo los cuatro tramos que el plan nombra (538–568, 612–629, 728–740 y 854–890).
- Cada objeción cita los archivos que leí. Esos archivos son iguales en la revisión de referencia `ff333da` y en el árbol actual `28dfad5`; donde uso la diferencia entre las dos, lo digo.
- No ejecuté ningún render, ninguna conversión ni ningún guion del proyecto. Lo que necesita un piloto está marcado así.

## Decisión del owner

El owner leyó el cierre de este informe y respondió el 2026-12-28 a la primera de sus decisiones: "se retiran cuado exista ariadne". Los cuatro libros NGR son de transición. El resto del informe queda como se escribió antes de esa respuesta, y esta sección dice qué cambia.

**Cambia la corrección de la objeción 1.** Ya no conviene mejorar la composición de los libros. Compartir el Markdown compuesto servía para mantener dos lectores a la vez, y va a quedar uno. En este punto lo más simple pasa a ser lo que propone Codex: un exportador que lee los registros, los textos y las tablas y compone para Ariadne.

- `chapters.R` y `book.R` no se tocan: se retiran con los libros. Quedan sin efecto los dos primeros cambios de "Cambiar antes del piloto" y la frontera propuesta en "Dónde separar el contenido común de la presentación".
- El exportador es el sucesor de `chapters.R`. Reutiliza su carga y sus validaciones de los registros (`chapters.R:39–98`) en lugar de reescribirlas en otro lenguaje.
- Las reglas que hoy solo están en el código del compositor pasan una vez al exportador, con una lista explícita: el orden de secciones y universidades (`book.R:23–24`), el identificador de cada curso (`chapters.R:66`), la nota † (`chapters.R:131`), la referencia de una obra (`chapters.R:72–75` y `134`), la línea de universidad y dirección con "listed in" (`chapters.R:138`), los conteos de la portada (`chapters.R:181–189`) y las columnas de rankings (`chapters.R:191–202`).
- Mientras existan los dos lectores, una regla que cambie se cambia solo en el exportador.

**Se mantienen las objeciones 2 a 8.** La unidad es el pasaje compuesto, y lo compone el exportador, no el navegador. El índice son los registros tal como están. Hay un solo renderizador. La universidad sin vía es un estado normal. Las citas van sin número. Hace falta la tabla de fuentes. La entrega es un solo archivo.

**Cambia la demostración de fidelidad.** Comparar Ariadne con los libros pasa a ser la prueba de aceptación para retirarlos: cada línea que los libros imprimen (las páginas de `_book/`, los bloques que incluyen y las portadas) tiene que estar en alguna unidad. Se corre hasta el retiro. Después, el control permanente va de los insumos al archivo exportado.

**Consecuencias de orden y de identidad.**

- La lectura completa sigue el orden de `params.yml` y no el de los másters, que desaparecen. Es el mismo orden: `chapters.R:161–172` saca de ahí las listas de los másters.
- El retiro es el momento de pasar a un archivo por curso; antes no.
- El texto de las portadas (`index.book.bioengineering.en.qmd:5–7` y sus tres pares) es el único contenido escrito para la forma de libro y fuera de `_chapters/`. Falta decidir si pasa a Ariadne.
- La publicación con `ngr deploy` sigue sin verificar. Con los libros retirados deja de ser obvio que Ariadne se publique por NGR.

## Veredicto

La dirección del plan es correcta: una sola edición en `pipe2027`, sin base de datos, sin migrar textos y con dos salidas de la misma revisión.

El plan falla en un punto de estructura. Hace que el exportador de Ariadne vuelva a componer las páginas desde los registros y los bloques. Esa composición ya existe en el motor de los libros, y parte de lo que el lector lee solo existe en el código de ese motor. Con el plan habría tres implementaciones de las mismas reglas, y una cuarta en el navegador si se sigue la maqueta.

La corrección mínima es compartir el Markdown ya compuesto y no los insumos. Un solo compositor escribe las páginas, los libros las renderizan con NGR y Ariadne las convierte y las indexa. Con ese cambio se simplifican también la navegación, las citas y el control de cobertura.

## Arquitectura mínima

Cuatro piezas, en este orden de dependencia.

1. **Un compositor.** `scripts/setup/chapters.R` escribe todas las páginas como Markdown estático con sus includes. Hoy lo hace para las materias y no para Programs y Enrollment, que se arman al renderizar.
2. **Una unidad.** La unidad de lectura es el pasaje compuesto con un identificador estable: la ficha de un curso con su encabezado, el bloque de una universidad en una sección, la tabla de una materia, su nota, su bibliografía, el texto y las tablas de una portada.
3. **Una exportación.** Un paso convierte las páginas compuestas a HTML por unidad y serializa los registros tal como están. Entrega un solo archivo con las unidades, los registros, las referencias y la revisión de Git de la que salió.
4. **Un visor.** Una vista es un título y una lista ordenada de identificadores de unidad. El visor filtra, busca y concatena unidades con un solo renderizador. No interpreta Markdown, no numera citas y no compone texto.

El control es independiente del compositor: va de los insumos (archivos de `_chapters/` y renglones de los registros) al archivo exportado.

Lo primero que cambiaría es el punto 1, antes de escribir ningún visor. Es un cambio chico en un guion que ya existe y se verifica renderizando los cuatro libros antes y después.

### Costo y riesgo frente al plan

- **Plan de Codex.** Se mantienen el compositor de los libros (dos mecanismos), un exportador que recompone desde los registros, un visor con un renderizador por entrada y por modo, la numeración de citas por contexto y un control que recorre los másters. Cada regla nueva de composición se escribe en tres lugares. El riesgo de pérdida es medio: todo texto que el compositor genera y ningún registro guarda depende de que alguien lo copie al exportador.
- **Esta propuesta.** Se mantienen un compositor con un solo mecanismo, un paso de conversión sin reglas editoriales, un visor con un renderizador y un control por contención de texto. Una regla nueva se escribe una vez. El riesgo de pérdida es bajo: una página de forma desconocida sigue siendo una unidad que se lee entera.
- **Propuestas anteriores.** Sin comparar, por el alcance.

## Objeciones

### 1. Composición en tres lugares

Falla del plan.

- **Evidencia.** `scripts/setup/chapters.R:123–141` escribe la página entera de una materia: la tabla, la nota, la sección Bibliography, el encabezado de cada curso con su universidad y su dirección, y el include de la ficha. `scripts/setup/book.R:17–35` arma Programs y Enrollment en el render, listando la carpeta `_chapters/`. El caller `_book/routes.qmd` tiene 12 líneas y solo llama a `.printChapter`. El plan dice en su sección 1 que el exportador "leería el registro, los textos y las tablas".
- **Recorrido que la reproduce.** Abrir Transport Phenomena. La nota "† No current distance section confirmed in the pages read." (`_book/transport.qmd:28`) sale de `chapters.R:131`. El texto "listed in" delante de una dirección (`_book/transport.qmd:37`) sale de `chapters.R:138`. Ninguno de los dos está en un registro ni en un bloque. Un exportador que lee registros, textos y tablas no los recibe: los omite o los vuelve a escribir a mano.
- **Cambio que la reproduce.** Sumar un bloque nuevo de Enrollment. Los libros lo componen al renderizar, porque `book.R:17` lista la carpeta y `book.R:23–24` lo ordena. Ariadne lo muestra solo si su exportador repite esa selección y ese orden.
- **Daño.** Los libros y Ariadne divergen sin que cambie ningún contenido. Cada regla del compositor se mantiene en `chapters.R`, en `book.R` y en el exportador. En la maqueta hay una cuarta copia en el navegador: `mdBlock` e `inline` (líneas 544–562) interpretan Markdown y citas con expresiones regulares.
- **Corrección mínima.** `chapters.R` escribe también Programs y Enrollment como páginas estáticas, con el encabezado de cada sección, una entrada por universidad y el include de su bloque. El exportador de Ariadne no compone: toma las páginas ya compuestas. Alternativa más chica: que el exportador sea R y llame a `.printChapter`. Comparte la regla, pero deja esas páginas fuera de Git y fuera del control por includes.
- **Requiere piloto.** Que la forma estática dé en Quarto las mismas pestañas y la misma barra lateral que hoy.

### 2. Unidad de exportación

Falla del plan.

- **Evidencia.** El plan exporta "el contenido por bloques". Lo que el lector lee de un curso es más que su bloque: en `_book/transport.qmd:47–51` están el encabezado con el nombre del curso, la línea con la universidad y la dirección del programa de la materia, y recién después el include de `_chapters/transport.UF.EML6934.md`.
- **Daño.** Si la unidad es el archivo, el visor tiene que rearmar el encabezado y la línea de la universidad desde el registro. Es la misma recomposición de la objeción 1, ahora dentro del visor.
- **Corrección mínima.** La unidad es el pasaje compuesto. Los cursos ya tienen identificador estable y público: `sec-<materia>-<universidad>-<curso>` (`chapters.R:66`), que es también el destino de los enlaces de la tabla (`_book/transport.qmd:17–22`). Conviene usarlo tal cual y no inventar otro en el índice. Programs y Enrollment no lo tienen: `book.R:31` imprime la etiqueta de la universidad sin identificador. La composición estática se lo da, con capítulo, sección y universidad.
- **Requiere piloto.** Dónde va ese identificador dentro de una pestaña de Quarto sin alterar la pestaña.

### 3. Índice como segundo modelo de datos

Falla del plan, en parte reconocida por el plan.

- **Evidencia.** Los registros afirman pocas relaciones: curso, materia y universidad con sus campos (`README.md:85–89`); obra, materia y página (`README.md:90–100`); lugar en un ranking; capítulo y libro (`params.yml:89–126`); y el nombre del archivo de un bloque, que da capítulo, sección y universidad (`README.md:65–69`). No afirman qué programas hay dentro de un bloque: `_chapters/routes.degrees.JHU.md` tiene dos, en las líneas 1 y 8. Tampoco qué cursos son de un plan ni qué vía da acceso a qué curso.
- **Recorrido que la reproduce.** El caso de UOC del plan pide distinguir la asignatura obligatoria de otra que cita la misma página. El plan la nombra como texto en `_chapters/bioengineering.programs.UOC.md:20`. El registro tiene las dos asignaturas con la misma página y sin ninguna columna que hable del plan (`courses.tsv:432–433`). La única forma de marcar una como obligatoria es comparar el texto de la viñeta con el nombre del registro. Eso es inferir, y además las cadenas no coinciden letra por letra, porque el bloque escribe los acentos como entidades HTML.
- **Daño.** Un índice con entidades propias (programa, orientación, vía de un curso) es una segunda edición de hechos. Se mantiene a mano o se infiere, y las dos cosas contradicen la edición única.
- **Corrección mínima.** El índice son los registros serializados tal como están, renglón por renglón, más las listas de unidades de cada vista. No tiene entidades nuevas. Una relación que ningún registro afirma no está en el índice, y entonces el visor no puede mostrarla; queda legible en su pasaje. Así la regla del plan ("mostrar una relación académica únicamente si hay un pasaje que la respalde") se cumple por construcción y no por criterio caso por caso.
- **Consecuencia en las pruebas del plan.** En UOC el visor no marca ninguna asignatura como obligatoria. En Johns Hopkins, la ficha de EN.545.604 ofrece ir a Enrollment de esa universidad como navegación, sin atribuirle condiciones.
- **Dos casos del mismo principio.** El registro trae campos que los libros no imprimen: el texto con que una página nombra una obra, que para Fisher incluye el DOI (`books.tsv:161`), mientras `chapters.R:134` imprime solo la referencia abreviada. El plan pide que ese DOI se pueda consultar, y con los registros serializados enteros ya está. La prioridad de distancia tiene un solo campo normalizado, `confirmed`; `format` es texto libre como lo imprime cada página, y a veces está vacío (`courses.tsv:437–438` y `442`). Un filtro de modalidad sobre `format` sería una clasificación inferida.

### 4. Un renderizador por entrada y por modo

Riesgo de sobreingeniería en el plan; ya ocurre en la maqueta.

- **Evidencia.** El plan pide cuatro entradas, dos modos (Explore y Full reading), conservar el lugar al alternar, direcciones directas y comparación. En la maqueta, `render` (líneas 881–890) reparte entre nueve funciones de pantalla (`bookScreen`, `subjectScreen`, `drawCatalog`, `table`, `universities`, `bibliography`, `full`, `compare` y `one`), y la línea 854 trata a Transport Phenomena como caso especial.
- **Daño.** Cada entrada nueva multiplica pantallas. El plan exige que el mismo visor sirva a Imaging sin código particular, y con la maqueta no se cumple. Conservar el lugar entre dos modos con renderizadores distintos obliga a traducir posiciones.
- **Corrección mínima.** Una vista es una lista ordenada de unidades. La lectura completa de un libro es la lista en el orden de su máster. Una materia, una universidad o un resultado de búsqueda son otras listas de las mismas unidades. Conservar el lugar es buscar el mismo identificador en la otra lista, y una dirección directa es la vista más el identificador.
- **Postergar.** La comparación de cursos. No figura entre los requisitos del usuario que el plan enumera.

### 5. Universidad sin vía

El plan acierta en la regla y la trata como caso límite; la maqueta la incumple.

- **Evidencia.** En la maqueta, `docsPanel` toma la primera universidad del grupo cuando la elegida no tiene bloque y pisa la elección del lector (líneas 617–618). Al entrar a una carrera, la línea 856 preselecciona Johns Hopkins.
- **Recorrido que la reproduce.** Bioengineering, Programs, MIT, Enrollment. Existe `_chapters/bioengineering.programs.MIT.md` y no existe ningún bloque de Enrollment de MIT.
- **Daño.** El lector ve las condiciones de otra universidad bajo su recorrido.
- **Corrección mínima.** La regla del plan alcanza: la selección cambia solo por acción del lector. Falta tratar el caso como normal. De las 20 universidades con bloque de Programs, 10 no tienen bloque de Enrollment. La página de una universidad lista lo que la base tiene de ella (planes, vías, cursos, rankings) y dice lo que no tiene.

### 6. Número de cita por contexto

Falla del plan.

- **Evidencia.** El plan dice que "el número visible depende del contexto de lectura". La maqueta lo calcula por libro con `numOf` (línea 538) y guarda cada referencia como ya impresa en `lib.printed` (línea 565).
- **Daño.** Cada vista necesita el orden de referencias de su contexto. Un bloque nuevo corre todos los números que le siguen, y eso produce diferencias que no son editoriales; el propio plan pide registrarlas aparte. El número tampoco identifica nada: el mismo bloque de Enrollment está en los cuatro libros con cuatro números.
- **Corrección mínima.** En Ariadne la llamada de cita es un enlace a su referencia por clave, sin número. La referencia se muestra con la unidad: institución, título de la página, dirección y fecha, que es lo que traen las entradas (`bib/UF.bib:1–6`). Los libros conservan su numeración de Quarto.
- **Requiere piloto.** Que Pandoc deje cada llamada con su clave en el HTML y que una sola pasada sobre los `.bib` dé el texto de cada referencia.

### 7. Registro por fuente repartido

Falla del plan en su sección 4.

- **Evidencia.** El plan pide conservar por fuente dirección, fecha, huella y copia. Hoy la dirección y la fecha están en `bib/` (`bib/UF.bib:1–6`). La copia, su fecha y su huella están en `evidence/<vía>/index.tsv`, fuera de Git (`.gitignore:7–8`, `README.md:164–165`). El cotejo apunta además a una carpeta fechada con una constante (`checks/lines.py:30`).
- **Cambio que la reproduce.** Refrescar una página a la que la universidad le quitó una frase. `scripts/lot/copies.py:45` no vuelve a pedir una dirección que ya está en el índice de su carpeta, así que el refresco va a una carpeta nueva y quedan dos copias. `checks/lines.py:121–132` junta todas las copias legibles de la dirección y `isPrinted` (líneas 74–75) acepta el texto si está en cualquiera. La frase quitada sigue dando `TRUE`.
- **Daño.** El cambio no se detecta, y entonces no hay pasaje anterior ni nuevo que mostrar. En otra máquina no hay copias.
- **Corrección mínima.** Una tabla de fuentes en Git, con un renglón por clave de cita: dirección, fecha de la copia vigente, huella y ubicación de la copia. El cotejo lee la copia que ese renglón nombra. Un refresco suma una copia fechada y cambia el renglón, y ese cambio es lo que dispara la revisión. Las copias pueden seguir fuera de Git.
- **Destinos afectados.** Conviene calcularlos comparando las páginas compuestas antes y después, no predecirlos desde la fuente. Hay un caso real entre las dos revisiones: sumar 14 renglones a `books.tsv` cambió tres páginas de materia y tres resúmenes, pero también la tabla de rankings de dos portadas y la lista de bibliografías de dos másters (`git diff --stat ff333da 28dfad5`). Las páginas compuestas están en Git, así que ese `git diff` ya es la revisión de cambios editoriales que el usuario pide.

### 8. Entrega en tres productos

Falla menor del plan.

- **Evidencia.** El plan entrega un índice, el contenido por bloques y las referencias, y pide rechazar una entrega que mezcle revisiones.
- **Corrección mínima.** Un solo archivo con la revisión de Git adentro. No puede mezclar versiones. El tamaño lo permite: `_chapters/` pesa 683 KB y las páginas compuestas 237 KB. Tampoco hacen falta carga diferida, un servicio de búsqueda ni un servidor.
- **Requiere piloto.** La búsqueda en todo el texto dentro del navegador con ese tamaño.

## Tres decisiones

### Dónde separar el contenido común de la presentación

En el Markdown compuesto que escribe `chapters.R`.

- **Común:** los bloques, los registros, `bib/`, el compositor y sus páginas con identificadores.
- **Solo NGR:** las opciones de los másters, el perfil, el tema, las pestañas y la numeración.
- **Solo Ariadne:** la conversión a unidades, la serialización de los registros y el visor.

Para que esa frontera sea limpia hay que sacar dos cosas de las páginas compuestas: el código R de los callers de Programs y Enrollment (`_book/routes.qmd:1–12`) y el bloque de estilos repetido al principio de cada página de materia (`_book/transport.qmd:3–11`), que es presentación metida en el contenido.

En los archivos que leí, la conversión de Ariadne tiene que traducir tres construcciones de Quarto: los includes, los enlaces a archivos `.qmd` (`_book/summary.bioengineering.md:3`) y los atributos de tabla. Ninguna lleva reglas editoriales.

Conviene mantener independiente el control. Va de los insumos a la salida y nunca usa el código del compositor. Con callers estáticos, su mitad de cobertura es una resta: archivos de `_chapters/` que ningún caller incluye. Hoy esa resta no se puede hacer para Programs y Enrollment sin repetir el patrón de `book.R:17`. Ese patrón deja fuera sin aviso un archivo con un punto de más en el nombre, y `chapters.R:46–49` tampoco lo rechaza. Lo leí en el código; no lo ejecuté.

### Cuándo cambiar la identidad

No antes del piloto. Coincido con el plan en postergar y agrego el disparador y una guarda.

- **Cursos.** Vale agrupar por universidad y clave de curso. Hoy el mismo curso en dos materias son dos archivos con el mismo texto: `signals.UTHealth.BMI6331.md` e `imaging.UTHealth.BMI6331.md` (`courses.tsv:437–438`). Eso ya contradice "actualizar una fuente por vez" en el almacenamiento. La guarda barata es un control: un par repetido tiene que tener los mismos campos y el mismo archivo, byte por byte. Pasar a un archivo por curso conviene cuando el primer refresco obligue a editar dos copias o cuando Ariadne sea el lector principal, lo que ocurra antes.
- **Programas y vías.** La identidad es el bloque: capítulo, sección y universidad. No crearía la entidad programa. Los enlaces a tramos dentro de un bloque se agregan solo si el piloto muestra que un bloque largo no se encuentra.

### Cómo demostrar la fidelidad sin el HTML de Quarto

Sobre el archivo exportado y los insumos, sin pasar por Quarto.

- **Lectura completa.** Por libro, la lista de unidades en el orden del máster cubre cada archivo incluido y cada renglón de registro. Cada línea de cada bloque aparece, en orden, en el texto de su unidad. Ningún archivo de `_chapters/` queda fuera de toda vista.
- **Citas.** Por unidad, la secuencia de claves del archivo exportado es la de sus líneas de origen, y cada clave resuelve a una referencia con su dirección.
- **Mutaciones.** Las tres del plan (quitar un párrafo, cambiar una cita, desconectar un capítulo) son baratas y las conservaría.

No hace falta comparar Ariadne con los libros: salen de las mismas páginas compuestas. Tampoco hace falta automatizar el cotejo desde la interfaz, como pide el paso 2 del plan. Con un solo renderizador alcanza con comprobar que cada identificador de cada vista se dibuja.

## Cierre

### Conservar

- La edición única en `pipe2027`, sin servidor de base de datos, sin migrar textos y sin cambiar claves ni archivos al principio.
- El contenido preparado antes de publicar y el visor estático.
- La regla de no mostrar una relación académica sin pasaje, y la de no cambiar la selección del lector.
- El piloto antes de generalizar, las pruebas por mutación y la segunda ejecución sin cambios.
- Dejar el módulo AOM y la publicación para después de probar la actualización.

### Cambiar antes del piloto

1. Componer Programs y Enrollment como páginas estáticas con identificadores, y verificar que los cuatro libros no cambian.
2. Sacar el bloque de estilos de las páginas de materia.
3. Definir la exportación como unidades compuestas, registros serializados y referencias, en un solo archivo con su revisión.
4. Definir una vista como lista de unidades y el visor con un solo renderizador.
5. Quitar de las pruebas del plan lo que pide inferir: el caso de UOC pasa a ser "el visor no marca obligatoriedad".

Antes de la prueba de actualización, y no antes del piloto: la tabla de fuentes en Git y el cotejo contra la copia vigente.

### Postergar

- La comparación de cursos.
- Las entidades programa, orientación y vía por curso.
- Una clasificación de modalidad.
- El cambio de claves y de nombres de archivo.
- La biblioteca R y el skill. Las herramientas que hoy piden páginas son Python (`scripts/lot/`) y el compositor es R; qué pasa a la biblioteca se decide con el flujo probado.
- La publicación. No verifiqué si el manifiesto de NGR admite un directorio estático.

### Decisiones del usuario

1. **Los libros NGR, ¿son permanentes o de transición?** El plan dice que "los libros mantienen su flujo NGR". El owner le dijo a esta sesión el 2026-12-28: "todo esto sera dstruido como estructura y convertido a aplicacion". Si los libros se retiran, la composición puede vivir del lado de Ariadne y el modelo de Codex pasa a ser el más simple. Si se quedan, conviene esta propuesta. Respondida el 2026-12-28: se retiran cuando exista Ariadne (sección "Decisión del owner").
2. **Citas sin número en Ariadne.** Recomiendo que sí.
3. **Filtro de distancia.** Con los datos de hoy solo puede usar `confirmed`. Un filtro por modalidad pide una columna nueva y trabajo editorial.
4. **Refresco y la regla de un intento por dirección.** Refrescar es volver a pedir una dirección ya pedida. Hace falta su palabra sobre cuándo eso es legítimo.

### Qué me haría cambiar de opinión

- Que el piloto muestre que Pandoc no reproduce los pasajes desde el Markdown compuesto, o que la forma estática rompe las pestañas o la barra lateral de los libros. Entonces vale el exportador de Codex, con `.printChapter` llamado desde R para no duplicar la regla.
- Que los libros se retiren (decisión 1).
- Que el usuario pida como filtros relaciones que hoy son texto. Entonces sí se justifican registros nuevos y un índice más rico.
- Que el contenido crezca un orden de magnitud con las carreras que vienen. Entonces el archivo único se parte por materia.

## Comprobado y por comprobar

- **Comprobado en archivos:** lo citado con archivo y línea en cada objeción, leído en esta sesión.
- **Comprobado antes de la corrección de alcance:** recalculé los conteos de control del plan y coinciden. No los repito acá.
- **Requiere piloto:** la composición estática de Programs y Enrollment en Quarto; la conversión con Pandoc de las páginas compuestas, con entidades, caracteres escapados, tablas y bloques; el corte en unidades; las citas sin número; la búsqueda en un solo archivo.
- **Sin verificar:** el contrato de `ngr deploy` para un directorio estático; el resto de la maqueta fuera de los tramos leídos; las propuestas anteriores.
