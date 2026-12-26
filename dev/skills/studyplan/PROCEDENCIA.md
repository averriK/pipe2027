# Procedencia del borrador de skill

26 de diciembre de 2026. Acompaña a `SKILL.md`, de esta carpeta. Trae un renglón por cada regla del borrador, con la cita literal que la respalda y el lugar donde está. Nada de esto está en el catálogo de skills ni aprobado.

## Cómo leerlo

- Cada renglón abre con las primeras palabras de la regla, como están en `SKILL.md`.
- Las citas van entre comillas angulares, con las erratas de su fuente, y cada una lleva entre paréntesis el alias de su fuente y el renglón.
- **Respaldo: palabras** quiere decir que la regla nace de palabras del propietario que un ruling conserva. **Respaldo: página** quiere decir que no hay palabras suyas sobre la regla y que la respalda un documento del repositorio o un skill aprobado; esos renglones lo dicen, para que pueda tacharlos. **Respaldo: práctica** quiere decir que la regla describe lo que las dos sesiones hicieron y el estado registra, sin palabras suyas ni documento aprobado.
- Lo que una sesión leyó «sin confirmar» no es respaldo. Donde una regla roza una de esas lecturas, el renglón lo dice.

## Fuentes y alias

Las rutas parten de la raíz de `pipe2027`. Los renglones son los de cada archivo el 26 de diciembre de 2026; los del estado, los de la versión que entró al commit que sigue a `9c45453` en `dev`. El estado se reescribe: si un renglón no coincide, se busca la frase citada.

- `ESTADO` = `dev/SoT/deep-research/STATE.md`. Es una vista que se reescribe y que editan dos sesiones: sus renglones pueden moverse. Sus rulings van del renglón 5 al 48 y cada uno lleva su fecha, que es lo que identifica la cita; los renglones citados son los de la lectura de esa tarde, con 326 en total.
- `REGLAS` = `dev/SoT/deep-research/route.rules.md`, las reglas de los lotes, escritas por la sesión de la rama BIO.
- `PLAN` = `dev/SoT/deep-research/PLAN.md`, el plan que el propietario aprobó el 24 de diciembre (`ESTADO:15`) y que se reescribió el 25.
- `RENDER` = `.claude/skills/ngr/references/render.md`, la referencia de render del skill `ngr`, como la trajo el catálogo ese día.
- `GLOBAL` = `~/.claude/CLAUDE.md`, las reglas globales del propietario.

## Validación humana

- **Treat every task datum or decision assumed or inferred by the agent as invented.** Respaldo: página. Es el párrafo común de los skills de la casa, que sale de «an input assumed or inferred by the agent is invented and invalid until the user explicitly validates it» (`GLOBAL`, Authority).
- **In this skill the owner validates, per branch: its alias and its title.** Respaldo: palabras. Los dos títulos los dijo él: «"Remote CS Study Plan" deberia ser Computer Science (CS)» (`ESTADO:39`) y «Bioengineering & BioTechnology (BIO)?» (`ESTADO:41`). Los alias `bio` y `cs` son elección de una sesión, sin validar (`ESTADO:313`).
- **the families of careers.** Respaldo: palabras. «64carreras es u n error. la "Carrera" es una seleccion de materias con un eje o objetivo tematico especifico» (`ESTADO:12`).
- **the universities whose plans and catalogues are read.** Respaldo: palabras. «harvard, MIT stanfords, UTexas o Jhopkins o universisdads prestigiosas con opciones de cursos a distancia» (`ESTADO:7`). Las universidades de cada lote de CS las eligió la sesión y el estado lo dice lote por lote.
- **the list of subject chapters.** Respaldo: palabras. «mi si es condicional a validar luego» (`ESTADO:38`).
- **every commit, push and delegation.** Respaldo: palabras. Regla permanente: «commit y push solo con su palabra cada vez» (`ESTADO:19`); el costo antes de cada encargo (`ESTADO:16`).
- **The agent proposes the rest and says so where it writes it.** Respaldo: práctica. El reparto de cada curso y las claves figuran en el estado como «elección de `pipe`, sin validar» (`ESTADO:116`, `136`, `162`).

