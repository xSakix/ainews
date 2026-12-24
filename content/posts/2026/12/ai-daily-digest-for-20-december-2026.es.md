+++
title = "Resumen diario de IA – 20 de diciembre de 2026"
slug = "resumen-diario-de-ia-20-de-diciembre-de-2026"
description = "La Reserva Federal de Nueva York mide una brecha en las expectativas de los trabajadores, investigadores del BPI rastrean la deuda vinculada a la IA y un modelo de identificación de aves funciona en un teléfono."
tags = ["business", "models", "research", "projects"]
date = 2026-12-20T03:57:43+01:00
draft = false
+++

Los trabajadores que antes daban respuestas similares sobre la probabilidad de perder su empleo ahora perciben riesgos distintos. El cambio aparece en una encuesta de la Reserva Federal de Nueva York mucho antes de que nadie pueda decir qué puestos concretos ha desplazado la IA.

## Lo más destacado

**Los trabajadores estadounidenses en empleos más expuestos a la IA sitúan su riesgo de despido casi tres puntos porcentuales por encima.**

Investigadores de la Reserva Federal de Nueva York cruzaron una encuesta mensual a trabajadores con un índice de las tareas que la IA podría acelerar en cada ocupación. Antes de 2024, quienes estaban por encima y por debajo de la exposición mediana daban respuestas similares al ser preguntados por la probabilidad de perder su empleo en el año siguiente. En junio de 2026, el grupo más expuesto situaba sus probabilidades casi tres puntos porcentuales más arriba, una diferencia relativa del 28 %.

La encuesta se realizó desde enero de 2013 hasta junio de 2026. La brecha resultó especialmente visible entre los titulados universitarios y quienes perciben ingresos más altos. La distribución ocupacional de la exposición se mantuvo bastante estable; lo que varió fueron las expectativas declaradas por los trabajadores. La encuesta no muestra si un empleador instaló una herramienta o eliminó un puesto.

Fuente: https://libertystreeteconomics.newyorkfed.org/2026/12/ai-exposure-and-the-rise-of-labor-market-pessimism/

**Investigadores del BPI rastrean el 18 % de la deuda ligada a la IA hasta las aseguradoras.**

¿Quién posee la deuda detrás de un nuevo centro de datos? Investigadores del Banco de Pagos Internacionales (BPI) estiman que los bancos y los fondos de crédito privado concentran en conjunto alrededor del 30 % de la deuda vinculada a la IA, las aseguradoras el 18 % y los fondos de inversión el 16 %. No lograron rastrear más de una sexta parte hasta un tenedor identificable. Ese vacío importa al calcular dónde recaería una pérdida.

Las aseguradoras de vida estadounidenses compran valores respaldados por contratos de arrendamiento de centros de datos a grandes empresas tecnológicas. Esos títulos pueden ofrecer un rendimiento superior al de los bonos corporativos de los inquilinos y, al mismo tiempo, recibir la misma baja exigencia de capital que otra deuda con alta calificación. Los autores calculan pérdidas iniciales moderadas para el conjunto de las aseguradoras en escenarios históricos de tensión, aunque podrían ser mayores en entidades concretas. Las estimaciones son propias de los autores.

Fuente: https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk

**El modelo pequeño de una aplicación de identificación de aves superó a su modelo maestro en fotografías de campo.**

John Lian quería identificar cientos de aves en su biblioteca fotográfica sin enviar cada imagen a una API de pago. Su modelo WingCLIP-0.3 tiene 38,7 millones de parámetros y se ejecuta en un navegador o en un iPhone. En su prueba con la colección NABirds de Cornell, situó la especie correcta en primer lugar en el 86,8 % de los casos, frente al 86,3 % de su modelo maestro de 304 millones de parámetros, BioCLIP-2.

Ambos modelos debían elegir entre 11 167 especies, aunque las imágenes de prueba solo abarcaban 401 especies norteamericanas. Lian lo entrenó con imágenes distintas de iNaturalist durante unas treinta horas de GPU. No midió la precisión de la API de pago original, y los modelos propietarios de observación de aves quedaron fuera de su comparación. Los pesos publicados tienen una licencia no comercial.

