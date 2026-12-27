# Comprobaciones del candidato

- biostat.md, SHA-256 9699be6e0a6c01e2991c9b609143e2859cb612d348e02b38934168743148d0a2. cmp dio igualdad con los tres archivos de _chapters/ en orden Courses, Syllabus y Bibliography, separados por una línea vacía.
- python3 -I -B checks/lot.py . dev/SoT/deep-research/uw.certificates.2 evidence/uw.certificates devolvió {'quotes': 136, 'elements': 21, 'failures': 0}. grep -F encontró las 136 citas sin unir renglones. Las ocho claves UW2026i a UW2026p amplían UW2026a a UW2026h. Se reutiliza UW2026h.
- Pandoc de markdown a plain con --fail-if-warnings --citeproc y las dos bibliografías terminó con código 0 y ninguna clave @UW cruda.
- check_entities.py sobre el candidato corregido salió con código 1 por las 10 señales de registro. No encontró números, nombres ni siglas sin apoyo. Las 10 señales se cotejaron en biostat.provenance.md y se conservan como texto de UW.
- La comprobación de ASCII halló apóstrofos tipográficos, rayas de intervalo o de separación y un espacio duro en 14 líneas de citas literales de biostat.md (11, 13, 28, 57, 69, 70, 97, 101, 115, 155, 157, 173, 175 y 205). Se retienen dentro de las comillas conforme a route.rules.md:99, pues sustituirlos por entidades impediría el cotejo textual. Fuera de las citas el candidato es ASCII.
- El texto es solo inglés según route.rules.md. No hay ecuaciones, anclas, traducción ni comparación bilingüe. Este lote no ensambla ni renderiza el libro. El coordinador comprueba la integración.
- Las fechas de consulta coinciden con las líneas de index.tsv señaladas en biostat.contract.md. La revisión de programas se limita a los textos guardados, sin afirmar cotejo visual del PDF.
