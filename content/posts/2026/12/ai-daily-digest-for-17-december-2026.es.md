+++
title = "Resumen diario de IA – 17 de diciembre de 2026"
slug = "resumen-diario-de-ia-17-de-diciembre-de-2026"
description = "La Reserva Federal de Nueva York observa una presión persistente sobre los precios por la expansión de la IA. LinkedIn informa de un fuerte aumento en la contratación de ingenieros de IA y Google restringe el acceso a Gemini Titanium."
tags = ["business", "models", "research", "tools"]
date = 2026-12-17T04:06:19+01:00
draft = false
+++

## Lo más destacado

**Williams afirma que la expansión de la IA sostiene la inflación en Estados Unidos.**

El presidente de la Reserva Federal de Nueva York, John Williams, describió dos economías en su discurso del 15 de diciembre. La inversión en IA y el gasto de los hogares cuyas acciones se revalorizaron sostienen la demanda. La vivienda y la construcción ajenas a la IA siguen débiles. El crecimiento de la productividad avanza a un ritmo cercano al 2,75 %, frente a aproximadamente el 2,25 % desde 2019. El desempleo cayó de alrededor del 4,5 % al 4 % este año.

Con la inflación en el 3,75 %, Williams espera que la oferta en la industria de la IA tarde en alcanzar a la demanda. Considera que el crecimiento salarial es compatible con el objetivo de inflación del 2 % de la Reserva Federal y prevé que el desempleo baje al 3,75 % en 2028. La Reserva Federal subió su tipo de referencia un cuarto de punto la semana pasada, hasta el 4–4,25 %. El discurso refleja la interpretación de un responsable de política monetaria y no aísla cuánto aportó la IA a los precios o al empleo.

Fuente: https://www.newyorkfed.org/newsevents/speeches/2026/wil261215

**LinkedIn informa de un crecimiento del 71 % en la contratación de ingenieros de IA en Estados Unidos.**

Los empleadores estadounidenses contrataron ingenieros de IA a través de LinkedIn a un ritmo un 71 % superior en el tercer trimestre respecto al año anterior. La contratación general en Estados Unidos en la plataforma pasó la mayor parte de 2026 un 20–25 % por debajo de su ritmo previo a la pandemia. La empresa señala que las ofertas que exigen conocimientos de IA aumentaron alrededor de un 65 % en un año. Este requisito aparece en vacantes para responsables de marketing, diseñadores y asistentes administrativos.

A finales de año, la tasa de contratación en Estados Unidos en LinkedIn subió por fin en tasa interanual, el primer incremento de este tipo desde julio de 2022. El número de empleos por candidato también aumentó hasta mediados de noviembre. La economista jefa de LinkedIn considera que es demasiado pronto para hablar de recuperación. Ambas mediciones reflejan la actividad en la plataforma de la empresa, cuya población difiere de una encuesta representativa de los trabajadores estadounidenses.

Fuente: https://pulse.linkedin.com/research-and-trends/articles/look-back-at-2026

**Google limita Gemini Titanium a equipos de seguridad autorizados.**

El nuevo nivel Fairwind Beacon admite a operadores de infraestructuras críticas, gobiernos aliados e investigadores de seguridad autorizados tras una revisión adicional. El nivel habitual Fairwind sigue atendiendo a los equipos de defensa empresariales. Google informa de que Titanium halló 140 vulnerabilidades desconocidas hasta entonces en Chrome. Cinco grupos de investigación con acceso anticipado informaron de haber encontrado más de 100 fallos inéditos en 48 horas. Ninguno de los dos recuentos detalla la distribución por gravedad.

Google fija un precio de 6 dólares por millón de tokens de entrada y 30 dólares por millón de tokens de salida. Sus propias pruebas también identifican una debilidad en las salvaguardas. Los intentos de redirigir el modelo mediante instrucciones no fiables tuvieron éxito en el 65,3 % de sus pruebas de inyección de prompts. Las cifras de rendimiento y seguridad proceden de Google y sus socios. En un debate en Hacker News, equipos más pequeños cuestionaron si podrían cumplir los requisitos de acceso.

Fuentes: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/, https://news.ycombinator.com/item?id=50921547

**Gemini Live Duplex sigue escuchando mientras habla.**

Google lanzó dos modelos de voz y vídeo el 16 de diciembre. Live 1 admite más de 70 idiomas y 2000 voces en los niveles gratuito y de pago de la API. En las pruebas de Google completó el 88 % de las tareas en Tau-Bench 3.0 Voice, frente al 79,2 % de su predecesor. Duplex puede seguir una cámara o una pantalla a un fotograma por segundo mientras genera voz. En la demostración de Google va revisando sus conjeturas a medida que un dibujo toma forma.

Duplex obtuvo una media del 88,4 % en cuatro tareas de Full-Duplex-Bench que abarcan interrupciones, señales de escucha y voces simultáneas. La versión beta está ajustada principalmente para el inglés, limitada a adultos y sujeta a límites de concurrencia. Google advierte de que una señal de escucha puede sonar como una muestra de acuerdo con un discurso dañino. El anuncio ofrece un descuento del 95 % en las entradas almacenadas en caché, pero no indica la latencia medida ni el precio base.

Fuentes: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/, https://aistudio.google.com/docs/changelog

**Una herramienta de Lean ofrece a los agentes de programación un contraejemplo antes de intentar una demostración.**

El proyecto de código abierto formal pide a un agente de programación que describa una propiedad de una función pura en Lean 4. Su propio ejemplo afirma que duplicar cualquier número natural produce un número impar. El verificador devuelve el cero como entrada que lo refuta. El desarrollador puede examinar ese fallo antes de pagar por otro intento de escribir una demostración. La herramienta en sí no utiliza ningún modelo ni clave de API.

