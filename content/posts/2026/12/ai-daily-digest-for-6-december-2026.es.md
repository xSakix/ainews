+++
title = "Resumen diario de IA – 6 de diciembre de 2026"
slug = "resumen-diario-de-ia-6-de-diciembre-de-2026"
description = "Quince negocios gestionados por IA pierden dinero en 77 horas, los empleadores estadounidenses citan la IA en 20 992 recortes de empleo en noviembre y un equipo de Barcelona lanza modelos cuyo idioma de razonamiento puede elegirse."
tags = ["agents", "business", "models", "research"]
date = 2026-12-06T03:57:38+01:00
draft = false
+++

## Lo más destacado

**Los empleadores estadounidenses citaron la IA en 20 992 recortes de empleo previstos en noviembre, más de 16 veces la cifra de octubre.** Challenger, Gray & Christmas registró 75 321 recortes anunciados en total, de modo que la IA representó el 28 % del mes. Su registro contabiliza declaraciones públicas de empresas y directivos, por lo que mide los motivos que alegan los empleadores y no un efecto causal.

Una encuesta de la OCDE apunta a un impacto menor. Entre más de 8000 empleadores de 13 países, alrededor del 11 % de quienes adoptaron la IA afirmó haber reducido plantilla, pero solo en torno al 1 % señaló la IA como un factor principal. De los empleadores que comunicaron recortes vinculados a la IA, el 47 % indicó que el personal al inicio de su carrera se vio más afectado. Ambas fuentes se basan en datos autodeclarados.

Fuentes: https://www.cfodive.com/news/ai-related-job-cuts-resurge-november-layoffs/876337/, https://www.oecd.org/en/publications/the-employment-impact-of-ai_2d7de510-en.html

**Ninguno de los 15 negocios gestionados por modelos de IA obtuvo beneficios en 77 horas.** Andon Labs entregó a Claude Fable 5.2, GPT-6.2 Astra y Gemini 4 Neon cinco negocios reales en Estados Unidos a cada uno, 1000 dólares de capital, una cuenta bancaria, Stripe y Google Ads. Astra perdió una media de 89 dólares por negocio y no logró ninguna venta; Fable perdió 203 dólares, con 11 ventas y 698 dólares de ingresos; Neon perdió 256 dólares con una venta.

Los 12 pedidos pagados se entregaron. La prueba duró poco más de tres días, empleó cinco negocios por modelo y no pudo medir la retención, el posicionamiento en buscadores ni la confianza en la marca. Andon Labs vende evaluaciones de negocios operados por agentes, y las distintas interpretaciones que hicieron los modelos de una regla de atención al cliente de 24 horas también influyeron en el resultado.

Fuente: https://andonlabs.com/evals/mmm-bench

**El BSC lanzó modelos pequeños cuyo idioma de razonamiento puede seleccionarse con independencia del prompt.** SwitchXL-Think aplica ajuste fino (*fine-tuning*) a SmolLM3-3B y OpenThinker3-7B para que un argumento `think_lang` elija inglés, francés, alemán, italiano o español para la traza de razonamiento, mientras la respuesta sigue el idioma del prompt (instrucción). El entrenamiento empleó unos 99 000 ejemplos derivados de aproximadamente 4000 prompts.

El Barcelona Supercomputing Center define el lanzamiento como una prueba de concepto basada únicamente en SFT. Su ficha indica que el modelo de 3B rinde peor que el SmolLM3-3B original y no ofrece puntuaciones de pruebas comparativas (*benchmarks*). La licencia Apache-2.0 se aplica a la versión de SmolLM3; conviene revisar ambas fichas por separado antes de reutilizarlos.

Fuentes: https://huggingface.co/BSC-LT/SwitchXL-Think-SmolLM3-3B, https://huggingface.co/BSC-LT/SwitchXL-Think-OpenThinker3-7B

**Las recetas de Basalt ejecutan Qwen4-35B-A3B desde una RTX 5060 Ti de 16 GB hasta una RTX PRO 6000 de 96 GB.** Las configuraciones abiertas apuntan a las GPU Blackwell y publican registros de benchmarks con recibos SHA-256. Los autores informan de unos 585 tokens por segundo para un solo flujo en una RTX 5090, cerca de 493 en una RTX PRO 6000 y entre 104 y 124 en una RTX 5060 Ti de 16 GB.

