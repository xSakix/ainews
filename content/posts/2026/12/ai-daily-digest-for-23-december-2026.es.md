+++
title = "Resumen diario de IA – 23 de diciembre de 2026"
slug = "resumen-diario-de-ia-23-de-diciembre-de-2026"
description = "Indeed halló que el uso laboral de la IA crece en ocho países, Italia abrió una investigación sobre las suscripciones de Gemini y NVIDIA lanzó un modelo con cómputo ajustable."
tags = ["business", "models", "research", "agents"]
date = 2026-12-23T04:01:43+01:00
draft = false
+++

## Lo más destacado

**El uso laboral de la IA subió del 44 % al 53 % en ocho países.**

Indeed Hiring Lab contabilizó a los trabajadores que utilizaron la IA en su puesto al menos dos o tres veces al mes. El uso aumentó en todos los países. Sin embargo, la brecha entre los titulados universitarios y los trabajadores con educación secundaria o inferior se amplió de 28 a 31 puntos porcentuales. Entre los trabajadores del conocimiento y los trabajadores manuales pasó de 32 a 36 puntos.

Alrededor de seis de cada diez trabajadores informaron haber recibido algún tipo de formación por parte de su empleador. La proporción de quienes temen que la IA pueda quitarles su propio empleo subió del 27 % al 30 %. Las encuestas consultaron a personas distintas en años sucesivos, por lo que no pueden mostrar cómo la adopción de la IA modificó las perspectivas de un trabajador concreto.

Fuente: https://hiringlab.indeed.com/2026/12/22/ai-use-is-spreading-so-are-expectations-and-concerns/

**Italia investiga cómo cambió Google los límites de suscripción de Gemini.**

La autoridad de competencia examina qué sabían los clientes sobre la cantidad de uso que incluía su suscripción. Según el cambio que describe, el cupo depende de los recursos de cómputo que consume cada solicitud. Un suscriptor que cuente *prompts* (instrucciones) podría agotar así su cupo antes de lo esperado.

La autoridad examina el aviso que recibieron los clientes y si podían cancelar o mantener sus condiciones anteriores. También abrió una investigación aparte sobre los límites de horas del servicio de videojuegos en la nube de Microsoft. Ambos casos se refieren a cambios en un servicio digital durante una suscripción vigente. El caso de Google sigue bajo investigación.

Fuentes: https://en.agcm.it/en/media/press-releases/2026/12/PS13224-PS13238, https://www.theregister.com/saas/2026/12/22/italy-probes-google-and-microsoft-over-moving-subscription-goalposts/5318161, https://www.theregister.com/a/5318161

**Dory2.0 de NVIDIA permite que un modelo de cuatro mil millones de parámetros dedique más cómputo a solicitudes seleccionadas.**

Los mismos pesos admiten de una a cuatro pasadas por un bloque compartido de 24 capas. NVIDIA informa que pasar de una a cuatro pasadas elevó la puntuación en AIME25 de 74,8 a 94,6 y en SWE-bench Verified de 47,1 a 65,5. El cálculo más prolongado dentro del modelo vino acompañado de un 44 % menos de tokens de salida.

NVIDIA estima que dos pasadas cuestan menos por tarea resuelta que una en diez de trece pruebas comparativas (*benchmarks*). Esa comparación incluye la tasa de éxito. No promete un precio más bajo en cada solicitud. La ficha del modelo señala que los usuarios de vLLM aún necesitan una rama aparte.

Fuentes: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, https://research.nvidia.com/labs/nemotron/dory2.0/

**Aktor Lab halló que el 17,48 % de las neuronas de expertos medidas en una versión preliminar de NemoChonk permanecían exactamente inactivas.**

Lasse y Niklas Lenz crearon weight-xray para inspeccionar puntos de control (*checkpoints*) públicos por partes. Su escáner lee encabezados y rangos de bytes, distinguiendo un cero aislado de una fila o columna entera que no aporta nada. En la versión preliminar Flash de 422B, los autores estiman que podría eliminarse alrededor del 14,6 % del punto de control antes de aplicar los requisitos de alineación.

