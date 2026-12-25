## Objective
Probar en frío el mensaje de arranque del relevo (`dev/SoT/deep-research/PLAN.md`, sección 7.6) y su inventario (sección 1) como la sesión que los recibe, sin conversación ni memoria previas: decir si con eso un agente sabe qué está investigado, en qué ruta quedó, qué no entró al libro y qué falta, o si repetiría investigación ya hecha. No se ejecuta ninguna tarea del relevo. El producto es `dev/SoT/deep-research/prompt-test/FINDINGS.md`.

## Rulings
- Owner, 2026-12-25, textual, al mensaje de arranque anterior: "tu prompt no sirve. auditaste con codex? no tiene contexto. nosabe lo que investigaste loq ue ya guardaste lo que no promocionaste. es altamente risgos que haga todo el research denuevo... no sirve" y "donde estan los paths de todo lo que sabes? de todo loq ue tienes? de loq ue no tienes? de loq ue falta?".
- Owner, regla vigente en el estado del coordinador: una auditoría "con codex" se corre con `codex exec` y el modelo de su configuración.
- Qué se hace, en este orden:
  1. Leer solo el mensaje de arranque (sección 7.6 del plan, el texto citado con `>`). Antes de abrir cualquier otro archivo, escribir en `FINDINGS.md`, bajo "Lo que dice el mensaje solo", qué entendiste: qué está investigado y en qué ruta, qué está compilado y no está en el libro, qué no existe, qué harías primero y qué saldrías a buscar fuera del repositorio. Ese texto no se corrige después.
  2. Leer las secciones 1 y 7 del plan. Por cada afirmación de 1.1 a 1.4, comprobar en el repositorio que la ruta existe y que contiene lo que la sección dice, cantidades incluidas. Los datos del commit `1c4ce1f` y de la rama `main` se comprueban con `git cat-file -e`, `git ls-tree` y lecturas acotadas; ningún archivo de más de 200 KB se lee entero.
  3. Buscar lo que la sección 1 omite o describe mal: recorrer `dev/SoT/deep-research/`, `kb/`, `_book/`, `_chapters/`, `bib/`, `evidence/` y las secciones `Evidence and no-repeat` y `Effects` de `dev/SoT/deep-research/STATE.md`, y listar el material investigado, guardado o descartado que el inventario no nombra.
  4. Para cada tarea de 7.3 A y B, decir qué dato un agente podría creer que falta y salir a investigar cuando ya está en el repositorio, con su ruta; y qué dato falta de verdad sin que el relevo lo diga.
  5. Decir qué frase del mensaje de arranque es falsa, ambigua o empuja a repetir trabajo.
- No se corrige nada, no se une nada, no se renderiza, no se toca el libro, ni Git, ni la red. Solo se escribe dentro de `dev/SoT/deep-research/prompt-test/`. No se leen `dev/SoT/deep-research/handoff-audit/` ni `dev/SoT/deep-research/scale-audit/`.
- Producto: `FINDINGS.md`, en español, breve y sin tablas con texto en las celdas. Primero "Lo que dice el mensaje solo". Después los hallazgos numerados, del más grave al menos grave, cada uno con archivo y línea, qué trabajo se repetiría o qué dato se perdería, y la corrección mínima. Al final, lo que está bien y no se toca. Sin hallazgos de estilo ni de redacción.
- El hijo no pregunta al owner.

## Evidence and no-repeat
NEXT-CLOSED {"evidence":"Los cinco pasos se documentaron en dev/SoT/deep-research/prompt-test/FINDINGS.md:1–35. Se cotejaron la lectura inicial por SHA-256, las rutas y los recuentos con el material local y el histórico. Se leyeron los diez hallazgos y se verificó el archivo final. Se trajo y leyó maintenance para el cierre del hijo.","id":"prompt-cold-test"}
- La lectura en frío anterior, `dev/SoT/deep-research/handoff-audit/`, comprobó si las tareas del relevo se podían ejecutar como estaban escritas. Esa comprobación no se repite.
- La lectura inicial de la cita de `PLAN.md:291–314` quedó fijada en las siete primeras líneas de `FINDINGS.md` (SHA-256 `fe5baa6d25976021757216a036fc2796576c5c03168068f43811f33e99b94a25`). No se vuelve a escribir.
- Cotejado el inventario de `PLAN.md` (SHA-256 `31b0954ab37cb3bfada784ccf626783508f59c7ae523f4ae6aa38f417cd794f9`) con el árbol, los includes del master, los lotes, las copias locales y lecturas acotadas de `1c4ce1f` y `main`. El mensaje prohíbe la web pero deja ocultas las seis fuentes de `PENDING.md:3–8` en `us-life-sciences/FINDINGS.md:332`. El índice de `evidence/physiology-credit.zip` comparte 18 URL literales con las fichas y siete por la base y rutas de `kb/A1/jhu.md:111–123`. La copia de la UOC en ese ZIP conserva diez materias básicas y 19 optativas ausentes de `_chapters/bio.engineering.md:274–304`.

## Effects
- `dev/SoT/deep-research/prompt-test/FINDINGS.md` (SHA-256 `bb7c85e0977f627818e36e0164b798863804adc1e5296a7ed0520bdbe8ffac91`) conserva la lectura inicial y diez hallazgos con sus rutas y correcciones mínimas. Sin ejecución del relevo ni cambios en el plan, el libro o Git. La carpeta queda para el join del coordinador.

## Blocker
none

## Next
none

## Status
DONE