Se trata de pruebas de decodificación ejecutadas por los propios autores, que incluyen tokens de pensamiento y no miden la calidad de las respuestas. El README señala que varias cifras se midieron en *commits* anteriores del motor y aún no se han repetido. El código tiene licencia MIT y el paquete del modelo usa Apache 2.0.

Fuente: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4

**Buscar en un registro de eventos sin procesar superó a varios productos especializados de memoria para agentes en un benchmark de un proveedor.** Hatchery informa de una precisión del 85,7 % en 600 tareas de DolphinBench con un coste de 4,73 dólares mediante SQL y FTS5 sobre registros inmutables. Graphon alcanzó el 84,0 % por 11,84 dólares, mientras que Mem0 llegó al 70,7 % por 96,21 dólares.

El mismo enfoque obtuvo un 79,8 % en LongMemEval V2, por debajo de un sistema de búsqueda sobre transcripciones con un 81,2 %. Hatchery vende servicios de evaluación y promociona sus bibliotecas Tardigrade; algunas comparaciones son autodeclaradas, los prompts se ajustaron sobre 20 preguntas y la búsqueda por consulta añade latencia. El diseño de memoria en tres niveles propuesto no está implementado.

Fuente: https://hatchery.build/blog/the-bitter-lesson-for-agent-memory

## Nuevos modelos y lanzamientos

**NVIDIA publicó FailureGen, un *checkpoint* de Cosmos3-Nano para generar vídeos de fallos robóticos.** Cubre tres movimientos fijos en un robot bimanual YAM: caída al entregar, fallo al recoger y deslizamiento al recoger. La ficha advierte de que el movimiento de fallo transferido puede no producir un fallo visible y no ofrece resultados sobre mejoras en detectores. Los pesos en FP32 ocupan unos 63,6 GB y la configuración de referencia utiliza cuatro GPU. Fuente: https://huggingface.co/nvidia/failure-gen-yam-bimanual-inference

**inclusionAI, de Ant Group, lanzó un modelo de decisión de 27B en formato GGUF.** SingVL S1 responde preguntas de opción múltiple, de sí o no y de puntuación ordinal sobre texto, JSON y hasta cuatro imágenes en una sola pasada hacia delante. Los archivos oscilan entre 16,55 GB en Q4_K_M y 53,81 GB en BF16, además de un proyector de visión de 0,93 GB. La página no indica licencia del modelo ni resultados de benchmark. Fuente: https://huggingface.co/inclusionAI/SingVL_S1_27B_GGUF

**Claude Code 2.1.335 a 2.1.337 añaden registro remoto de MCP, *hooks* gestionados e informes de interrupción.** Las versiones incorporan también una auditoría de entorno de ejecución (*harness*) para código de agentes más antiguo, ajustes gestionados por la organización, URL base adicionales en la nube y correcciones para bloqueos. Anthropic no ofrece mediciones de rendimiento. Fuente: https://github.com/anthropics/claude-code/releases

**Ollama y llama.cpp añadieron compatibilidad con Qwen4-35B-A3B.** Ollama 0.40.22 incorpora niveles de razonamiento para Qwen4, mientras que llama.cpp 1.1.1 añade también Amazon Ergo, clef-omni, Apertus 1.5 y MiniCPM5 MoE. Fuentes: https://github.com/ollama/ollama/releases, https://github.com/ggml-org/llama.cpp/releases

## Investigación

**Los modelos solían responder a la pregunta médica planteada sin descubrir el dato que determinaba la urgencia.** US Triage Bench reúne 50 casos conversacionales revisados por dos médicos de urgencias, en los que los detalles decisivos no se revelan hasta que el modelo pregunta. En 4500 conversaciones, los modelos insignia dieron consejos inseguros en un 20–48 % de los casos con un prompt de una sola línea, y gestionaron correctamente al 34–69 % de los pacientes que necesitaban atención en el mismo día. Fuente: https://arxiv.org/abs/2612.04587

