# Auditoría del plan a escala

**Dictamen. El plan necesita correcciones antes de ejecutarse.** El riesgo principal es producir cientos de referencias a cursos sin poder determinar cuáles se pueden cursar, cómo inscribirse y qué contenidos aportan. El presupuesto de 100 millones de tokens tampoco tiene respaldo suficiente.

Audité la versión de [PLAN.md](dev/SoT/deep-research/PLAN.md) del 25 de diciembre contra las instrucciones del [estado del coordinador](dev/SoT/deep-research/STATE.md), las 25 fichas, los capítulos actuales, las copias de Fisiología y los materiales de `main`. En adelante, `STATE.md` designa el estado del coordinador.

## Hallazgos, de mayor a menor gravedad

### 1. Secciones 1, 2 y 4. El plan confunde cursos identificados con opciones disponibles

El paso 1 imprime los cursos de las fichas y el paso 5 cuenta universidades por materia. Las entradas contienen restricciones que invalidan esa operación.

- Harvard incluye BIOS E-207, exclusivamente presencial. `kb/A1/harvard.md:59`.
- Columbia desconoce cuáles de sus cursos de ingeniería se dictan a distancia cada período. `kb/A1/columbia.md:30–41`.
- Illinois incluye secciones cerradas a estudiantes externos. `kb/A1/uiuc.md:38,47–52`.
- UOC desconoce qué asignaturas del grado admite cursar individualmente. `kb/A1/uoc.md:28–43,51–54`.
- Washington exige para utilizar ciertos créditos una condición de admisión cuya disponibilidad para estudiantes internacionales resulta contradictoria. `kb/A1/uw.md:23–27`.

El owner exige crédito universitario con destino académico y prohíbe Coursera. También prohíbe inferir condiciones de acceso. `STATE.md:7,10,14`.

**Texto sustitutivo**

> Cada curso conserva la vía de acceso, la modalidad documentada, el crédito y su destino académico, con sus condiciones. Separar las opciones confirmadas de los candidatos cuya disponibilidad o aplicación del crédito sigue pendiente. Identificar los cursos que requieren admisión a una carrera. Excluir de la oferta los cursos exclusivamente presenciales, sin crédito y de Coursera. Contar por separado las opciones confirmadas y los candidatos.

### 2. Paso 1. La primera unidad prometida no puede completarse con sus entradas actuales

Encontré diez filas de Bioquímica. Varias carecen del enlace necesario para acreditar el curso individual.

- UCLA enumera CHEM XL 153A, pero su bibliografía solo identifica individualmente un curso de Histología. `kb/A1/ucla.md:30,43–50`.
- Berkeley enumera MCELLBI X115A y aporta como registro individual el de Anatomía. `kb/A1/berkeley.md:30,46–54`.
- Penn enumera PHYL 2200 y enlaza el registro de PHYL 1200. `kb/A1/penn.md:27–28,32–40`.
- Florida indica que los créditos de BCH 4024 quedaron sin leer. `kb/A1/uf.md:29`.
- UOC identifica Bioquímica sin código y sin confirmar su disponibilidad individual. `kb/A1/uoc.md:33,51–54`.

El paso 1 manda los cursos sin fuente identificable a pendientes. El paso 2 recibe únicamente los cursos que entraron al libro. Los pendientes desaparecen del trabajo posterior. `PLAN.md:86–91,99`.

**Texto sustitutivo**

> La primera unidad recorre las diez filas de Bioquímica. Publica únicamente los datos respaldados por las fuentes identificables y conserva los demás cursos como pendientes de verificación. El paso 2 recibe tanto los cursos publicados como esos pendientes. La comprobación de cobertura incluye cursos sin código y cursos mencionados fuera de las tablas.

La última condición importa porque Columbia enumera cuatro cursos de Nursing en un párrafo. `kb/A1/columbia.md:43`.

### 3. Secciones 2 y 4. `Requirement` puede atribuir obligaciones inexistentes

`kb/A1/core.md:20` combina materias exigidas y alternativas obligatorias. Su fila de Bioquímica incluye Stanford. El propio libro coloca BIO 83 entre las alternativas, junto a BIO 82. `_chapters/bio.engineering.md:161–171`.

