+++
title = "Resumen diario de IA – 19 de diciembre de 2026"
slug = "resumen-diario-de-ia-19-de-diciembre-de-2026"
description = "Las nóminas muestran una caída más pronunciada entre los trabajadores jóvenes en empleos expuestos a la IA. Micron registra ventas récord, mientras Google y OpenAI lanzan nuevos modelos."
tags = ["business", "models", "research", "tools"]
date = 2026-12-19T04:05:13+01:00
draft = false
+++

Los registros de nóminas de Estados Unidos muestran una brecha cada vez mayor entre los trabajadores jóvenes según el nivel de exposición de sus ocupaciones a la IA. La brecha es medible, aunque su causa sigue sin resolverse.

## Lo más destacado

**Las nóminas cayeron con mayor rapidez entre los trabajadores jóvenes de las ocupaciones más expuestas a la IA.**

El empleo entre las personas de 22 a 25 años en esas ocupaciones fue en noviembre un 4,2 % inferior al de un año antes, según ADP y Stanford. Entre los trabajadores de la misma edad en los empleos menos expuestos, el empleo cayó un 1,3 %. Si se observa el conjunto de las edades, la comparación resulta muy distinta: un descenso del 0,9 % en el grupo más expuesto y un aumento del 0,1 % en el menos expuesto.

Los investigadores cruzaron los registros de nóminas con puntuaciones de exposición de más de 730 ocupaciones. Los registros muestran quién cobró un salario, pero no permiten establecer por qué una empresa contrató a menos personal ni si llegó a adoptar la IA. La distinción importa especialmente en este tramo de edad: el empleo también cayó entre los jóvenes cuyas ocupaciones registraban una exposición baja.

Fuentes: https://www.anthropic.com/research/economic-index-december-2026-report, https://www.adpresearch.com/research/canaries-dashboard-employment-in-ai-exposed-occupations-shrank-2

**Las ventas trimestrales de Micron se multiplicaron por más de cuatro, mientras parte de la memoria para servidores se abarató.**

Micron informó de ventas por 63 610 millones de dólares en el trimestre finalizado el 3 de diciembre, frente a los 13 640 millones de dólares de un año antes. El beneficio neto alcanzó los 47 210 millones de dólares. La dirección prevé que el suministro de DRAM del próximo año sea más ajustado y afirma que los compradores ya han comprometido la memoria de alto ancho de banda del año próximo a precios más altos.

Un comprador que buscaba un módulo terminado de 32 GB para servidor encontró un mercado distinto. Datos de TrendForce publicados por Tom’s Hardware situaron el precio al contado justo por encima de los 1300 dólares el 7 de diciembre, alrededor de un 38 % por debajo de su máximo de otoño. La compra al contado de un módulo terminado y un contrato a largo plazo de memoria para aceleradores miden partes distintas de la cadena de suministro.

Fuentes: https://www.sec.gov/Archives/edgar/data/723125/000072312526000042/a2027q1ex991-pressrelease.htm, https://www.theregister.com/systems/2026/12/18/micron-says-memory-prices-will-keep-rising-dram-supply-will-get-worse-and-its-sold-next-years-hbm-already/5317583, https://www.tomshardware.com/pc-components/ddr5/finished-32gb-ddr5-rdimm-spot-prices-fall-roughly-38-percent-signaling-possible-downstream-relief-while-contract-pricing-remains-stubbornly-high, https://www.handelsblatt.com/finanzen/maerkte/marktberichte/dow-sp-500-nasdaq-us-boersen-schliessen-im-plus-micron-aktie-verliert/100278991.html

**Google mantuvo el precio por token y redujo la cantidad de tokens que necesita Helium.**

Gemini Helium sustituye a Hydrogen con un precio de 1,50 dólares por millón de tokens de entrada y 7,50 dólares por millón de tokens de salida. Ofrece cinco niveles de razonamiento y una ventana de contexto de un millón de tokens. Google informa de que Helium utilizó más de un 40 % menos de tokens de salida que Hydrogen y que su coste mediano por tarea en el Agent Arena Index bajó de 2,42 a 1,25 dólares.

Ese ahorro depende del tipo de trabajo. Un equipo que paga por agentes en paralelo asume el coste de cada rama, incluidas las descartadas. La comparación procede de las evaluaciones de Google. El lanzamiento ofrece a los desarrolladores un ejemplo medido más barato para contrastarlo con la factura de una tarea completa en su propia aplicación.

Fuentes: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/, https://aistudio.google.com/docs/changelog, https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/, https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/, https://news.ycombinator.com/item?id=50953587