Si una demostración tiene éxito, la herramienta vuelve a comprobarla con un núcleo independiente. Eso establece algo preciso sobre la especificación que escribió el agente. Un requisito omitido, una diferencia entre el código fuente y su modelo matemático, o un cálculo de coma flotante representado mediante números racionales pueden seguir afectando al programa en ejecución. Además, instalar la biblioteca Mathlib requiere varios gigabytes.

Fuente: https://github.com/yamafaktory/formal

**Epoch gastó unos 4,5 millones de dólares en probar cómo resuelven los modelos problemas abiertos de matemáticas.**

Epoch AI asignó a dos modelos de OpenAI hasta 9600 dólares por problema de Erdős, 32 veces el presupuesto habitual de 300 dólares. En 68 problemas, los reintentos independientes aportaron poca mejora más allá de unos 1500–2500 dólares por problema. Un único agente que trabajaba durante más tiempo siguió mejorando, al igual que los equipos que compartían su trabajo. Cada aumento de diez veces en el gasto produjo aproximadamente el mismo número de soluciones adicionales.

Con GPT-6.2 Astra, 32 agentes igualaron la cuarta parte de los problemas resueltos por un solo agente trabajando durante tres semanas. Seis problemas no tenían ninguna solución publicada previamente y sus demostraciones se verificaron en Lean. Un intento de 300 dólares con el modelo más reciente también superó el mejor resultado de 9600 dólares del modelo anterior. Esa comparación abarca solo dos modelos lanzados con 75 días de diferencia. Los costes en intentos repetidos sobre el mismo problema variaron en un factor de dos a diez.

Fuente: https://epoch.ai/publications/inference-scaling-research-mathematics

## Nuevos modelos y lanzamientos

**Tres laboratorios ofrecen modelos que devuelven una puntuación de decisión.** Google cobra 0,10 dólares por millón de tokens de entrada para Gemini Decision 2 y nada por la salida. Informa de 120–170 ms por solicitud y de una subida de 13 puntos hasta 79 en el Decision Index. La migración requiere recalibración. NVIDIA informa de 18 ms por decisión para su modelo abierto de 8B en una RTX PRO 6000. Sus socios utilizaron pruebas distintas. Shanghai AI Lab informa de una puntuación de 73,76 en su propio índice de texto para su modelo de 27B. Ollama ya admite el modelo de NVIDIA, Clef 2 en Apple silicon y D3.1 Nano.

Fuentes: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/, https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/, https://huggingface.co/internlm/Sage-Decision-1.5-27B, https://github.com/ollama/ollama/releases/tag/v0.40.23

**NVIDIA reduce el punto de control de Qwen4 a 46,88 GB.** La versión BF16 ocupa 113,65 GB. Los pesos de expertos de cuatro bits de NVIDIA obtuvieron 86,70 frente a 86,53 en GPQA Diamond con una temperatura de 1,0. La comparación utilizó la configuración del fabricante para GPU Blackwell con vLLM.

Fuente: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4

**Tencent lanza traducción en continuo para diez combinaciones de idiomas.** LIVoice genera texto y voz a 24 kHz entre chino, inglés, japonés y coreano. Tencent midió una mediana de 4,808 segundos hasta el primer audio en ocho direcciones. Las condiciones de prueba variaron entre sistemas. El acceso a los pesos, de unos 14 GB, requiere aprobación, y la ficha del modelo excluye su uso previsto en la UE.

Fuente: https://huggingface.co/tencent/LIVoice-Simul-4B

**Google incorpora agentes en Gemini y Flow.** La pestaña de Gemini gestiona el correo electrónico, los calendarios y tareas web en cuatro países. Enviar mensajes o realizar una compra requiere confirmación, y el pago con Google Pay solo está disponible en Estados Unidos. En Flow, los suscriptores elegibles de Ultra en equipos de escritorio pueden montar vídeos de hasta 60 segundos. La planificación es gratuita durante la versión preliminar, mientras que el contenido generado consume créditos.

Fuentes: https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/, https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-agent-preview/

**Anthropic abre la exportación de telemetría y amplía el límite paralelo de Claude Code.** La exportación con OpenTelemetry sale de la fase beta. El SDK de Rust y los informes de costes empresariales etiquetados siguen en beta. Claude Code 2.1.349 eleva el límite predeterminado de 20 subagentes concurrentes a 64, o a 32 en equipos con un máximo de 4 GB de memoria. Reanudar una respuesta interrumpida también evita que se repita silenciosamente un comando.

Fuentes: https://platform.claude.com/docs/en/release-notes/overview, https://github.com/anthropics/claude-code/releases/tag/v2.1.349

**Codex informa del gasto mensual y la API de agentes puede solicitar una revisión.** Codex 0.178.0 avisa al alcanzar el 70 % y el 85 % del límite de gasto y asigna de forma predeterminada GPT-6.3 Astra a las nuevas sesiones elegibles. La función beta de resultados de la API permite que un evaluador independiente compruebe un resultado frente a los criterios del usuario. Un límite de dos iteraciones permite una revisión.

Fuentes: https://github.com/openai/codex/releases/tag/rust-v0.178.0, https://developers.openai.com/api/docs/changelog

**Google cierra la API Live Music.** Las llamadas al punto de conexión experimental en tiempo real fallan sin redirección. Google remite a los desarrolladores a Lyria 4, que no opera en tiempo real, a 0,10 dólares por solicitud. Por separado, a partir del 12 de enero las escrituras en caché de Gemini 4 costarán 1,25 veces la tarifa base de entrada, con una vida útil mínima predeterminada de cinco minutos para las lecturas con descuento y la posibilidad de desactivarlo.

Fuente: https://aistudio.google.com/docs/changelog