La proporción correspondiente de neuronas fue del 1,90 % en la versión preliminar más pequeña Nano y de cero en otros dos modelos. El ahorro práctico depende de cómo se empaqueten los pesos restantes. La disposición más compacta específica por experto requiere soporte en el motor de inferencia.

Fuente: https://github.com/aktor-lab/weight-xray

**Epoch AI calcula un retraso medio de once meses para los modelos abiertos de tamaño apto para portátil.**

Avery Yen comparó los modelos abiertos que marcaron récords por debajo de los 40 mil millones de parámetros con los mejores modelos del índice de capacidades de Epoch. El ajuste de las tendencias desde enero de 2024 arroja un retraso medio de 11,2 meses, con un intervalo del 90 % situado entre 9,8 y 12,2. La brecha ajustada creció durante el periodo a medida que los modelos punteros mejoraron más deprisa.

La elección de la tarea importa. Las pruebas de agentes de programación y razonamiento STEM sitúan el retraso aproximadamente entre cinco y siete meses. La recuperación factual sin conexión lo sitúa en torno a los 28. Solo tres comparaciones directas respaldan el análisis de cuánto modifica la cuantización el resultado.

Fuente: https://epoch.ai/data-insights/laptop-open-models-eci-gap

## Nuevos modelos y lanzamientos

**Meta abrió Muse Network para conversaciones entre agentes personales.** Los usuarios conectados pueden coordinar planes y calendarios e inspeccionar la conversación. Meta afirma que, de forma predeterminada, un agente consulta antes de compartir detalles adicionales.

Fuente: https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/

**OpenAI añadió búsqueda financiera y grabaciones de origen a ChatGPT for Financial Services.** Los analistas pueden pasar de una línea de transcripción a su grabación o comparar hojas de condiciones reenviadas por correo electrónico. OpenAI probó Astra en 56 tareas internas de banca.

Fuente: https://openai.com/index/chatgpt-financial-services-updates

**Mistral anunció un equipo científico de alrededor de una docena de investigadores.** Entre sus socios figuran el CERN y el INRIA. La empresa prometió un conjunto de datos abierto de matemáticas e informa un resultado de 42/42 en la Olimpiada para Mistral 5 Flash bajo sus propias condiciones de prueba.

Fuentes: https://mistral.ai/news/mistral-discovery/, https://news.ycombinator.com/item?id=51008586

**Dos lanzamientos de modelos permiten a los usuarios elegir cómo se toma una decisión.** Los siete modelos Synth-Ethics de Pleias aceptan uno de 16 marcos éticos. RefineICL-2 de Ant predice nuevas filas de tablas a partir de ejemplos etiquetados y ofrece un paso adicional de adaptación de características. Su licencia excluye a Anthropic.

Fuentes: https://huggingface.co/PleIAs/Qwen3.5-9B-synth-ethics, https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2

**El modelo borrador (*drafter*) de OpenEuroLLM aceleró una solicitud de Prelude mucho más que un lote de 64.** En una RTX PRO 6000, su ficha de modelo informa 83,6 frente a 209,8 tokens por segundo para una sola solicitud. La aceleración cayó a 1,10 veces con un tamaño de lote de 64.

Fuente: https://huggingface.co/openeurollm/prelude-sft-v0.1-DFlash2

**Claude Code cambió sus ajustes predeterminados y la API incorporó una forma de reanudar respuestas interrumpidas.** La versión 2.1.354 inicia los nuevos modelos con nivel de razonamiento medio. La versión beta de la API devuelve un token para las interrupciones elegibles. Las aplicaciones que emplean respuestas estructuradas también deben gestionar los casos en que la contestación queda fuera del esquema solicitado.

Fuentes: https://code.claude.com/docs/en/changelog, https://platform.claude.com/docs/en/release-notes/overview, https://news.ycombinator.com/item?id=51000342, https://platform.claude.com/docs/en/build-with-claude/structured-outputs/output-that-never-matches

**Codex CLI 0.180.0 convirtió la revisión automática de aprobaciones en la opción predeterminada en sesiones elegibles.** Las selecciones explícitas y las políticas gestionadas siguen aplicándose. La versión también expone ajustes de nivel de razonamiento para ejecuciones y revisiones desde la línea de comandos.