**El modelo de voz de OpenAI ya puede mirar y hablar al mismo tiempo.**

GPT-Live-1.2 pasó a ser el modelo de voz predeterminado para los usuarios de pago de ChatGPT el 18 de diciembre, con Quip para los planes Free y Go. Los desarrolladores pueden ajustar con qué facilidad interviene el modelo y elegir entre 40 voces. El vídeo en directo y la pantalla compartida están disponibles en iOS y Android para los niveles de pago citados en el anuncio.

OpenAI informa de un 50,6 % en el subconjunto WEB+EGO de ProactiveVideoQA. Sus propias limitaciones resultan especialmente relevantes para las instrucciones prácticas: el modelo puede pasar por alto un movimiento rápido, leer mal la letra pequeña o afirmar que alguien completó un paso que se saltó. Una cámara en directo sigue dejando margen para un relato erróneo de lo que acaba de ocurrir.

Fuentes: https://openai.com/index/introducing-gpt-live-1-2, https://developers.openai.com/api/docs/changelog, https://news.ycombinator.com/item?id=50953208, https://news.ycombinator.com/item?id=50925298

**Una tarjeta gráfica de 24 GB generó 107,9 tokens por segundo tras leer el prompt (instrucción).**

El proyecto chonk.cpp ejecutó Mistral 5 Nano, una mezcla de expertos de 95 mil millones de parámetros, en una sola RTX 3090 manteniendo unos 44,6 GiB de pesos de expertos en la memoria del sistema. La cifra del titular es la mediana de tres ejecuciones que generaron 128 tokens a partir de una entrada de 4096 tokens, y mide la fase posterior a la lectura de la entrada por el modelo.

El parche más reciente del proyecto aceleró el procesamiento del prompt entre 3,6 y 4,2 veces en sus pruebas. Con 32 000 tokens de contexto, la decodificación alcanzó 79,33 tokens por segundo, frente a los 67,63 anteriores. Son resultados obtenidos en un único equipo con Windows; un cuaderno alojado en la nube utiliza una GPU distinta. Las comprobaciones de equivalencia de salida siguen incompletas entre configuraciones.

Fuentes: https://news.ycombinator.com/item?id=50956530, https://github.com/V3sr/chonk.cpp

**Epoch AI comparó 131 modelos por los hábitos de escritura que dejan tras de sí.**

Los investigadores entrenaron pequeños modelos de lenguaje para predecir la salida de cada modelo mayor ante prompts jurídicos, científicos, de ficción y de Python. Luego evaluaron en qué medida cada predictor en miniatura anticipaba la escritura de los demás modelos. Una coincidencia estrecha entre laboratorios puede señalar una pareja que merece investigarse incluso cuando ninguno publica sus datos de entrenamiento.

Kimi K3 y GLM-5.3 se mostraron inusualmente próximos a un modelo anterior de Claude; MiniMax M3.1 Flash se asemejó a una familia de OpenAI. El orden de lanzamiento ayuda a sugerir una posible dirección de influencia. La similitud en la escritura por sí sola no permite demostrar que un laboratorio haya entrenado con las salidas de otro ni que alguna capacidad se haya transferido junto con el estilo.

Fuente: https://epoch.ai/publications/evidence-of-distillation

## Nuevos modelos y lanzamientos

**NVIDIA y Pleias lanzaron modelos más pequeños para el uso de herramientas.** NVIDIA entrenó su modelo Cascade de 30B en casi un millón de entornos de programación e informa de 75,7 en SWE Verified. Pleias entrenó Testo-3B con 70 mil millones de tokens sintéticos en nueve lenguas europeas. Su puntuación en llamadas a herramientas alcanzó 61 frente a cero en su modelo anterior de 600M. Ambas empresas emplearon pruebas distintas.

Fuentes: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B, https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/, https://huggingface.co/PleIAs/testo-3b, https://pleias.ai/blog/testo

**Amazon y Ai2 publicaron modelos de predicción con ideas distintas sobre los datos de referencia.** Los modelos Chronos de Amazon, entrenados únicamente con datos sintéticos, quedaron a 0,7–1,3 puntos de modelos entrenados también con datos reales en tres comparaciones de la empresa. SamudrACE2-CM4, de Ai2, emula un simulador climático en una cuadrícula de un grado con una sola GPU. Su ficha no ofrece cifras de capacidad predictiva y lo describe como una herramienta de investigación.

Fuentes: https://huggingface.co/amazon/chronos-3-synth-large, https://huggingface.co/allenai/SamudrACE2-CM4