Además, `core.md:26` menciona la Universidad de Mendoza, cuya fuente no figura en `core.md:54–68`. Los planes de referencia tampoco coinciden exactamente con los del capítulo de carreras.

**Texto sustitutivo**

> `Requirement` distingue materia obligatoria, alternativa y optativa según el plan citado. La tabla de `core.md` sirve para localizar los planes que corresponde consultar. Solo se atribuye obligatoriedad cuando el requisito concreto la acredita. Los planes sin fuente identificable quedan pendientes.

### 4. Secciones 2 y 4. Falta una parte sustancial de Computer Science

El owner pidió construir los ejes a partir de ambas familias de carreras. `STATE.md:8,12`.

Los 16 capítulos proceden de la lista biomédica preliminar. Quedan sin destino materias de programación, algoritmos, estructuras de datos, sistemas, bases de datos, matemática y física que ya aparecen en `_chapters/cs.programs.md:11–14,79–84,108–119,292–304`.

El paso 3 tampoco tiene dónde colocar varios programas de referencia de CS. Por ejemplo, `087dec8:Stanford/computer-science/syllabi/CS111_operating-systems-principles.md:1–11`.

**Texto sustitutivo**

> Los 16 capítulos son la primera cobertura de la lista biomédica. Antes de cerrar D3, identificar en los capítulos de carreras las materias de ambas familias que quedan sin eje. Presentar una agrupación compacta que preserve la distinción entre materia, curso y título universitario. No cargar el programa local de UNCUYO.

La cifra de veinte capítulos es orientativa. No justifica excluir disciplinas enteras.

### 5. Pasos 1 y 2. La comprobación de citas reproduce el problema de Fisiología

El plan propone comprobar mecánicamente que cada cita textual aparece en su copia. Eso permite detectar transcripciones incorrectas, pero deja pasar atribuciones falsas.

Comprobé dos casos concretos.

- `kb/A1/jhu.md:25` afirma que los cursos EP tienen tres créditos. La cita asociada informa un arancel.
- `_chapters/physio.enrollment.md:45` conserva «may pursue this program». La copia `evidence/physiology-credit.zip`, miembro `jhu-ep-admission.txt:77–79`, sitúa esa frase en un párrafo sobre el programa residencial de inteligencia artificial.

También hay un conflicto de ejecución. El paso 1 prohíbe descargas y D6 exige cotejar citas contra copias que ya fueron eliminadas para A1. `STATE.md:63`.

**Texto sustitutivo**

> Cada afirmación se verifica contra el pasaje que acredita el curso, la unidad, el período y las condiciones indicadas. La comparación textual complementa esa lectura. En el paso 1 se distingue lo trasladado de A1 de lo vuelto a comprobar en una fuente primaria. El paso 2 verifica únicamente los pasajes que utiliza el libro y resuelve los pendientes de la unidad.

### 6. Paso 2. La lista de 27 unidades deja cursos sin investigar

Conté 60 filas de vías en las 25 fichas. Las 27 del plan proceden de las dos primeras secciones de `options.md`, que constituyen una selección.

Quedan fuera del orden de trabajo USC, Case Western Reserve y Maryland, cuyas fichas contienen cursos concretos. También UT Arlington y UF EDGE. `kb/A1/usc.md:24–32`, `case.md:24–35`, `umd.md:23–34`, `utexas.md:51–54`, `uf.md:12,33`.

Además, una ficha no equivale necesariamente a una universidad. `utexas.md:3,9–13` reúne tres instituciones.

**Texto sustitutivo**

> Las 27 vías son la primera prioridad. Al terminar el paso 1, reconciliar cada curso y pendiente con su institución y vía. Identificar las vías adicionales que requieren admisión, las omitidas por el resumen y las que carecen de cursos pertinentes. Ningún curso queda sin destino de investigación o motivo explícito de exclusión.

### 7. Sección 2. `Routes` vuelve a imprimir material de investigación excesivo

La regla de generar un bullet por fila de `Evidence` produciría **218 bullets**, cada uno con hecho, transcripción y cita.

Incluye información como el porcentaje de profesores afiliados de Harvard y la empresa que presta servicios a Case Western Reserve. `kb/A1/harvard.md:33`, `case.md:21`.

A la vez, deja fuera restricciones decisivas alojadas en `Limits`, como la negativa de Harvard SEAS a reconocer créditos de Extension. `kb/A1/harvard.md:86`.