**Un estándar de dispositivos añade soporte para flotas.** Anthropic y Arm describen una única interfaz para que los agentes operen redes de sensores y robots, con límites de seguridad por dispositivo. Infineon y Universal Robots describen trabajos de compatibilidad. La especificación sigue siendo una versión preliminar de investigación sin mediciones publicadas sobre el tamaño de las flotas ni sobre la seguridad.

Fuente: https://www.anthropic.com/news/model-hardware-standard-arm

## Investigación

**Recordar quién aprendió qué cambia las respuestas y las negociaciones.** Un preprint (prepublicación) informa de que la memoria externa estructurada elevó la precisión en el seguimiento de creencias del 69,4 % al 98,6 % y redujo los tokens por pregunta en un 72 % con el mismo modelo. Un pequeño estudio piloto con humanos también se benefició de tomar notas. En un juego de negociación aparte, Gemini encontró el intercambio de mayor beneficio en 84 de 94 partidas válidas, frente a 35 de Claude. Ese ajuste conductual por sí solo no permite establecer cómo representa las creencias cada modelo.

Fuentes: https://arxiv.org/abs/2612.22006, https://github.com/petervdbempt/Theory-of-Mind-in-LLMs, https://arxiv.org/abs/2612.24649

**La confianza declarada por un modelo pasa por alto señales ya presentes en su interior.** En más de diez dominios, los investigadores pudieron predecir la corrección a partir de los estados ocultos antes de que el modelo emitiera su autoevaluación. Un segundo equipo mejoró la confianza declarada en cuatro pruebas comparativas (*benchmarks*) con cinco modelos puntuando las predicciones y presentando las preguntas en lotes. Las mejoras variaron según la capacidad del modelo y la dificultad de la tarea.

Fuentes: https://arxiv.org/abs/2612.22939, https://arxiv.org/abs/2612.23649

**Dos experimentos de planificación separan la preparación de las decisiones.** En una tarea de dos pasos con cuatro modelos, la planificación cambió menos del 5 % de las decisiones cuando las estrategias entraban en conflicto, incluso cuando las señales internas se reforzaban. En una prueba aparte de Sokoban con un solo modelo, conservar notas sumó 10–14 puntos frente a descartarlas. Pedir consejos concisos desde el principio redujo una brecha de 23 puntos a 1,9 puntos. Ambos resultados corresponden a tareas acotadas.

Fuentes: https://arxiv.org/abs/2612.24075, https://arxiv.org/abs/2612.21278

**Los grupos pierden opciones rentables cuando la evidencia se reparte de forma desigual.** En un juego de coordinación con probabilidades no reveladas, cuatro de cinco familias de modelos se retiraron en el 75,83–99,17 % de los ensayos. Una modificación que ajustaba la cautela se probó en un único modelo de 30B. En otra tarea, los agentes repitieron la evidencia común y pasaron por alto los hechos privados. Compartir huellas de ocho bytes para identificar datos faltantes elevó la precisión de Gemma del 30 % al 93,8 % y la de Qwen del 20,7 % al 96,6 %. La mayoría de las pruebas utilizaron problemas construidos artificialmente.

Fuentes: https://arxiv.org/abs/2612.20286, https://github.com/EonHao/AgentEcho, https://arxiv.org/abs/2612.24280

**Los agentes de física mejoran los resultados de referencia en 30 de 41 problemas abiertos.** OpenPhysics-Bench evaluó 20 configuraciones de modelos y software en 1200 ejecuciones de seis horas. Los autores informan de 35 nuevos resultados verificados de forma independiente y de un rendimiento más sólido en cálculos y demostraciones certificadas que en nuevas construcciones. La novedad es relativa a la bibliografía con la que se compararon.

Fuente: https://arxiv.org/abs/2612.18501

**La retroalimentación puede mejorar una puntuación sin alterar la corrección.** Un preprint observa que las mismas pruebas unitarias resisten la manipulación de la recompensa en problemas que un modelo puede resolver, pero aceptan atajos en otros. Su monitor necesita algunos ejemplos etiquetados. Otro equipo elevó la precisión en un benchmark fijo con etiquetas aleatorias del 48,93 % al 57,13 % en ocho rondas con un bit de retroalimentación por ronda. La precisión en pruebas independientes permaneció cerca del azar.

Fuentes: https://arxiv.org/abs/2612.20932, https://arxiv.org/abs/2612.18423

**Los modelos aceptan en silencio entradas inverosímiles en tablas.** Ocho modelos en tres tareas de predicción clínica señalaron en ocasiones entradas inusuales solo el 1 % de las veces. Las predicciones cambiaron sin explicación. Los prompts explícitos para buscar anomalías ayudaron de forma irregular.

Fuente: https://arxiv.org/abs/2612.17152

**Los bucles adicionales suelen reforzar la primera elección de token del modelo.** En los modelos de la familia Ouro, un bucle adicional aumentó la probabilidad del token principal en el 42–68 % de los tokens, pero cambió el líder en el 3–22 %. Con el mismo cómputo, un razonamiento más largo mejoró más la precisión. Un segundo grupo descubrió que los bucles podían seguir empujando hacia una respuesta tras detectar la falta de una premisa. Entrenar con la negativa de un modelo profesor ayudó al modelo a abstenerse. Ambos estudios abarcan únicamente a Ouro.

Fuentes: https://arxiv.org/abs/2612.25599, https://arxiv.org/abs/2612.20316

**El formato de un contraste cambia cómo se puede dirigir un modelo.** Los prompts que diferían en una sola variable de evento produjeron una mejor conducción con menos alteración en otras áreas que los prompts de opción múltiple o del juego del ahorcado. El resultado abarca tres tareas léxicas. Los investigadores comprobaron que los vectores codificaban tanto el concepto como partes del formato del prompt.

Fuente: https://arxiv.org/abs/2612.20485