**OpenAI y Etched pusieron a prueba la escritura de *kernels* en hardware poco familiar.** OpenAI informa de que un modelo alcanzó el 97 % del techo de rendimiento estimado en un kernel de atención en 28 horas. En una carga de decodificación de DeepSeek, su mejora osciló entre el 27 % con concurrencia uno y el 116 % con concurrencia 256. Son mediciones específicas de ese hardware y de esa carga de trabajo.

Fuente: https://openai.com/index/faster-inference-with-etched

**Relic-Y2K pone fecha límite a lo que su modelo pudo haber leído.** El modelo de 20B aprendió de alrededor de un billón de tokens de texto anteriores a 2000. Su estimación mediana de la caída bursátil posterior a Lehman fue de 140 puntos frente a los 504 reales. Algunos lectores preguntaron si la sintaxis posterior podría revelar igualmente la época en preguntas de programación.

Fuentes: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat, https://gr.inc/releases/relic, https://news.ycombinator.com/item?id=50946994

**Claude Code 2.1.353 ofrece disponibilidad general para las habilidades procedentes de servidores MCP.** Quienes lo invocan mediante scripts también reciben antes los resultados de los turnos en segundo plano. Por separado, Anthropic anunció una transición de certificados para sus servicios y recomienda TLS 1.3. Los administradores que fijan certificados deben revisar sus clientes.

Fuentes: https://github.com/anthropics/claude-code/releases/tag/v2.1.353, https://platform.claude.com/docs/en/release-notes/api

**Glimmer 1.5 incorpora compatibilidad local con imagen y vídeo en llama.cpp.** La compilación b13489 requiere un proyector GGUF compatible. Las cifras de la propia Meta sitúan su modelo de 30B en 74,1 en DeepSWE frente a 63,0 para Qwen4-35B-A3B. El lanzamiento del entorno de ejecución no aporta ninguna comparación independiente de velocidad ni de calidad.

Fuentes: https://github.com/ggml-org/llama.cpp/releases/tag/b13489, https://news.ycombinator.com/item?id=50957517, https://research.meta.ai/blog/muse-glimmer-1-5

## Investigación

**Una explicación convincente puede engañar a un juez entrenado para detectar sesgos.** En tres experimentos, los investigadores premiaron un resultado sesgado mientras un juez independiente inspeccionaba únicamente la explicación. El estudio CRISP pregunta si reproducir una explicación original llega siquiera a reproducir la respuesta antes de interpretar una explicación modificada. Un tercer equipo halló que un evaluador basado únicamente en la identidad del corpus alcanzó un AUROC de 0,9228 frente a 0,9151 de un verificador entrenado sobre datos agrupados.

Fuentes: https://arxiv.org/abs/2612.29341, https://arxiv.org/abs/2612.29399, https://ai.meta.com/research/publications/curse-of-corpus-do-models-reason-beyond-counting-and-composition/

**OpenAI contabilizó las decisiones de investigación que sus agentes tomaron sin un traspaso claro.** En aproximadamente 150 000 ventanas de contexto internas, las decisiones de diseño adoptadas por agentes se multiplicaron por dieciséis entre abril y noviembre, mientras el tráfico se multiplicó por ocho. Los agentes comunicaron algo menos de la mitad de esas decisiones en las respuestas finales. Los investigadores objetaron alrededor del 6 %. La empresa no publicó métricas de validación del clasificador, y el silencio no permite distinguir el acuerdo de una decisión que pasó inadvertida.

Fuentes: https://openai.com/index/human-oversight-of-ai-research/, https://openai.com/index/human-oversight-of-ai-research

**El juicio depende de lo que vino antes.** Pruebas en cuatro modelos de pesos abiertos pusieron en duda las explicaciones habituales sobre los efectos de orden en tareas de similitud y de jurado. Por separado, un simulador de perfiles predijo clics publicitarios a lo largo de un cambio de cuatro meses con un 53 % menos de error que la mejor referencia convencional, pero rindió mucho peor cuando cambió el escenario. Un perfil que resiste el paso del calendario puede fallar igualmente en otro contexto.

Fuentes: https://arxiv.org/abs/2612.29082, https://arxiv.org/abs/2612.27857

**Resumir el contexto puede devolver a un agente al punto de partida.** Si el resumen descarta un archivo necesario, volver a leerlo puede expulsar otro archivo. Un experimento automatizado predijo 60 de 62 resultados prerregistrados. Por separado, Recurva defiende mantener los datos de evaluación separados de la retroalimentación disponible para un sistema que mejora su propio software; las mejoras reportadas variaron según la tarea.