## El libro

- **One project holds every branch. A branch is one book.** Respaldo: palabras. «pensemos en un libro por TIPO de carrera, CS, BIO. de ese modo podemos ir incrementando la base de datos con otras universidades del mundo» (`ESTADO:30`) y «lo interesante es poder agregar en el futoro otros grupos, adeas de BIO y CS» (`ESTADO:24`). Que las ramas compartan un proyecto y un libro conjunto es lo que el repositorio tiene; ver la contradicción en `PENDIENTE.md`.
- **Programs, what to study.** Respaldo: palabras. «El primer capitulo es el de los programas. […] El proposito de este capitulo es entender que estudiar, antes que donde» (`ESTADO:8`).
- **Routes, how one enters.** Respaldo: palabras. Opción que eligió: «Routes y tres secciones: Las reglas de cada universidad […] van una sola vez en un capítulo Routes. Cada capítulo de materia lleva Courses, Syllabus y Bibliography» (`ESTADO:27`). Las tres secciones `Open`, `Graduate` y `Degrees` son las del volcado (`ESTADO:75`), sin palabras suyas; UF EDGE y Johns Hopkins Bloomberg siguen sin clasificar (`ESTADO:130`).
- **Subjects, one chapter per subject.** Respaldo: palabras. «cada capitulo aborda un eje tematico, que comprende uno o mas cursos muyrelacionados con contenidos comunes» y, por eje, «que universidades ofrecen esos cursos, que cursos ofrece cada una, cuantas horas, que programa tienen esos cursos, y que bibliografia» (`ESTADO:8`).
- **The unit of content is the block.** Respaldo: palabras. «para que futuros resarch agregen curso, programas X, Y, Z en bloques y los renders solo implqien acutalizar lo smasters y sus tabsets (automatizad)S con los nuevos agregados. es el modelo NGR "multi-sitio"» (`ESTADO:35`); al diseño que se le presentó: «armalo» (`ESTADO:36`). La forma del nombre del bloque, el registro en `params.yml` y los dos guiones de `scripts/setup/` son el diseño de la sesión (`ESTADO:109`, `114`); sus nombres no están validados (`ESTADO:112`). Que la migración estaba ordenada es lectura de la sesión de «avanza asi ahora», sin confirmar (`ESTADO:38`).
- **sections and tabs in the order of the registry.** Respaldo: palabras. «ok a lo que propones con el orden» (`ESTADO:38`).
- **optional `part`.** Respaldo: palabras y página. «veo titulos y secciones llamada sigual, parace qu einventaste o rellenaste heading.s […] no respetan el modelo NGR» (`ESTADO:39`); la corrección que se aplicó es la propuesta de la auditoría de Codex (`ESTADO:130`, `132`).

## Reglas de contenido