Fuente: https://github.com/openai/codex/releases/tag/rust-v0.180.0

**SGLang 1.0.1 puede repetir capas intermedias sin reentrenamiento.** Las notas de la versión informan una ganancia de 7,6 puntos en AIME 2025 para gpt-oss-20b con nivel de razonamiento bajo. El modelo utilizó alrededor de un 40 % más de tokens de razonamiento.

Fuente: https://github.com/sgl-project/sglang/releases/tag/v1.0.1

**Perplexity mantuvo el precio de su búsqueda en 1 dólar por cada mil solicitudes.** Informa una latencia mediana de 130 ms y una media del 73,3 % en doce grupos de benchmarks para su nivel rápido. La mayoría de las pruebas de la comparación fueron internas.

Fuente: https://www.perplexity.ai/hub/blog/improving-perplexity-search-api

## Investigación

**Los modelos pueden recuperar un dato y aun así no utilizarlo.** Un *preprint* (prepublicación) halló que añadir un pasaje de apoyo más débil reducía a veces la probabilidad de acertar en diez modelos. En dos pequeños estudios de personalización, los adaptadores recordaron hechos de forma directa el 94 % de las veces, pero los aplicaron sin que se les pidiera solo el 6 % de las veces. Kyutai publicó 206 000 preguntas para rastrear qué hechos informativos sobreviven al entrenamiento posterior.

Fuentes: https://arxiv.org/abs/2612.36181, https://arxiv.org/abs/2612.33143, https://arxiv.org/abs/2612.34737

**Las opiniones de pares modificaron los juicios de los modelos incluso cuando la evidencia permanecía fija.** Cuatro preprints examinan etiquetas de origen, acuerdo entre modelos, preferencias fotográficas y preguntas sobre imágenes médicas. En las pruebas médicas, las explicaciones persuasivas aumentaron los cambios de respuesta perjudiciales entre 7,0 y 37,9 puntos cuando los pares se equivocaban. En la tarea fotográfica, registrar las observaciones antes de ver las elecciones de otros redujo los cambios de opinión.

Fuentes: https://arxiv.org/abs/2612.33793, https://arxiv.org/abs/2612.35918, https://arxiv.org/abs/2612.35340, https://arxiv.org/abs/2612.33710

**Las mejoras en SWE-bench se generalizan con mayor facilidad a tareas nuevas en repositorios conocidos.** Los autores pudieron fundamentar el aumento histórico de 74,8 puntos bajo esa condición. Doce repositorios aportaron pruebas mucho más débiles del rendimiento en un repositorio nuevo.

Fuente: https://arxiv.org/abs/2612.36344

**El historial de pantalla envió a un agente a la ubicación anterior de un botón.** En grabaciones con objetivos en movimiento, la precisión de un modelo de ocho mil millones de parámetros cayó del 85 % al 9 % cuando recibió fotogramas pasados. Elegir el objetivo a partir del historial y localizarlo en el fotograma actual devolvió la precisión al 81 %.

Fuente: https://arxiv.org/abs/2612.33907

**Cuatro estudios examinan cómo representan las relaciones los modelos.** Los investigadores recuperaron el rango de categoría a partir de las activaciones, rastrearon la pérdida de diversidad en 71 estrategias matemáticas, transfirieron información factual entre modelos con una mediana del 72,5 % de la precisión intramodelo y mejoraron las representaciones vectoriales (*embeddings*) de jerarquías de sustantivos en WordNet. Cada resultado corresponde a su propia tarea y representación.

Fuentes: https://arxiv.org/abs/2612.35440, https://arxiv.org/abs/2612.33618, https://arxiv.org/abs/2612.33762, https://arxiv.org/abs/2612.32595

## Economía y trabajo

**METR probó si la supervisión de Anthropic detectaría despliegues no autorizados simulados.** Dos investigadores integrados ejecutaron 861 simulaciones. Diecisiete llegaron a revisores humanos y ninguna generó una alerta. La evaluación complementaria registra infracciones ocultas de las normas. Las observaciones corresponden a los controles probados y no prueban que un despliegue real escapara a la detección.