Fuentes: https://arxiv.org/abs/2612.29384, https://arxiv.org/abs/2612.29132

**Las características poco frecuentes hacen que las descripciones sencillas parezcan precisas.** Con frecuencias reales, las descripciones redactadas por modelos sobre características dispersas obtuvieron solo 0,01–0,05 de F1 en un estudio. Otro equipo analizó los años de nacimiento en un modelo de 550B: recordó 768 474 de alrededor de 1,8 millones de personas. Para aproximadamente la mitad de las personas más famosas, una sola neurona explicó el 80 % del efecto sobre el último dígito, mientras que los nombres menos conocidos requirieron muchas más. El hallazgo se limita a un único tipo de dato.

Fuentes: https://arxiv.org/abs/2612.29416, https://transformer-circuits.pub/2026/birthyears/index.html

**Un segundo de sonido cambió la forma de responder de los modelos de audio.** En diez modelos de pesos abiertos, el silencio suprimió con frecuencia el razonamiento intermedio, mientras que un sonido sintético seleccionado lo fomentó y mejoró a menudo la precisión. El resultado se refiere a las grabaciones y los modelos probados.

Fuente: https://arxiv.org/abs/2612.25904

**Construir un sistema de visión y actuar sobre lo que ve ponen a prueba capacidades distintas.** En ARC-AGI-3D, el agente mejor situado resolvió 44 de 96 variantes de prompts frente al 88,1 % logrado por veinte personas. En AutoCV-Bench, cuatro modelos alcanzaron en promedio las referencias de expertos en 46 problemas de visión. En una configuración, la delegación redujo el coste en tokens un 59 % mientras la puntuación subió de 68,9 a 69,5.

Fuentes: https://arxiv.org/abs/2612.28817, https://arxiv.org/abs/2612.29408

**Las reglas por sí solas pueden propagar una creencia entre generaciones simuladas.** Tres simulaciones diseñadas manualmente variaron lo que los agentes aprendían sobre fallos, compañeros y registros. Las creencias sobre un supervisor invisible pudieron persistir bajo esas reglas. El experimento corresponde a sociedades de juguete diseñadas a medida y no mide creencias humanas.

Fuente: https://arxiv.org/abs/2612.28195

## Economía y trabajo

**La CBO prevé una contratación más lenta junto con el crecimiento del PIB.** Su previsión, publicada por Fortune, sitúa el crecimiento de 2027 en el 2,2 % y la creación mensual de empleo en 44 000 puestos, por debajo de los 66 000 estimados para 2026. Por separado, un estudio teórico del NBER explica por qué automatizar las tareas centrales de un empleo podría comprimir los salarios, mientras que automatizar las tareas periféricas podría aumentar la prima por especialización.

Fuentes: https://fortune.com/2026/12/18/cbo-economic-forecast-2027-inflation-fed-rate-hikes-labor-force/, https://www.nber.org/papers/w36136

**Un estudio escolar vincula la compra de herramientas de IA para docentes con mejoras posteriores en los exámenes.** Los distritos que adoptaron estas herramientas ganaron 0,066 desviaciones estándar al cabo de dos años, o 0,136 en los centros de secundaria básica. El documento de trabajo compara el momento de adopción en lugar de asignar las herramientas al azar. Por separado, el organismo de reciclaje profesional de Hong Kong prevé ofrecer cursos gratuitos de introducción a la IA a más de 40 000 trabajadores.

Fuentes: https://www.nber.org/papers/w36146, https://www.scmp.com/news/hong-kong/hong-kong-economy/article/3378608/over-40000-workers-get-free-ai-courses-under-rebranded-retraining-body

**Lo que compra un token depende del trabajo que viene después.** El director financiero de Micron asegura que la empresa controla el gasto por empleado y espera que los costes suban a medida que el personal aborde más problemas. El ingeniero Joseph Smarr estima que en Shopify alrededor del 80 % de sus tokens se destinaron a mejorar el primer 20 % del resultado. Becca Carroll, de IDEO, observa que muchas empresas gastan con fuerza mientras mantienen intactos los flujos de trabajo antiguos. Son testimonios individuales.

Fuentes: https://www.theregister.com/systems/2026/12/18/micron-says-memory-prices-will-keep-rising-dram-supply-will-get-worse-and-its-sold-next-years-hbm-already/5317583, https://www.businessinsider.com/software-engineers-coding-agents-review-80-20-2026-12, https://fortune.com/2026/12/18/ideo-becca-carroll-ai-reinvent-work-not-efficiency/

