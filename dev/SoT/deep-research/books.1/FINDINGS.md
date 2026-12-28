# Obras de las bibliografías

Los 144 renglones de las 23 bibliografías `_chapters/<clave>.bibliography.md` están en `works.tsv`, una fila por renglón, con los campos copiados del texto del renglón. Dos renglones son la misma obra si imprimen el mismo ISBN, o el mismo título y el mismo primer autor; el título se compara por sus palabras, en minúsculas, y el primer autor por su apellido. Una obra cuenta una vez en cada materia donde aparece, y las obras se cuentan entre los renglones de clase `book`.

## Recuento

| Materia | Renglones | Obras | No son un libro |
|:--|--:|--:|--:|
| programming | 4 | 4 | 0 |
| discrete | 3 | 2 | 0 |
| algorithms | 3 | 2 | 1 |
| theory | 3 | 3 | 0 |
| networks | 1 | 1 | 0 |
| databases | 3 | 3 | 0 |
| software | 1 | 1 | 0 |
| security | 6 | 6 | 0 |
| data | 3 | 3 | 0 |
| ai | 5 | 5 | 0 |
| biology | 8 | 7 | 1 |
| biochem | 5 | 4 | 0 |
| genetics | 6 | 5 | 0 |
| orgchem | 10 | 7 | 2 |
| anatomy | 7 | 6 | 0 |
| physio | 11 | 11 | 0 |
| histopath | 7 | 6 | 0 |
| biostat | 38 | 34 | 0 |
| biomech | 3 | 3 | 0 |
| biomat | 3 | 3 | 0 |
| signals | 7 | 7 | 0 |
| transport | 2 | 2 | 0 |
| bioinf | 5 | 5 | 0 |

`architecture`, `os`, `instrum`, `sysbio` y `biotech` no tienen archivo. Las 23 bibliografías suman 124 obras distintas. Cuatro renglones tienen otra clase: `algorithms:2`, el enlace al ebook gratuito de Erickson (`link`); `biology:2`, el vale del kit de laboratorio Bi 204 (`access code`); y `orgchem:1` y `orgchem:6`, Organic Chemistry Model Kit y Organic Molecular Model Kit (`kit`).

## Obras en varias materias
- `theory:1`, `theory:2` y `theory:3` imprimen el mismo texto que `security:1`, `security:2` y `security:3`, con otra cita: Cryptography & Network Security de Stallings, Intro To Modern Cryptography de Katz y Understanding Cryptography de Paar.
- `biology:6`, `genetics:5` y `physio:10` imprimen Biology: How Life Works, ©2023 Macmillan, ISBN 9781319571788.
- `anatomy:5`, `anatomy:6` y `histopath:2` imprimen Principles of Human Anatomy de Tortora y Nielsen, "14th or 15th Edition".

## Ediciones y formatos
- `discrete:1` y `discrete:2`, Discrete Math & Its Appl de Rosen, 8th Edition: "Loose-Leaf" y "Ebook (180 Days)".
- `biochem:1` y `biochem:2`, Lehninger Biochemistry de Cox, 2025: "Ll" y "Ebook (180 Days)".
- `genetics:2` y `genetics:3`, Genetics de Pierce, 7th Edition: sin formato impreso, de 2019, y "Ebook (180 Days)", de 2024.
- `histopath:3` y `histopath:4`, Applied Pathophysiology de Braun: 3rd Edition, de 2016, y 4th Edition, de 2022.
- `orgchem:3` y `orgchem:9`, Organic Chemistry as a Second Language: Second Semester Topics de Klein: el mismo ISBN, 9781119493914.
- `biostat:8`, `biostat:24` y `biostat:36`, Statistical Modeling for Biomedical Researchers, 2nd edition, 2009, con el autor impreso como "Dupont WD", "Dupont, WD" y "Dupont".
- `biostat:15` y `biostat:22`, The Practice of Statistics in the Life Sciences de Baldi y Moore, 4th edition: de 2013 y de 2018.
- `biostat:17` y `biostat:28`, Fundamentals of Biostatistics de Rosner: 5th ed., de 1995, y un renglón sin edición ni año.