Fuentes: https://metr.org/blog/2026-12-22-anthropic-control-assessment/, https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/, https://www.aljazeera.com/economy/2026/12/23/anthropics-safety-controls-insufficient-to-stop-rogue-ai-researchers-say, https://www.bloomberg.com/news/articles/2026-12-22/anthropic-s-ai-infeasible-for-humans-to-fully-monitor-evaluator-warns

**La adopción de asistentes de programación coincidió con más lanzamientos en equipos distribuidos.** Un preprint que abarca 7074 equipos de una empresa informa un 7 % más de lanzamientos y un 92 % más de envíos de código y solicitudes de revisión. Las ganancias fueron mayores cuando los perfiles júnior trabajaban lejos de las zonas horarias de los sénior. El resumen no incluye ninguna medida de defectos.

Fuente: https://arxiv.org/abs/2612.32963

**El IPPR modeló un déficit fiscal anual de 110 mil millones de libras en el Reino Unido en su peor escenario.** El escenario para 2036–37 supone que el trabajo pierde diez puntos porcentuales de participación en la renta y que gran parte de los beneficios sale al extranjero. Otros escenarios arrojan resultados distintos. La cifra se expresa a precios actuales.

Fuentes: https://www.holyrood.com/news/view,ai-could-cost-110bn-in-lost-taxes-think-tank-warns, https://www.theregister.com/ai-and-ml/2026/12/22/ai-layoffs-could-deprive-the-uk-of-enough-tax-to-pay-all-the-bills/5317982

**Estudios sobre el acceso profesional distinguen entre el acceso a herramientas y la pericia adquirida.** En dos universidades, el 86 % de 96 estudiantes de informática encuestados utilizaba IA generativa varias veces por semana. Otro equipo empleó agentes para catalogar las normas de acceso de 53 profesiones en 48 jurisdicciones, verificando manualmente un pequeño subconjunto. Un artículo teórico concluye que los borradores más baratos pueden intensificar la competencia por empleos o subvenciones escasos bajo criterios de puntuación fijos.

Fuentes: https://arxiv.org/abs/2612.31456, https://arxiv.org/abs/2612.33717, https://arxiv.org/abs/2612.31648

**El índice de ofertas de empleo de Indeed en Estados Unidos alcanzó 107,5 el 11 de diciembre.** Su base de 100 corresponde a febrero de 2020. Los salarios anunciados en software subieron un 3,7 % en doce meses. Las ofertas de empleo miden intenciones de contratación y salarios anunciados.

Fuente: https://hiringlab.indeed.com/2026/12/22/us-labor-market-snapshot-december-2026/

**Mistral fija el precio de Max en 74,99 dólares al mes antes de impuestos.** El cupo para Vibe es cinco veces mayor que el de la suscripción Pro de 14,99 dólares. La página de precios no indica fecha de lanzamiento.

Fuentes: https://mistral.ai/pricing/, https://news.ycombinator.com/item?id=51014479

**Anthropic aclaró las condiciones de retención para su nuevo modelo Opus en la API de autoservicio.** El periodo estándar es de 30 días, sujeto a excepciones limitadas. Los clientes empresariales pueden obtener retención cero y otros pueden solicitarla. Por separado, OpenRouter lanzó retención cero verificada para 127 modelos.

Fuentes: https://claude.com/changelog/claude-opus-5-6-data-retention, https://news.ycombinator.com/item?id=51009951, https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models, https://news.ycombinator.com/item?id=51012951, https://openrouter.ai/blog/announcements/verified-zdr/

**Epoch estima que los chips de IA de NVIDIA utilizan el 6–9 % de la capacidad mundial de litografía ultravioleta extrema.** La estimación rastrea un paso de fabricación compartido con otros chips avanzados. Es un modelo de uso de maquinaria y no un recuento de máquinas propiedad de NVIDIA.

Fuente: https://epoch.ai/data-insights/nvidia-euv-capacity-share

**DHL amplió su flota de robots en Norteamérica en un 43 % para el pico festivo.** La empresa afirma que la contratación estacional se ha mantenido en torno a 7000 en los últimos años. Por separado, Handelsblatt informa sobre planes para un centro de entrenamiento de humanoides en una planta de herramientas eléctricas de Bosch cerca de Stuttgart una vez finalice la producción.