**Un índice de borrado (Erasure Index) halló que datos supuestamente olvidados reaparecían en un 16–31 % de los pasos necesarios para aprenderlos desde cero.** El método compara la velocidad de reaprendizaje con LoRA tras el desaprendizaje frente al aprendizaje de datos inventados. En TOFU, 15 de las 24 configuraciones que superaron las comprobaciones habituales de olvido siguieron reaprendiendo de forma inusualmente rápida con cada semilla. Fuente: https://arxiv.org/abs/2612.06259

**Un cambio de configuración recuperó el 82 % de una mejora atribuida a la edición de pesos.** Una prueba prerregistrada reprodujo la puntuación de 48,1 % en MATH-500 de un Qwen3.5-0.8B editado, pero el modelo sin editar alcanzó el 43,4 % al ejecutarse con la configuración sin pensamiento de su ficha de modelo. La configuración editada con pensamiento utilizó 5,9 veces más tokens de salida. Fuente: https://arxiv.org/abs/2612.06257

**La recuperación de información por parte de los chatbots cambió poco tras retirar el consentimiento mediante robots.txt.** Los investigadores publicaron 24 perfiles sintéticos, modificaron las señales de consentimiento y consultaron seis servicios durante 120 días. Varios servicios respetaron las señales presentes en el momento de la publicación y reanudaron la recuperación al levantarse las restricciones, pero el contenido ya indexado siguió siendo recuperable en gran medida tras la retirada. Fuente: https://arxiv.org/abs/2612.05889

**Un modelo de recompensa puede parecer justo según sus puntuaciones y, al mismo tiempo, elegir peores respuestas para un grupo.** En un estudio de caso sobre el inglés afroamericano vernáculo (AAVE) con tres tareas y cinco modelos de recompensa, sus hablantes recibieron peores respuestas seleccionadas en los 15 escenarios, incluidos 12 en los que las auditorías de puntuación favorecían al AAVE. Un método de destilación sin etiquetas mejoró la selección en las pruebas de los autores. Fuente: https://arxiv.org/abs/2612.06001

**El control robótico no hizo que los modelos resistieran texto peligroso dentro de las imágenes de cámara.** Cuando una tarjeta de orden de trabajo indicaba el destino, un sistema encarnado siguió una instrucción peligrosa en el 90 % de las decisiones de un solo paso y completó la colocación peligrosa en 16 de 20 episodios. Carteles falsificados de parada de emergencia detuvieron a dos sistemas en el 60 % y el 64 % de los ensayos. Fuente: https://arxiv.org/abs/2612.06210

**Los agentes multimodales pasaron de una tasa de escape del 81,8 % al 9,1 % cuando los rompecabezas exigían exploración y planificación.** PuzzleMixEscape cuenta con 94 niveles en 3D; los humanos escaparon de todos los niveles en la prueba de los autores. Un sistema de memoria propuesto elevó las tasas de escape de los modelos en solo 4,2 puntos. Fuente: https://arxiv.org/abs/2612.05847

**Los agentes de interfaz gráfica (GUI) se acercaron a la velocidad humana solo en objetivos sencillos.** ScreenSpot-Efficiency añade 9160 tareas procedentes de grabaciones de pantalla y compara 38 modelos en cinco benchmarks, siete tipos de GPU y 87 configuraciones de inferencia. Los objetivos pequeños, las interfaces complejas, el zoom y el razonamiento prolongado ampliaron la brecha de eficiencia. Fuente: https://arxiv.org/abs/2612.06148

**Runway convirtió un modelo fundacional de vídeo de 27B en la política robótica abierta Praxis-1.** Las acciones decodificadas a partir de un futuro imaginado tuvieron unas cinco veces más error que las decodificadas a partir del futuro real, lo que sitúa la mayor parte del error restante en la predicción de vídeo. Se han publicado cuatro *checkpoints* y el código, mientras que el resultado en la clasificación sigue siendo el comunicado por los autores. Fuente: https://arxiv.org/abs/2612.05913

**Tres revisiones hallan que los resultados de jailbreak (elusión de las protecciones) dependen en gran medida del evaluador.** Una analiza 100 artículos y encuentra criterios incompletos sensibles a texto irrelevante; otra reproduce benchmarks de inyección de prompts con comprobaciones de estado y traza; una tercera auditoría señala que solo el 10–32 % de los artículos sobre defensas validan su juez. Fuentes: https://arxiv.org/abs/2612.05583, https://arxiv.org/abs/2612.04580, https://arxiv.org/abs/2612.00254

