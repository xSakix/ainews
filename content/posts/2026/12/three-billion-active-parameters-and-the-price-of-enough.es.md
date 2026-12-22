+++
title = "Tres mil millones de parámetros activos y el precio de lo suficiente"
slug = "tres-mil-millones-de-parametros-y-el-precio-de-lo-suficiente"
description = "Alibaba ha publicado Qwen4-35B-A3B con licencia Apache 2.0 y ha reducido su arquitectura dispersa de nueva generación a un modelo que solo activa tres mil millones de parámetros por token. En los foros de ingeniería y entre quienes usan equipos propios, el lanzamiento ha desplazado la conversación sobre quién encabeza las pruebas comparativas hacia una pregunta práctica: ¿cuán barato, rápido y fácil de controlar debe ser un modelo abierto para que deje de compensar una suscripción de doscientos dólares en la nube?"
tags = ["models", "community", "business"]
date = 2026-12-04T06:00:00+01:00
draft = false
+++

El radiador se enciende con un chasquido a las cinco y media de la mañana. Antes de que hierva el agua, la luz azul de una ventana de terminal atraviesa mi escritorio. El contador de descarga rebasa despacio los ochenta gigabytes y, junto a mi rodilla, zumba al mínimo el ventilador de una sola tarjeta gráfica de consumo. Hace dos años, esperar a que llegaran los pesos de un modelo suponía reservar una tarde y prepararse para una decepción. Esta mañana veo cómo un modelo disperso de treinta y cinco mil millones de parámetros va llenando un disco local, mientras en otra pestaña espera sin abrir un correo sobre mi factura de la nube. La distancia entre lo que pertenece a un centro de datos en San Francisco y lo que cabe en silencio sobre un escritorio se ha reducido al grosor de un archivo de cuantificación.

## Una arquitectura en miniatura tras un nombre engañoso

Alibaba lanzó Qwen4-35B-A3B el 4 de diciembre de 2026, el primer modelo público de pesos abiertos de la generación Qwen4. Sobre el papel, la cifra más llamativa parece modesta. La estructura principal tiene treinta y cinco mil millones de parámetros y solo activa tres mil millones por cada token generado. Aun así, admite de forma nativa texto, imágenes y video en una ventana de contexto de un millón de tokens. En las pruebas de lanzamiento de Alibaba obtuvo 61,8 en DeepSWE, justo por delante de su predecesor Qwen3.8-Flash-Next, mucho mayor con sus 125 000 millones de parámetros. Flash-Next conservó, sin embargo, una ventaja de once puntos en FrontierCode.

Para quien intente ejecutar el modelo en casa, el nombre oculta una realidad física importante. La arquitectura incorpora una tabla de representaciones de bigramas y trigramas con veinte mil millones de parámetros y un módulo de predicción de varios tokens con otros dos mil millones. El conjunto completo de pesos publicado en Hugging Face almacena en realidad unos 56 800 millones de parámetros en treinta y tres archivos que suman 113,6 gigabytes. Esa memoria adicional es herencia directa de Qwen3.8-Flash-Next, que sirvió de ensayo general para la arquitectura de Qwen4.

Semanas antes del lanzamiento, varios ingenieros ya habían reconstruido el esquema examinando propuestas de cambios de código abierto en OpenVINO, SGLang y Qwen-Code. Esos cambios revelaban cuarenta capas: treinta bloques Gated DeltaNet y diez capas Qwen Sparse Attention. De los 256 expertos seleccionables, ocho permanecen activos junto a un experto compartido. Es un reflejo a escala reducida de los 512 expertos y diez plazas activas de Flash-Next. Los primeros usuarios que probaron los nuevos pesos con Unsloth observaron una diferencia marcada según el presupuesto de razonamiento. En el nivel bajo, el modelo parecía impetuoso y hacía cambios de código poco pulidos. En el alto conservaba la rapidez y dejaba de caer en los bucles repetitivos que habían entorpecido versiones abiertas anteriores.

## Las pruebas comparativas frente a las ventanas de mantenimiento

Las evaluaciones independientes pronto pusieron las cifras en perspectiva. Al máximo nivel de razonamiento, Artificial Analysis otorgó a Qwen4-35B-A3B 25 puntos en su Intelligence Index y midió 238 tokens por segundo. El costo medio fue de 55 centavos de dólar por tarea, con tarifas de API de seis centavos por millón de tokens de entrada y de 36 a 48 por millón de salida. Los gigantes propietarios siguen muy por encima. Claude Fable 5.2, de Anthropic, lidera el mismo índice con 65 puntos. En diciembre, un análisis longitudinal independiente de Sebastian Raschka situó el retraso de los lanzamientos insignia de pesos abiertos entre dos y seis meses respecto de la frontera propietaria.

Pero las conversaciones en Hacker News y Reddit revelan lo poco que pesa esa diferencia para los ingenieros que miden el rendimiento de su inversión. Un administrador de sistemas contó que había cancelado un plan mensual de Claude de doscientos dólares y contratado ChatGPT por veinte. Qwen3.8-Flash-Next se ocupaba de más del 95 % de su trabajo habitual de programación e infraestructura con Ansible, Prometheus, VictoriaMetrics, Zabbix y Grafana. Otros desarrolladores utilizan pesos abiertos mediante OpenRouter y opencode a entre 150 y 300 tokens por segundo para investigar vulnerabilidades y resolver tareas verificables. En ese terreno, la velocidad, el bajo costo y la ausencia de negativas arbitrarias pesan más que la finura de los modelos de vanguardia.