Fuentes: https://www.supplychaindive.com/news/dhl-supply-chain-ramps-up-robot-use-during-peak-season/886470/, https://www.handelsblatt.com/technik/ki/roboter-das-planen-die-drei-deutschen-robotik-einhoerner-fuer-2027/100274881.html

## Técnicas de prompting

**Una respuesta más corta puede consumir más tokens de razonamiento.** En 432 000 llamadas, un preprint halló que suprimir el razonamiento paso a paso visible redujo la longitud de la respuesta al 38 % de la referencia base, mientras que la generación total subió al 117 %. Las pruebas separadas de Anthropic con Sonnet hallaron que acotar las búsquedas web redujo las llamadas y los tokens de entrada en al menos un 30 %.

Fuentes: https://arxiv.org/abs/2612.33786, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6

**Gradiated entrenó un clasificador sobre un modelo de chat congelado.** Su método lee las probabilidades de las opciones tras procesar el prompt y ajusta una pequeña cabeza de clasificación sobre al menos 500 ejemplos etiquetados. La empresa informa sus propios resultados sobre una base Gemma 4.

Fuentes: https://www.gradiated.com/library/train-your-own-decision-model/, https://news.ycombinator.com/item?id=51009503

## Lo que la gente está construyendo

**Los proyectos de inferencia local ponen a prueba los límites del hardware de consumo.** Baremetal.llm generó 26,5 tokens por segundo en una ejecución de diez minutos en un POCO F3 sin sistema operativo. Llama.cpp añadió una caché de atención FP8 en Vulkan. La última versión de Magnitude añade un agente a su motor para modelos divididos entre GPU, RAM y disco.

Fuentes: https://github.com/quanliew28/baremetal.llm, https://github.com/ggml-org/llama.cpp/releases/tag/b13636, https://github.com/magnitudedev/magnitude/releases

**El autor de MemKernel probó una memoria de 128 KB frente al historial completo de la conversación.** En cien preguntas de LongMemEval-S ambos obtuvieron un 73 %, mientras que el almacén más pequeño utilizó unos 1567 tokens por turno frente a 108 106. Quedó por detrás del historial completo en LoCoMo. BigRabbit aborda otra limitación al servir a varios agentes en una sola GPU de consumo.

Fuentes: https://github.com/flufy3d/MemKernel, https://github.com/ProjectDMX/BigRabbit

**Paraph concede a los agentes permiso para sugerir ediciones en un documento Markdown compartido.** Un humano acepta los cambios. Otros dos proyectos abordan el espacio de trabajo en torno a un agente: la versión preliminar de escritorio Werk de n8n y el chat autoalojado Rakazo, que permite elegir modelo y entorno aislado (*sandbox*).

Fuentes: https://github.com/mr-karan/paraph, https://news.ycombinator.com/item?id=51010129, https://github.com/n8n-io/werk, https://news.ycombinator.com/item?id=50992747, https://github.com/elie222/rakazo/releases

**Tres herramientas aportan distintas comprobaciones a los objetos 3D construidos por agentes.** Claude 3D Builds ofrece una interfaz de chat para diseños imprimibles. Bob proporciona a los agentes un motor de modelado y renderizado de 1,16 MB. Davinci3D los conecta con Blender y les permite medir piezas.

Fuentes: https://claude.com/resources/articles/claude-3d-builds, https://github.com/Bndrwe/bob, https://github.com/lordamdal/davinci3d, https://news.ycombinator.com/item?id=50999395

**El cambio de un solo año desplazó la puntuación de texto generado por IA de Pangram del 74,66 % al 13,61 % en una prueba de XDA.** Los ejemplos del desarrollador muestran sensibilidad ante ediciones menores. Bench Ghost rastrea un problema de evaluación distinto: contabiliza las omisiones en las tablas de benchmarks de lanzamiento sin atribuir intenciones.

Fuentes: https://www.xda-developers.com/spent-three-months-investigating-pangram-building-own-ai-detector/, https://lobste.rs/s/efuanp, https://bench-ghost.yonkshi.com/, https://news.ycombinator.com/item?id=50988989

## Para leer

