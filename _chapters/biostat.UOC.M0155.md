Hablando en líneas generales podemos considerar la estadística como la ciencia que se ocupa de la recogida, modelización y análisis de datos en presencia de incertidumbre, es decir, asumiendo que la mayoría de los procesos que contempla, se llevan a cabo sobre muestras que representan información parcial o incompleta, aunque pretendidamente representativa, de la población que se desea estudiar. [@UOC2026al]

**Requirements.** Esta asignatura no tiene prerrequisitos, cuando menos dueños del máster, ya que se sitúa al comienzo del mismo. Sin embargo es importante tener en cuenta que, tal y como se indica en la guía del máster, si que se recomiende o se requiere haberla cursado antes de otras asignaturas como Regresión, Diseño de Experimentos o Análisis Multivariante. [@UOC2026al]

**Objectives** [@UOC2026al]

- Al finalizar la asignatura, el estudiante deberá haber adquirido una comprensión profunda de los siguientes conceptos:
- Modelos probabilísticos aplicados a fenómenos biológicos y sus reglas fundamentales (probabilidad, independencia, probabilidad condicionada).
- Variables aleatorias univariantes y multivariantes, sus características y distribuciones asociadas (normal, multinomial, etc.).
- Fundamentos de inferencia estadística: el concepto de muestreo, estimación, y verosimilitud, junto con los diferentes tipos de estimadores (máxima verosimilitud, bayesianos) y sus propiedades.
- Intervalos de confianza y su estimación mediante métodos clásicos y bootstrap, aplicados a distintos tipos de parámetros y distribuciones.
- Pruebas de hipótesis, incluyendo los diferentes tipos de errores, significación, potencia, y las pruebas más comunes (paramétricas y no paramétricas).
- Métodos de computación intensiva, como el bootstrap y los tests de permutación, aplicados en el contexto de inferencia estadística.
- Los estudiantes desarrollarán habilidades prácticas esenciales para el análisis y aplicación de la inferencia estadística, incluyendo:
- Aplicación de reglas de probabilidad y distribuciones en la modelización de datos biológicos.
- Capacidad para identificar y utilizar distribuciones de probabilidad apropiadas en contextos biológicos y bioinformáticos.
- Implementación de técnicas de estimación y verificación de hipótesis en problemas reales de la bioestadística.
- Uso competente de software estadístico R para llevar a cabo análisis inferenciales, incluyendo la simulación de distribuciones, la creación de estimadores y la aplicación de pruebas estadísticas.
- Realización de tests estadísticos avanzados para datos categóricos y cuantitativos, tanto paramétricos como no paramétricos.
- Aplicación de métodos computacionales como el bootstrap y el test de permutaciones para realizar inferencias robustas en escenarios complejos.
- La asignatura permitirá a los estudiantes desarrollar las siguientes competencias clave:
- Razonamiento crítico para interpretar y validar modelos estadísticos y conclusiones inferenciales en contextos científicos.
- Capacidad para modelizar la incertidumbre en situaciones reales mediante la aplicación de la probabilidad y los métodos inferenciales.
- Resolución de problemas bioestadísticos mediante el diseño de experimentos y el análisis adecuado de los datos mediante técnicas inferenciales.
- Capacidad de trabajo en equipo para desarrollar proyectos que involucren la aplicación de la inferencia estadística a problemas de investigación en biología y bioinformática.
- Comunicación efectiva de resultados estadísticos a través de informes y presentaciones utilizando un lenguaje claro y comprensible para profesionales de distintas disciplinas.
- Estas competencias preparan a los estudiantes para enfrentar desafíos tanto en la investigación como en la práctica profesional, dotándolos de herramientas tanto metodológicas como computacionales.

**Topics** [@UOC2026al]

