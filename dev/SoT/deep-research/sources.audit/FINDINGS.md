# Auditoría de `checks/sources.R` — `eb20d80`

**Los registros reproducen el cálculo del guion, pero todavía hay problemas que corregir antes de usarlo periódicamente.** El más grave afecta la prohibición de volver a pedir páginas a sitios que rechazaron la descarga.

## Hallazgos

1. **Grave. Los rechazos se olvidan al reanudar.**  
   `checks/sources.R:47-66` inicializa `Refused` vacío en cada ejecución. El índice conserva los pedidos anteriores, pero el guion no recupera sus rechazos.

   Con `python3 -B` y `csv.DictReader` reconstruí los pendientes inmediatamente después del 403 de Brandeis en `evidence/sources/2026-12-26/index.csv:245`. Al reanudar quedan habilitadas las otras tres páginas. En una corrida nueva quedan habilitadas las cuatro, porque Brandeis tampoco figura en `ledgers/hosts.csv`.

   **Corrección.** Recuperar los rechazos del índice al reanudar y conservarlos entre corridas. Aplicar la misma regla a 403 y 429.

2. **Grave. Las redirecciones pueden eludir la exclusión de sitios.**  
   `checks/sources.R:38-49,58-64` comprueba el dominio inicial y habilita `followlocation = TRUE`. Si el servidor redirige hacia un dominio excluido, el cliente puede pedirlo antes de que el guion examine la respuesta. Además, atribuye un eventual rechazo al dominio inicial.

   `Rscript --vanilla -e` confirmó que `xml2::url_parse()` conserva las mayúsculas. Las variantes en mayúsculas de dos dominios excluidos tampoco pasaron el filtro de igualdad y sufijo. En esta corrida no encontré destinos finales excluidos. La única diferencia entre URL inicial y final fue la barra final de Stanford, en `index.csv:211`.

   **Corrección.** Normalizar los dominios y comprobar cada destino antes de seguir una redirección. Registrar el rechazo del sitio que efectivamente respondió.

3. **Alta. Las tres alertas de Stanford proceden de una captura incompleta.**  
   `checks/sources.R:24-28,71-77,105` clasifica cualquier respuesta HTML 200 como leída. `ledgers/sources.csv:117` registra siete citas y tres frases faltantes para `Stanford2026e`.

   `Rscript --vanilla -e` con `xml2::xml_text()` y una lectura independiente con `lxml` devolvieron `Loading page` como contenido de `<main>`. La captura tampoco contiene `BMDS`. `bib/references.bib:1478-1482` apunta al catálogo general.

   Las tres alertas corresponden a `ledgers/quotes.csv:13,18,415`. Dos repiten la descripción de BMDS 214 y una corresponde a BMDS 224.

   **Corrección.** Clasificar la captura como incompleta y dejar esas comparaciones indeterminadas hasta disponer de la página específica de cada curso. La evidencia actual no permite afirmar que las frases desaparecieron.

4. **Alta. Una clave bibliográfica puede reutilizar una captura de otra URL.**  
   `checks/sources.R:48,69-70` reanuda por `key` y descarta la URL original del índice al construir el registro. Si se corrige una URL conservando su clave, puede atribuir el contenido anterior a la dirección nueva.

   El cruce con `data.table` dio 270 claves habilitadas, 270 indexadas y cero diferencias de URL en esta corrida. El riesgo aparece cuando cambia la bibliografía.

   **Corrección.** Verificar conjuntamente clave y URL antes de reutilizar cualquier captura. Informar las discrepancias antes de comparar.

5. **Alta. El registro pierde la causa de los fallos y no identifica las páginas cambiadas.**  
   `checks/sources.R:53-55,69-74,81-90,112-118` descarta `error`, asigna fecha de comprobación incluso a pedidos omitidos, reemplaza el registro anterior y comunica únicamente el total de huellas diferentes.

   `nl -ba` sobre `index.csv:245-248` mostró un 403 y tres omisiones expresas. `ledgers/sources.csv:10-13` presenta las cuatro como `failed`. El índice tiene 270 filas y solo 267 respuestas HTTP.

   Además, una lectura fallida pierde la huella anterior. Cuando la página vuelve a estar disponible, el cálculo ya no puede determinar si cambió desde la última lectura válida.

   **Corrección.** Conservar la causa, distinguir omisión de intento fallido, preservar la última lectura válida e informar las claves que cambiaron, desaparecieron o quedaron sin comprobar.