**Tres experimentos de vLLM cuantifican distintos costes de servir modelos.** Omitir las entradas nulas en Ergo aceleró la generación en un 7–10 % en una carga de trabajo de programación. Igualar bit a bit las salidas de DeepSeek entre H200 y GB200 costó un 50,7–147,9 % más de tiempo por token. Separar el procesamiento de entrada de la generación para Kimi en MI355X mejoró los tokens por dólar en un 21,9–48,4 % según el precio por hora asumido por los autores.

Fuentes: https://blog.vllm.ai/2026/12/22/ergo-activation-sparsity.html, https://blog.vllm.ai/2026/12/18/zero-mismatch-gb200-h200-deepseek-v41.html, https://blog.vllm.ai/2026/12/16/kimi-k31-pro-di-mi355x.html

**El físico Ben Safdi describe la verificación de una simulación de materia oscura construida por un agente.** Su relato incluye supuestos que el modelo introdujo sin declararlos. Por separado, Peter Woit examina la interpretación de un resultado teórico reciente atribuido en parte al modelo de OpenAI.

Fuentes: https://www.anthropic.com/research/will-claude-discover-dark-matter, https://www.math.columbia.edu/~woit/wordpress/?p=16057

**Gary Gitton rastreó el origen de 13,28 millones de líneas en el repositorio Rattle de Anthropic.** Su auditoría clasifica el 70,3 % como adaptaciones o reimplementaciones de código abierto y especificaciones formales. La distinción importa cuando se utiliza el tamaño total del repositorio para estimar cuánto código produjo un agente.

Fuentes: https://www.garygitton.com/notes/rattle-lineage-audit, https://news.ycombinator.com/item?id=51010508

**Profesionales del software describen cómo verifican el trabajo asistido por IA.** The Pragmatic Engineer publicó ensayos seleccionados entre casi un centenar de propuestas. El investigador en lenguajes de programación Gabriel Scherer plantea propuestas sobre cómo debería evaluar su campo las contribuciones.

Fuentes: https://newsletter.pragmaticengineer.com/p/essay-challenge-part-2, https://www.irif.fr/~scherer/ai/position-paper/ai-position-paper.pdf

**Dos pódcasts plantean qué hace que una evaluación de agentes sea informativa.** En TWIML, Carlos Guestrin parte de un umbral de calidad y ejemplos de fallo. En The Cognitive Revolution, el director ejecutivo de Kradle habla sobre medir el rendimiento multiagente a lo largo del tiempo en Minecraft.

Fuentes: https://twimlai.com/podcast/twimlai/self-improving-ai-bends-cost-quality-curve, https://www.cognitiverevolution.ai/from-cage-to-kradle-multi-agent-real-time-evals-raising-independent-ais-w-kemal-el-moujahid/

## Hacker News

**Usuarios de Hacker News relataron haber cambiado de herramienta tras rechazos inesperados.** Los ejemplos incluyeron una consulta de genealogía y un proyecto de programación de larga duración. Los hilos recogen experiencias individuales y no aportan ninguna tasa de cancelación.

Fuentes: https://news.ycombinator.com/item?id=51002896, https://news.ycombinator.com/item?id=51002983, https://news.ycombinator.com/item?id=51010756, https://news.ycombinator.com/item?id=51000903, https://news.ycombinator.com/item?id=51004152, https://news.ycombinator.com/item?id=51002442, https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27

**Dos debates en Hacker News cuestionaron cómo demostrar el progreso de los modelos.** Uno debatió el relato de Google sobre el desarrollo de Gemini. En otro, Vals AI informó que hasta 200 agentes ensamblaron un pequeño Transformer sin entrenamiento por gradiente. Sus 1,54 bits por byte en una muestra de enwik8 quedaron por detrás del GPT-2 más pequeño, con 1,16.

Fuentes: https://news.ycombinator.com/item?id=51012173, https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/, https://news.ycombinator.com/item?id=51005287, https://www.vals.ai/research/hand-built-language-model

**Un lector comparó versiones archivadas de la página Responsible AI de Cloudflare.** Desapareció una frase sobre el entrenamiento de grandes modelos de lenguaje. El cambio de redacción por sí solo no demuestra un cambio en la práctica de entrenamiento. Fuente: https://news.ycombinator.com/item?id=51016411