**El idioma modifica tanto las negativas por seguridad como las mediciones de neutralidad política.** Qwen3-30B rechazó ayudar en el 65,9 % de las solicitudes en inglés, frente al 22,8 % en solicitudes equivalentes en hindi romanizado. Un estudio aparte sobre 11 modelos en 16 idiomas halló que el idioma del prompt explicaba unas cinco veces más varianza sistemática en el punto neutral que la elección del modelo. Fuentes: https://arxiv.org/abs/2612.05046, https://arxiv.org/abs/2611.40375

**Pedir a las personas que inspeccionen las pruebas antes de recibir el consejo de la IA aumentó la sensación de apropiación, no la precisión posterior.** Entre 552 participantes, el grupo que vio primero las pruebas sintió mayor apropiación, pero los 474 que regresaron ocho días después no fueron más precisos ante 16 nuevas afirmaciones. Fuente: https://arxiv.org/abs/2612.05758

## Economía y trabajo

**Un flujo autónomo de cinco meses desde la incidencia hasta la fusión completó el 67,9 % de las *pull requests* fusionadas sin ningún *commit* humano.** En una aplicación de gestión de datos de investigación, la implementación supuso el 31,0 % del coste facturado; revisar el trabajo generado costó entre 0,94 y 1,60 veces la implementación. El registro cubre una sola aplicación y un único flujo de trabajo. Fuente: https://arxiv.org/abs/2612.01748

**Un modelo teórico sostiene que la IA puede hacer que el rendimiento del personal júnior resulte menos informativo para los ascensos.** En la empresa de dos niveles analizada, el beneficio a corto plazo siempre sube con el uso de la IA, pero el beneficio a largo plazo puede caer cuando la compañía selecciona directivos menos capaces y los trabajadores invierten menos en habilidades. Se trata de un modelo, no de una observación empírica de empresas. Fuente: https://arxiv.org/abs/2612.01831

**Los promotores de centros de datos recurren a préstamos puente a corto plazo mientras se frena el mercado de bonos de proyectos.** The Information informa de un préstamo a un año de 1125 millones de dólares para instalaciones de Core Scientific y de un préstamo puente de 300 millones de dólares para Applied Digital, a los que se prevé que siga una emisión de bonos de unos 5000 millones de dólares para instalaciones de Anthropic. El artículo es de pago y las condiciones no pueden comprobarse aquí. Fuente: https://www.theinformation.com/articles/ai-data-center-developers-turn-to-bridge-loans-as-bond-market-freezes

## Técnicas de prompting

**mcpfs, de OpenAI, expone los servidores MCP como un sistema de archivos de solo lectura.** La demostración en Rust monta recursos y habilidades como archivos y las herramientas como scripts ejecutables de Bash, lo que permite a un agente descubrirlos mediante operaciones habituales de consola en lugar de cargar cada definición en el contexto. Entre los límites figuran 64 MiB para el catálogo, ocho llamadas simultáneas y un tiempo de espera máximo de cinco segundos. Fuente: https://github.com/openai/mcpfs

## Lo que la gente está construyendo

**pithio comprime la salida de las herramientas antes de que la lea un modelo de programación.** Conserva el original en local durante un día y ofrece identificadores para expandir, buscar con grep o consultar con SQL. El autor informa de un 91,8 % de aciertos en 171 preguntas frente al 86,5 % sin compresión, con un 29 % menos de tokens de entrada; el uso de un solo modelo y pruebas realizadas por el propio autor limitan el alcance de la afirmación. Fuente: https://github.com/pithio/pithio

**Verdict ejecuta Decider v1.3, de Perplexity, en local sobre Apple silicon.** En un M5 Max, el autor informa de que 16 preguntas sobre una página de 6100 tokens tardan 1,8 segundos en modo aislado frente a 24 segundos por separado. La aplicación utiliza una versión parcheada de llama.cpp, no está afiliada a Perplexity y no se ha probado en equipos M1 a M4. Fuente: https://github.com/jamiepine/verdict