6. **Media. Una página se procesa con codificación equivocada.**  
   `checks/sources.R:25` usa el UTF-8 predeterminado de `xml2::read_html()`. `index.csv:52` declara ISO-8859-1 para `UPC2026b`.

   `Rscript --vanilla -e` encontró **98 caracteres de reemplazo** con la lectura actual y cero con ISO-8859-1. La segunda recuperó `Créditos Optativos`, visible en la línea 274 de la copia. `ledgers/sources.csv:245` conserva la huella del texto deteriorado. Esa fuente todavía no tiene frases entre comillas.

   **Corrección.** Respetar la codificación declarada y hacer visible cualquier pérdida durante la decodificación.

7. **Media. Se descargan fuentes que el libro no cita.**  
   `checks/sources.R:35-47,92-107` prepara los pedidos antes de extraer las citas.

   `pandoc --from=markdown --to=json` y el recuento independiente dieron 276 claves citadas frente a 278 entradas bibliográficas. `ASU2026c` y `Berkeley2026a` tienen cero citas en `ledgers/sources.csv:4-5` y respuestas 200 en `index.csv:204,234`.

   **Corrección.** Extraer primero las claves citadas y limitar los pedidos a ese conjunto.

8. **Media. La huella depende de la normalización y de texto ajeno a la cita.**  
   `checks/sources.R:20-28,76-80` elimina todos los espacios, aplica NFKC y calcula la huella del documento completo.

   Con `lxml` y `hashlib` sobre los mismos archivos, conservar un espacio entre palabras cambió las 252 huellas HTML. Omitir únicamente NFKC cambió 54. Cinco coincidencias aparecen exclusivamente dentro de elementos `hidden` en `quotes.csv:272,323,328,329,334`.

   **Corrección.** Identificar la versión del método de comparación y separar cambios del documento de cambios en las frases verificadas. Una modificación del método necesita una nueva base de comparación.

## Lo que comprobé y está bien

- Los SHA-256 del guion, los tres CSV y el ZIP coinciden con los indicados. Los 263 archivos del ZIP coinciden byte por byte con la carpeta de evidencia.
- Recalculé independientemente **las 278 filas de fuentes y las 414 atribuciones de frases**. Coinciden todos los campos y el orden.
- Las 413 frases agrupadas por archivo, línea y texto dan 348 presentes, tres ausentes de la captura y 62 sin comparar. Las 349 filas `TRUE` incluyen las dos fuentes de `_chapters/physio.credit.md:67`.
- Los estados suman 252 `read`, 10 `unread`, ocho `refused` y ocho `failed`. Hay una corrección al informe original. Las diez copias sin leer son **nueve PDF y un JSON**, este último en `index.csv:221`.
- Dos ejecuciones temporales sin red, después de comprobar cero pedidos pendientes, reprodujeron ambos CSV byte por byte. Usar únicamente los fragmentos del commit produjo 345 comparaciones, diez faltantes y quince frases sin cita. La diferencia corresponde a las tres correcciones locales de Physiology.
- La extracción de citas, la asociación con la primera cita posterior de la línea y la exclusión de atributos coinciden con los 35 fragmentos actuales. Las condiciones independientes, los diagnósticos con `message()` y las mutaciones por referencia son compatibles con las reglas revisadas. Los nombres de carpetas concuerdan con la separación de responsabilidades de `reports/README.md:101-131`.

## Límites de la auditoría

- El contador de `checks/sources.R:122` cubre frases entre comillas. No comprueba las 1.921 líneas citadas sin comillas ni detecta notas sin cita como `_chapters/physio.enrollment.md:51,129,143`. Por eso, cero frases sin cita no certifica el cumplimiento de la regla editorial del owner.
- No hice pedidos a universidades. No pude comprobar el contenido servido mediante JavaScript, los cuerpos de las respuestas 202 ni la conducta real ante un 429.
- No modifiqué las capturas para repetir la prueba de alteración manual. Tampoco hay una segunda corrida histórica disponible para medir cambios reales.

Dejé la auditoría cerrada y validada en `dev/SoT/deep-research/sources.audit/STATE.md`, con estado `DONE`. No modifiqué el guion, los registros, el libro ni Git.