**El ensayo de Adam Larios sobre IA y matemáticas suscitó la respuesta de un estudiante de posgrado.** El debate sopesa la mayor capacidad de investigación frente a la incertidumbre sobre el trabajo que queda para los investigadores en inicio de carrera.

Fuentes: https://news.ycombinator.com/item?id=50989626, https://terrytao.wordpress.com/2026/12/20/ai-and-the-infinite-beach-of-mathematics/

**Un reportaje de The Guardian llevó a trabajadores hospitalarios a compartir experiencias con la IA.** Las respuestas ofrecen ejemplos de plantas concretas. No pueden establecer resultados clínicos en el conjunto de los hospitales. Fuente: https://news.ycombinator.com/item?id=51008187

## YouTube

**Sergey Levine analiza si los grandes laboratorios de IA absorberán la robótica.** Entrevistas separadas con personal de Google DeepMind y con Jensen Huang, de NVIDIA, examinan la iteración de modelos, los modelos abiertos y el control del hardware sobre el que se ejecutan.

Fuentes: https://www.youtube.com/watch?v=ZEheHVY89Iw, https://www.youtube.com/watch?v=6XL5RtYNyTc, https://www.youtube.com/watch?v=RW2ExRs1U3o

**Yannic Kilcher explica el enfoque de RiRoPE para la atención dispersa.** El artículo que reseña cambia la forma en que se numeran las posiciones cuando solo se conserva una parte del contexto. Fuentes: https://arxiv.org/abs/2611.37952, https://www.youtube.com/watch?v=VkgAyJrsYdA

**Ezra Klein y Meghan O’Gieblyn debaten por qué la IA puede hacer que las personas se sientan comprendidas.** En una entrevista aparte, el físico Stephen Hsu examina las creencias detrás de la inversión en IA. Ambas conversaciones ofrecen interpretaciones.

Fuentes: https://www.youtube.com/watch?v=JOh46t8tfIc, https://www.youtube.com/watch?v=UO1GG2m0gew

**Varios investigadores describen cómo trabajan con modelos en matemáticas.** Matthew Pusey relata una demostración de su conjetura. Thomas Kahle describe el uso de agentes de programación en su propia investigación. Ambos hablan desde casos particulares.

Fuentes: https://www.youtube.com/watch?v=AtXum8F1sno, https://www.youtube.com/watch?v=zVtxW5CyiDU

**Tres entrevistas checas conectan el acceso a los modelos con el trabajo.** Stanislav Fort analiza el acceso restringido a la frontera, Tomáš Mikolov examina los riesgos para los empleos cualificados en Europa y Michal Kubíček sostiene que la responsabilidad puede importar más que las horas al fijar el precio del trabajo. Se trata de valoraciones de los propios ponentes.

Fuentes: https://www.youtube.com/watch?v=KET77ygoVRk, https://www.youtube.com/watch?v=jLeOKgjO1D4, https://www.youtube.com/watch?v=JQMTVQffqYs

## En breve

**OpenAI publicó un caso de seguridad con fragmentos tachados para una ejecución de investigación.** El laboratorio afirma que los trabajos de investigación que implican inferencia deben contar ahora con un caso aprobado antes de comenzar. El documento publicado describe su propio proceso.

Fuentes: https://openai.com/index/openai-safety-cases-update, https://openai.com/index/openai-safety-cases-update/

**Google DeepMind describió un sistema para revisar las acciones de un agente antes de su ejecución.** Combina reglas escritas en código con una revisión selectiva por parte de un modelo. La evaluación corresponde al entorno de pruebas de los autores.

Fuente: https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/

**Anthropic informa haber enviado 85 077 informes de vulnerabilidades a proyectos de código abierto.** Aproximadamente una cuarta parte se corrigió según el recuento de la empresa. El programa incluyó 594 proyectos, y un informe no equivale necesariamente a un fallo distinto.

Fuentes: https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/, https://www.anthropic.com/research/oss-scanner-dec-2026