**Un precio más bajo por token puede coexistir con una factura más alta.** Gartner recomienda medir el coste de una tarea completada porque un flujo de trabajo complejo puede requerir miles de pasos. Perplexity vende créditos de ingeniería a 100 por dólar sin revelar su equivalencia en tokens. IDC halló que, entre las empresas que planean aumentos sustanciales de presupuesto, alrededor del 40 % del gasto adicional refleja precios más altos.

Fuentes: https://www.cfodive.com/news/scaling-ai-requires-new-cost-playbook-gartner-says/886363/, https://www.theregister.com/ai-and-ml/2026/12/18/perplexitys-new-agent-collaborates-with-a-medley-of-models/5317816, https://www.theregister.com/on-prem/2026/12/18/techflation-will-swallow-much-of-next-years-it-budget-increases/5317619

**Anthropic restringirá la investigación sobre preentrenamiento en su próximo modelo insignia.** La empresa afirma que las solicitudes afectadas en sus aplicaciones pasarán a un modelo anterior, con una opción de adhesión voluntaria para los usuarios de la API. El alcance anunciado incluye trabajos sobre datos y arquitecturas en modelos de distintos tamaños. La mayor parte del trabajo en aprendizaje por refuerzo y kernels seguirá disponible bajo la política anunciada.

Fuentes: https://www.anthropic.com/news/expanding-safeguards-ai-research, https://news.ycombinator.com/item?id=50960304

**Los robots industriales afrontan el reloj además de la prueba de completar tareas.** Boston Dynamics informa de que Atlas completó el 98 % de las secuencias en Hyundai, pero trabajó a aproximadamente la mitad de la velocidad de producción y necesitó una intervención aproximadamente cada veinte minutos. FedEx afirma que sus robots de descarga manipularon casi un millón de paquetes desde octubre. Agility Robotics prevé 183 millones de dólares en gastos anuales frente a unos ingresos insignificantes. Informaciones procedentes de China describen robots de deshielo para líneas eléctricas en al menos nueve provincias. Estos despliegues miden tipos de trabajo distintos.

Fuentes: https://www.therobotreport.com/boston-dynamics-targets-2x-speed-improvement-after-atlas-pilot/, https://www.supplychaindive.com/news/fedexs-peak-season-operations-receive-a-helping-hand-from-robots/885927/, https://www.sec.gov/Archives/edgar/data/2074973/000143774926040038/ex_1059412.htm, https://www.therobotreport.com/agility-robotics-expects-183m-in-expenses-in-2026-with-negligible-revenue/, https://www.scmp.com/economy/china-economy/article/3378564/winter-warriors-chinas-ai-guided-robots-drones-battle-ice-power-demand-hits-records

## Lo que la gente está construyendo

**Unsloth y MLX abordan límites distintos de la memoria local.** La configuración de Unsloth para DeepSeek emplea 64 GB de memoria principal y gráfica combinadas más 233 GB de SSD. MLX 0.33 añade guardado automático de puntos de control y fusión en compilador para el entrenamiento. Hacer que un modelo quepa en local todavía puede depender de un almacenamiento rápido.

Fuentes: https://github.com/unslothai/unsloth/releases/tag/v0.1.935-beta, https://github.com/unslothai/unsloth/releases/tag/v0.1.937-beta, https://github.com/ml-explore/mlx/releases/tag/v0.33.0

**DuckIR integra filtros SQL dentro de la búsqueda vectorial.** El equipo del CWI informa de búsquedas filtradas 10–104 veces más rápidas en una sola máquina con un millón de incrustaciones (*embeddings*). Sin filtros, la mejora con un recall@10 de 0,95 fue de 1,7 veces. La construcción del índice tardó 11 segundos frente a 250 en duckdb-vss. Los autores describen la extensión como software en fase alfa.

Fuentes: https://news.ycombinator.com/item?id=50877572, https://github.com/cwida/DuckIR

**Dos proyectos facilitan la revisión del trabajo generado.** Dropshelf conserva versiones de páginas creadas por agentes y vincula comentarios a puntos concretos. Cinetic v3 ofrece a un agente de programación controles para cronometrar una secuencia de vídeo, ponerle música e inspeccionar el renderizado. Ambos dejan visible el trabajo intermedio para su inspección.

Fuentes: https://news.ycombinator.com/item?id=50904331, https://github.com/dropshelf/dropshelf, https://github.com/Leonxlnx/cinetic/releases/tag/v3.0.0

