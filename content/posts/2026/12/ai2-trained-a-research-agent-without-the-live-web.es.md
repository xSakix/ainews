+++
title = "Ai2 entrenó un agente de investigación sin la web en vivo"
slug = "ai2-entreno-un-agente-de-investigacion-sin-la-web-en-vivo"
description = "Ai2 entrenó su agente DR Tulu 2 de 4000 millones de parámetros en entornos de búsqueda simulados localmente, lo que redujo el coste declarado en búsquedas de 4548 a 17,52 dólares. El lanzamiento abierto muestra cómo la práctica controlada puede sustituir el acceso a la web en vivo durante el entrenamiento, aunque deja la prueba de transferencia en manos de evaluaciones realizadas por los propios autores."
tags = ["research", "agents", "models"]
date = 2026-12-02T03:58:34+01:00
draft = false
+++

Un agente de investigación comenzó con una pregunta sobre capibaras. Realizó 35 búsquedas en una colección de artículos científicos, leyó 17 páginas y reunió 75 datos procedentes de 50 documentos. Después redactó una nueva pregunta de investigación, una rúbrica de evaluación con 20 criterios y el recorrido de búsqueda que tendría que seguir otro agente.

Ese ejemplo procede del nuevo *framework* DR-Anything de Ai2, que genera entornos de práctica para agentes de investigación profunda. Ai2 utilizó esos entornos para entrenar DR Tulu 2, un modelo de 4000 millones de parámetros que busca información, lee y redacta informes. El instituto publicó los pesos, el código, los datos de entrenamiento y los entornos el 1 de diciembre.

## La búsqueda se convirtió en el cuello de botella del entrenamiento

Los agentes de investigación profunda aprenden mediante intentos repetidos. Lanzan consultas, abren páginas, recopilan pruebas y reciben una recompensa por la respuesta final. Ese proceso puede exigir más de 100 búsquedas en un solo intento y cerca de diez millones de consultas a lo largo de una sesión de entrenamiento, según Ai2.

El DR Tulu original buscaba en la web en vivo mediante API comerciales. Ai2 afirma que la factura de búsquedas rondaba los 5000 dólares por cada entrenamiento. Los límites de tasa también dejaban a la espera el *hardware* de entrenamiento: en la comparación sobre la que se apoya DR Tulu 2, cada ejecución en la web en vivo esperaba una media de 186 segundos por las búsquedas.

DR-Anything traslada esa actividad a un entorno local. Parte de una colección de documentos y de un pequeño conjunto de semillas, que pueden ser nombres, datos o documentos que los usuarios han abierto. Un agente de investigación preentrenado busca en la colección, reúne pruebas y genera preguntas. Las preguntas breves reciben respuestas de referencia; los informes más extensos reciben rúbricas de evaluación.

El framework no deja al agente con una carpeta limpia de documentos de apoyo. Para cada pregunta generada, propone búsquedas probables, recupera los diez primeros resultados y añade esas páginas a la colección. El material distractor e irrelevante permanece en el entorno. El motor de búsqueda local emplea BM25, un método consolidado de coincidencia de términos que resulta más débil que la recuperación semántica moderna, pero lo bastante barato como para ejecutarse a gran escala.

## Un motor de búsqueda más débil exigió una práctica más difícil

Ai2 mantuvo deliberadamente simple el recuperador. Cuando resulta fácil recuperar las pruebas, un modelo puede acertar sin aprender a reformular una consulta ni a seguir un rastro más largo. Un recuperador más débil obliga a la política a probar más búsquedas, leer más páginas y decidir cuándo la evidencia es suficiente.

El equipo construyó tres entornos. General Web entrenó al agente para conectar pruebas entre distintas fuentes. Finance utilizó extensos documentos financieros. Science exigió sintetizar hallazgos de investigación. DR Tulu 2 partió de Qwen3.5-4B y se entrenó mediante aprendizaje por refuerzo en esos entornos de forma secuencial.

A diferencia de varios agentes de investigación abiertos, el proceso no empleó ajuste fino (*fine-tuning*) supervisado sobre respuestas escritas por un modelo maestro ni destilación a partir de un modelo mayor. Cada entorno ofrecía dos herramientas. Search devolvía fragmentos de diez resultados. Webterminal descargaba páginas completas y permitía al agente inspeccionarlas con herramientas habituales de línea de comandos como `grep` y `head`.

La configuración admitía un contexto de 128 000 tokens y hasta 150 llamadas a herramientas por intento. Los agentes abiertos anteriores solían entrenarse con contextos de entre 16 000 y 64 000 tokens y en ocasiones solo permitían diez llamadas a herramientas, según la comparación de Ai2.

## El coste pasó de las consultas a la preparación

Ai2 informa de que construir y utilizar los entornos simulados costó 17,52 dólares en tarifas de API de búsqueda, frente a los 4548 dólares de un entrenamiento equivalente en la web en vivo. A partir de ahí, las búsquedas del entrenamiento se ejecutaron en local. La espera media por búsqueda cayó de 186 segundos a 0,8 segundos.