- Unidad I. Probabilidad y variables aleatorias
- 1.1. Introducción: modelos probabilísticos en Biología.
- 1.2. Probabilidad y reglas de cálculo de probabilidades.
- 1.3 Independencia y probabilidad condicionada. Ley de Probabilidad Total. Teorema de Bayes
- 1.4 Aplicacion de las probabilidades en bioestadística: Evaluación de tests diagnósticos
- Unidad II. Variables aleatorias y distribuciones
- 2.1 La modelización de la variabilidad biológica: variables aleatorias
- 2.2 Características de las variables aleatorias: esperanza y varianza
- 2.3 Distribuciones de probabilidad notables.
- 2.4 La familia exponencial de distribuciones
- Unidad III: Distribuciones multidimensionales e Independencia
- 3.1 Variables aleatorias multidimensionales.
- 3.2 Distribuciones conjuntas, marginales y condicionales,.
- 3.3 Valores esperados, covariancia y correlación.
- 3.4 Independencia de variables aleatorias
- 3.5 Distribuciones multivariantes: multinomial y normal bivariante.
- 3.6 Leyes de los grandes números y teorema central del límite
- Unidad IV: Introducción a la  inferencia estadística: muestreo y estimación
- 4.1 Los problemas de la inferencia estadística.
- 4.2 Muestreo y distribuciones en el muestreo.
- 4.3 La verosimilitud y su papel en la inferencia estadística
- 4.4 El problema de la estimación. Tipos de estimadores.
- 4.5 Métodos de obtención de estimadores. Estimadores máximo verosímiles  y estimadores bayesianos.
- 4.6 Propiedades de los estimadores.
- 4.7 Aplicaciones: estimación del error estándar y cálculo del tamaño muestral. Introducción al bootstrap
- Unidad V Estimación mediante intervalos de confianza.
- 5.1 Estimadores por intervalo: intervalos de confianza
- 5.2 Intervalos de confianza para características de una población normal (media, varianza),
- 5.3 Intervalos de confianza bootstrap.
- 5.4 Intervalos de confianza para proporciones binomiales
- 5.5 Intervalos de confianza para parámetros en muestra grandes y para casos generales (tasas, OR, ...)
- 5.6  Aplicaciones: cálculo del tamaño muestral
- Unidad VI: Pruebas de hipótesis
- 6.1 Conceptos básicos: pruebas de hipótesis y de significación, pruebas unilaterales y bilaterales, tipos de error, valores críticos de test y p-valores
- 6.2 Potencia de un test. Cálculos de potencia y de tamaño de la muestra. Tamaño del efecto.
- 6.3 Métodos de construcción de tests.
- 6.4 Problemas asociados al uso de tests estadísticos. La crisis de la significación.
- Unidad VII: Aplicaciones de los tests estadísticos
- 7.1 Pruebas de normalidad.Pruebas gráficas.  El test de Shapiro-Wilks
- 7.2 Pruebas de hipótesis para constrastar variables cuantitativas: pruebas paramètricas t-test y Anova
- 7.3 Pruebas de hipótesis para constrastar variables cuantitativas: pruebas de hipótesis no paramétricas de Wilcoxon y Kruskal-Wallis
- 7.4. Contrastes para datos categóricos. Pruebas binomiales, ji cuadrado y test de Fisher.
- 7.5. Riesgo relativo y razón de «odds»
- Unidad VIII: Métodos de computación intensiva y comparaciones múltiples
- 8.1 Tests de permutaciones; ¿Qué?, ¿Cuándo?, ¿Cómo?
- 8.2 El bootstrap en contraste de hipótesis
- 8.3 El problema de las comparaciones múltiples
- 8.4. Métodos de control de error: FWER y FDR

**Examinations** [@UOC2026al]

- La asignatura solo puede aprobarse con el seguimiento y la superación de la evaluación continua (EC). La calificación final de la asignatura es la nota obtenida en la EC.

**Grading** [@UOC2026al]

- Opción para superar la asignatura: EC
- Nota final de asignatura: EC

**Resources** [@UOC2026al]

- 2. Probabilidad y variables aleatorias II
- 3. Introducción a la inferencia estadística. Muestreo y estimación
- 4. Introducción a la inferencia estadística. Intervalos de confianza
- 5. Contrastes de hipótesis
- Estadística
- Inferencia estadística. Aplicación de pruebas de hipótesis
- Inferencia estadística. Introducción y plan docente
- Inferencia estadística. Probabilidad y variables aleatorias I
- Módulo 1. Estadística descriptiva
- Módulo 10. Regresión lineal simple
- Módulo 11. Regresión lineal múltiple
- Módulo 12. El análisis de la varianza (ANOVA)
- Módulo 2. Muestreo
- Módulo 3. Probabilidad
- Módulo 4. Variables aleatorias
- Módulo 5. Teorema del límite central
- Módulo 6. Intervalos de confianza
- Módulo 7. Contraste de hipótesis
- Módulo 8. Contraste de dos muestras
- Módulo 9. Contraste de varianzas
- Vídeo de presentación de la asignatura Inferencia estadística