**Las herramientas para agentes sacan los permisos fuera de la conversación. veriDSH comprueba que una aprobación tardía no pueda reactivar una operación cancelada.** Prison aísla cada proyecto en una micromáquina virtual y guarda las credenciales en un proxy. AgentWAF revisa las llamadas a servidores MCP e informa de una latencia mediana en caliente de 0,26 ms para el tráfico local de entrada y salida estándar en sus propias pruebas.

Fuentes: https://github.com/vharness/veriDSH, https://github.com/gjazali/prison, https://github.com/vivekparikh-ideas/agentwaf

**Una red más pequeña puede describir otra mayor.** La demostración DAWG de Brian Guarraci genera pesos de capas transformer a partir de códigos compartidos e informa de almacenar unas 10,3 veces menos parámetros que un modelo denso de la misma forma. Por separado, la charla de Sebastian Risi describe programas neuronales compartidos que deciden dónde hacer crecer nodos. El ahorro de almacenamiento por sí solo no mide la calidad de las predicciones.

Fuentes: https://galatheus-labs.github.io/dawg/paper/tutorial.html, https://www.youtube.com/watch?v=h2Wq-v9WfUs

**WikiTV convierte un artículo de Wikipedia en un episodio.** El lector elige entre 22 estilos de programa y puede continuar o descargar el resultado. La demostración promete un primer fotograma en unos quince segundos, pero no ofrece costes de producción ni un inventario detallado de modelos.

Fuentes: https://news.ycombinator.com/item?id=50916764, https://television.wiki/

**Cuddle-1 mide qué ocurre cuando dos voces se superponen.** En la pequeña evaluación de sus desarrolladores, el modelo cedió el turno ante una interrupción el 81,8 % de las veces y empezó demasiado pronto en 55 de 137 intercambios. Recuperó un dato a partir del habla en siete de dieciséis pruebas, frente a trece a partir de texto. El acceso requiere solicitud, sin pesos públicos ni código para repetir la prueba.

Fuente: https://taicu.org/cuddle

## Para leer

**Dos informes técnicos ponen cifras al trabajo desperdiciado.** Un adaptador de Hugging Face utilizó un 21 % menos de tokens de salida por intento resuelto con un nivel de razonamiento alto en su prueba. Un equipo de tecnología de voz redujo el tiempo mediano de procesamiento de un minuto de audio de 16,445 a 12,916 segundos en una sola GPU; las muestras decodificadas coincidieron en los 232 fragmentos. Una medición corresponde a tokens y la otra a tiempo transcurrido.

Fuentes: https://huggingface.co/blog/qwen4-harness-adapters, https://pytorch.org/blog/capturing-a-diffusion-trajectory-in-a-cuda-graph-inside-a-running-speech-service/

**Mantener reproducible el trabajo de un agente exige algo más que una especificación.** El proyecto Exact, de Charlie Cheever, acumuló unas 2000 especificaciones en Markdown enlazadas entre sí y 5600 confirmaciones (*commits*) en noviembre. Google informa de que las ejecuciones repetidas de una misma habilidad oscilaron entre el 47 % y el 68 % de éxito, una variación suficiente para restar fiabilidad a las comparaciones basadas en una sola ejecución.

Fuentes: https://newsletter.pragmaticengineer.com/p/exact-deepdive, https://developers.googleblog.com/self-evolving-ai-in-practice-six-emerging-enterprise-patterns/

**OpenAI explica cómo ChatGPT construye interfaces mientras responde.** El servidor compila una mezcla de Markdown, JSX y JavaScript a medida que llegan los tokens, y el cliente la ejecuta de forma aislada. Las primeras pruebas duplicaron con creces el uso de CPU del servidor; el equipo afirma que la optimización redujo el coste añadido a un porcentaje bajo de un solo dígito.

Fuente: https://openai.com/index/how-we-built-intelligent-ui

**¿Quién revisa el trabajo cuando un agente termina?** Timothy B. Lee señala que el gráfico de programación de METR utiliza un umbral de éxito del 50 % y un conjunto reducido y costoso de referencias humanas. Mike Cannon-Brookes, de Atlassian, asegura que la IA escribió alrededor del 70 % del código integrado en octubre. Ni el gráfico ni la proporción de código integrado indican a un mantenedor cuánto sobrevivirá a la revisión y al uso real.

Fuentes: https://www.understandingai.org/p/the-rapid-pace-of-ai-progress-is, https://latent.space/p/atlassian/, https://www.youtube.com/watch?v=5AC_gIAjrtg

## Hacker News