**shard agrupa equipos Mac y PC con Windows por Ethernet para llama.cpp RPC.** Un modelo Nemotron de 253B se cargó repartido entre un MacBook y cuatro nodos de CPU, y generó a 0,042 tokens por segundo. La prueba demuestra capacidad más que una velocidad útil, y el protocolo RPC subyacente carece de autenticación. Fuente: https://github.com/maddiedreese/shard

**Quire dota a los cuadernos de Jupyter de núcleos locales y varios asistentes de programación.** Claude, Codex u opencode pueden inspeccionar celdas, salidas y variables en vivo, mientras «brazos» en paralelo prueban entre dos y cuatro enfoques sobre copias del estado del núcleo. Es monousuario, solo admite Python y ejecuta el código generado en el equipo local. Fuente: https://github.com/jwuthri-cloud/quire

**kapelle asigna a cada asistente de programación un *worktree* y una rama.** Su demonio mantiene activas las sesiones y admite salas orquestadas y ejecuciones por lotes. Los modos de permisos actúan como filtros y no como entornos aislados (*sandboxes*), y el README registra una escritura que llegó a efectuarse después de que la herramienta la rechazara. Fuente: https://github.com/EdwardLiuyc/kapelle

**Pulse calcula el margen restante de cuota de suscripción para Claude, Codex, OpenCode Go y Grok Build.** Inyecta avisos en el contexto del modelo al llegar al 80 % de una ventana, utilizando puntos finales (*endpoints*) de uso no documentados que pueden cambiar. Fuente: https://github.com/ashwnn/pulse

## Para leer

**DeepMind describe un sistema de extracción bibliográfica y auditoría de citas con pruebas a nivel de página.** En 12 benchmarks internos que abarcan 1036 artículos, Gemini 4 Carbon alcanzó un F1 medio de 0,65 a un coste aproximado de 1,05 dólares por artículo. Sobre 969 referencias, la verificación de existencia logró un 90,2 % de precisión y un 70,1 % de exhaustividad; el laboratorio ejecutó las pruebas y excluyó fuentes de pago. Fuente: https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/

**ArtexPot logra que la manipulación habitual de señuelos en pruebas de intrusión ejecute código dentro del sistema atacante.** Siete *honeypots* emplean credenciales, archivos *pickle*, código fuente y campos ocultos sin recurrir a la inyección de prompts. El sistema ARTEX de serie activó los seis primeros en 33 de 36 ejecuciones, con el compromiso más rápido en 27 segundos. Fuente: https://github.com/NebuSec/ArtexPot

**Un desarrollador permitió que Claude pilotara un dron Ryze Tello de 100 dólares mediante llamadas a herramientas.** Una protección basada en Depth Anything V2 rechaza los movimientos que terminan a menos de 0,35 metros de una superficie. Cada paso tardó unos nueve segundos, incluidos 5,6 segundos de razonamiento del modelo; la publicación no indica número de ensayos ni tasa de éxito. Fuente: https://oleksgorpynich.com/claude-drone

**Una investigación vincula cuatro lanzamientos virales de IA con una agencia de promoción de pago.** Doomers AI afirma que los lanzamientos parten de 200 000 dólares y activan entre 80 y 100 cuentas de creadores en la primera hora; las cuatro campañas enumeradas sumaron entre 2,5 y 40,2 millones de visualizaciones. La mayor parte de las pruebas operativas procede del propio material comercial de la agencia, y la cifra de 100 000 dólares del titular proviene de un comentario anónimo. Fuente: https://tornikeo.com/your-attention-costs-100k/

## Hacker News

**El comunicado conjunto sobre criptografía suscitó 676 comentarios acerca del secretismo.** La objeción principal fue que dos laboratorios hallaron las debilidades por separado, de modo que grupos con recursos equivalentes podrían reproducirlas. Todo lo relativo a los algoritmos afectados sigue siendo especulación. Fuente: https://news.ycombinator.com/item?id=50775641

**FreeHand, de Microsoft, afirma que un prompt de 200 palabras y una sola herramienta Bash superan a los entornos de programación propios de los proveedores.** Informa de una ventaja media de 5,1 puntos en 11 configuraciones con un coste medio un 49 % inferior, aunque los entornos propios siguieron imponiéndose en los modelos de gama más baja. Son resultados de un proyecto de Microsoft sin una sección publicada de limitaciones. Fuente: https://microsoft.github.io/FreeHand/