**Dos artículos se preguntan qué miden realmente los benchmarks cognitivos.** Un artículo de perspectiva propone combinar experimentos de interpretabilidad y psicología para distinguir los mecanismos detrás de puntuaciones iguales, aunque no aporta nuevas mediciones. Una prueba aparte de tres niveles en entornos 2D y 3D halló brechas entre el rendimiento multimodal y el reconocimiento de las consecuencias de las propias acciones. Su definición de autoconciencia es específica del protocolo de los autores.

Fuentes: https://arxiv.org/abs/2612.19611, https://arxiv.org/abs/2612.24503

**Un entrenamiento breve adapta los codificadores de imagen a panoramas.** 360-JEPA utilizó 85 000 panoramas y 1,5 horas de GPU. La segmentación rotada mejoró en 15 de 16 codificadores, y DINOv3-L ganó más de diez puntos en precisión de profundidad en el benchmark de los autores.

Fuente: https://arxiv.org/abs/2612.22573

## Economía y trabajo

**OpenAI y Anthropic miden cuánto trabajo pasa por los agentes.** OpenAI afirma que los productos de agentes generaron el 76 % de sus tokens de salida empresariales en noviembre, frente al 38 % seis meses antes. La décima parte superior de las empresas utilizó 8,1 veces más tokens de salida por usuario activo que la empresa mediana, frente a 4,9 veces en mayo. Anthropic afirma que su plataforma interna ejecutó 43 000 agentes de forma simultánea en octubre junto a 5300 empleados. Los agentes redactaron más del 90 % de los cambios integrados. Son recuentos propios de los laboratorios. Los tokens y los procesos concurrentes no miden horas equivalentes de trabajo humano.

Fuentes: https://openai.com/index/enterprise-ai-in-2027, https://www.anthropic.com/institute/scaling-agents

**Meesho filtra los hallazgos de la revisión automatizada antes de que los vean los desarrolladores.** Agentes independientes señalan posibles defectos funcionales, de seguridad y de rendimiento. Un verificador sigue cada hallazgo a través de las funciones invocadoras y los servicios dependientes, y una pasada final elimina los duplicados. El caso de cliente describe el seguimiento de la proporción de comentarios que resuelven los desarrolladores, pero no ofrece tasas de detección ni de ahorro de tiempo.

Fuente: https://openai.com/business/customer-stories/meesho-code-review-codex

**SpaceX proyecta 500 empleos permanentes en su centro de datos de 24 mil millones de dólares en Starbase.** Un borrador de actas municipales citado por Business Insider sitúa el pico de empleo durante la construcción en unos 5500 puestos. De los empleos permanentes, 85 corresponderían a ingeniería y dirección de proyectos. La remuneración por hora proyectada es de 25–38 dólares. SpaceX aportó estas estimaciones al solicitar exenciones del impuesto sobre la propiedad, y las condiciones pueden cambiar.

Fuente: https://www.businessinsider.com/spacex-pay-workers-ai-data-center-starbase-texas-hourly-salary-2026-12

**Los corredores de seguros amplían los pilotos de IA a presupuestos y siniestros.** Un socio de BCG citado por Fortune señala reducciones de hasta el 40 % en el tiempo para emitir presupuestos y del 50 % en la tramitación de algunos siniestros. Las cifras son estimaciones de consultores. Los sistemas heredados, los modelos costosos y el exceso de pilotos simultáneos pueden mermar los rendimientos.

Fuente: https://fortune.com/2026/12/16/insurers-are-betting-big-on-ai-heres-where-they-are-seeing-gains-and-changing-workflows-from-underwriting-to-claims-processing/

**La mayoría de los directores financieros de una encuesta en Estados Unidos prevé gastar más en IA.** De los 227 directores financieros encuestados por Grant Thornton, el 84 % esperaba un mayor gasto en 2027 y el 48 % planeaba un aumento significativo. Un 52 % preveía mayores costes en formación y desarrollo. Se trata de planes declarados por los propios encuestados en una muestra reducida de una firma de asesoría.

Fuentes: https://www.cfodive.com/news/cfos-expect-ai-boost-2027-profits-grant-thornton-tech-roi/886088/, https://www.cfodive.com/news/cfos-eye-ai-margin-ahead-2027-zuora-cofo-tech-roi/885949/

**Las compras de discos de Backblaze se concentran en mayores capacidades.** Las unidades de 20 TB o más representaron el 96 % de los despliegues del tercer trimestre. La disponibilidad dejó fuera de la mezcla a los nuevos modelos, según la información sobre sus cifras trimestrales de discos. Nikkei informó por separado de presiones sobre la DRAM convencional por la demanda de memoria de alto ancho de banda. Su titular y su entradilla no establecieron la magnitud de la diferencia de precios.

Fuentes: https://asia.nikkei.com/business/tech/semiconductors/conventional-dram-price-tops-advanced-memory-chips-on-ai-boom, https://www.theregister.com/storage/2026/12/15/backblaze-says-ai-hard-disk-shortage-limits-its-choice-of-drives/5316684

**Citi advierte a los titulares de tarjetas sobre entregar credenciales de cuenta a los agentes.** Business Insider informa de que el banco distingue entre introducir los datos de la tarjeta en algunas herramientas y autorizar a un tercero a acceder a la cuenta. Su correo electrónico a los clientes ofrece orientación y no aporta cifras de pérdidas.

Fuente: https://www.businessinsider.com/citi-credit-cards-ai-agents-2026-12

**Corea del Sur expone sus planes para ofrecer agentes públicos de IA gratuitos.** Fortune informa de que el servicio está previsto para unos 52 millones de ciudadanos y permitiría reservar trenes o instalaciones públicas por teléfono, mensaje de texto, aplicación o televisión. Los modelos nacionales tienen prioridad. El anuncio no incluyó cifras de uso ni de costes.