**Texto sustitutivo**

> `Routes` resume por vía las condiciones que determinan si se puede estudiar y utilizar el crédito. Incluye admisión, residencia, idioma, inscripción, exámenes, presencialidad, límites y reconocimiento. Consulta también `Limits` y las condiciones particulares de cada curso. Conserva las transcripciones extensas en la evidencia. Cada afirmación publicada lleva su cita.

### 8. Pasos 2 y 5. Faltan entregables para elegir e inscribirse

El paso 2 pide períodos, duración y requisitos, pero su definición de terminado se concentra en citas y archivos zip. Puede aprobarse sin fechas de inscripción, enlace de registro, condiciones para cursar desde el exterior o carga horaria útil.

Ya existen datos aprovechables. Queen's informa entre 114 y 126 horas de aprendizaje por curso. Edimburgo describe 100 horas de trabajo para un curso de diez créditos. `kb/A1/queens.md:21`, `edinburgh.md:22`.

La copia `evidence/physiology-credit.zip`, miembro `ucla-physci-xl3.txt:109–245`, contiene 16 reuniones de tres horas. Permite calcular **48 horas programadas de clase y laboratorio**, diferenciadas del trabajo independiente.

**Texto sustitutivo**

> Por curso, verificar modalidad, período y sección, fechas de inscripción, enlace oficial, elegibilidad desde el exterior, requisitos, exámenes y laboratorios, créditos y destino, duración, horas de clase y carga total cuando estén documentadas. Distinguir cada clase de horas y cualquier cálculo efectuado. Separar la oferta vigente de los programas históricos. Al cerrar la unidad, informar qué cursos permiten tomar una decisión de inscripción y cuáles conservan una condición pendiente.

El paso 5 debe contar esas opciones y los programas disponibles. También debe recuperar el objetivo original de identificar qué universidad cubre más materias aprovechables durante la carrera de CS. `STATE.md:7`.

### 9. Pasos 2 y 3. El inventario sobrestima la cobertura de programas

En `087dec8` comprobé **54 archivos de referencia**, distribuidos en 24 de MIT, 12 de Stanford y 18 de UNER.

Su contenido es heterogéneo.

- Stanford identifica doce páginas públicas, varias parciales. `087dec8:Stanford/INDEX.md:165–179,240–244`.
- MIT incluye una portada de curso sin página de programa. `087dec8:MIT/INDEX.md:149`.
- UNER conserva material de archivo de 2016–2019. `087dec8:UNER/INDEX.md:90,145`.

En Florida, GMS 6440 aporta objetivos y fechas de tareas. GMS 6474 aporta temas semanales. `_chapters/physio.syllabus.md:29–57`. La expresión «programa completo» oculta esa diferencia para la consulta del owner.

**Texto sustitutivo**

> Clasificar cada fuente según el contenido efectivamente disponible. Distinguir descripción de catálogo, objetivos, programa con temas, calendario y bibliografía. Registrar el período correspondiente. Incorporar como referencias únicamente los materiales pertinentes a los ejes del libro, identificando su carácter histórico, presencial o abierto cuando la fuente lo permita.

Corregir también la ubicación de la regla de trabajo independiente de Harvard. Está en `physiology-credit.zip`, miembro `harvard-hes-faq.txt:21`. El archivo `physiology-syllabus.zip` contiene las tres lecturas de Harvard y la librería de Oregon State.

### 10. Paso 4 y D7. Sumar créditos por prefijo produce comparaciones engañosas

El prefijo identifica una unidad académica en algunos catálogos. No establece uniformemente el contenido ni la obligación curricular.

- Johns Hopkins ofrece secuencias alternativas de diseño por ocho créditos. Sumarlas todas multiplicaría el requisito. `_chapters/bio.engineering.md:59–67`.
- El capítulo de Biotecnología repite AS.410.605 y AS.410.606 dentro de requisitos de distintas orientaciones. `_chapters/bio.technology.md:31–44`.
- UOC presenta materias sin código. `_chapters/bio.engineering.md:274–304`.
- UBA expresa la carga en horas. `_chapters/bio.related.md:460–474`.

