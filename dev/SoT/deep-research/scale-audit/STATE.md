## Objective
Auditar `dev/SoT/deep-research/PLAN.md`, el plan a escala del libro que el coordinador escribió el 2026-12-25, antes de que se ejecute: decir qué le falta frente a lo que el owner pidió, qué pasos no se pueden ejecutar como están escritos, qué es exceso, si el costo estimado es creíble, y qué contradice una regla del owner. No reescribe el plan.

## Rulings
- Owner, 2026-12-25, textual, la orden de esta auditoría: "prepara el plan detalado. audita el plan con codex. deja le plan listo para ejecutar y un handoff por si se terminan los cereditos y debeo implementarlo con otro agente fable". El ejecutor de esta auditoría es Codex, con el modelo y el esfuerzo de su configuración.
- Owner, 2026-12-24, textual, lo que el plan tiene que resolver: "te faltan cientos de materias, decenas de universidades y programas,. tienes un plan?" y, antes, "no puedo opinar. te falta el 90% de las cosas que te pedi".
- Los demás pedidos y reglas del owner, con sus palabras y su fecha, están en los Rulings de `dev/SoT/deep-research/STATE.md`: se leen ahí y no se resumen acá.
- Qué se audita, en este orden:
  1. Faltantes. Cada cosa que el owner pidió (los programas de las carreras para entender qué estudiar antes que dónde; unos 20 capítulos por eje temático; por eje, qué universidades ofrecen los cursos, qué cursos ofrece cada una, cuántas horas, qué programa y qué bibliografía; cursos a distancia con crédito; cinco libros por curso y Zotero; el mapa para elegir, inscribirse y cursar; la base para consultar con oracle): qué paso del plan la entrega, cuál queda sin paso y cuál se posterga sin motivo.
  2. Viabilidad. Para cada paso: si sus entradas existen en el repositorio como el plan las describe (se comprueba leyendo los archivos, no el plan), si un agente nuevo que lee solo el estado y el plan lo puede ejecutar sin adivinar, y dónde dos agentes producirían resultados distintos por una instrucción ambigua.
  3. Exceso. Cada pieza del plan que ninguna frase del owner pide, y lo que repite el exceso de la prueba de Fisiología.
  4. Costo. Si las estimaciones de la sección 6 son creíbles frente a las mediciones que citan el plan y el estado, qué del método hace crecer los tokens, y si hay una forma más barata de llegar a lo mismo.
  5. Contradicciones con una regla del owner.
  6. Decisiones D1 a D7 de la sección 3: si alguna ya está respondida por palabras del owner que el estado cita, si alguna no es del owner sino de la política o del agente, y si falta alguna que el plan resuelve por su cuenta sin decirlo.
- Forma del producto, en el mensaje final y en español: hallazgos ordenados del más grave al menos grave. Cada hallazgo dice la sección del plan, qué dice el plan, por qué es un problema (la frase del owner o el dato observado, con ruta y línea) y qué texto va en su lugar. Después, en pocas viñetas, los cambios mínimos que dejan el plan ejecutable. Viñetas o párrafos, sin tablas con texto en las celdas. Sin elogios y sin relleno.
- Solo lectura: no se edita `PLAN.md` ni ningún otro archivo del repositorio salvo este `STATE.md`. Sin mutaciones de Git. Sin pedidos a servicios externos ni a la red: la auditoría se hace con el repositorio.
- El hijo no pregunta al owner: cierra cada duda con la lectura más estrecha y la deja escrita al final de su mensaje.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"2026-12-25. Dictamen en el mensaje final sobre dev/SoT/deep-research/PLAN.md (SHA-256 5ec480a0122563f8135c8b00f8285d9f1633775978250c6bd8835c345d0770d1). Se contrastaron los pasos, D1 a D7 y el handoff con las instrucciones y las entradas locales. La misión termina con el dictamen, aunque el coordinador todavía no haya copiado el mensaje.","id":"audit-scale-plan"}
- Versión de trabajo en dev sobre 006ecd9. El plan y los capítulos de carreras leídos difieren de lo disponible en ese commit. Fuentes del encargo y del costo en `dev/SoT/deep-research/STATE.md` líneas 7–24, 63–69, 98 y 102, y `dev/SoT/deep-research/plan-audit/STATE.md` líneas 30 y 36. Se usaron las mediciones registradas, sin volver a procesar las transcripciones.
- `_master/A1.qmd` líneas 6–62. En las 25 fichas conté 60 filas de vías, 218 de evidencia y 196 filas en las tablas de cursos, incluidas 17 descripciones. Las diez filas de Bioquímica incluyen cursos sin fuente individual y una materia de grado sin código. Los programas y el libro se cotejaron desde `manifest.json` líneas 3–24 y `_master/book.en.qmd` líneas 5–14. Las dos copias en `evidence/` coinciden por SHA-256 con las registradas por el coordinador.
- En 087dec8 hay 54 archivos de referencia Markdown en los directorios de programas indicados, 24 de MIT, 12 de Stanford y 18 de UNER. Los índices y los textos consultados distinguen programas, páginas parciales y material histórico.

## Effects
- Dictamen independiente. Corregir antes de ejecutar el plan. Separar oferta comprobada, candidatos y referencias, reincorporar los pendientes al paso 2, comprobar el alcance de cada afirmación, conservar las alternativas de los planes y completar los ejes de CS. Faltan pruebas de inscripción, comparación de programas y bibliografía por curso. El costo global no está calibrado por lote. No se ejecutó ningún paso ni se modificó el plan, el libro o Git. El informe se entrega al coordinador como texto.

## Blocker
none

## Next
none

## Status
DONE