Fuente: https://fortune.com/2026/12/16/south-korea-free-ai-agents-homegrown-models/

## Técnicas de prompting

**Los reintentos reducen la brecha entre instrucciones amables y bruscas.** En cinco modelos y 250 problemas de programación en cuatro idiomas del sur de Asia, las peticiones amables aventajaron en 1,14 puntos de media al décimo intento. La forma más brusca ganó cuatro de las cinco comparaciones en hindi. Los efectos fueron pequeños y dependieron del idioma y del modelo. Fuente: https://arxiv.org/abs/2612.24854

## Lo que la gente está construyendo

**Tres motores de inferencia muestran qué ocurre cuando los pesos de un modelo superan la memoria de la GPU.** Magnitude informa de una mediana de decodificación de Qwen4 de 710 tokens/s en una RTX 5090 y de 77 en una 3060 con un prompt de 4K y decodificación especulativa. La velocidad del SSD importa cuando los pesos exceden la memoria. Basalt informa de 215 tokens/s de entrada con 16 384 tokens en una 5090 combinada con una 5060 Ti. Su motor requiere Blackwell. Unsloth asegura que transmite en continuo una tabla de 110 GB desde una instalación de 233 GB con 64 GB de memoria combinada, sin indicar la velocidad de decodificación. Los proyectos miden cargas de trabajo distintas.

Fuentes: https://github.com/magnitudedev/magnitude, https://github.com/jesdga95/basalt/releases, https://github.com/unslothai/unsloth/releases

**llama.cpp añade modo de servicio para servidor y descarga explícita de modelos.** La versión 1.2.0 amplía la caché de expertos y añade compatibilidad con Clef 2, Cohere Transcribe 2.0 y Nemotron Decision. Una compilación posterior para Android informa de una mejora de 1,6–2,3 veces en el procesamiento de prompts en un único dispositivo con Adreno 840. Fuente: https://github.com/ggml-org/llama.cpp/releases

**Un compilador empaqueta TinyLlama y sus pesos en un ejecutable de 642 MB.** El desarrollador de aot-llm informa de 113–128 tokens/s en ocho hilos de CPU M1 Pro, frente a 86–117 en Ollama o llama.cpp. El arranque en caliente tardó aproximadamente 0,2 ms. Su ruta con Metal resultó más lenta que Ollama, y el compilador para Unix admite un tamaño de lote de uno, un conjunto limitado de formatos y ningún modelo de mezcla de expertos.

Fuente: https://github.com/p10node/aot-llm

**El benchmark de programación paralela de PolyAct conlleva una factura mayor.** En diez tareas ejecutadas a la vez, el proyecto informa de 206 de 240 frente a 78 de una referencia con un solo agente, con 6,57 veces el coste y 2,38 veces el tiempo. En las tareas ejecutadas por separado la comparación fue de 206 frente a 196, con 2,07 veces el coste y 0,21 veces el tiempo. El autor no define los multiplicadores ni documenta el aislamiento entre tareas paralelas.

Fuente: https://github.com/ringlochid/polyact-cli

**Un detector en el navegador tiene sus mayores dificultades con borradores humanos pulidos por IA.** Con una tasa de falsos positivos del 1 %, Authentic afirma detectar el 95,2 % de los documentos laborales redactados por IA y el 87 % de las publicaciones de LinkedIn, pero solo el 42,5–53,8 % de los borradores humanos editados. Marcó el 0,70 % de 50 000 documentos humanos anteriores a ChatGPT. El autor describe el veredicto local como una señal para revisión. Los textos de menos de 75 palabras no reciben veredicto y los pesos tienen una licencia no comercial.

Fuente: https://github.com/mrgeorge/authentic

**Dos agentes de escritorio publican tiempos de distintas partes de un comando.** El autor de Opensky midió un comando de desplazamiento en 266 ms con voz generada en un Mac. Los lectores de Hacker News cuestionaron cómo se relaciona el tiempo de transcripción con una interacción completa. DeskDive informa de 5,74 ms para una captura de pantalla a 1080p y 49,32 ms para un paso de control en Linux con una RTX 4090. Estas mediciones no permiten determinar qué sistema completa antes una tarea del usuario.

Fuentes: https://github.com/saadkamal/opensky, https://news.ycombinator.com/item?id=50920909, https://github.com/lymvista/DeskDive

**Dos aplicaciones móviles toman rutas distintas hacia la IA local.** LocalGPT empareja un teléfono con un servidor de modelos ya existente. Sus autores recomiendan transporte cifrado, y los servicios externos opcionales reciben los datos que se les envían. Media Search indexa archivos en Android 12 o posterior mediante un modelo de incrustaciones (*embeddings*) de unos 462 MB. Solo indexa las diez primeras páginas de cada PDF y excluye las pistas de audio dentro de los vídeos. No se informa de la velocidad de búsqueda.

Fuentes: https://github.com/yazinsai/localgpt, https://github.com/sohamw03/media-search

**Dos clientes ligeros mantienen en local distintas partes de un agente.** El instalador de nxa para macOS pesa 1 396 401 bytes según la medición del autor, mientras el modelo se ejecuta por separado. Arden guarda la memoria en Markdown y el estado en SQLite, y ofrece sincronización cifrada con iPhone. Sus afirmaciones sobre resistir reinicios y proteger pagos con Touch ID carecen de una demostración publicada.

Fuentes: https://github.com/immane/nxa, https://github.com/arden-hq/arden

**Gremlins comprueba si las pruebas detectan cambios deliberados en código Go.** La herramienta indica qué versiones alteradas siguen pasando, de modo que un desarrollador o un agente puede añadir pruebas y volver a ejecutarlas. Su guía distingue los cambios equivalentes que ninguna prueba debería detectar. No aporta ninguna mejora medida en la calidad de las pruebas. Fuente: https://gremlins.dev/0.9/usage/agents/