El software en producción cambia más despacio que el entusiasmo en los foros. Un ingeniero de infraestructura admitió que seguía ejecutando Qwen 3.6 27B detrás de un proxy LiteLLM y un clúster vLLM, aunque había descargado Flash-Next meses atrás. Concertar una ventana de mantenimiento para un servicio interno en funcionamiento le costaba más esfuerzo del que ahorraría con la actualización. Otros participantes, más escépticos, sostenían que los modelos abiertos baratos siguen acumulando deuda técnica difícil de ver en tareas largas de programación y que no igualan lo que los sistemas de vanguardia podían entregar hace seis meses. Hasta los defensores de los modelos propietarios sonaban cansados. Uno contó que acabó gritándole a Claude Opus 5.5 después de que este refundiera veinte funciones duplicadas en una y borrara, sin avisar, una docena de correcciones que tanto había costado conseguir.

## Qué se gana al regalar los pesos

Detrás de la comparación técnica queda una pregunta comercial sin resolver. Cuando un desarrollador europeo o norteamericano descarga desde Hangzhou unos pesos con licencia Apache 2.0 y ejecuta el modelo en su propio hardware o mediante un intermediario, Alibaba no cobra nada por la inferencia. En Reddit, los lectores bromeaban con humor negro sobre la esperanza de que Qwen4 dejara obsoletos por fin los modelos cerrados de pago. Uno calificó esa expectativa de puro consuelo y pidió otra dosis del inhalador. Después llegó una pregunta económica más directa: ¿qué gana Alibaba si las empresas occidentales adoptan sus pesos sin llegar a usar Alibaba Cloud?

Nadie en esos hilos dio una respuesta redonda. Solo quedó una observación pragmática: la apertura de una empresa dura mientras las cuentas la recompensen. Entretanto, los límites del hardware inquietan más a la comunidad que la geopolítica. Quienes usan estaciones de trabajo de consumo rogaban a Alibaba que no aumentara tanto los parámetros de las futuras versiones Flash como para obligarlos a pasar de la cuantificación de cuatro bits a una compresión de dos bits que empeora los resultados. Cada mil millones de parámetros adicionales en los expertos seleccionables dejan otra máquina fuera de la inferencia local. Cada mejora en las tablas de n-gramas o en la eficiencia de la caché KV da un respiro.

Hacia las siete, la luz del día teñía de gris la ventana detrás del monitor y por fin se verificó la suma de comprobación. Cargué una versión cuantificada de Qwen4-35B-A3B, puse el razonamiento en nivel alto y le pasé un enrevesado script de refactorización que llevaba posponiendo desde el martes. Los tokens fluían por la pantalla sin avisos de límite de uso, sin errores 429 de un proxy intermedio y sin que subiera un contador en la esquina. No era la mente más brillante del planeta; en la segunda revisión aún encontré un caso límite que había pasado por alto. Era rápido, funcionaba en mi equipo y, para el trabajo que tenía delante esa mañana, bastaba.

## Referencias

Alibaba Qwen Team. Qwen/Qwen4-35B-A3B Model Card. [https://huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)

Artificial Analysis. Qwen4 35B A3B — Intelligence, Performance and Price Analysis. [https://artificialanalysis.ai/models/qwen4-35b-a3b](https://artificialanalysis.ai/models/qwen4-35b-a3b)

BenchLM. LLM Price vs Performance: Best Value AI Models (December 2026). [https://benchlm.ai/llm-price-performance](https://benchlm.ai/llm-price-performance)

Hacker News Community. How Far Behind Are Open-Weight Models?. [https://news.ycombinator.com/item?id=50748168](https://news.ycombinator.com/item?id=50748168)

Kazantsev, Roman. OpenVINO Commit c6574311febd99d46775c0b23e3b0530bb8acf59. [https://github.com/rkazants/openvino/commit/c6574311febd99d46775c0b23e3b0530bb8acf59](https://github.com/rkazants/openvino/commit/c6574311febd99d46775c0b23e3b0530bb8acf59)

OpenVINO Toolkit Contributors. Pull Request 40118. [https://github.com/openvinotoolkit/openvino/pull/40118](https://github.com/openvinotoolkit/openvino/pull/40118)

Plotly Engineering. Two Years of LLM Progress on Data Analysis. [https://plotly.com/blog/llm-progress-data-analysis-2024-2026/](https://plotly.com/blog/llm-progress-data-analysis-2024-2026/)

QwenLM Contributors. Qwen-Code Pull Request 15762. [https://github.com/QwenLM/qwen-code/pull/15762](https://github.com/QwenLM/qwen-code/pull/15762)

Reddit r/LocalLLaMA Community. Apsara Conference: Qwen4 Next Week. [https://www.reddit.com/r/LocalLLaMA/comments/1xif6lf/apsara_conference_qwen4_next_week/](https://www.reddit.com/r/LocalLLaMA/comments/1xif6lf/apsara_conference_qwen4_next_week/)

SGLang AMD Contributors. SGLang AMD Mono Pull Request 227. [https://github.com/sgl-project/sgl-amd-mono/pull/227](https://github.com/sgl-project/sgl-amd-mono/pull/227)