Los archivos originales del commit `1c4ce1f` conservan información que permite recuperar parte de la agrupación. Por ejemplo, `programs/wf_78ba4fc8-dbe.json`, `.degrees[0].plans[1].courses[1,2,5,6]`, distingue los requisitos generales de los de una orientación opcional.

**Texto sustitutivo**

> Recuperar primero los encabezados, condiciones y alternativas de cada plan utilizado. Aprovechar los campos originales `area` y `requirement` como localizadores y comprobar el grupo en la fuente. Conservar las unidades originales. Comparar los mínimos publicados para áreas identificables y excluir del cálculo las alternativas no resueltas. Mostrar las materias que sustentan cada comparación.

Retiraría D7 en su formulación actual. La comparación de carreras sí fue solicitada. El método por prefijos es una propuesta del agente.

### 11. Secciones 4 y 6. El presupuesto no está calibrado

La aritmética de 27 unidades de dos a tres millones da 54–81 millones. Sumados los demás pasos, el intervalo resulta **77–111 millones de tokens procesados**.

El problema está en la unidad presupuestada.

Harvard enumera 23 códigos en `kb/A1/harvard.md:51–68`. Descontando BIOS E-207 quedan 22 candidatos. Dividirlos en dos sesiones todavía deja once por sesión, por encima del umbral que motivó la división.

Las mediciones registradas son:

- Ocho cursos de Fisiología consumieron 39,86 millones de tokens de entrada en 144 llamadas. El 98,84 % correspondió a lecturas de caché. `dev/SoT/deep-research/plan-audit/STATE.md:30,36`.
- La edición de una sola sección consumió 11,97 millones. `STATE.md:98`.
- El volcado de carreras por guion consumió 13,4 millones. `STATE.md:102`.

Los 10 millones del paso 1 son una hipótesis. Los 2–3 millones por vía del paso 2 carecen de medición comparable. Los pasos 3 y 4 tampoco definen su primera unidad.

**Texto sustitutivo**

> Presupuestar y medir por separado la extracción mecánica, la investigación y la verificación. Compartir las fuentes de cada universidad. Dividir el trabajo en tantos lotes como hagan falta para mantener pequeño el contexto. Medir el primer lote de cada paso antes de proyectar el resto. Informar llamadas, tokens de entrada, lecturas de caché, cursos investigados y programas recuperados. El costo total se recalcula con esas mediciones.

Eliminaría la extrapolación de mil millones. Los consumos acumulados no permiten inferir directamente el costo monetario ni la duración de una investigación distinta.

### 12. Secciones 3 y 5. D6 contradice el procedimiento editorial vigente

D6 propone integrar borradores y aplicar `writing` cuando el owner lo solicite. El skill exige contrato y espécimen antes de escribir prosa, verificación de la fuente y auditoría antes de integrar. Permite renderizar trabajo en curso claramente identificado para una comprobación visual. `.agents/skills/writing/SKILL.md:40–62,275–290,313–326`.

El candidato de Credit sigue sin aceptación. `STATE.md:98`. El owner pidió prosa profesional y auditoría de alucinaciones. `STATE.md:9–10`.

**Texto sustitutivo**

> Separar la recopilación estructurada de la redacción editorial. La recopilación puede avanzar sin presentar como terminada la prosa del libro. Para una revisión visual, preparar un borrador identificado como tal. Aplicar el contrato editorial vigente antes de integrar textos, salvo que el owner autorice expresamente otra modalidad para este producto.

No interpretaría «me falta el 90 %» como una dispensa de los controles de contenido.

### 13. Sección «Después». Tres objetivos centrales quedaron sin procedimiento

Los cinco libros por curso, BioPlan y las consultas de oracle aparecen como una enumeración sin entradas, salida ni criterio de terminación. El owner describió consultas concretas. `STATE.md:8,13`.

**Texto sustitutivo**

> Una vez obtenido el programa de un curso, distinguir su bibliografía publicada de la investigación de cinco libros clave para ese curso. Documentar el fundamento de cada selección, verificar la edición e incorporar las referencias aceptadas a BioPlan mediante `zot`.
>
> Comprobar que el libro permite localizar opciones a distancia por materia, acceder a su inscripción y consultar sus programas. Cuando el owner aporte un programa propio, comparar los temas documentados en ambos textos con sus citas. Una ausencia documental queda limitada al texto examinado.
>
> Preparar la consulta con oracle sobre el material del libro e identificar su ejecutor antes de la primera corrida.