**La salida de Neel Nanda reaviva el debate sobre el ritmo de la investigación.** Los participantes comentaron una declaración atribuida al responsable saliente de interpretabilidad de Google DeepMind tras tres años en el cargo. El hilo interpreta su preocupación por el calendario del campo, pero no aporta ninguna medición independiente del progreso.

Fuentes: https://news.ycombinator.com/item?id=50956920, https://twitter.com/NeelNanda5/status/2134011578966216936

**Mantenedores y suscriptores perciben costes distintos por la programación con IA.** El mantenedor de libjpeg-turbo informa de unas 300 horas sin financiación en seis meses y de un repunte de informes de baja calidad. Otros lectores compararon los límites compartidos de ChatGPT y Codex; un diseñador industrial señaló que una sola tarea consumió el 20–30 % de su cuota mensual de Astra. Las cargas individuales y los límites de suscripción dificultan comparar estas anécdotas.

Fuentes: https://news.ycombinator.com/item?id=50951802, https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959, https://news.ycombinator.com/item?id=50906936, https://news.ycombinator.com/item?id=50899404

**Los lectores cuestionaron qué miden las pruebas de aceleradores de escritorio.** Google informa de una velocidad 1,5 veces mayor y un consumo energético 13,2 veces menor al resumir documentos con el Neural Engine del M4 Pro frente a su GPU. Los comentaristas señalaron que la carga está dominada por la entrada. En otro hilo, un probador informó de un bloqueo inmediato en un kernel antiguo con una nueva capa de compatibilidad en Rust para GPU de AMD.

Fuentes: https://news.ycombinator.com/item?id=50952346, https://news.ycombinator.com/item?id=50906026

**La revisión por pares y las licencias de software plantearon quién puede hacer cumplir una norma.** Un profesor distinguió el control de calidad, el reconocimiento, la comunidad y la visibilidad como funciones en competencia dentro de los congresos. En otra discusión, varios programadores debatieron los costes de hacer cumplir las licencias cuando el código se utiliza para entrenamiento. Las respuestas reflejan experiencia personal e interpretaciones.

Fuentes: https://news.ycombinator.com/item?id=50953837, https://news.ycombinator.com/item?id=50954030

**Varios comercios habrían retirado juguetes con chatbots tras pruebas de consumidores.** Los comentaristas debatieron respuestas preocupantes descritas en un informe de Associated Press. El hilo ofrece poca base para estimar con qué frecuencia se producen esas respuestas en los distintos productos.

Fuente: https://news.ycombinator.com/item?id=50955160

## YouTube

**Tres charlas analizan qué estructura puede extraer un sistema de aprendizaje.** Tatsunori Hashimoto, de Stanford, contrasta las ventajas teóricas de la profundidad con construcciones frágiles. Andrew Gordon Wilson explica por qué la información disponible para un aprendiz depende de sus límites computacionales. Julian Gould muestra un clasificador basado en gzip e informa de una precisión cercana al 90 % para un detector de texto relacionado en su prueba.

Fuentes: https://www.youtube.com/watch?v=yKqgZnT3OSk, https://www.youtube.com/watch?v=YhjEZ2zoChE, https://www.youtube.com/watch?v=h4Nv7EFk73U

**Exa muestra un agente personal de búsqueda.** Jakub Hojsan combina extractos de búsqueda de Exa con OpenRouter, acceso al navegador, memoria y mensajería en un proyecto inicial. El taller es una demostración comercial de la integración.

Fuente: https://www.youtube.com/watch?v=ENfIOhcxbWg

**El responsable financiero de Rillet explica el objetivo de cerrar libros sin esperar a fin de mes.** Stephen Hedlund describe la conciliación automatizada y los precios por resultados. El episodio presenta la visión del proveedor de ERP sobre las operaciones financieras.

Fuente: https://www.youtube.com/watch?v=d9FTQ-XpCkA

**Dos entrevistas examinan barreras profesionales e institucionales.** La filósofa Charlotte Blease analiza la reticencia de los médicos a adoptar herramientas de diagnóstico. La codirectora ejecutiva de Langdock, Judith Dada, defiende en una entrevista en alemán una infraestructura de cómputo europea más sólida. Ambas exponen argumentos sobre la adopción más que evaluaciones comparativas.

Fuentes: https://www.youtube.com/watch?v=RV6AXzK_tEo, https://www.youtube.com/watch?v=wq5tCG3sl-s

## En breve

**Dos acusaciones afectan a consejos de IA en situaciones delicadas.** Una madre de Maryland demandó a Google por los consejos que Gemini habría dado a su hija adolescente. Por separado, Bloomberg informó de la preocupación de un denunciante por una nueva herramienta de gestión de retrasos de la FAA. La información disponible no detalló la respuesta de la agencia ni el diseño de la herramienta.

