# Plan de Estudios 2023 (LCC, DC-FCEyN-UBA) — Temas por materia obligatoria

Extraído de: Plan-de-Estudios-Lic-Cs-Computacion-2023-v11_2025.pdf
Fuente (HTTP 200, recuperado 2026-07-21):
https://computacion.dc.uba.ar/wp-content/uploads/2025/11/Plan-de-Estudios-Lic.-Cs-Computacion-Version-11_2025.pdf

Tabla de dos columnas por materia: "Temas del Plan" (contenidos mínimos oficiales)
y "Temas sugeridos 2019" (desagregado detallado propuesto por la Comisión Curricular).
Es lo más cercano a un programa detallado que el DC publica abiertamente para las
obligatorias del Plan 2023. NO incluye bibliografía.

Layout de columnas preservado (texto extraído con `pdftotext -layout`).

---

```

   VERSIÓN 1.6 (Versión elevada a CODEP, 6/2022 con actualizaciones hasta Nov 2025)
                                                                           ​     10
Materia                          Temas del Plan                               Temas sugeridos 2019

Introducción a la Programación   Elementos básicos de lógica y                Panorama general de la computación,
(IP)                             demostración: lógica proposicional, lógica   incluyendo descripción de la carrera.
10 hs                            de primer orden.
                                                                              Lógica proposicional: sintaxis, semántica,
                                 Algoritmos y resolución de problemas.        tautologı́a, consecuencia semántica, conjunto
                                 Introducción al desarrollo de software       satisfacible. Lógica de primer orden: términos,
                                 mediante programación imperativa y/o         fórmulas, variables libres y ligadas,
                                 funcional y sus principales estructuras y    interpretación, valuación, niveles de verdad,
                                 tipos de datos.                              consecuencia semántica, conjunto satisfacible.

                                 Introducción al cálculo de complejidad       Algoritmos y resolución de problemas.
                                 algorítmica.                                 Variables, expresiones y tipos.
                                                                              Herramientas de abstracción y modularización.
                                                                              Separación de comportamiento e
                                                                              implementación. Noción de contrato (informal).

                                                                              Estructuras de control: secuencia, selección,
                                                                              iteración y recursión.

                                                                              Tipos de datos: booleanos, enteros, tipos
                                                                              enumerados, tuplas, registros (structs), listas.


                                                                              Tipos abstractos de datos: interfaz pública vs.
                                                                              representación privada. Arreglos, pilas, colas,
                                                                              conjuntos, diccionarios.

                                                                              Nociones básicas de modularización (ej.
                                                                              clases).

                                                                              Nociones básicas de testing.

                                                                              Cálculo de operaciones elementales, e
                                                                              introducción al análisis de peor caso de una
                                                                              función.

Álgebra                          Operaciones entre conjuntos. Funciones.      Conjuntos: definiciones, pertenencia,
10 hs                            Relaciones de equivalencia, particiones.     contenciones, operaciones. Leyes de De
                                 Inducción completa.                          Morgan. Cardinal de conjuntos finitos.
                                 Definiciones inductivas. Análisis
                                 Combinatorio: combinaciones,                 Tablas de verdad y relación con lógica
                                 permutaciones, variaciones. Números          proposicional. Igualdad de conjuntos.
                                 enteros: divisibilidad, máximo común
                                 divisor y mínimo común múltiplo, números     Producto cartesiano. Conjunto de Partes (y su
                                 primos, teorema fundamental de la            cardinal para cjtos finitos). Números
                                 aritmética. Factorización. Congruencias.     combinatorios y nociones básicas de
                                 Números complejos: teorema de De             probabilidad discreta (casos favorables sobre
                                 Moivre, raíces n-ésimas de la unidad.        casos totales).
                                 Polinomios: teorema del resto,
                                 divisibilidad, teorema de Gauss.             Relaciones: definición, su representación como
                                                                              grafos. Relaciones de orden y equivalencia.
                                                                              Clases de equivalencia. Clausura transitiva.
                                                                              Funciones: Definición. Composición. Funciones
                                                                              inyectivas, sobreyectivas, biyectiva, inversa.
                                                                              Cuantificadores: noción intuitiva

                                                                              Definición “intuitiva” de los números naturales,
                                                                              primeras demostraciones por inducción
                                                                              (simple).

                                                                              Enteros. Divisibilidad y primeras propiedades.
                                                                              Primos y Compuestos. Algoritmo de división.




  VERSIÓN 1.6 (Versión elevada a CODEP, 6/2022 con actualizaciones hasta Nov 2025)
                                                                          ​     11
                                                                            Aplicaciones del algoritmo de división.
                                                                            Escrituras en distintas bases, sistemas de
                                                                            numeración. Máximo común divisor. Algoritmo
                                                                            de Euclides (y su complejidad), escritura del
                                                                            máximo común divisor como combinación
                                                                            lineal. Números coprimos. Propiedades.


Algoritmos y Estructuras de   Nociones básicas de especificaciones          Especificación formal de software. Introducción
Datos (AED).                  formales de software, validación,             a la validación y verificación.
15 hs                         verificación.
                              Demostración formal de corrección de          Métodos de demostración formal de correctitud
                              programas.                                    (ej. weakest precondition). Teorema del
                              Análisis y diseño de estructuras de datos     invariante.
                              fundamentales, sus principales algoritmos
                              y su impacto en la complejidad                Análisis básico de algoritmos: análisis
                              algorítmica. Modularización.                  asintótico, modelo RAM. Caso peor, promedio
                                                                            y mejor.

                                                                            Impacto de la complejidad algorítmica en el
                                                                            diseño de estructuras de datos.

                                                                            Algoritmos de búsqueda y ordenamiento
                                                                            básicos y avanzados. String matching.
                                                                            Estructuras para búsqueda y ordenamiento:
                                                                            árboles de búsqueda, árboles balanceados,
                                                                            árboles digitales, hashing, colas de prioridad.
                                                                            Tipos de datos inductivos.

Sistemas Digitales (SD)       Estructura de un computador. Sistemas de      Estructura de un computador
5 hs                          numeración y representación. Lógica           Sistemas de Numeración y representación.
                              digital. Diseño RTL. Circuitos secuenciales   Bases de numeración, sistemas de codificación
                              sincrónicos.                                  (ASCII UTF, etc)
                                                                            Lógica Digital: Compuertas, Diseño y
                                                                            optimización de funciones: Mapas K.
                                                                            Diseño RTL (Register Transfer Logic). Somera
                                                                            introducción a un HDL.
                                                                            Multiplexores / Demultiplexores. Símbolo tabla
                                                                            de verdad código HDL.
                                                                            Codificadores / Decodificadores. Símbolo tabla
                                                                            de verdad código HDL.
                                                                            Three state (High Z).
                                                                            Circuitos secuenciales sincrónicos.
                                                                            Latch D. Flip Flop D. Sumadores, Contadores.

Técnicas de Diseño de         Conceptos básicos de técnicas                 Conceptos básicos y utilidad de las técnicas
Algoritmos (TDA)              algorítmicas y técnicas principales:          algorítmicas.
10 hs                         búsqueda iterativa, divide and conquer,
                              backtracking, programación dinámica y         Divide and conquer: definición, cálculo de
                              búsqueda local. Nociones básicas de           complejidad, teorema maestro y aplicación a
                              teoría de grafos. Recorrido de grafos.        problemas de ordenamiento, matrices y
                              Aplicación de las diferentes técnicas a       geometría (ej. puntos cercanos, cápsula
                              problemas de grafos, cadenas y                convexa).
                              geometría. Resolución heurística de
                              problemas de optimización.                    Recorridos de grafos y árboles usando DFS y
                                                                            BFS; aplicación a problemas de grafos,
                                                                            incluyendo cálculos de distancias y cómputo de
                                                                            componentes.

                                                                            Búsqueda iterativa y backtracking: árbol de
                                                                            backtracking, implementación, tipos de
                                                                            recorridos y aplicación a problemas, incluyendo
                                                                            mochila y problemas de grafos (coloreo, clique
                                                                            máxima).




  VERSIÓN 1.6 (Versión elevada a CODEP, 6/2022 con actualizaciones hasta Nov 2025)
                                                                          ​     12
                                                                              Programación dinámica: principio de
                                                                              optimalidad, superposición de subproblemas,
                                                                              memorización; aplicación a problemas de
                                                                              strings y grafos, incluyendo camino mínimo.

                                                                              Algoritmos golosos; aplicación a problemas de
                                                                              grafos incluyendo árbol generador mínimo.
                                                                              Búsqueda local y su aplicación a problemas
                                                                              incluyendo flujo máximo en grafos.
                                                                              Algoritmos aproximados y heurísticas para
                                                                              problemas intratables, incluyendo clique,
                                                                              coloreo y viajante de comercio.
                                                                              Diseño de estructuras de datos como soporte
                                                                              para los distintos algoritmos (e.g., colas de
                                                                              prioridad, disjoint sets, listas de adyacencias,
                                                                              árboles sobre vectores, etc.)

Paradigmas de Programación       Características básicas del diseño e         Sintaxis, Intérpretes y Compiladores de
(PP)                             implementación de lenguajes de               Lenguajes. Teoría de tipos. Metaprogramación.
10 hs                            programación. Fundamentos de los             Fundamentos de los paradigmas funcional,
                                 principales paradigmas de programación.      imperativo, lógico y OO. Semántica
                                 Semántica formal de lenguajes de             operacional.
                                 programación.

Arquitectura y Organización de   Computadores de propósito dedicado vs.       Computadores de Propósito dedicado vs
Computadores (OC)                propósito general. Computadores              propósito general. Organización general de un
10 hs                            dedicados: microcontroladores.               sistema de cómputo. Similitudes y diferencias,
                                 Diseño lógico sobre dispositivos lógicos     entre computadores dedicados y de propósito
                                 programables. Softcores.                     general. Aplicación de cada uno.
                                                                              Computadores dedicados: Microcontroladores.
                                                                              Estructura de la CPU. Memoria. Gestión de I/O
                                                                              (pooling vs interrupciones). Periféricos.
                                                                              Computadores de Propósito general. Sistema
                                                                              de memoria: Memoria Cache. Principio de
                                                                              vecindad o localidad. Cache asociativo.
                                                                              Protocolos de coherencia (MESI). Máquina de
                                                                              ejecución de instrucciones. Pipeline,
                                                                              superescalar, Predictores de salto, Ejecución
                                                                              fuera de orden. Descripción de una FPU.
                                                                              Diseño Lógico sobre Dispositivos Lógicos
                                                                              Programables.
                                                                              Estructura de una FPGA. LUTs (Look Up
                                                                              Tables).
                                                                              Formalización de un Lenguaje de Descripción
                                                                              de Hardware (Verilog o VHDL).
                                                                              Datapath. Unidad de control. Registros.
                                                                              Protocolos de Acceso a Buses.
                                                                              Softcores. CPU, Memoria, e I/O. Diseño de un
                                                                              juego simple de instrucciones: OPCODES.
                                                                              Modos de direccionamiento. Síntesis de una
                                                                              CPU sencilla programada con las instrucciones
                                                                              diseñadas. Interfaz ensamblador - lenguajes de
                                                                              alto nivel.

Ingeniería de Software (IS)      El proceso de desarrollo de software y sus   Nociones básicas sobre el proceso de
10 hs                            distintas fases. Técnicas de modelado y      desarrollo de software. Especificaciones.
                                 especificación de problemas.                 Modelado del dominio del problema y
                                 Arquitecturas y diseño de software.          modelado del dominio de la solución. Diseño
                                 Validación y Verificación. Técnicas          Orientado a Objetos. Domain Driven Design.
                                 modernas de construcción de software a       Patrones de diseño. Readaptabilidad.
                                 mediana / gran escala.                       Introducción a la Validación y Verificación.
                                                                              Jerarquía de testing. Integración Continua. Test
                                                                              Driven Development. Técnicas de análisis de




  VERSIÓN 1.6 (Versión elevada a CODEP, 6/2022 con actualizaciones hasta Nov 2025)
                                                                          ​     13
                                                                            código.

Sistemas Operativos (SO)       Arranque de un sistema de cómputo.           Arranque de un sistema de cómputo
10 hs                          Hardware de soporte a un sistema             Hardware de soporte a un sistema operativo.
                               operativo. Conceptos arquitecturales de      Gestión de Memoria. Segmentación vs.
                               sistemas operativos.                         paginación descripción de una MMU. Memoria
                                                                            Virtual. Gestión de Interrupciones y
                                                                            excepciones. Sistema de Protección. Gestión
                                                                            de tareas.
                                                                            Conceptos arquitecturales de sistemas
                                                                            operativos. Scheduling. Alocación de memoria.
                                                                            Gestión de procesos. Intercomunicación.
                                                                            Device Drivers. Sincronización. Seguridad.
                                                                            Virtualización.

Análisis Matemático            Topología en R y en Rn. Límite de            Vectores y geometría del espacio. Curvas y
10 hs                          sucesiones. Límite de funciones de Rn en     superficies paramétricas. Funciones vectoriales
                               Rk. Funciones continuas. Cálculo             y de varias variables. Límite y continuidad de
                               diferencial en varias variables: derivadas   curvas y de funciones de 2 y 3 variables.
                               parciales, diferencial, teoremas de la       Derivadas de curvas. Recta tangente.
                               función implícita y de la función inversa,   Derivadas parciales. Gradiente. Polinomio de
                               aproximación polinomial. Extremos de         Taylor. Extremos. Campos vectoriales.
                               funciones de varias variables,               Integración. Integrales dobles en regiones
                               multiplicadores de Lagrange. Integrales      rectangulares y regiones generales. Integrales
                               dobles y triples, aplicaciones.              triples.




Álgebra lineal computacional   Elementos de álgebra lineal.                 Espacios vectoriales y bases. Espacios
(ALC)                          Resolución algorítmica de sistemas           vectoriales reales. Subespacios, sistemas de
10 hs                          lineales, factorizaciones de matrices y el   generadores e independencia lineal, bases,
                               cálculo de autovalores.                      dimensión. Transformaciones lineales,
                                                                            representación matricial de una transformación
                                                                            lineal, subespacios fundamentales asociados a
                                                                            una matriz; núcleo, imagen, co-núcleo y
                               Representación de números reales en la       coimagen. Formas bilineales, representación
                               computadora. Error de representación y       matricial. Aplicaciones.
                               propagación de error.
                                                                            Productos internos. Desigualdad de
                                                                            Cauchy-Schwarz, vectores ortogonales,
                                                                            desigualdad triangular. Normas, equivalencia
                                                                            de normas, normas matriciales. Matrices
                                                                            definidas positivas.

                                                                            Sistemas lineales. Solución de sistemas
                                                                            lineales. Eliminación Gaussiana (caso regular),
                                                                            factorización LU. Factorización de matrices
                                                                            simétricas: Cholesky. Matrices ortogonales,
                                                                            factorización QR.

                                                                            Error y condicionamiento de matrices.
                                                                            Aplicaciones.

                                                                            Autovalores y autovectores, propiedades
                                                                            básicas de los autovalores. Teorema de
                                                                            Gerschgorin. Bases de autovectores y
                                                                            diagonalización. Autovalores de matrices
                                                                            simétricas, el teorema espectral. El método de
                                                                            la potencia, el algoritmo QR. Valores
                                                                            singulares, la descomposición SVD.

                                                                            Descomposición de Schur. Forma canónica de
                                                                            Jordan. Aplicaciones.




  VERSIÓN 1.6 (Versión elevada a CODEP, 6/2022 con actualizaciones hasta Nov 2025)
                                                                          ​     14
                                                                                Matrices positivas, cadenas de Markov y
                                                                                Teorema de Perron-Frobenius.

                                                                                Métodos iteración para sistemas lineales.
                                                                                Resolución iterativa de sistemas lineales, los
                                                                                métodos de Jacobi y Gauss-Seidel, SOR.
                                                                                Subespacio de Krylov. Gradiente conjugado.
                                                                                Aplicaciones.

                                                                                Aproximación e Interpolación. Problemas de
                                                                                cuadrados mínimos. Interpolación funcional.
                                                                                Aplicaciones.


Redes de Comunicaciones y         Principales arquitecturas, capas y            Introducción a las redes fijas y móviles. Teoría
Cómputo Distribuido (RCD)         protocolos de red. Teoría de la               de la información. Principales arquitecturas,
10 hs                             información. Cómputo distribuido.             capas y protocolos de red. Análisis de
                                                                                desempeño, escalabilidad, seguridad y
                                                                                confiabilidad. Plataformas de cómputo
                                                                                distribuido tipo cloud, fog y edge públicas y
                                                                                privadas. Orquestación de servicios,
                                                                                virtualización de redes y servicios. Cómputo y
                                                                                red definidos por software. Internet de las
                                                                                cosas. Blockchain.

Lenguajes formales, Autómatas y   Lenguajes y su clasificación. Autómatas       Definición de lenguaje y jerarquía de Chomsky.
Computabilidad (LAC).             para decidir y enumerar los distintos tipos   Lenguajes regulares: gramática, autómatas
5 hs                              de lenguajes.                                 finitos determinísticos y no determinísticos,
                                                                                expresiones regulares. Lenguajes no
                                  Lenguajes no decidibles y no                  regulares y lema de pumping.
                                  enumerables. Nociones de                      Lenguajes libres de contexto: gramática,
                                  computabilidad. Determinismo y no             autómatas de pila, lenguajes determinísticos.
                                  determinismo. Concepto general de             Gramáticas LR y nociones básicas de su
                                  algoritmo (Tesis de Church-Turing).           aplicación a problemas de parsing. Lenguajes
                                                                                no libres de contexto y lema de pumping.

                                                                                Máquinas de Turing (determinísticas) y función
                                                                                parcial computable. Tesis de Church. Intérprete
                                                                                universal. Teorema del parámetro, recursión y
                                                                                punto fijo. Halting problem. Diagonalización.
                                                                                Lenguajes computables y computablemente
                                                                                enumerables. Teorema de Rice.

Estadística Computacional (EC)    Principios y aplicaciones de probabilidad y   Variables aleatorias discretas y continuas.
10 hs                             estadística para la resolución                Probabilidad. Distribuciones y técnicas de
                                  computacional de problemas basados en         muestreo.
                                  datos. Validación de hipótesis, exploración
                                  de datos. Introducción a la inferencia        Estadística descriptiva.
                                  estadística. Clasificación y regresión.
                                  Métricas de evaluación y selección de         Aprendizaje automático: Algoritmos de
                                  modelos. Importancia de la inferencia         regresión y clasificación. Ajuste y sobreajuste.
                                  estadística para el aprendizaje automático    Regularización. Técnicas y métricas de
                                  y la inteligencia artificial.                 evaluación y selección de modelos (validación
                                                                                cruzada, precisión, recall, etc.).

                                                                                Test estadísticos.


Programación Concurrente y        Modelos de concurrencia y paralelismo.        Concurrencia vs. paralelismo. Modelos de
Paralela (PCP)                    Conflictos de concurrencia y mecanismos       concurrencia: memoria compartida, modelo de
10 hs                             de sincronización. Principales algoritmos     actores, pasaje de mensajes .
                                  distribuidos.                                 Programación concurrente.




  VERSIÓN 1.6 (Versión elevada a CODEP, 6/2022 con actualizaciones hasta Nov 2025)
                                                                          ​     15
                                                                             Propiedades y conflictos de concurrencia:
                                                                             safety y liveness; deadlocks, livelocks,
                                                                             starvation, race conditions.

                                                                             Mecanismos de sincronización: semáforos,
                                                                             mutexes, monitores, barreras.
                                                                             Nociones básicas de paralelismo.
                                                                             Análisis de algoritmos paralelos. Complejidad
                                                                             (trabajo y span).

                                                                             Estructuras de datos inmutables. Algoritmos
                                                                             distribuidos: leader election, atomic commit,
                                                                             exclusión mutua, búsquedas distribuidas,
                                                                             algoritmos de consenso.

                                                                             Problemas clásicos:
                                                                             Acuerdo bizantino, Intuición de safety, liveness,
                                                                             fairness, Algoritmo del banquero, Panadería de
                                                                             Lamport, Exclusión mutua y locks distribuidos,
                                                                             Elección de líder.




Complejidad Computacional (CC)   Equivalencia entre lenguaje y problema de   Equivalencia entre lenguaje y problema de
5 hs                             decisión. Concepto de reducción de          decisión. Concepto de reducción entre
                                 lenguajes. Concepto de complejidad de       lenguajes: reducciones many-one y pruebas de
                                 problemas: noción de problemas tratables    no-computabillidad de conjuntos. Conjuntos
                                 e intratables. Clases de complejidad de     Sigma_n y Sigma_ n-completos.
                                 lenguajes.                                  Máquinas de Turing no determinísticas.
                                                                             Complejidad temporal: complejidad en distintos
                                                                             modelos de cómputo, equivalencia polinomial
                                                                             de modelos de cómputo. Determinismo versus
                                                                             no determinismo. P vs. NP: reducciones de
                                                                             tiempo polinomial. Clase NP-completo.
                                                                             Teorema de Cook. Otras clases de
                                                                             complejidad temporal y sus reducciones (ej.
                                                                             EXPTIME, etc).
                                                                             Complejidad espacial: PSPACE vs. NPSPACE,
                                                                             teorema de Savitch. Clase LOGSPACE,
                                                                             algoritmos LOGSPACE y reducciones
                                                                             LOGSPACE. Clases de complejidad espacial y
                                                                             su relación con clases temporales. Problemas
                                                                             PSPACE-completos.
                                                                             Tratabilidad: explicación del teorema de la
                                                                             jerarquía temporal y sus consecuencias.
                                                                             Circuitos booleanos, complejidad basada en
                                                                             circuitos y su relación con complejidad sobre
                                                                             MTs.

Almacenamiento y Recuperación    Modelado de datos. Principales modelos      Modelado de datos transaccionales y
de Información (ARI)             para almacenamiento y recuperación de la    orientados a consulta. Lenguajes de
10 hs                            información. Lenguajes de manipulación      manipulación de datos. Pautas de diseño de
                                 de datos.Tópicos de calidad y gobierno de   bases de datos. Transacciones. Limitaciones
                                 datos. Pautas de diseño y arquitectura de   del modelo relacional y modelos alternativos de
                                 bases de datos.                             bases de datos. Optimización de Consultas.
                                                                             Recuperación y Control de Concurrencia.
                                                                             Arquitectura de datos. Tópicos de gobierno de
                                                                             datos. Pautas de seguridad y normas legales
                                                                             vinculadas a los datos.




  VERSIÓN 1.6 (Versión elevada a CODEP, 6/2022 con actualizaciones hasta Nov 2025)
                                                                          ​     16
```