El ahorro no hace que el entorno sea gratuito. Hay que recopilar, indexar y almacenar los documentos. Un modelo capaz genera las preguntas y las rúbricas. El entrenamiento sigue consumiendo tiempo de aceleradores. La comparación aísla la factura recurrente de búsquedas y el retraso que esta impone en las ejecuciones largas de agentes.

Los entornos locales también cambian lo que los investigadores pueden controlar. Pueden inspeccionar los documentos que produjeron una recompensa, reproducir los resultados de búsqueda de un agente y construir colecciones especializadas. Ai2 informa de que bastaron 100 preguntas generadas para mejorar el rendimiento en un nuevo ámbito de investigación.

El control introduce otro riesgo. Un agente podría aprender las particularidades del simulador en lugar de una estrategia general de investigación. La prueba central consistía, por tanto, en comprobar si una política entrenada con búsquedas locales mediante BM25 podía funcionar en la web en vivo.

## El modelo se transfirió en las pruebas de Ai2

Ai2 entrenó agentes equivalentes con las mismas preguntas usando búsqueda simulada y búsqueda en vivo. Tras 200 actualizaciones, el agente simulado obtuvo 37,3 en BrowseComp frente a 34,4 del entrenamiento en la web en vivo. Alcanzó 53,5 frente a 49,1 en FinSearchComp y 23,7 frente a 22,7 en FrontierScience-Research. En el promedio de las tres pruebas, la política simulada llegó a 38,2 en la evaluación sobre la web en vivo, frente a 35,4 del agente entrenado en la web en vivo.

Los autores describen ese resultado como la ausencia de una brecha observable entre la simulación y el entorno real. Es una afirmación más acotada que sostener de forma general que la práctica sintética siempre se transfiere. El mismo equipo seleccionó los entornos, dirigió el entrenamiento y evaluó tres pruebas comparativas (*benchmarks*). El resultado no cuenta con replicación independiente.

En un conjunto más amplio de diez benchmarks, Ai2 informa de una puntuación media de 49,3 para DR Tulu 2. El modelo de partida obtuvo 30,8. Tongyi DeepResearch, con un resumidor de páginas independiente, logró 39,6, lo que deja al nuevo modelo 9,7 puntos por delante. En BrowseComp-Plus, Tongyi siguió ligeramente por delante, con 53,6 frente a 53,1.

El tamaño hace que la comparación resulte llamativa. DR Tulu 2 tiene 4000 millones de parámetros. Ai2 comunica 49,3 para Qwen3.5-397B-A17B, de 397 000 millones de parámetros, en la misma tabla, una diferencia de 0,9 puntos. Un sistema propietario sigue en cabeza: GPT-6.1 Sol obtuvo 65,7 en nueve benchmarks de búsqueda frente a 48,8 de DR Tulu 2.

Esas son las mediciones de Ai2. Algunas referencias de comparación emplean un resumidor de páginas de 30 000 millones de parámetros que puede sumar entre 2,0 y 11,7 puntos. Las comparaciones de precios suponen prompts en caché y tarifan los agentes postentrenados al mismo precio que sus modelos base. Los artefactos publicados permiten inspeccionar las afirmaciones, pero será la reproducción la que determine cuánto procede del modelo, de los entornos y del sistema de evaluación.

## Un entorno de entrenamiento se convierte en producto

El lanzamiento trata el entorno como parte del modelo. DR-Anything contiene el mecanismo que recopila páginas, crea tareas, elabora criterios de calificación y sirve las búsquedas. Los desarrolladores pueden sustituir las colecciones de Ai2 por sus propios documentos financieros, científicos o internos y entrenar después un agente con preguntas que esa colección permita responder.

Ese enfoque se parece a la simulación en robótica y a los repositorios generados para agentes de programación. El modelo aprende en un mundo que los investigadores pueden reiniciar, inspeccionar y reproducir antes de entrar en el mundo menos controlado en el que trabajará. El artefacto valioso es, por tanto, más que un único *checkpoint* de 4000 millones de parámetros. Es un método para fabricar práctica sin pagar por cada interacción en vivo.

La pregunta sobre los capibaras acabó convertida en un pequeño entorno propio: 73 páginas web adicionales, once consultas simuladas y una rúbrica elaborada a partir de las pruebas. Ninguna factura de búsquedas en vivo llegó cuando el siguiente agente empezó a aprender de ella.

## Referencias

- Ai2. (2026). *Introducing DR Tulu 2: An Open Deep Research Agent Trained in Diverse Simulated Environments*. https://allenai.org/blog/dr-tulu2

- Ai2. (2026). *DR Tulu 2 Code and Training Infrastructure*. https://github.com/allenai/dr-tulu

- Ai2. (2026). *DR-Tulu2-4B Model Card*. https://huggingface.co/allenai/DR-Tulu2-4B

- Robertson, S., & Zaragoza, H. (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. https://doi.org/10.1561/1500000019