Fuente: https://johnlian.net/posts/wingdex/

**Prime Intellect publicó los pesos de un modelo que activa 13 000 millones de sus 284 000 millones de parámetros.**

INTELLECT-4 parte de un modelo de DeepSeek. Prime Intellect informa de más de cinco millones de ejecuciones de entrenamiento (*rollouts*) en nueve días y medio con 456 GPU B200. En su evaluación de entrenamiento DeepSWE, el acierto en el primer intento con el nivel máximo de razonamiento subió del 38,0 % al 56,6 %. Al final, incluso el ajuste de menor esfuerzo superó la puntuación inicial de esfuerzo máximo usando un tercio menos de tokens.

El modelo de texto admite un millón de tokens de contexto. Su comparación publicada empleó distinto software para ejecutar diferentes agentes y tomó la puntuación más alta entre los resultados publicados previamente y los medidos de nuevo en cada celda. Las estimaciones de coste proceden de una fórmula. Quienes elijan un modelo para una aplicación existente disponen así de pesos para probar, pero no de una comparación controlada de costes para su propia carga de trabajo.

Fuentes: https://www.primeintellect.ai/blog/intellect-4, https://huggingface.co/PrimeIntellect/INTELLECT-4

**El agente de juego más fuerte de Epoch ganó 15 de 90 partidas, por detrás de un jugador humano destacado.**

Epoch AI puso a tres modelos a jugar al modo Dread Mode de Slay the Spire 2 con los mismos controles disponibles para las personas. GPT-6.3 Astra ganó el 16,67 % de sus partidas, el modelo de Google el 6,67 % y el de Anthropic ninguna. La tasa media de victorias humanas en los datos fue del 6,10 %. Un *streamer* cuyas partidas comprobaron los investigadores ganó 23 de 66, es decir, el 34,85 %.

Cada modelo se enfrentó a las mismas quince condiciones iniciales aleatorias para cada uno de seis personajes. Las partidas humanas no utilizaron ese conjunto fijo y los intentos repetidos de un mismo jugador guardan relación entre sí. Además, un error de interfaz puede terminar la partida de un modelo. Estas cifras describen victorias en las condiciones probadas dentro de una versión beta cambiante del juego.

Fuente: https://epoch.ai/data-insights/slay-the-spire-2-dread-mode

**Meta publicó los pesos de modelos que aprenden del habla en varios flujos.**

GSLM2 combina un modelo de lenguaje hablado con el codificador SpidR 2.0. El codificador convierte el audio en unidades discretas a distintos niveles de abstracción y un modelo compartido aprende cómo evolucionan juntos esos flujos. El trabajo abarca desde 90 millones hasta 6500 millones de parámetros e incluye entrenamiento con hasta seis millones de horas de habla.

El artículo apareció el 31 de octubre; la novedad de diciembre es el acceso a los pesos bajo una licencia no comercial. Los investigadores informan de mejoras en tres tareas lingüísticas. Esas tareas miden lo que un modelo aprende del habla, pero no establecen cómo manejaría una conversación un asistente de voz desplegado.

Fuentes: https://huggingface.co/facebook/gslm2-6.5b, https://arxiv.org/abs/2611.01143

## Nuevos modelos y lanzamientos

**Granite Switch de IBM puede evaluar la conversación que acaba de leer.** La versión preliminar combina un modelo base de 8000 millones de parámetros, un adaptador de seguridad y once sondas en un punto de control de unos 9600 millones de parámetros. Al cambiar de modo puede reutilizar la caché de la conversación. IBM no ofrece puntuaciones de pruebas comparativas (*benchmarks*) en la ficha y pide realizar pruebas a nivel de aplicación.

Fuente: https://huggingface.co/ibm-granite/granite-switch-4.2-preview

**Los entornos de ejecución locales amplían la compatibilidad con los modelos de diciembre.** Ollama 0.40.25 añade NemoChonk en MLX y Muse Glimmer 1.5. LM Studio 1.2.7 incorpora Glimmer y compatibilidad con el razonamiento y las llamadas a herramientas de DeepSeek V4.1. La versión beta de Unsloth añade entrenamiento GRPO local junto con soporte para las nuevas familias de modelos. Su cifra de 64 GB para DeepSeek suma la memoria principal y la memoria gráfica.