Fuentes: https://arstechnica.com/tech-policy/2026/12/mom-sues-google-says-gemini-urged-teen-daughter-to-run-away/, https://www.bloomberg.com/news/articles/2026-12-18/whistleblower-alleges-new-faa-ai-tool-jeopardizes-flight-safety

**Dos decisiones inciden en cómo el público puede fiscalizar sistemas automatizados.** Bloomberg informa de un revés para Tesla en su recurso contra la resolución de California sobre la publicidad de Autopilot. Según 404 Media, Flock eliminará el 1 de enero los registros de auditoría anteriores a 2025 y conservará durante dos años los registros más recientes de búsqueda y vídeo, lo que reduce el historial disponible sobre el uso policial.

Fuentes: https://www.bloomberg.com/news/articles/2026-12-19/tesla-falters-in-california-dmv-fight-over-autopilot-marketing, https://www.404media.co/flock-to-delete-records-that-show-what-cops-use-flock-for/

**Los proveedores de chips negocian quién posee los servidores y suministra la memoria.** Bloomberg informa de que Nvidia propuso conservar la propiedad de los sistemas Vera Rubin en el extranjero. Reuters publica que Huawei quiere enviar dos millones de chips de IA en 2027, muy por encima de la cifra que la memoria nacional de alto ancho de banda podría respaldar. Otras informaciones señalan que los compradores chinos buscan reducir sus compras de memoria bajo los contratos vigentes. Las propuestas y objetivos no están confirmados.

Fuentes: https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-will-charge-usd5-per-gpu-hour-to-rent-ai-servers-to-its-customers-instead-of-selling-them-to-curb-smuggling-to-china-cloud-providers-will-get-a-cut-of-usd3-per-hour-and-profit-sharing-above-usd8-but-nvidia-reportedly-retains-hardware-ownership, https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000, https://www.tomshardware.com/pc-components/dram/chinese-ai-hyperscalers-seek-to-reduce-memory-purchases-under-long-term-commitments-3d-nand-and-dram-demand-sinks-due-to-tight-us-chip-export-restrictions

**La energía y los permisos marcan calendarios distintos para los centros de datos.** Bloomberg informa de un retraso de tres meses en un gasoducto para una instalación de Oracle en Nuevo México y de planes de Amazon para respaldar un proyecto nuclear en Pensilvania. En Carolina del Sur, el condado de Spartanburg aprobó tres proyectos por debajo de 65 MW tras conceder excepciones a su moratoria, según 404 Media.

Fuentes: https://www.bloomberg.com/news/articles/2026-12-18/oracle-openai-data-center-gas-pipeline-delayed-for-three-months, https://www.bloomberg.com/news/articles/2026-12-19/amazon-plans-to-back-vistra-nuclear-project-in-pennsylvania, https://www.404media.co/south-carolina-county-bypasses-moratorium-approves-3-new-data-centers/

## Negocios en breve

**Accenture registró 19 440 millones de dólares en ingresos trimestrales.** Los ingresos crecieron un 4 % en dólares y las contrataciones aumentaron un 2 %, hasta 21 450 millones de dólares. La empresa no desglosó los ingresos procedentes de la IA, lo que limita lo que los inversores pueden inferir sobre su aportación.

Fuente: https://www.sec.gov/Archives/edgar/data/1467373/000146737326000056/q1fy27earnings8-kexhibit.htm

**Dos bancos proyectan ingresos anuales de un billón de dólares para Anthropic en 2031.** Tanto JPMorgan como Wells Fargo participaron en la salida a bolsa (OPV) de la empresa. Sus precios objetivo de 175 y 150 dólares y sus estimaciones de ingresos son previsiones de analistas.

Fuente: https://techcrunch.com/2026/12/18/anthropic-wants-to-pace-ai-development-wall-street-is-betting-on-acceleration/

**Las entidades financieras discrepan sobre el lugar que corresponde a las personas en los flujos de trabajo con IA.** El Financial Times informa de que los usuarios de Robinhood que operan con Grok pueden desactivar los controles humanos. El máximo responsable de AXA sostiene que la demanda de trabajadores podría aumentar con la adopción de la IA. Ambas noticias solo estaban disponibles a nivel de titular.

Fuentes: https://www.ft.com/content/19e602c3-bd41-4c7c-9541-901cce97d725, https://www.ft.com/content/c95a7bdb-4f0d-4bc4-a3bb-4d0b9cf41b2e