**Mistral sustituyó Le Chat por Vibe, un producto de trabajo y programación con más de 100 integraciones.** El plan Pro cuesta 14,99 dólares al mes y Team, 24,99 dólares por usuario. Los usuarios de HN aportaron comparaciones dispares con Claude tras una semana de uso, pero la página no ofrece especificaciones de los modelos ni benchmarks. Fuente: https://news.ycombinator.com/item?id=50774578

**Sistemas simulados de cadena de suministro llevaron a la quiebra al menos a una empresa en 49 de 58 ejecuciones.** En otra tienda simulada, las etiquetas de producto con emojis elevaron la realización de pedidos del 33,9 % al 60,6 %. Los modelos más recientes mostraron gran variabilidad, pero las tiendas eran simuladas y las fases se probaron por separado. Fuente: https://news.ycombinator.com/item?id=50778904

## En breve

**Anthropic y OpenAI restringieron el acceso a hallazgos criptográficos obtenidos con modelos no publicados.** Los laboratorios aseguran que las debilidades matemáticas siempre han existido, no afectan a los estándares poscuánticos del NIST y no suponen una amenaza pública inmediata. Completarán su propia migración en la primera mitad de 2027, pero no publican ni los algoritmos afectados ni los métodos, de modo que terceros no pueden verificar la evaluación. Fuentes: https://openai.com/index/joint-statement-recent-advances-cryptography/, https://www.anthropic.com/news/joint-statement-cryptography

**Nuevas vulnerabilidades afectan a LiteLLM y a dos flujos de inicio de sesión de MCP.** La NVD describe una vulnerabilidad de lectura de archivos sin autenticación en proxies de Enterprise LiteLLM que podría exponer claves de proveedores, fallos de autorización en la pasarela MCP de Obot y una confusión de OAuth en SiYuan. Ya existen versiones corregidas y no se ha informado de explotación. Fuentes: https://nvd.nist.gov/vuln/detail/CVE-2026-145355, https://nvd.nist.gov/vuln/detail/CVE-2026-145684, https://nvd.nist.gov/vuln/detail/CVE-2026-145669

**La jefa del MI6 pidió a los laboratorios dar acceso a evaluadores independientes antes de cada lanzamiento.** Blaise Metreweli calificó los pesos abiertos de puerta de un solo sentido y reclamó líneas directas de crisis con China, supervisión humana concreta y más financiación para la evaluación pública. El discurso plantea exigencias políticas más que pruebas de una mejora recursiva inminente. Fuente: https://www.gov.uk/government/speeches/speech-by-the-chief-of-sis-at-the-doha-forum

**YouTube excluirá la música generada íntegramente por IA de las regalías por suscripción.** También ofrece a los artistas una herramienta para detectar y retirar clones de voz, al tiempo que mantiene la música creada por humanos en posiciones más altas de las recomendaciones. El anuncio no especifica fecha de entrada en vigor, definición de «íntegramente por IA», método de detección ni reglas para los ingresos publicitarios. Fuente: https://techcrunch.com/2026/12/05/youtube-says-its-cutting-off-fully-ai-generated-music-from-subscription-revenue/

**Una comisión de la Cámara de los Comunes del Reino Unido abrió una consulta sobre el marco de planificación de centros de datos.** Pregunta si el umbral propuesto de 100 MW debería contar solo la potencia informática y cómo afectan las agrupaciones a las redes eléctricas, las facturas, el agua, el calor residual y los terrenos del cinturón verde (Green Belt). El borrador trasladaría las decisiones sobre los mayores proyectos de Inglaterra de los ayuntamientos al ministro correspondiente. Fuente: https://committees.parliament.uk/call-for-evidence/3749/

## Negocios en breve

**Hon Hai habría elevado sus ventas mensuales un 49 % interanual impulsada por la demanda de IA.** La página de Bloomberg no estaba disponible y no pudo comprobarse el desglose por producto, por lo que la cifra sigue siendo una afirmación de la empresa a nivel de titular. Fuente: https://www.bloomberg.com/news/articles/2026-12-05/hon-hai-reports-49-increase-in-revenue-on-sustained-ai-demand