Fuentes: https://github.com/ollama/ollama/releases/tag/v0.40.25, https://lmstudio.ai/changelog, https://github.com/unslothai/unsloth/releases/tag/v0.1.939-beta

**llama.cpp fusionó operaciones de expertos en Vulkan.** El autor de la compilación b13522 informa de una mejora de media geométrica del 5,6 % en la generación en ocho modelos de mezcla de expertos con una RTX 5090. El procesamiento de prompts permaneció dentro del ruido de medición. Compilaciones posteriores añadieron multiplicación bfloat16 en Vulkan y cambios en la carga de modelos cuantizados en CUDA.

Fuentes: https://github.com/ggml-org/llama.cpp/releases/tag/b13526, https://github.com/ggml-org/llama.cpp/releases/tag/b13522

**La API de Claude puede recibir imágenes desde herramientas MCP.** Una interfaz beta pasa imágenes procedentes de resultados de herramientas al modelo, lo que le permite inspeccionar un gráfico o una captura de pantalla devueltos. Por separado, OpenAI describe un complemento de marketing que conecta directrices de marca, investigación de clientes y herramientas de campaña. Sus ejemplos de rendimiento proceden de clientes.

Fuentes: https://platform.claude.com/docs/en/release-notes/overview, https://openai.com/index/market-beyond-your-means/

## Investigación

**Aprender a revisar y aprender cuándo detenerse son habilidades distintas.** En seis linajes de modelos de hasta 32 000 millones de parámetros, el entrenamiento por imitación distinguió mejor las revisiones útiles de las inútiles que el aprendizaje por refuerzo basado solo en el resultado. SkipStop utiliza un modelo congelado para detectar cuándo seguir pensando cambia poco el resultado. Sus autores informan de un 40 % menos de tokens con casi la misma precisión en su comparación.

Fuentes: https://arxiv.org/abs/2612.21468, https://arxiv.org/abs/2612.25461

**El lugar donde un modelo guarda un dato cambia cómo puede recuperarse.** En modelos híbridos controlados, aumentar el número de capas de atención debilitó la influencia del estado recurrente en las respuestas exactas, mientras mantuvo señales sobre el idioma y el estilo. En otro experimento, las actualizaciones asociativas de pesos permitieron a Qwen2.5-1.5B recuperar 504 de 512 datos inventados presentados en grupos de 32. El resultado corresponde a una tarea controlada de recuerdo.

Fuentes: https://arxiv.org/abs/2612.28608, https://arxiv.org/abs/2612.23547

**La descripción que un modelo hace de su usuario puede divergir de su comportamiento.** Un estudio separa lo que se le dice a un modelo sobre quien escribe de lo que infiere a partir del texto. Un artículo de postura defiende comprobaciones conductuales antes de atribuir creencias a características internas. Un tercer estudio halló que ajustar y probar un borrador de conceptos con datos solapados puede hacer que el borrado parezca más completo de lo que es.

Fuentes: https://arxiv.org/abs/2612.29034, https://arxiv.org/abs/2612.22864, https://arxiv.org/abs/2612.27328

**Las métricas de calidad de respuesta detectaron cambios silenciosos de modelo que las de interacción pasaron por alto.** En 866 527 conversaciones públicas de un servicio, las medidas de respuesta señalaron cinco de siete sustituciones no anunciadas con un margen de falsas alarmas del 5 %. Las medidas de interacción no señalaron ninguna. Las fechas de sustitución se infirieron a partir del historial de software, y continuar una conversación revela poco sobre si una persona notó el cambio.

Fuente: https://arxiv.org/abs/2612.22758

**Más comentarios de revisión pueden parecer una mejor detección de errores.** En un estudio con siete modelos, un mayor nivel de razonamiento elevó el coste por error coincidente en los cinco modelos probados con un límite de dos comentarios. Emparejar comentarios con errores conocidos requirió criterio, incluidos dos jueces de IA. Por separado, Qodo informa de que GPT-5.6 usó aproximadamente la mitad de tokens por revisión que GPT-5.5 y fue 1,5 veces más rápido en su benchmark. Ambos estudios miden costes diferentes.