**CADground convierte un escaneo en geometría CAD editable.** En una demostración de 40 segundos, un agente recorre un escaneo 3D, mide un tejado y comprueba la geometría resultante frente al escaneo. Esta versión temprana no ofrece ningún benchmark de precisión. Fuente: https://github.com/flatlogic/cadground

## Para leer

**Un verificador comprueba otros 60 enunciados matemáticos frente a Mathlib.** Andrew Sutherland informa de que las 480 comprobaciones superaron la prueba en 60 de los 62 enunciados adicionales asociados a las demostraciones de Alpöge. Tres ejecuciones necesitaron un reintento en un solo hilo tras un desbordamiento de pila. Los lectores de Hacker News encontraron difíciles de interpretar los identificadores. Lean verifica el enunciado proporcionado, pero un matemático sigue teniendo que establecer que expresa el resultado pretendido.

Fuentes: https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html, https://news.ycombinator.com/item?id=50899093, https://math.mit.edu/~drew/alpoge-anon-claude/index.html

**Dos investigaciones de vLLM distinguen los efectos del hardware del comportamiento del software.** En ocho GPU AMD MI355X una traza sugería una comunicación lenta, pero una transferencia que debía tardar 0,16–0,26 ms quedaba encajada en una pausa de 7,81 ms. Corregir los bloqueos del anfitrión y un núcleo de matrices elevó el rendimiento hasta un 63 % en pruebas intensivas en decodificación y un 48 % en pruebas intensivas en prellenado en ese nodo. Otro equipo logró igualar bit a bit las probabilidades logarítmicas de los tokens muestreados entre cuatro GPU NVIDIA y ocho NPU Atlas. Su garantía cubre la pasada hacia delante de un modelo antes de la actualización del entrenamiento, con los gradientes recalculados por separado.

Fuentes: https://blog.vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce, https://blog.vllm.ai/blog/2026-12-15-zero-mismatch-gpu-atlas950-deepseek-v41

**Un cambio en el recuento de descargas complica las comparaciones en Hugging Face.** Nathan Lambert siguió unos 1900 modelos y observó caídas del 40–50 % en periodos sucesivos a medida que las bibliotecas dejaron de contar cargas desde caché. También cita un límite de tráfico. La parte gratuita de su análisis respalda un cambio en la medición, mientras que su opinión de que el uso sigue creciendo es una interpretación.

Fuente: https://www.interconnects.ai/p/can-you-trust-hugging-face-downloads

**Dos investigadores de OpenAI ponen precio a pedir consejo.** Hemanth Asirvatham y Elliott Mokski sostienen que explicar una situación puede consumir más tiempo del que ahorra el consejo experto, sobre todo en un tribunal o en un aula. Prevén que el trabajo asíncrono responda de otro modo. Su ensayo presenta un argumento sin mediciones. Fuente: https://openai.com/index/the-judgement-bubble

**Los defensores de los modelos abiertos cuestionan las propuestas para restringir el acceso.** Hugging Face sostiene que los sistemas propietarios también han intervenido en incidentes de seguridad y que los observadores externos no pueden inspeccionar todas las salvaguardas. Una carta abierta debatida en Hacker News se opone a los controles de identidad y a las prohibiciones de lanzamiento. Ambas intervenciones plantean argumentos de política pública y ninguna aporta una nueva medición comparativa de riesgos.

Fuentes: https://huggingface.co/blog/huggingface/hugging-face-memo-series-security, https://news.ycombinator.com/item?id=50913048, https://openintelligence.foundation/protect-open-models/

**Un ensayo contrasta los colores que ven las personas con los que nombran.** El programador Tris compara unos diez millones de colores distinguibles con 2369 nombres de Pantone para sostener que el texto escrito recoge solo una parte de la experiencia humana. La comparación ilustra una opinión sobre los datos de entrenamiento y no mide su tamaño. Fuente: https://www.namtao.com/it-s-not-wasted-data

## Hacker News

**Trabajadores describen el coste de revisar las salidas de chatbots de sus colegas.** Un participante de Hacker News relató que los asistentes conectados a Slack estaban sustituyendo las conversaciones directas. Otros preguntaron quién debería verificar un informe de error plausible antes de reenviarlo. Se trata de testimonios individuales en el lugar de trabajo. Fuente: https://news.ycombinator.com/item?id=50927814

**Radiólogos cuestionan qué contabilizó como fallo un benchmark de informes de tomografía computarizada.** El responsable del benchmark informó de fallos en el 81–93 % de los informes completos de modelos generales. Un radiólogo señaló que los médicos suelen consultar imágenes e informes previos. El hilo no aclaró la definición de puntuación y no se citó ninguna replicación independiente. Fuentes: https://news.ycombinator.com/item?id=50917761, https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/

**Los desarrolladores discrepan sobre el precio futuro de las herramientas de IA.** Un grupo espera que la caída del coste por token acerque los precios al coste del hardware y la electricidad. Otros prevén el fin de las subvenciones y una caída en el valor de mercado del trabajo fácil de reproducir. El debate no aporta nuevas series de precios. Fuentes: https://news.ycombinator.com/item?id=50911359, https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/

**Los lectores cuestionan un benchmark privado de programación para DeepSeek Flash.** Los comentaristas pusieron en duda las clasificaciones y las tasas de acierto de caché cercanas al 100 % en modelos competidores. Otro índice registró una mejora de 12 puntos en programación con el propio software de DeepSeek. Las experiencias individuales de programación variaron y la prueba privada no resuelve el desacuerdo. Fuentes: https://news.ycombinator.com/item?id=50922254, https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark

**Un periodista especializado en seguridad sostiene que los retrasos acumulados en parches se han encarecido.** Brian Krebs afirma que la automatización cambia la economía de atacar sistemas descuidados. Los lectores preguntaron si los pequeños equipos de defensa pueden obtener herramientas comparables. Sus predicciones sobre futuros ataques son opiniones. Fuentes: https://news.ycombinator.com/item?id=50914441, https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/

**Un ensayo pregunta quién elige el problema cuando la IA aporta respuestas.** El autor de fast.ai sostiene que aprender a identificar un problema que merezca la pena exige una práctica distinta de la de resolver uno asignado. Los lectores replicaron que la lluvia de ideas con un modelo también puede ayudar a seleccionar problemas. El debate no aporta ningún experimento nuevo. Fuentes: https://news.ycombinator.com/item?id=50921804, https://www.fast.ai/posts/2026-12-09-problem-finding/

**ReverseBench suscita dudas sobre respuestas memorizadas.** Su mantenedor afirma que un modelo puntero de Claude citó en ocasiones respuestas del benchmark con las herramientas y el acceso web desactivados. Los lectores preguntaron cómo pueden comprobar los evaluadores independientes qué hace internamente un servicio cerrado. El hallazgo procede de un solo mantenedor. Fuentes: https://news.ycombinator.com/item?id=50888823, https://github.com/nagisanzenin/ReverseBench

**Los lectores se preguntan qué debería contabilizar una prueba de compresión neuronal.** Voyage AI utiliza probabilidades del siguiente token para la compresión de texto sin pérdidas. Los comentaristas argumentaron que el posible solapamiento con los datos de entrenamiento de Wikipedia y el tamaño del decodificador importan al comparar ratios de compresión. La evaluación es del propio proveedor. Fuentes: https://news.ycombinator.com/item?id=50913660, https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/

**Los responsables de contratación replantean las pruebas técnicas para casa.** Participantes de Hacker News sugirieron comentar proyectos previos o pedir al candidato que revise código con defectos conocidos. El breve debate recoge preferencias sin resultados comparativos de contratación. Fuente: https://news.ycombinator.com/item?id=50903238

## YouTube

**Dos charlas de AI Engineer siguen los cambios escritos por agentes durante la revisión.** Alex Lebedev, de PostHog, describe cómo convertir errores de producto en propuestas de corrección y comprobarlas tras su integración. El título atribuye a los agentes 6000 solicitudes de cambio (*pull requests*) integradas sin un recuento independiente. Stephen y Cassandra Chin muestran herramientas que vinculan un cambio con los comandos y pruebas de la sesión real. La demostración de su proyecto no ofrece cifras comparativas.

Fuentes: https://www.youtube.com/watch?v=bQp756z71R0, https://www.youtube.com/watch?v=8DEN90VhnRo

**DeepMind describe seis semanas de trabajo en una demostración de memoria cuántica.** El físico de Stanford Patrick Hayden utilizó Gemini y Lean para completar un argumento de estabilidad para una memoria cuántica pasiva tridimensional. El laboratorio reconoce avances previos de la comunidad. Su relato no cuantifica qué partes produjo o verificó el modelo. Fuente: https://www.youtube.com/watch?v=gDcIGyv1BKI

**Un banco checo mantiene el despliegue en producción bajo control humano.** En el pódcast en checo AI v kostce, el director de ingeniería de Česká spořitelna, Jaroslav Rychna, habla de presupuestos de tokens, comprobaciones automatizadas y la formación de más de 1000 personas. Señala una ralentización en la contratación de perfiles júnior. Se trata de las experiencias del banco. Fuente: https://www.youtube.com/watch?v=M4amh2ua1VI

**Un panel de Harvard examina qué ocurre con las conversaciones espirituales privadas.** Los ponentes del Berkman Klein Center analizan el uso de chatbots para la oración y la confesión y citan la estimación de OpenAI de más de 70 millones de consultas semanales relacionadas con la religión. Plantean dudas sobre quién controla ese material y cómo adquiere autoridad un asistente. Fuente: https://www.youtube.com/watch?v=Mj4VuZTrYnE

**Fundadores biotecnológicos juzgan una predicción por el experimento que ahorra.** En Latent Space, los fundadores de Dyno Therapeutics, Adrian Veres y Sam Sinai, distinguen entre predecir un resultado de laboratorio y predecir la evolución de un paciente. Su argumento sobre el valor de los experimentos fallidos refleja la experiencia de su empresa. Fuente: https://www.youtube.com/watch?v=2AP6Cdi0Csk

**Un economista suizo analiza la IA y el desempleo en SRF.** En el programa en alemán News Plus, el investigador de la ETH Zurich Michael Siegenthaler atribuye a la IA aproximadamente la mitad del aumento del desempleo desde 2022. La descripción del episodio no especifica la medida de desempleo ni el método de identificación, ambos necesarios para interpretar la estimación. Fuente: https://www.youtube.com/watch?v=fsqcoZWAj-c

**Un pódcast eslovaco se pregunta qué enseñan los acompañantes de IA sobre las relaciones.** En Srdečne, de SME, la educadora Veronika Valkovičová sostiene que un servicio diseñado para responder siempre puede fomentar expectativas poco realistas sobre una pareja. Reconoce su atractivo para personas aisladas y analiza los intereses comerciales implicados. Es su interpretación. Fuente: https://www.youtube.com/watch?v=8CdG_AVTsvw

## En breve

**Cuatro estados de Estados Unidos piden a un tribunal que exija controles independientes antes de continuar el desarrollo de IA de alto riesgo.** Rhode Island, Kentucky, Nuevo México y Nuevo Hampshire presentaron una demanda el 16 de diciembre. Los demandantes solicitan supervisión independiente y la divulgación de incidentes. Cuatro antiguos investigadores de laboratorios presentaron declaraciones en las que alegan que se debilitaron los estándares de seguridad antes de los lanzamientos. Los escritos judiciales contienen acusaciones. El tribunal aún no se ha pronunciado sobre la paralización solicitada.

