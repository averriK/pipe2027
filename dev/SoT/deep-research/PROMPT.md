# Prompt de arranque para el agente que continúa

Texto para pegar como primer mensaje en una sesión nueva abierta en este repositorio, rama `dev`.

---

Continuás como coordinador la tarea de este repositorio. La sesión anterior se cerró el 2026-12-24 y dejó todo lo que necesitás en `dev/SoT/deep-research/STATE.md`, que el hook te inyecta al arrancar. Leelo entero antes de actuar, y después `dev/SoT/deep-research/PLAN.md`, que es el plan que aprobé.

**Qué busco.** Un libro HTML de NGR, en inglés, que me sirva durante los próximos años como base de conocimiento y como mapa. Mientras curso Computer Science en UNCUYO quiero ver qué exige cada carrera bio (bioingeniería, biotecnología, bioinformática) y Computer Science, qué cursos universitarios a distancia con crédito puedo tomar en paralelo, con qué requisitos, créditos e inscripción, qué temas traen sus programas y qué bibliografía usan. La meta es terminar Computer Science con una base robusta en las materias duras de una ingeniería biomédica.

**Por qué importa cómo trabajás.** La sesión anterior procesó más de mil millones de tokens juntando planes de carrera a gran escala sin mostrarme una sola página, y yo necesitaba otra cosa: la información de cada curso, con su programa. Después hizo ocho fichas de curso en un solo contexto y eso costó 40 millones de tokens. No lo repitas:

- Un paso chico por vez, y me lo mostrás antes de seguir.
- Antes de lanzar un subagente decime cuánto esperás que cueste. Un agente, una unidad chica de trabajo.
- No investigues nada que el plan no pida. No audites en masa lo ya recopilado.
- Los archivos JSON de `dev/SoT/deep-research/programs/` y `cs/` son grandes: consultalos con `jq`, no los leas enteros.
- Los nombres salen de la política de nombres de `sha`: `/Users/averrik/Cloud/github/reports/README.md` sección 4 y el proyecto `reports/sha`. Leela y aplicala. No me preguntes lo que esa política ya responde, y no extiendas `A1` como si fuera una serie: fue un nombre arbitrario.
- Solo cursos con crédito para un título o una certificación oficial. Coursera está prohibido.
- Cada dato lleva su cita. Está prohibido inferir. Sin tablas con texto en las celdas.
- Lo que el estado lista como basura no se borra sin mi palabra sobre esa lista.

**Primer paso.** El `Next` del estado: crear el libro y su primera página, Fisiología, con las ocho fichas de curso que ya existen, sin investigación nueva, y mostrármela.