Fuentes: https://arxiv.org/abs/2612.25690, https://openai.com/business/customer-stories/qodo

**Las afirmaciones sobre cuantización y entrenamiento cambian según la referencia base.** En NF4, Llama-3.1-8B perdió 5,12 puntos en BBQ, Qwen2.5-7B perdió 0,83 y Mistral-7B no mostró una pérdida significativa. En una replicación aparte de PROF-GRPO, la referencia de entrenamiento habitual no mejoró al modelo original en MATH-500, lo que dejó sin comprobar la explicación propuesta para la mejora del nuevo método.

Fuentes: https://arxiv.org/abs/2612.24159, https://arxiv.org/abs/2612.22800

**Predecir un mundo y controlarlo premian errores distintos.** Añadir predicción de observaciones redujo el éxito medio en ScienceWorld en 14,05 puntos a lo largo de tres semillas bajo una regla de ponderación de pérdida. Otro estudio probó cinco modelos de mundo aprendidos y halló que sus aparentes leyes físicas podían reflejar límites de memoria o la forma en que la información circula por la red.

Fuentes: https://arxiv.org/abs/2612.28456, https://arxiv.org/abs/2612.25794

**Las personas aprendieron la estructura de un edificio virtual sin un mapa explícito.** En un estudio con 35 adultos que recorrían ocho salas, los participantes que recibieron una regla alineada con la distribución del edificio captaron una regularidad a nivel de sus alas. Cruzar el límite entre alas ralentizó la recuperación de información. La evidencia procede de una pequeña tarea humana de navegación.

Fuente: https://arxiv.org/abs/2612.23308

## Economía y trabajo

**Investigadores suizos estiman una contribución de la IA al aumento del desempleo.** En once sectores la tasa subió del 3,7 % al 5,2 %; los autores atribuyen 0,8 puntos porcentuales a la IA generativa, según SRF y swissinfo. El estudio original no estaba disponible y los investigadores reconocen una desaceleración económica. En otro reportaje estadounidense, Business Insider siguió a siete graduados en informática; uno envió más de 400 solicitudes. Esa experiencia no permite establecer la frecuencia de tales búsquedas.

Fuentes: https://www.swissinfo.ch/eng/future-of-work/study-ai-is-driving-up-unemployment-in-switzerland/92544490, https://srf.ch/news/wirtschaft/studie-der-kof-ki-verursacht-zusaetzlich-20-000-arbeitslose-in-der-schweiz, https://www.businessinsider.com/computer-science-graduates-job-market-ai-era-2026-12

**El Banco de Inglaterra señala el gasto en IA entre las razones por las que la actividad británica superó las previsiones.** Su comité votó cinco a cuatro a favor de mantener el tipo de interés oficial en el 4 %; la minoría quería el 4,25 %. Las actas citan los servicios empresariales relacionados con la IA, pero no cuantifican su aportación al crecimiento. Identifican las alteraciones energéticas como el principal motor de la inflación.

Fuente: https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/december-2026

**Una comparación de modelos calcula el precio por tarea completada.** La instantánea del 15 de diciembre de Lukas Schwab situó al modelo mejor puntuado de Anthropic 0,74 puntos de índice por delante de GPT-6.3 Astra, a un coste por tarea 4,3 veces superior. El resultado depende del índice elegido, los ajustes de razonamiento y la fecha. Los lectores debatieron si esa carga de trabajo se parece a sus propias sesiones de programación.

Fuentes: https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html, https://news.ycombinator.com/item?id=50971112

**Un controlador aéreo identificado describió conflictos con recomendaciones de la FAA.** Michael Rejent declaró ante el Congreso que las recomendaciones de SMART habían contradicho el criterio local en varios incidentes este otoño. Sus abogados afirman que una implantación apresurada aumentó la carga de trabajo. Los informes también describen conversaciones preliminares sobre aeronaves en altitud. Esas conversaciones carecen de calendario de despliegue y atañen a un nivel de responsabilidad distinto al de una herramienta que asesora sobre la congestión.

