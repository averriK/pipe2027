# Auditoría de exceso del plan

**El principal exceso fue intentar construir una base exhaustiva antes de demostrar que una materia permite elegir cursos y comparar programas.** La prueba de Fisiología produjo catorce fichas y un solo programa con temas semanales entre los ocho cursos con crédito.

## Hallazgos, de mayor a menor gravedad

**1. Secciones 4 y 8. El consumo de Fisiología no justifica repetir el método.**

Verifiqué la transcripción de la investigación con crédito, ejecutada con Opus 5.5.

- 144 llamadas al modelo.
- 39.863.346 tokens de entrada, de los cuales el 98,84 % fueron lecturas de caché.
- 255.727 tokens de salida, incluidos 149.996 de razonamiento.
- El contexto creció de 34.574 a 477.864 tokens.
- Hubo 123 operaciones Bash, 32 ediciones y 17 búsquedas. De las ediciones, 24 correspondieron al registro de citas.

Los 40 millones miden procesamiento acumulado, incluyendo contexto reutilizado. No equivalen a 40 millones de tokens nuevos ni permiten calcular directamente el costo monetario. Los otros 21 millones atribuidos por el plan a las seis fichas sin crédito quedaron fuera del objetivo vigente.

Mantendría Opus con esfuerzo máximo, como pediste, pero con investigaciones acotadas, evidencia compartida y resultados parciales. Eliminaría la extrapolación de mil millones de tokens.

[Medición y evidencia](dev/SoT/deep-research/plan-audit/STATE.md#effects) · [Plan, sección 8](dev/SoT/deep-research/PLAN.md#8-costo)

**2. Secciones 1, 5 y 6. La primera etapa reconstruye información que ya conocés.**

Cargar los 44 programas de UNCUYO, convertirlos y clasificar toda la carrera contradice tu última instrucción. También invalida la prioridad de investigación basada en calcular automáticamente qué te falta.

Eliminaría esa carga. El programa local entra cuando lo proporcionás para una comparación concreta. Los planes de Computer Science de otras universidades conservan su utilidad como referencia.

[Plan, líneas 93–113](dev/SoT/deep-research/PLAN.md#5-qué-falta) · [Instrucciones, línea 6](dev/SoT/deep-research/plan-audit/STATE.md)

**3. Secciones 2 y 5. Se confunden filas, cursos y materias.**

Comprobé que las 1.832 entradas de planes incluyen 243 alternativas y 147 grupos de optativas identificados literalmente como tales. En las 196 filas de `kb/A1/` hay 179 filas por materia y 17 descripciones de catálogo.

Una sola fila de Florida contiene cinco cursos de Fisiología. Harvard registra búsquedas sin resultados. Johns Hopkins repite cursos bajo distintas materias.

Convertir cada fila en ficha genera duplicados y registros ficticios. Conservaría los planes originales, sus requisitos y sus alternativas. Solo desarrollaría fichas individuales de cursos remotos identificados.

[Florida, línea 32](kb/A1/uf.md#courses-on-the-base-list) · [Harvard, líneas 51–68](kb/A1/harvard.md#courses-on-the-base-list) · [Johns Hopkins, líneas 62–71](kb/A1/jhu.md#courses-on-the-base-list)

**4. Secciones 2 y 4. Las ocho fichas llamadas completas tienen información esencial pendiente.**

- Florida GMS 6474 aporta temas semanales.
- Florida GMS 6440 aporta objetivos.
- Los otros seis aportan descripciones, sin programa detallado leído.
- Solo cuatro fichas contienen bibliografía.
- Johns Hopkins carece de confirmación de la modalidad del curso en un período concreto.
- UC San Diego condiciona la transferencia del crédito a la institución receptora.

Las ocho fichas contienen 238 entradas de evidencia, 23 repetidas literalmente al quitar su numeración.

Conservaría las citas y el cotejo obligatorio. Guardaría una sola vez las reglas comunes de inscripción, admisión, exámenes y crédito de cada unidad. Los detalles administrativos secundarios, como devoluciones y vencimientos de tareas de períodos anteriores, pueden permanecer en las fuentes.

[Ocho fichas y limitaciones](dev/SoT/deep-research/physiology-credit/FINDINGS.md) · [Seis fichas excluidas](dev/SoT/deep-research/physiology-open/FINDINGS.md)

**5. Secciones 2 y 7, decisión 2. Una clasificación auditable todavía puede producir inferencias falsas.**

Recomiendo separar los hechos citados de las clasificaciones, con un límite. Las clasificaciones sirven para navegar. No acreditan equivalencias, cumplimiento de requisitos, reconocimiento de créditos o cobertura curricular.

El índice preliminar reúne fisiología humana, vegetal y bacteriana bajo la misma materia. Contar esas asignaciones produciría comparaciones engañosas.

Tampoco corresponde asignar cada línea de cada programa a un tema universal. Para detectar brechas alcanza con comparar los programas seleccionados y citar ambos. Un tema ausente del texto disponible queda como **no documentado**.

[Índice preliminar, líneas 1264–1299](dev/SoT/deep-research/programs/subjects.md#physiology-19-universities-34-rows)

**6. Secciones 2 y 6. La bibliografía introduce una dependencia circular.**

El plan obtiene el temario de los programas y también de los índices de los libros. Después elige cinco libros por frecuencia de aparición en una materia. Pediste cinco libros clave **por curso**, investigados después de conocer su programa.

Conservaría la bibliografía publicada en cada programa. La selección de cinco libros y su incorporación a Zotero quedan para la etapa posterior.

**7. Secciones 2, 6 y 7. Nueve clases de ficha y tres vistas automáticas adelantan trabajo innecesario.**

Las carreras, planes, materias, cursos, programas, temas, libros, vías y fuentes son conceptos útiles. Ninguna consulta exige nueve estructuras independientes desde el comienzo.

El libro HTML NGR puede ser la primera interfaz de consulta. El mapa interactivo y la preparación específica para oracle pueden aprovechar los mismos datos cuando estén disponibles. Evitaría desarrollar simultáneamente tres generadores o un descargador por universidad antes de demostrar su necesidad.

## Versión mínima recomendada

- **Carreras y materias.** Índice navegable con los planes existentes, incluyendo Computer Science. Agrupación provisional hasta que puedas revisarla.
- **Cursos a distancia.** Una ficha por curso con universidad, unidad, nivel, modalidad, créditos y su destino, requisitos, duración, horas, inscripción, fechas, arancel disponible, programa y bibliografía. Cada dato conserva su fuente.
- **Programas.** Uno por curso, con sus temas publicados. Los programas presenciales sirven como referencias identificadas. El navegador autorizado permite recuperar programas públicos dinámicos.
- **Primera entrega.** Una página de Fisiología en el libro HTML, con las ocho fichas existentes resumidas, sus opciones de inscripción, las condiciones del crédito y los programas disponibles. Mostrar explícitamente qué comparaciones siguen pendientes. No hace falta investigación nueva para preparar esta entrega.
- **Después.** Completar los programas faltantes de los cursos prioritarios, comparar cuando exista un programa aportado por vos y ampliar el mapa materia por materia. Conservar todo lo recopilado.

La interpretación más estrecha que adopté admite como opciones únicamente cursos universitarios a distancia con crédito y destino académico documentado. Coursera queda excluido. La ausencia de requisitos publicados no demuestra elegibilidad, y una certificación condicionada no garantiza reconocimiento posterior.

Auditoría cerrada y validada. `PLAN.md` permanece intacto.