- **Credit.** Respaldo: palabras. «Coursera esta prohibido. se rquieren cursos concreditos para carreras de grado y posgrado o certificaciones oficoals, que luego permitan aspirar a un titulo» (`ESTADO:14`) y «illinois entra, tiene credito» (`ESTADO:46`). El borrador trae ese caso y no una regla general: que toda sección con crédito entre aunque sus clases vayan por una plataforma de cursos abiertos es lectura de la sesión y espera su palabra.
- **Seriousness.** Respaldo: palabras. «que seria una falla? un curso que sea liviano, no comolos de grado en contenidos. un curso qie tenga cora duracion, un curso que no pertenezca a uan universida presitgiosa», «si existe el mandato de ir a dar examenes viajando, no es un impedimenteo» y «no pimporta si no sabmos los costos» (`ESTADO:7`).
- **A fact is what a page prints.** Respaldo: palabras. «esta prohibido inferirencia. cada curso, cada nota, cada parrafo debe tener una cita» (`ESTADO:10`). «An absence is not printed unless the source itself prints it» es de las reglas de los lotes (`REGLAS:50`), respaldo: página.
- **The link leads to the item.** Respaldo: palabras. «queremos verificarq eue l enlacen me manda a la materia, programa o lista re biliografia que se supone ebe ser» (`ESTADO:40`). La segunda frase, que la copia nombre el código o el título, es un cambio de método que propuso la auditoría de Codex (`ESTADO:145`) y que las reglas ya traen (`REGLAS:33`): respaldo: página.
- **Form.** Respaldo: palabras. «no queremos tablas en donde las celdas tengan texto. preferimos bullets, o parrafos» (`ESTADO:11`); «hay un abuso de bullets. la idea de un bullet es una lista» y «los tabsets tienen titulos largos. debes compactarlos al minomo» (`ESTADO:18`); «los tituos no deben incluir metadata» (`ESTADO:44`); «2. ingles» (`ESTADO:9`).
- **Unfinished subjects.** Respaldo: palabras. «3. si tu trbajo no esta terminado bes terminarlo. ela pregunta es irrelevenate» (`ESTADO:41`) y «Pare ceque alguos capitulos esperaban varias secciones y tienen solo una. eso es mal diseño» (`ESTADO:39`). Que una sola universidad también sea trabajo sin terminar es lectura de la sesión (`ESTADO:150`); el borrador la deja para su palabra.
- **Names.** Respaldo: palabras. «acaso no tienes una politica de namming de sha?» (`ESTADO:17`). El resumen de la política en una frase es de la sesión; ninguna lectura suya de esa política está validada (`ESTADO:17`).

## Abrir una rama

- **1. Obtain from the owner the alias, the title and the families of careers.** Respaldo: palabras. Los mismos renglones de «Validación humana».
- **2. Programs chapter.** Respaldo: palabras. `ESTADO:8`, como arriba, y «el capitulo 2 sera igual al 1 pero en CS» (`ESTADO:8`).
- **3. Subject list.** Respaldo: palabras. «no queremos un capitulo de Biologia ing y otro capitulo de microbiologia» (`ESTADO:8`); «1586 cursos? como es posible? deberian ser 40, 80 a lo mas. tomas coo curso cada titulo diferente?» (`ESTADO:12`); «auditaste con codex el numero dsuficiente de universdades para esataseguro que esos sonlos ejes de materiaes? […] dejate la nota luego si no te olviadsate de nada cuando apreendas d mas universidads» (`ESTADO:38`). Darle la lista con cuántos planes traen cada materia es método de la sesión (`AXES.md`, `ESTADO:78`), y esa clasificación por palabra clave falló en los grupos chicos (`ESTADO:80`).
- **4. Registry.** Respaldo: práctica. Así entraron los diez ejes de CS y después `networks` y `data` (`ESTADO:116`, `147`). Que las claves de capítulo sean únicas entre ramas sale de que todos los bloques comparten `_chapters/`; no hay palabras suyas.
- **5. Master and cover.** Respaldo: página. La forma del libro de documentación y el título de la portada, `title: "# <title> {.unnumbered}"` (`RENDER:164-183`); la validación de alias, master y ruta de salida antes de escribir un manifiesto la pide el skill `ngr` (`.claude/skills/ngr/SKILL.md:30-37`).
- **6. Queue.** Respaldo: página. La cola de vías es `QUEUE.md` (`PLAN:274`, `ESTADO:78`); las vías descartadas llevan su motivo (`PLAN:20`).

## Sumar un lote

