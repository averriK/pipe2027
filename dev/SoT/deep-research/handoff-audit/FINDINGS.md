# Relevo del paso 1

El cierre de A falla incluso con una unión correcta. Plan, estados y lotes se citan desde `dev/SoT/deep-research/`.

1. **Arranque.** Los tres capítulos de `PLAN.md:20-24` frente a los cinco de `_master/book.en.qmd:11-15` activan la parada de `PLAN.md:247`. Marcar el inventario como anterior al piloto. Sustituir el permiso de adelantar tareas de `PLAN.md:201-203` por la regla de `STATE.md:28`. Mientras la sesión anterior tenga una delegación en curso, la segunda no ejecuta nada en la misma copia. Comprobar también las delegaciones ajenas a los nueve lotes.

2. **A2, A8 y B1. Cobertura.** `PLAN.md:103-106,214-221` exige fragmento o pendiente para cada curso. `a1.rules.md:45,57` da otro destino a siete cursos, incluidos dos que solo aparecen en descripciones (`kb/A1/jhu.md:82-83`, `a1.jhu/UNASSIGNED.md:1-2`, `STATE.md:126`). Admitir también `UNASSIGNED.md` sin duplicarlos. Registrar aparte descartes expresos como ME 389M (`kb/A1/utexas.md:44`).

3. **A2. Recuento.** `PLAN.md:210` compara unidades distintas. UOC tiene 17 candidatos en 11 bullets, Harvard 21 entradas para 20 códigos (`a1.columbia/STATE.md:14`, `a1.harvard/STATE.md:13`). BIOE 432 figura en Courses por Illinois Online y pendiente por Grainger (`a1.stanford/_chapters/sysbio.courses.md:12-14`, `a1.stanford/PENDING.md:12`). Cotejar por ficha, vía y código o título, registrar cada destino y separar filas, cursos y apariciones. Incluir párrafos, descripciones y piloto.

4. **A2 y B3. Admisión.** `PLAN.md:44` reserva Graduate para vías que exigen título. Para UF EDGE y Bloomberg solo consta el nivel (`kb/A1/uf.md:12`, `kb/A1/jhu.md:12`, `a1.oregon/STATE.md:14`, `a1.jhu/STATE.md:14`). Dejar pendiente esa clasificación. Mantener como borrador los Candidates afectados por D7 (`PLAN.md:89,231`, `a1.rules.md:51`).

5. **B3. Cola.** Las 27 posiciones de `PLAN.md:114,223` agrupan vías. `kb/A1/options.md:24,42` reúne dos de Arizona State y dos de Washington (`asu.md:9-10`, `uw.md:11-12` en esa carpeta). Cruzar las 60 filas de Routes con esas prioridades, conservar las subopciones y especificar el orden o motivo de exclusión de las restantes. Restituir dos criterios omitidos de `STATE.md:7`. Se admite viajar a rendir y el arancel puede faltar.

6. **A3 y A6. Pendientes.** Concatenar las 88 líneas deja todo bajo `# Biochemistry` (`PENDING.md:1-8`). Separar los seis del piloto, los nuevos y las cuatro descripciones diferidas (`PLAN.md:211,214`, `a1.{jhu,columbia,queens,case}/_chapters/physio.syllabus.md:3`). Conservar vía, fuente y motivo aunque cambie el formato. En `a1.utexas/PENDING.md:1-3` hay clave y ninguna vía comprobada (`kb/A1/asu.md:9-18`). Preservar el motivo y las citas de `a1.jhu/UNASSIGNED.md:1-2` aunque otras filas carezcan de cita (`a1.columbia/UNASSIGNED.md:1-3`).

7. **A5 y A8. Render.** `PLAN.md:213-216` prueba el master antes de agregar las claves nuevas. Adelantar la bibliografía o probar solo con el piloto. Comprobar capítulos, navegación, pestañas y destino real del enlace, incluso si termina con éxito (`.claude/skills/ngr/references/render.md:207-217`). Hay un ejemplo de partes en `/Users/averrik/Cloud/github/reports/sha/_master/book.en.qmd:11-28`.

8. **A2. Fuentes.** El control por URL de la fila (`PLAN.md:210`) rechazaría una fuente complementaria. BIOL 5341 cita 71 y 73 por el curso y 72 por la modalidad (`kb/A1/utexas.md:37,51,109-111`, `a1.utexas/_chapters/histopath.courses.md:5`). Comprobar cada dato con su pasaje y clave, incluidas citas múltiples y fuentes de tabla o vía.

9. **B2. Materias.** Entre los 1.663 bullets hay alternativas y cupos sin materia (`_chapters/bio.engineering.md:28-30`, `_chapters/cs.programs.md:50-66`). Incorporar la regla de `STATE.md:8,12` a `PLAN.md:222`. Agrupar por materia común, distinguir optativas genéricas y conservar las dudas para D3. Aclarar dónde entregar la lista.

10. **A3. Pestañas.** El recuento global de `PLAN.md:211` oculta duplicados locales. Verificar una pestaña por institución y fragmento, en especial Harvard, Johns Hopkins y Florida (`_chapters/physio.courses.md:3,35,53`). Agregar los bloques de vía dentro de cada pestaña sin reescribir los cursos anteriores. Aclarar qué prevalece en `a1.rules.md:80` cuando la etiqueta heredada supera dos palabras, como UC San Diego (`_chapters/physio.courses.md:97`, `a1.queens/_chapters/routes.open.md:10`).

11. **A9. Costo.** `PLAN.md:161,217` contempla la falta de registros de los hijos. Indicar también cómo localizar la transcripción propia y, si falta, declarar esa parte sin medir. Los 627.030 tokens de `STATE.md:126` corresponden solo a los nueve lotes.

## Lo que se conserva

- `PLAN.md:185-193`. Reglas locales, continuidad y coordinación, estado, plan, reglas del volcado, política de nombres, muestra del libro, fichas y nueve estados legibles. Están las copias locales de los skills indicados. El catálogo remoto de Claude quedó fuera de la prueba local.
- `PLAN.md:199-209`. Rama `dev`, HEAD `043f3e0`, cambios locales presentes, estado válido y nueve lotes DONE ya registrados (`STATE.md:100-108`). A1 no requiere repetir su `join`.
- `PLAN.md:211-214`, `a1.rules.md:29-45,86`. Los 117 fragmentos son bloques de pestaña. Hay Courses para los 14 callers nuevos y para Physiology. Limitar la unión a los nueve nombres de `PLAN.md:192` porque `a1.pilot` ya se integró (`STATE.md:125`). Las 103 entradas nuevas y las 175 de `bib/references.bib` tienen claves y URL literales únicas. Las 121 claves citadas en fragmentos y listas resuelven. Queda el cotejo de contenido de A2.
- A7 y A8. `index.qmd:7-9` ya describe el borrador y el orden propuesto. Basta comprobarlo tras el render. `manifest.json:15-21` coincide con el alias y destino de `PLAN.md:106,216`.