Fuentes: https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/, https://www.handelsblatt.com/politik/international/luftfahrt-us-luftfahrtbehoerde-will-aufgaben-von-fluglotsen-an-ki-uebertragen/100279129.html

**La restricción de preentrenamiento de Anthropic provocó una protesta de licencias y compromisos de cancelación.** Varios desarrolladores publicaron MITNC-1.0, que retira permisos a Anthropic, y una campaña comenzó a reunir compromisos. TechCrunch informó de críticas del director ejecutivo de Epic Games, Tim Sweeney. Por separado, un investigador describió un falso positivo, mientras otros comentaristas propusieron aportar evaluaciones a modelos abiertos. Las publicaciones y los compromisos son prueba de una protesta, pero no ofrecen un recuento fiable de suscripciones canceladas.

Fuentes: https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/, https://www.businessinsider.com/anthropic-claude-ai-safety-backlash-distillation-china-model-training-2026-12, https://news.ycombinator.com/item?id=50966598, https://news.ycombinator.com/item?id=50970379, https://news.ycombinator.com/item?id=50965083, https://github.com/the-shop/mitnc, https://dumpclaude.com/, https://news.ycombinator.com/item?id=50971192, https://news.ycombinator.com/item?id=50968353, https://news.ycombinator.com/item?id=50960937, https://www.interconnects.ai/p/anthropics-guardrails-against-open

## Lo que la gente está construyendo

**Proyectos de inferencia de escritorio informan de mejoras con hardware y prompts distintos.** Los 713,4 tokens de salida por segundo de Loopy en una RTX 5090 usaron generación especulativa y un solo prompt promediado en tres ejecuciones. Actual Computer publicó su motor local con nuevas operaciones matriciales para NVIDIA y Apple M5. CDX Fold afirma lograr hasta un 44,1 % menos de pico de memoria en Metal. Por separado, JetBrains informa de 167 tokens por segundo en una RTX 4070 SUPER de 12 GB. Se trata de mediciones de desarrolladores en condiciones diferentes.

Fuentes: https://github.com/itsthecsguy/loopy, https://github.com/actual-computer/actual-cpp, https://cdxengine.com/fold_en, https://news.ycombinator.com/item?id=50964502, https://blog.jetbrains.com/junie/2026/12/qwen4-35b-junie-local/

**Dos desarrolladores facilitaron la inspección o el alojamiento de servicios de agentes.** La adaptación no oficial en Go de Hindsight implementa 102 de 137 rutas HTTP y 39 herramientas MCP. Su autor informa de 59–83 MB de memoria residente en un despliegue pequeño, frente a 429–484 MB del original. Patchbay observa transcripciones de sesiones desde un solo proceso de Node.js y muestra agentes, asistentes y prompts en un navegador.

Fuentes: https://github.com/nkopylov/hindsight-go-port/, https://github.com/ktataa/patchbay

**Freefall conecta entrada de voz y pantalla con un agente de escritorio para Mac.** El proyecto separa una aplicación Swift en la barra de menús de su planificador en Python y verifica las acciones propuestas antes de ejecutarlas. Por separado, Open WebUI recomienda actualizar a la versión 0.14.3 por correcciones de seguridad. Sus notas de lanzamiento no identifican los fallos concretos.

Fuentes: https://github.com/walidboulanouar/freefall, https://github.com/open-webui/open-webui/releases/tag/v0.14.3

**La redacción del prompt modificó tanto diseños web como pedidos de componentes.** Slop Bench calificó 1100 sitios web generados con un único verificador. Seis de dieciocho habilidades de diseño empeoraron la puntuación de un modelo Claude. En 96 diseños simulados de placas de circuitos, Socket Index halló que añadir una instrucción de coste desplazó la elección dominante de microcontrolador de STMicroelectronics a WCH. Ninguno de los dos estudios mide qué compraron finalmente clientes reales.

Fuentes: https://github.com/dailydotdev/slop-bench, https://socketindex.com/