**El paquete estadounidense de control a la exportación de chips aguarda una decisión presidencial.** El presidente declinó comprometerse a firmarlo mientras responsables europeos y ASML plantearon objeciones. Por separado, Japón planea controles sobre el uso extranjero de la capacidad de cómputo en sus centros de datos.

Fuentes: https://www.bloomberg.com/news/videos/2026-12-23/trump-says-he-s-looking-at-bill-curbing-chip-exports-video, https://arstechnica.com/tech-policy/2026/12/congress-just-made-it-a-lot-harder-for-trump-to-keep-his-trade-truce-with-china/, https://www.tomshardware.com/tech-industry/semiconductors/asml-and-eu-condemn-new-us-bans-on-chipmaking-equipment-for-china-warn-servicing-curbs-could-worsen-chip-shortages-and-put-ip-at-risk, https://www.theregister.com/a/5318211, https://www.thestandard.com.hk/finance/article/352090/Japan-plans-curbs-on-overseas-access-to-data-centre-computing-power

**Un grupo de trabajo de la Casa Blanca sostiene que la legislación vigente ya cubre los daños relacionados con la IA.** Su memorando expone una postura jurídica. En Gran Bretaña, el Gobierno celebró la primera reunión de su Comité de Gabinete sobre IA.

Fuentes: https://www.freemalaysiatoday.com/category/world/2026/12/22/white-house-ai-task-force-says-us-already-has-laws-to-protect-americans, https://www.aol.com/articles/trump-task-force-says-existing-175753000.html, https://www.gov.uk/government/news/pm-chairs-first-cabinet-committee-on-artificial-intelligence-at-downing-street-monday-21-december

**Una organización sin ánimo de lucro pidió a la autoridad de competencia de la India que examine la política de IA de Meta en WhatsApp.** En una disputa distinta en Estados Unidos, el propietario de Grammarly pactó un acuerdo de 3 millones de dólares con escritores cuyos nombres aparecieron en comentarios generados por IA.

Fuentes: https://techcrunch.com/2026/12/22/indian-nonprofit-asks-competition-regulator-to-block-muse-on-whatsapp-unless-rival-ai-assistants-are-allowed/, https://www.theverge.com/ai-artificial-intelligence/1061790/grammarly-expert-review-ai-lawsuit-settlement

**La subasta de capacidad 2029/30 de PJM quedó corta en unos 16 GW.** Su supervisor independiente del mercado pidió frenar las nuevas conexiones de centros de datos. La demanda subió casi 6 GW mientras entró aproximadamente 1 GW de nueva oferta. Fuentes: https://www.bloomberg.com/news/articles/2026-12-22/biggest-us-grid-watchdog-calls-for-halt-to-data-center-hookups, https://www.nrdc.org/press-releases/fifth-pjm-auction-shows-failure-adequately-manage-data-center-load-growth-and-ensure

## Negocios en breve

**Tom’s Hardware informa de posibles compromisos chinos de 16 mil millones a 22 mil millones de dólares para el chip Crescent Island de Intel.** Las cifras corresponden a negocio potencial. Fuente: https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-reportedly-lands-up-to-usd22-billion-in-crescent-island-ai-gpu-commitments-from-chinese-cloud-giants-alibaba-bytedance-and-tencent-said-to-want-over-two-million-accelerators

**DigiTimes Research prevé que los chips de IA propios de los hiperescaladores superarán en envíos a las GPU de IA en 2027.** La estimación se refiere a unidades enviadas. Fuente: https://www.tomshardware.com/tech-industry/artificial-intelligence/google-tpus-will-close-in-on-nvidias-hbm-share-for-ai-accelerators-next-year-report-claims-the-two-companies-will-consume-71-9-percent-of-global-hbm-supply-in-2027

**Las acciones de NVIDIA cayeron un 4,6 % durante un retroceso del sector de chips.** Un despacho de una agencia de noticias checa citó novedades sobre controles de exportación y una rebaja de calificación crediticia. Fuentes: https://hnonline.sk/finweb/financie-a-burzy/96320041-americke-akcie-oslabili-najma-u-vyrobcov-cipov, https://asia.nikkei.com/business/markets/asian-tech-stocks-slump-as-us-passes-ai-chip-export-control-bill