## Posibles mismas obras
- `algorithms:2` y `algorithms:3` nombran a Erickson; el enlace no imprime título.
- `biology:3` y `biology:4`, de Morris, 4th Edition: "Bio: How Life Works" frente a "Biology: How Life Works".
- `biology:4` y la obra de `biology:6`, `genetics:5` y `physio:10` imprimen el mismo título; esa obra no imprime autor.
- `biostat:6` y la obra de `biostat:15` y `biostat:22` son de Baldi y Moore, 4th edition; `biostat:6` imprime el título como "Practice of Statistics in the Life Sciences" y las otras dos como "The Practice of Statistics in the Life Sciences".
- `biostat:3` y `biostat:14`, R for Data Science, imprimen a Wickham y a Grolemund en orden inverso; `biostat:3` es la 2nd edition, de 2023, y `biostat:14` es de 2017.
- `biostat:16` y `biostat:25`, Biostatistics: A Methodology for the Health Sciences, imprimen a Fisher y a Van Belle en orden inverso; `biostat:16` es de 1993 y `biostat:25`, la 2nd edition, de 2004.
- `orgchem:4` y `orgchem:7`, de Vollhardt y Schore: "Organic Chemistry Digital Update" frente a "ORGANIC CHEMISTRY".
- `orgchem:5` y `orgchem:8`, de Vollhardt: "Study Guide/Solutions Manual For Organic Chemistry Digital Update" frente a "STUDY GUIDE / SOLUTIONS MANUAL FOR ORGANIC".
- `biochem:3` y la obra de `biochem:1` y `biochem:2`: "Lehninger Principles Of Biochemistry" de Nelson, 8th Edition, frente a "Lehninger Biochemistry" de Cox, 1st Edition.

`orgchem:7` y `orgchem:10` imprimen el mismo título, Organic Chemistry, con primeros autores distintos, Vollhardt y Mcmurry, y quedan como obras distintas.

## Campos sin separar
- `biostat:33` imprime el título con una parte entre paréntesis y dos años, "(Introduction to) Categorical Data Analysis, Wiley, 2012 (2007)", y queda en una fila como lo imprime.
- La edición lleva dos datos en `anatomy:5`, `anatomy:6` y `histopath:2` ("14th or 15th Edition"), en `biostat:15` ("4th edition" y "3rd edition ok"), en `biostat:6` ("Fourth Edition" y "4th edition") y en `physio:2` ("UPDATED EDITION" y "7TH").
- `orgchem:3` imprime la edición dentro del título ("Second Language 5th: Second Semester Topics"); el título va sin "5th" y "5th" va a `edition`.
- El lugar de edición (`biostat:16`, `biostat:18`, `biostat:19`, `biostat:31`, `biostat:32` y `biostat:34`), las páginas (`biostat:16`, `biostat:18` y `biostat:19`), los enlaces de `algorithms:2` y `transport:2` y el número de kit de `biology:2` quedan en la columna `text`.
- En `biology:5` la editorial sale de "Pearson’s Campbell Biology"; en `biomat:1`, "Cambridge Texts" ocupa el lugar de la editorial.

## Límites
- Los campos salen del texto de cada renglón, sin cotejo con las copias guardadas ni con la web.
- Cuatro ISBN impresos fallan la prueba de forma o de dígito de control y quedan como se imprimen: 9781260026116 (`physio:3`), B00AC1EGXE (`physio:5`), B009LHFYNG (`physio:7`) y 978047141526, de 12 cifras (`transport:1`).
- En los 7 renglones de Berkeley con dos ISBN, el segundo es la forma de 13 cifras del primero; el relevo los describe como el ISBN de la obra y el del texto. 12 de los 19 ISBN-10 no tienen su forma de 13 cifras en ningún renglón.
- ¿Van juntas `biostat:8`, `biostat:24` y `biostat:36`, con el autor impreso de tres formas? Están unidas; con el nombre entero serían tres obras.
- ¿Es un libro `biostat:11`, "PSY317L Guidebook"? Queda como `book`, igual que `biology:3` y `biology:5`, que imprimen un ebook con acceso ("Etext W/4-Term Achieve Access", "Pearson eText --Instant Access").
