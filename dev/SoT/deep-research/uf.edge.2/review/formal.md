# Comprobaciones del lote UF EDGE 2

Identidad SHA-256 de review/candidate.md `97b6297853d1429aef48f97ec4905b5a3d4242f03eb311b28d9fc6745d5899f1`. El texto concatena los siguientes fragmentos de _chapters/ del lote con una línea vacía de separación.

1. transport.courses.UF.md, líneas 1-6
2. transport.syllabus.UF.md, líneas 8-58
3. transport.bibliography.UF.md, líneas 60-67
4. signals.courses.UF.md, líneas 69-73
5. signals.syllabus.UF.md, líneas 75-83

- `python3 -I -B checks/lot.py . dev/SoT/deep-research/uf.edge.2 evidence/uf.edge` devolvió 28 citas, 17 elementos y 0 fallas. Las seis claves tienen una definición cada una. UF2026ab y UF2026ac figuran en bib/UF.bib:190-202. UF2026aj, UF2026ak, UF2026al y UF2026am figuran en references.add.bib:1-27.
- grep -nF y comprobación de renglón por cita en las copias de evidence/uf.edge/text/. Se encontraron 3 en ema6136.txt, 3 en eee6512.txt, 3 en mae.txt y 19 en eml6934.txt, sin ausencias. La revisión por pasaje en provenance.md distingue las coincidencias repetidas.
- Ocho filas de urls.tsv tienen igual URL inicial y final y estado 200 en evidence/uf.edge/index.tsv. Coinciden los SHA-256 de los originales con las filas 2, 3, 7, 9, 14, 23, 25 y 26. Se reutilizaron las copias sin descargas.
- Pandoc 3.15, lectura markdown y salida plain con --citeproc --fail-if-warnings y las bibliografías bib/UF.bib y references.add.bib, terminó en 0. Se leyeron las seis referencias resueltas sin claves crudas ni avisos. No hay referencias cruzadas ni ecuaciones.
- En el recorrido por caracteres se encontró un U+00A0, en la cita de ema6136.txt:17. El requisito de reproducir un tramo literal en route.rules.md:79,99 y el modelo _chapters/instrum.syllabus.UF.md:5 requieren conservar el espacio entre EMA y 4125. El resto de los caracteres del candidato es ASCII.
- check_entities.py terminó en 1 por una marca de registro, Single, justificada en provenance.md. Cero siglas, nombres o cifras sin respaldo.
- El encargo es un candidato en inglés. No hay traducción paralela. La incorporación y el render corresponden al coordinador.