- **A lot is the catalogue of one route of one university.** Respaldo: página y práctica. `REGLAS:3`; los lotes de CS toman un catálogo entero (`ESTADO:135`, `152`, `158`), los de BIO hasta ocho cursos de una vía (`ESTADO:79`).
- **1. Probe.** Respaldo: página. «un pedido de sonda a la página de un curso» (`REGLAS:37`).
- **2. Scope.** Respaldo: práctica. `courses.tsv` con una fila por curso: `capítulo<TAB>código` en Johns Hopkins (`ESTADO:194`) y `capítulo<TAB>slug` en UOC (`ESTADO:217`); el reparto por título es de la sesión y está sin validar (`ESTADO:136`). «Un curso que la fuente muestra solo presencial o sin crédito no se publica: va a `PENDING.md`» (`REGLAS:52`).
- **3. Script, when the template is fixed.** Respaldo: palabras y página. «que es la aluciancion overkill que hiciste de fisiologia??? coo es posiblq que te tomo tantos tokens?» (`ESTADO:16`); el método por guion y su medición (`REGLAS:37`, `ESTADO:87`). Que el guion no cite una página que no es la de su curso es práctica: los de CS se detienen (`ESTADO:152`, `158`, `169`) y el de UOC la deja afuera y sigue (`ESTADO:217`). `python3 -I -B` es como el estado registra cada corrida (`ESTADO:135`). `notes.tsv` es práctica (`ESTADO:153`).
- **4. Copies.** Respaldo: palabras y página. Opción que eligió: «Zip en el repo, fuera de Git» (`ESTADO:21`), extendida a cada vía con su «1. ok.» (`ESTADO:31`). La carpeta, el índice y `pandoc --sandbox` (`REGLAS:32`); la URL final (`REGLAS:33`); negrita y cursiva (`REGLAS:34`).
- **5. Candidates.** Respaldo: página. `REGLAS:50` y los renglones que le siguen.
- **6. Check.** Respaldo: página. `checks/lot.py`, pasado al repositorio con su palabra: «si son cosas que vasmoa  reusar en un skill, si, pasalos. si son temporales, no» (`ESTADO:37`). Lo que comprueba (`ESTADO:83`, `124`).
- **7. Join.** Respaldo: página. `scripts/lot/join.py` (`ESTADO:124`); que no une un bloque de `routes` (`ESTADO:174`) y que identifica el curso por sus dos primeras palabras (`ESTADO:218`) son límites observados.
- **8. Registry.** Respaldo: palabras. «si, arma los dos masters y el registro de fuentes» (`ESTADO:313`, dicho a esta sesión). Lo que hace el guion (`ESTADO:94`).
- **9. Render.** Respaldo: página. El skill `ngr` y `RENDER`. Mirar el producto: «mira la barra la teral» (`ESTADO:39`).
- **10. Close.** Respaldo: palabras y página. El zip con su SHA-256 en el estado (`ESTADO:31`); el guion en `scripts/lot/`, por «si son cosas que vasmoa  reusar en un skill, si, pasalos» (`ESTADO:37`), aunque los cinco de CS siguen en la carpeta de su lote (`ESTADO:319`); la nota de los ejes, su pedido (`ESTADO:38`); el costo medido (`PLAN:206`). Decirle qué cursos ya permiten decidir una inscripción está en el `Next` del estado, sin palabras suyas citadas allí.

## Pedidos

- **One attempt per URL. A refusal is never worked around.** Respaldo: página. `REGLAS:24`. Lo rechazado «espera la palabra del owner» (`REGLAS:25`).
- **Plain `curl` with its factory identification.** Respaldo: página. `REGLAS:27`. La pausa más larga después de un pedido que no terminó es práctica (`ESTADO:195`); que el guion registre el pedido y se detenga, también (`ESTADO:194`).
- **A public page built with JavaScript is read with a browser only with the owner's word.** Respaldo: palabras. «4. si, hazlo. estas autorizado. esta es una inestigacionacademica y no viola ninguna patente o licencia» (`ESTADO:15`); que eso no alcanza a los hosts que rechazan la lectura automatizada es lectura de la sesión, sin confirmar (`ESTADO:15`). No usar una clave impresa en una página es decisión de la sesión (`ESTADO:133`).
- **No request carries the owner's name, e-mail or project.** Respaldo: palabras. Regla permanente (`ESTADO:19`).