**Impulse AI informa de medallas en diez de quince competiciones difíciles de MLE-bench.** También comunica diecinueve medallas en veintidós competiciones Lite. La empresa no reveló el modelo, el presupuesto de cómputo ni el grado de intervención humana. Su afirmación no puede leerse como una nueva entrada oficial aceptada en la clasificación, ya que el envío cerró en abril.

Fuente: https://www.impulselabs.ai/

## Para leer

**Servir grandes modelos en distintos dispositivos implica equilibrios diferentes.** Ingenieros de NVIDIA e Inferact igualaron las salidas hacia delante en sistemas H200 y GB200, pero el tiempo por token de salida aumentó un 50,7–147,9 %. AMD y vLLM informan de 63,1 millones de tokens por dólar en una configuración separada de prellenado y decodificación, asumiendo 1,50 dólares por hora de GPU. Con ocho chips Ascend, otro equipo informa de un 7,5 % más de rendimiento de salida al mover copias de expertos ocupados entre pasos. Los estudios utilizan modelos y métricas distintas.

Fuentes: https://vllm.ai/blog/2026-12-18-zero-mismatch-gb200-h200-deepseek-v41, https://vllm.ai/blog/2026-12-16-kimi-k31-pro-di-mi355x, https://vllm.ai/blog/2026-12-18-vllm-ascend-eplb

**Epoch estima una cuota global decreciente para las importaciones no autorizadas de chips a China.** Su cálculo basado en aduanas cayó del 8,83 % de la oferta mundial en el segundo trimestre de 2025 al 0,79 % en el tercer trimestre de 2026. Los datos de importaciones físicas no pueden captar todas las formas de acceso remoto. Tom’s Hardware informa de nuevos requisitos de Nvidia para que los proveedores de nube extranjeros rastreen a quienes alquilan sus recursos, basados en condiciones cuyo impacto en los envíos sigue siendo incierto.

Fuentes: https://epoch.ai/data-insights/china-chip-smuggling-shrinking-share, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidias-new-rules-force-ai-clouds-to-track-who-really-rents-their-ai-gpus-move-targets-chinese-remote-access-risks-shipment-delays

**Dos análisis de ingeniería separan generar trabajo de terminarlo.** Latent Space cita datos de LinearB según los cuales las solicitudes de incorporación de código (*pull requests*) de agentes esperaron 5,3 veces más tiempo hasta que alguien las atendiera; el 32,7 % se fusionó en treinta días, frente al 84,4 % de las solicitudes humanas. Las pruebas de hardware aparte de Sebastian Raschka muestran el coste del cómputo adicional: una, dos y tres pasadas por un modelo en bucle decodificaron a 68,0, 48,6 y 37,8 tokens por segundo en su DGX Spark.

Fuentes: https://latent.space/p/top-5-ai-dev-trends-2026/, https://magazine.sebastianraschka.com/p/roundup-looped-transformers-qwen4

**Maciej Cegłowski se pregunta qué solía demostrar el trabajo escrito.** En su crónica desde una cumbre en Cornell, sostiene que empleadores, tribunales y universidades trataban un documento como prueba de que alguien le había dedicado tiempo. Generar ese documento a bajo coste deja a la institución ante un problema de verificación. El ensayo desarrolla un argumento a partir de la observación.

Fuente: https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm

## Hacker News

**Los lectores debatieron la rendición de cuentas por las decisiones de los laboratorios y las matemáticas publicadas.** NPR informó sobre declaraciones juradas de exempleados de laboratorios en una demanda presentada por cuatro fiscales generales estatales. En otra discusión, el matemático Levent Alpöge se disculpó por su conducta en torno a una demostración asistida por Claude. Su relato sobre el comportamiento interno del modelo es una afirmación personal, distinta de la comprobación independiente de las matemáticas.

Fuentes: https://news.ycombinator.com/item?id=50964854, https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety, https://news.ycombinator.com/item?id=50969969, https://www.businessinsider.com/levent-alpoge-anthropic-math-apology-2026-12, https://news.ycombinator.com/item?id=50964415

