Lote `cs-oregon-ecampus-lot-1` cerrado. El `STATE.md` está en DONE y validado. Los candidatos están escritos, sin tocar el libro ni Git.

**Resultado principal**
- Ecampus lista 71 cursos `CS`, todos `Online`, en W27 y Sp27 (invierno y primavera de 2027). Los 71 están en `courses.md`.
- 43 de los 71 imprimen restricción de carrera en todas sus secciones, incluidos los ocho con ficha.
- Solo CS 101, CS 175 y CS 201 no imprimen restricción de carrera, facultad, nivel ni año. Tampoco una sección de CS 401 y una de CS 499.
- La lista manda a los postulantes sin título a la FAQ de EECS. Esa FAQ dice que se puede aplicar "as a Non-Degree student" y remite a otra página, que quedó sin leer (ver Pendiente).

**Fichas: CS 161, 225, 261, 271, 325, 340, 361 y 374**
- Ninguna palabra de la regla quedó sin curso.
- En los ocho están la descripción, los requisitos previos (catálogo 2026-2027 y los exigidos en W27 y Sp27), los exámenes y la frase de acceso al programa. Todos menos CS 161 llevan además la nota de secciones de W27.
- El programa completo de los ocho está solo en Canvas, para inscriptos.

**Libros (solo W27)**
- CS 225: dos títulos optativos, Rosen (en dos formatos) y Epp.
- CS 325: dos optativos, Erickson (con enlace gratuito) y Cormen.
- CS 361: uno obligatorio y gratuito, Letaw.
- CS 161, 261, 271 y 374: ninguno; remiten a Canvas, sin costo.
- CS 340: "No Course Materials Required".

**Comprobación:** las 77 citas se hallaron en la copia de su página. Las 19 claves (`OSU2026i` a `OSU2026aa`) tienen una sola entrada. No hay tablas ni bullets anidados.

**Para integrar**
- `checks/sources.R` quita los `<script>`, y la librería lleva los libros ahí. Las 12 citas de `bibliography.md` saldrán como faltantes aunque estén en la página.
- Conviene agregar `--sandbox` al `pandoc` de `route.rules.md`, porque sin esa opción pide los iframes de cada página. Mis dos primeras conversiones hicieron así hasta 14 pedidos no previstos a `www.googletagmanager.com`, sin datos del owner. Rehíce las copias con `--sandbox`.

**Pendiente**
- Falta leer `https://engineering.oregonstate.edu/EECS/MyEECS/non-degree-students`, la página que más importa para esta vía. Vi el enlace con la tercera tanda ya gastada; alcanza con un pedido.
- De los ocho cursos faltan el programa, las horas y la carga, y los libros de Sp27. En CS 161, 261, 271 y 374 faltan también los títulos de los materiales de W27.
- Las páginas leídas no imprimen el nivel (grado o posgrado) de los 71 cursos.
- CS 464: la sección de W27 figura `Cancelled`, así que el bullet lleva solo Sp27.

**Dudas, cerradas con la lectura más estrecha**
- Los períodos van como los imprime la fuente: `W27` y `Sp27`.
- Las secciones `Closed` cuentan como oferta. CS 403 y CS 469 solo tienen secciones así.
- `routes.open.md` trae las restricciones de carrera solo de los ocho cursos con ficha, más el límite de nivel de CS 161. No incluye las de facultad ni las de campus.
- El `+` inicial en el título de CS 426, 463 y 463H va como está impreso.
- En CS 340 el registro de la librería tiene id `none0`; la frase puede ser un texto por defecto.
- La FAQ da la carga del título postbaccalaureate (3 o 4 cursos, 40 a 80 horas semanales). La dejé fuera porque habla de ese título.
- No corrí la auditoría de entrega de `writing`: los candidatos son citas y datos de catálogo, no prosa.

**Otras materias de computación en la lista de Ecampus:** AI, DS, BIS, BANA, BDS y ECE; también MTH y ST.

**Consumo:** 48 llamadas a herramientas de 70. Fueron 20 pedidos en tres tandas, todos con respuesta 200. Ningún host rechazó.

**Archivos**
- En `/Users/averrik/Cloud/github/var/pipe2027/dev/SoT/deep-research/oregon.ecampus.cs.1/`: `courses.md`, `syllabus.md`, `bibliography.md`, `routes.open.md`, `references.add.bib`, `PENDING.md`, `urls.tsv` y `STATE.md`.
- Las copias están en `/Users/averrik/Cloud/github/var/pipe2027/evidence/oregon.ecampus/`: `raw/`, `text/` e `index.tsv`.