## Formas

- **Course bullet.** Respaldo: página. `REGLAS:52`. El rótulo `**Candidates**` es de `PLAN:93` y su destino es la decisión D7, abierta (`PLAN:134`). Que los créditos que la página no imprime vayan a `PENDING.md` y no a `Candidates` es práctica del lote de asignaturas libres de UOC (`ESTADO:216`).
- **Syllabus block** y **Bibliography block.** Respaldo: palabras. «push. aplica las formasa», a la muestra que se le mostró (`ESTADO:45`); el texto de la forma, `REGLAS:53-54`. La línea de período cuando un curso tiene datos de más de uno no estaba en la muestra: es elección de la sesión de BIO, sin validar (`ESTADO:45`). La clase `Optional` la sumó esa sesión a pedido de esta, por dos librerías que la imprimen.
- **`composeCourse` of `scripts/lot/block.py` owns these two forms.** Respaldo: página. `REGLAS:53`.
- **Route condition.** Respaldo: página. `REGLAS:55`.
- **Bibliography entry.** Respaldo: página. `REGLAS:56-67`. Un `.bib` por universidad es el diseño de bloques (`ESTADO:109`).
- **Pending line.** Respaldo: página. `REGLAS:68`.

## Qué prueban los cotejos

- **A green `checks/lot.py` and a clean registry prove that each quoted text is in the copy of its page.** Respaldo: práctica. «Solo compara frases entre comillas» (`ESTADO:94`, `106`); los hallazgos de la auditoría de enlaces (`ESTADO:141-145`); «Cada dato se lee en el pasaje que respalda ese curso, esa vía, ese período y esa condición» (`REGLAS:46`).
- **An audit […] is done by an independent agent, read-only, without network, with its cost stated first.** Respaldo: palabras. «ebes ser cuidadoso con el prompt para evitar que el agente queme millones de tokens haciendo OCR de una pagina» (`ESTADO:40`); «audita con codex las jerarquias de tus masters» (`ESTADO:39`); «audita por overkill tu plan con codex» (`ESTADO:16`).

## Costo y ejecutores

- **Say the expected cost, the executor and the model to the owner before every delegation.** Respaldo: palabras. `ESTADO:16`; «opus 5.6 max» (`ESTADO:26`); «Si usás subagentes, nunca Fable» (`ESTADO:29`). Medir el primer lote de cada paso (`ESTADO:23`, `PLAN:206`). Parar si pasa del doble de lo esperado es regla del plan (`PLAN:206`), no palabra suya.
- **A catalogue with a fixed template is done by script from a small context.** Respaldo: práctica. Las dos mediciones (`ESTADO:87`, `93`) y su respuesta a ellas, «1. ok. compacto» (`ESTADO:37`).
- **Nobody audits what it produced.** Respaldo: práctica. Acuerdo entre las dos sesiones (`ESTADO:313`) y «Codex no puede auditar lo que compiló» (`ESTADO:26`), que es frase de la sesión.
- **When two sessions share the checkout.** Respaldo: palabras y práctica. «necesio que te cordines con el para investigar en paralelo» (`ESTADO:30`) y «commit push. coordinado con el otro agente» (`ESTADO:41`); el modo es el acuerdo entre las sesiones (`ESTADO:313`).

## Límites

- **It does not select five key books per course, feed Zotero or run oracle.** Respaldo: palabras. Él los pidió y no están hechos: «sin los programas no podras definir la bibliografica lcave de caad curso (5 libros)» (`ESTADO:13`); la colección BioPlan (`ESTADO:8`); el ejecutor de oracle sigue sin resolver (`ESTADO:28`).
- **It does not watch a branch for changed or new courses.** Respaldo: palabras. «pensemos ademas en un skill que audite periodicamente los cambios en los cursos de la base de atos, y la aparicion de nuevos cursos» (`ESTADO:30`). No está diseñado ni construido.