**Una búsqueda más rápida puede trasladar el coste al almacenamiento.** Google describe un grafo de código en Spanner que permite a un agente recuperar la estructura sin leer repetidamente archivos enteros. Los lectores cuestionaron la dependencia del servicio. Por separado, un artículo informa de predicción del siguiente token en 0,76 ms con un solo núcleo de CPU. Un comentarista señala que la memoria completa de recuperación requiere alrededor de 18 GB; la afirmación de velocidad corresponde a esa configuración concreta.

Fuentes: https://news.ycombinator.com/item?id=50967147, https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner, https://news.ycombinator.com/item?id=50958326, https://arxiv.org/abs/2612.28930

## YouTube

**Tres entrevistas examinan qué ocurre cuando un agente debe elegir.** Stefania Druga analiza la carga de supervisar sesiones de programación en paralelo. Sebastian Risi describe cómo la selección visual converge en setas en Picbreeder. Chris Watkins ilustra cómo exigir una respuesta de sí o no antes de una explicación puede llevar a un modelo a defender una conjetura inicial. Se trata de demostraciones y argumentos en entrevistas.

Fuentes: https://www.youtube.com/watch?v=vMZJuiriKIc, https://www.youtube.com/watch?v=xXnf5WLL0Ws, https://www.youtube.com/watch?v=reY8fqEvozE

**Dos mesas redondas miran hacia el futuro de los negocios de agentes.** The Cognitive Revolution reúne a profesionales que trabajan en agentes personales, voz y producción de software. Once inversores de a16z comentan sus expectativas para 2027 en ingeniería de hardware, ciencia y costes. Lo segundo es una previsión de inversores.

Fuentes: https://www.youtube.com/watch?v=WaVCW8NSxIY, https://www.youtube.com/watch?v=GYrXuzZLoP4

**La regulación llegó a programas de fin de año en inglés y eslovaco.** Un debate del Institute of Art and Ideas pregunta cómo pueden los Estados ejercer poder sobre las empresas tecnológicas. Hard Fork examina las audiencias de Nvidia, y el Center for Humane Technology responde a preguntas de los oyentes. En Klik 418 de SME, Ondrej Podstupka y Martin Hodás debaten las propuestas para frenar el desarrollo de la IA a partir de 1:35 y el uso de equipos desde 19:18.

Fuentes: https://www.youtube.com/watch?v=VG5RQtS3jug, https://www.youtube.com/watch?v=uBNdA_R--KA, https://www.youtube.com/watch?v=GZVwc8Tfa5k, https://www.youtube.com/watch?v=DH01NTO_fLU

**Un reportaje desde Nigeria sigue el cribado de tuberculosis asistido por IA.** La periodista de The New York Times Stephanie Nolen examina si las herramientas pueden ayudar al personal sanitario a evaluar a más personas. La descripción del vídeo no aporta precisión diagnóstica ni cobertura poblacional, por lo que deja abierta la magnitud de cualquier beneficio.

Fuente: https://www.youtube.com/watch?v=MjXVaKuBuKk

## En breve

**La escasez de hardware y los planes de producción se reflejan en distintos precios.** Tom’s Hardware informa de una estimación de 8000 millones de dólares para la fábrica de investigación de Tesla y de equipos de escritorio japoneses de Unitcom que se venden con un módulo DDR4 reacondicionado de 16 GB. Los precios de esos PC oscilan aproximadamente entre 1112 y 1390 dólares según la tarjeta gráfica. La cifra de la fábrica es una estimación, mientras que los precios de los PC corresponden a configuraciones concretas.

Fuentes: https://www.tomshardware.com/tech-industry/semiconductors/teslas-r-and-d-terafab-chip-fab-cost-jumps-167-percent-to-usd8-billion-in-under-eight-months-massive-2-million-square-foot-fab-is-larger-than-americas-largest-chip-research-complex, https://www.tomshardware.com/pc-components/ram/memory-shortage-pushes-brand-new-gaming-pcs-to-ship-with-used-ram-unitcom-pairs-a-single-refurbished-16gb-ddr4-stick-with-ryzen-chip-starting-at-usd1-112