El libro HTML puede servir como primera interfaz mediante enlaces entre materia, curso, vía, programa y bibliografía. No hace falta construir otra aplicación para comprobar esas consultas.

### 14. Secciones 5 y 7. El handoff depende de archivos locales que otro agente podría no recibir

El checkout está en `dev`, sobre `006ecd9`. El plan nuevo, el estado y los capítulos de carreras contienen cambios sin commit. El master de `006ecd9` únicamente incluye Fisiología y Referencias. Las copias de `evidence/` están ignoradas por Git. `.gitignore:7–8`.

Además, `STATE.md:113` propone repetir la auditoría si falta `FINDINGS.md`. La delegación establece que el hijo entrega el dictamen por mensaje y el coordinador lo copia. `STATE.md:20`. Una misión terminada no puede relanzarse por faltar esa copia. `.agents/skills/continuity/references/coordination.md:36–44`.

**Texto sustitutivo**

> Antes del relevo, comprobar que el agente recibe el checkout que contiene el plan auditado, los capítulos de carreras y las copias de evidencia necesarias. El coordinador registra el dictamen de la delegación terminada. Si falta su copia, recupera el resultado de la ejecución original. No repite una misión cerrada. El mensaje de arranque conserva las decisiones pendientes y requiere una orden explícita de ejecución.

## Decisiones D1 a D7

- **D1.** La lectura pública con JavaScript ya está autorizada. Mantener separado el caso de los hosts que rechazaron el acceso. Sin nueva autorización, utilizar únicamente las fuentes accesibles. `STATE.md:15,67–68`.
- **D2.** Requiere decisión del owner. Centralizar reglas comunes es razonable. Disolver Credit y Enrollment exige preservar todos los datos particulares y sus condiciones.
- **D3.** Requiere decisión del owner después de incorporar las materias omitidas de ambas familias. La lista actual es incompleta.
- **D4.** La autorización disponible alcanza a Fisiología. Ampliar el almacenamiento a todas las unidades requiere su decisión. El diseño del índice y la comprobación de integridad corresponden al ejecutor. `STATE.md:21`.
- **D5.** Preparar la lista de programas restringidos puede formar parte del trabajo. Enviar solicitudes requiere autorización independiente.
- **D6.** Necesita una excepción explícita si se pretende integrar prosa antes de cumplir el procedimiento editorial. La preferencia por entregas únicamente en inglés ya está resuelta.
- **D7.** Sustituir el método propuesto antes de pedir una decisión. El owner ya solicitó comparar carreras.

Falta definir cómo tratar los cursos con crédito universitario cuyo destino académico permanece indocumentado. Recomiendo conservarlos como candidatos separados. Los nombres que surgen directamente de la política de `sha` corresponden al ejecutor, conforme a `STATE.md:17`.

## Cambios mínimos para dejar el plan ejecutable

- Corregir las condiciones de inclusión, el tratamiento de pendientes y la distinción entre requisitos y alternativas.
- Mantener el piloto de Bioquímica con sus diez filas y precisar qué dos universidades abarca `Routes`. Declarar el costo esperado antes de comenzar y detenerse tras informar el medido.
- Completar los ejes de Computer Science y conservar las restricciones relevantes de inscripción y reconocimiento.
- Reemplazar el presupuesto por universidad por mediciones de lotes pequeños. Limitar la investigación a los datos que permiten elegir, comparar e inscribirse.
- Dar un procedimiento verificable a los cinco libros por curso, BioPlan y las dos consultas principales de oracle.
- Resolver el modo de integración editorial y comprobar que el agente siguiente recibe la versión correcta del trabajo.

**Alcance del dictamen.** Adopté la interpretación más restrictiva de elegibilidad y reconocimiento académico. La auditoría fue local, sin investigación externa ni ejecución de los pasos del libro. Utilicé las mediciones de consumo registradas, sin reprocesar las transcripciones originales.

El [estado de la auditoría](dev/SoT/deep-research/scale-audit/STATE.md) quedó validado en `DONE`. `PLAN.md` conserva su SHA-256 original. No modifiqué el libro ni realicé operaciones de escritura en Git.