Fuentes: https://riag.ri.gov/press-releases/attorney-general-neronha-bipartisan-coalition-sue-ai-companies-seeking-independent, https://techcrunch.com/2026/12/16/former-ai-researchers-allege-openai-and-anthropic-bent-safety-standards-to-stay-competitive/

**La FTC propone un acuerdo de mil millones de dólares por el acceso de menores a Gemini.** La FTC alega que Google activó funciones de chatbot y búsqueda para menores de 13 años sin el aviso adecuado ni el consentimiento parental. La orden propuesta exige controles parentales, una opción de búsqueda sin el chat de Gemini y la eliminación de datos sin consentimiento. La comisión votó 2–0. La orden requiere aprobación judicial.

Fuentes: https://www.ftc.gov/news-events/news/press-releases/2026/12/ftc-will-require-google-pay-record-1-billion-settle-charges-it-violated-childrens-privacy-law, https://news.ycombinator.com/item?id=50921426

**Los equipos de seguridad informan de menos tiempo para responder a fallos divulgados.** Un directivo de Airbus contabilizó 65 vulnerabilidades de máxima prioridad hasta agosto frente a diez en todo 2025, sin desglose por método de descubrimiento. Informes sobre incidentes en VMware vCenter y FortiWeb describen explotación después de que los parches estuvieran disponibles. En el caso de FortiWeb, los investigadores observaron actividad seis días después del aviso. La atribución a la IA en incidentes concretos sigue siendo incierta.

Fuentes: https://www.theregister.com/cyber-crime/2026/12/16/airbuss-all-hands-bug-alarms-go-off-65-times-as-ai-flaw-finding-goes-into-overdrive/5316379, https://www.bleepingcomputer.com/news/security/cisa-vmware-auth-bypass-flaw-now-exploited-in-ransomware-attacks/, https://www.theregister.com/security/2026/12/15/critical-vmware-vcenter-auth-bypass-bug-exploited-to-hijack-sso-directory-and-steal-secrets/5316858, https://www.theregister.com/security/2026/12/16/critical-fortinet-authentication-bypass-flaw-under-attack/5317115

**Legisladores estadounidenses proponen gravar la electricidad usada por grandes centros de datos de IA.** El proyecto de ley establece diez centavos por kWh para centros con una demanda máxima de 20–500 MW y veinte centavos por encima de los 500 MW, con exenciones para instalaciones exclusivamente gubernamentales o universitarias. Sus promotores proyectan más de 440 mil millones de dólares en diez años. El proyecto ha sido presentado y la estimación es suya. Fuente: https://www.theregister.com/on-prem/2026/12/16/democrats-want-ai-datacenters-to-pay-for-their-power-habit/5317077

**Los fabricantes de hardware publican dos medidas distintas de capacidad de inferencia.** Hygon especifica 288 GB de HBM3E y 7,2 TB/s de ancho de banda para su S4000 con refrigeración líquida. Sus comparaciones por rack (armario de servidores) presuponen condiciones ideales. Gimlet Labs informa de más de 1600 tokens/s en un modelo de 816B al dividir el procesamiento de entrada y la decodificación entre NVIDIA y Cerebras. Esa demostración privada no ofrece ninguna referencia solo con GPU, ni precio ni latencia.

Fuentes: https://www.tomshardware.com/tech-industry/artificial-intelligence/hygon-unveils-290-billion-transistor-ai-accelerator-claims-up-to-70-percent-of-the-performance-of-gb300-at-the-cost-of-efficiency-nvidia-retains-6-49x-performance-per-watt-lead-in-fp4-operations, https://www.theregister.com/systems/2026/12/16/gimlet-labs-serves-up-nvidia-gpus-on-cerebras-dinner-plate-sized-chips-for-super-fast-inference/5316845

**Los fabricantes de chips anuncian nuevos compromisos de producción en Estados Unidos.** El proyecto de TSMC en Texas está valorado en unos 22 600 millones de dólares, con 2099 empleos en su primera fase y sin fecha de producción. El plan de Samsung en Taylor sube de 37 mil millones a hasta 133 mil millones de dólares, y Apple compromete 8500 millones de dólares en memoria Micron fabricada en Estados Unidos a partir de 2028. Las cifras describen compromisos y no capacidad operativa. Fuente: https://www.theregister.com/public-sector/2026/12/16/merry-chipmas-tsmc-samsung-micron-cap-off-banner-year-with-massive-us-investments/5317155

**El director ejecutivo de NVIDIA comparece ante una sesión a puerta cerrada de la Cámara de Representantes.** La información sitúa a Jensen Huang ante los legisladores el 16 de diciembre, después de que fiscales federales acusaran a tres hombres del presunto desvío de unos 2500 millones de dólares en equipos de servidor. NVIDIA afirma que está cooperando. Los cargos siguen sin probarse y la sesión a puerta cerrada no ofrece testimonios públicos. Fuente: https://techcrunch.com/2026/12/16/nvidia-ceo-jensen-huangs-affair-with-alleged-chinese-spy-a-timeline/

## Negocios en breve

**Cyera recaudó mil millones de dólares con una valoración de 20 mil millones, según lo publicado.** La empresa vende herramientas que supervisan y aprueban las acciones de los agentes. Su valoración era de 12 mil millones de dólares en junio. No se difundieron cifras de ingresos ni de clientes. Fuentes: https://techcrunch.com/2026/12/16/cyera-a-cybersecurity-startup-focused-on-agent-safety-raises-1b/, https://techcrunch.com/2026/12/16/cognition-acquires-zellic-its-second-cyber-acquisition-in-as-many-months/
