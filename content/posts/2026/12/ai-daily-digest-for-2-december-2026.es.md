+++
title = "Resumen diario de IA – 2 de diciembre de 2026"
slug = "resumen-diario-de-ia-2-de-diciembre-de-2026"
description = "Conductores acusan a seis cadenas de gasolineras de usar un software compartido de fijación de precios con IA para frenar la competencia, mientras Requesty mide que la caducidad de la caché de prompts supone el 23,1 % del gasto en agentes de programación de Claude. Amazon lanza Ergo, su modelo de 1,1 billones de parámetros."
tags = ["models", "business", "agents", "research"]
date = 2026-12-02T03:58:34+01:00
draft = false
+++

## Lo más destacado

**Un grupo de conductores ha demandado a Kalibrate y a seis cadenas de gasolineras por presunta fijación de precios mediante un software compartido con IA.** La propuesta de demanda colectiva en Pensilvania señala a Wawa, Speedway, KwikTrip, EG Retail, Murphy Oil y Quick Chek. Alega que los minoristas entregan datos de precios, costes y volumen a Kalibrate, que agrega la información del mercado y ayuda a las estaciones de servicio a evitar guerras de precios.

Kalibrate rechaza la acusación y asegura que sus clientes compiten con intensidad en los mercados locales. En junio se presentó una demanda relacionada en California. Se trata de acusaciones en demandas recién presentadas; ningún tribunal se ha pronunciado sobre ellas.

Fuente: https://gizmodo.com/ai-pricing-platform-used-by-major-gas-stations-sued-for-alleged-price-fixing-2000846974

**La caché de prompts de cinco minutos de Claude representó el 23,1 % del gasto en agentes de programación según los datos de Requesty.** El proveedor de pasarelas analizó los contadores de tokens y facturación de 30 días de tráfico procedente de Claude Code, OpenCode, Codex, Pi y Kilo. Las reconstrucciones de caché tras las pausas consumieron el 9,3 % del gasto comparable en GPT.

La brecha surgió en las pausas de 5–30 minutos: absorbieron el 15,2 % de la factura de Claude y el 0,8 % de la de GPT. Un descanso de ocho minutos en una sesión de Opus 5.5 de 210 000 tokens convierte una lectura de 0,04 dólares en una escritura de 1,05 dólares a precios de tarifa. Requesty afirma que las peticiones adaptativas para mantener activa la sesión (*keep-alive*) ahorraron alrededor de un 8–9 % en simulaciones de tráfico, mientras que aplicar de forma generalizada una caché de una hora encareció el 87–89 % de las sesiones. Las mediciones proceden del propio tráfico de un proveedor de pasarelas.

Fuente: https://www.requesty.ai/blog/claude-5-minute-prompt-cache

**Amazon lanzó Ergo, un modelo de pesos abiertos de 1,1 billones de parámetros para programación y agentes.** Este transformador de mezcla de expertos activa 55 000 millones de parámetros por token, admite una ventana de contexto de un millón de tokens y se distribuye en archivos que van desde 626 GB en MXFP4 hasta 2,22 TB en BF16. Bedrock cobra 1 dólar por millón de tokens de entrada y 3 dólares por millón de tokens de salida.

Amazon declara 74,2 puntos en DeepSWE, por debajo de los 77,9 de Kimi K3.1 Pro, y 46,2 en Terminal-Bench 4.0, frente a los 63,3 de Kimi. Ergo encabeza varias pruebas comparativas (*benchmarks*) internas de Amazon, pero la ficha del modelo advierte de que la precisión al primer intento queda por detrás de los modelos cerrados más capaces y de que las respuestas pueden ser erróneas pese a presentarse con seguridad. La licencia permite el uso comercial y la redistribución, pero prohíbe los intentos de eludir las medidas de seguridad.

Fuente: https://huggingface.co/Amazon-FMR/Ergo

**OpenAI unifica a partir de diciembre el uso de los planes de ChatGPT y Codex bajo un único límite.** La página de precios de OpenAI indica que ambos productos consumirán de una cuota compartida. Una información secundaria señala que los suscriptores de Plus, Pro y Business utilizan un único saldo de créditos, aunque OpenAI no precisa el día exacto de inicio ni explica cómo interactúan con este cambio los topes semanales de Pro.

Las licencias de Business cuestan 20 dólares al mes con facturación anual en el plan Standard y 100 dólares en el plan Premium. Los clientes que se den de alta hasta el 7 de diciembre reciben el doble de uso incluido y modo rápido hasta el 31 de diciembre. La promoción amplía temporalmente la misma cuota que compartirán Codex y ChatGPT.

Fuentes: https://openai.com/api/pricing/, https://cryptobriefing.com/openai-unifies-chatgpt-codex-token-allowance/

**n8n lanzó Nod, un agente personal de código abierto que pide permiso antes de realizar cualquier cambio.** Nod se ejecuta en el equipo del usuario y se conecta con Gmail, Calendar, Slack, Notion y la web. Utiliza Electron, Docker, Chromium y PostgreSQL, y su servidor comprueba cada acción que modifica el estado frente a las reglas del usuario.

El agente puede reclamar facturas, preparar resúmenes para llamadas y cancelar suscripciones en sitios web. El usuario elige el proveedor del modelo, y los instaladores cubren macOS 14+, Windows 11 y Linux x64 en versión preliminar. El repositorio suma unas 6000 estrellas, pero no muestra su fecha de lanzamiento inicial.

Fuente: https://github.com/n8n-io/nod

**IBM elevó la puntuación de un modelo abierto en tareas de varios pasos del 19 % al 52,8 % cambiando solo su entorno de ejecución de agentes.** Tanto CUGA como una referencia LangGraph ReAct utilizaron GPT-OSS-120B en VAKRA. IBM modificó la forma en que CUGA selecciona herramientas, ejecuta pasos y da formato a las respuestas finales, sin tocar el modelo ni añadir ajustes específicos para el benchmark.

El equipo expuso tres puntos de configuración reutilizables y mantuvo separado el adaptador de VAKRA. CUGA superó al agente de referencia en las cuatro capacidades del benchmark. Las cifras proceden de la propia evaluación de IBM, y la publicación advierte de que un benchmark no reproduce los permisos, la latencia ni la calidad de los datos de un entorno de producción.

Fuente: https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra

## Nuevos modelos y lanzamientos

**Ai2 lanzó DR Tulu 2, un agente de investigación profunda de 4000 millones de parámetros entrenado íntegramente con búsquedas simuladas.** Ai2 declara una puntuación media de 49,3 en diez benchmarks, frente a los 30,8 del modelo de partida y cerca de los 50,2 de Qwen3.5-397B-A17B. La búsqueda simulada costó 17,52 dólares durante el entrenamiento, frente a una estimación de 4548 dólares para la búsqueda web en directo. El modelo sigue por detrás de GPT-6.1 Sol en nueve benchmarks, con 48,8 frente a 65,7. Los pesos, el código, los datos y los entornos están disponibles. Fuente: https://huggingface.co/blog/allenai/dr-tulu2

**Google lanzó CellGemma para predecir cómo responden las células a fármacos y ediciones genéticas.** El modelo, basado en Gemma 4, añade unos 20 000 tokens genéticos y se entrenó con más de 564 millones de estados celulares. Google afirma que superó una referencia de desplazamiento medio en las 32 evaluaciones reservadas de diez benchmarks de perturbación. La evidencia en laboratorio húmedo se limita a una prueba de concepto en cáncer de tiroides, y la ficha del modelo excluye el uso clínico. Fuente: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/

**Mistral lanzó tres modelos de voz Voxtral Transcribe 3 para 53 idiomas.** Mini cuesta 0,003 dólares por minuto y procesa hasta 60 minutos; Realtime ofrece un retardo configurable de 80–1200 milisegundos. Mistral declara una tasa de error de palabra cercana al 4,0 % para Small y al 4,5 % para Mini en FLEURS, frente al 14,9 % de Whisper large-v3. Son mediciones propias de Mistral, y la publicación no indica licencia ni disponibilidad de pesos. Fuente: https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/

**Sakana AI lanzó aplicaciones gratuitas de Sakana Chat para iOS y Android.** La aplicación ofrece consultas, redacción y refinamiento de ideas en ocho países. Hay planes de pago previstos, pero la empresa no facilita precios ni fecha para incorporar sus modelos Fugu, Namazu y Sawara. Fuente: https://sakana.ai/sakana-ai-app/

**OpenAI llevó Codex, agentes gestionados y modelos de ciberseguridad de acceso restringido a Amazon Bedrock.** Los clientes que cumplan los requisitos pueden acceder a GPT-6 Cyber mediante Daybreak Red y a GPT-6 Sol y Luna mediante Daybreak Blue. OpenAI ofrece hasta 25 millones de dólares en créditos de AWS, con un tope de 50 000 dólares por cliente de servicios esenciales elegible hasta el 31 de marzo de 2027. La empresa no proporciona cifras de uso ni precios por token. Fuente: https://openai.com/index/openai-aws-reinvent-2026

**Claude Managed Agents entró en fase beta en Bedrock mientras Anthropic retiró rutas antiguas de su API.** Las peticiones a Sonnet 4.5 ya fallan en la API de Claude, y Opus 4.8 perdió el modo rápido. Managed Agents utiliza la facturación e IAM de AWS. Fuente: https://platform.claude.com/docs/en/release-notes/overview

## Investigación

**Cuatro artículos evalúan si los estados ocultos revelan conceptos erróneos, incertidumbre y fallos de seguridad.** Las sondas lineales detectan conceptos erróneos y respuestas desconocidas en los modelos, Latent Safety Bench de Fujitsu examina los estados ocultos de seguridad y un trabajo relacionado halló que la robustez varía entre poblaciones. Los resultados dependen de la construcción de las sondas y de tareas controladas, no de una supervisión en despliegue real. Fuentes: https://arxiv.org/abs/2611.36632, https://arxiv.org/abs/2611.39575, https://arxiv.org/abs/2611.38465, https://arxiv.org/abs/2611.38628

**Nuevos benchmarks muestran que las puntuaciones principales pueden ocultar sistemas frágiles.** Humanity's First Exam otorga a los modelos punteros un 96–98 % en pass@1, pero deja al descubierto fallos ante variantes repetidas y relacionadas. PhoneBench registra un 98 % en AndroidWorld, pero solo un 10,5 % en sus tareas cotidianas más difíciles, mientras que varias auditorías muestran que algunos verificadores antiguos aceptan estados incorrectos. Un estudio sobre arquitecturas de soporte (*scaffolds*) atribuye el 81–91 % de la varianza de capacidad al modelo cuando modelos y *scaffolds* se cruzan, aunque advierte de que la mayoría de las ejecuciones públicas confunden ambos factores. Fuentes: https://arxiv.org/abs/2611.39374, https://arxiv.org/abs/2611.41619, https://arxiv.org/abs/2611.41383, https://arxiv.org/abs/2611.40090

**Las pruebas cognitivas distinguen a los participantes humanos de los modelos que los imitan con un AUC de 0,993.** Otro estudio concluye que la perplejidad del modelo (*surprisal*) pasa por alto una ventaja humana para el texto impredecible pero informativo. Trabajos sobre NeuroAI, conectómica de transformadores y sociedades de agentes informan, por separado, de saturación en el alineamiento cerebral, grafos arquitectónicos recuperables y mejoras cuando la influencia social sigue a la competencia en lugar de a la popularidad. Fuentes: https://arxiv.org/abs/2611.39642, https://arxiv.org/abs/2611.36231, https://arxiv.org/abs/2611.36740, https://arxiv.org/abs/2611.38535, https://arxiv.org/abs/2611.35547

**Los modelos visuales de razonamiento suelen confiar más en el texto o en sus sesgos previos que en lo que ven.** En un estudio, diez modelos abiertos mantuvieron un 94 % de precisión tras una afirmación sin contenido, pero solo se recuperaron de una afirmación visual falsa el 50 % de las veces. Trabajos relacionados aíslan cabezas de atención que arbitran la evidencia de la imagen y muestran que un ajuste fino (*fine-tuning*) estrecho puede hacer que un modelo suene experto mientras presta menos atención a la imagen. Fuentes: https://arxiv.org/abs/2611.40756, https://arxiv.org/abs/2611.36891, https://arxiv.org/abs/2611.39855

**Los estudios de interpretabilidad evalúan cuándo las señales internas resultan utilizables.** La intensidad de J-Lens predice dónde puede decodificarse una señal de acción en dos agentes de entornos de cuadrícula. Un estudio sobre composicionalidad concluye que los modelos suelen recombinar estructuras conocidas en lugar de aprender reglas abstractas, mientras que un artículo de visión artificial analiza las conexiones descendentes en el reconocimiento de contornos ilusorios. Fuentes: https://arxiv.org/abs/2611.38349, https://arxiv.org/abs/2611.37618, https://arxiv.org/abs/2611.41589

**El interrogatorio interactivo redujo la ejecución de objetivos secundarios ocultos del 46,0 % al 20,7 % en SHADE-Arena.** Por separado, LEAF señala el diagnóstico causal como el principal cuello de botella en 40 trampas de manipulación robótica. Otros trabajos recuperan información oculta de códigos PIN a partir de probabilidades de tokens y demuestran la extracción de parámetros frente a un bloque de transformador. Fuentes: https://arxiv.org/abs/2611.36670, https://arxiv.org/abs/2611.40052, https://arxiv.org/abs/2611.41785, https://arxiv.org/abs/2611.39341

**Una escala Elo común sitúa la capacidad de los agentes corpóreos en torno a 18 veces la de RT-1.** Los autores enlazan cuatro benchmarks mediante 395 092 ensayos y estiman que la capacidad se duplica cada 8,5 meses, aunque con un intervalo de confianza amplio. Otro artículo muestra que los estados iniciales y los detalles de las instrucciones pueden alterar el éxito en más de 50 puntos, y un análisis de ICLR señala que las revisiones se han vuelto menos discriminantes a medida que crecieron los envíos. Fuentes: https://arxiv.org/abs/2611.37509, https://arxiv.org/abs/2611.38676, https://arxiv.org/abs/2611.40199

**La reescritura con LLM elimina las señales sociales de forma desigual.** Un *preprint* (prepublicación) informa de que cada 10 % de un mensaje reescrito elimina un 9,7 % de la toxicidad recuperable y un 7,8 % de la cortesía. Un estudio con currículos halla que las versiones masculinas reciben estimaciones salariales un 0,98–2,82 % más altas en diez paneles de modelos y perfiles. Un tercer artículo estima que cambiar de modelo, hora y ubicación podría reducir las emisiones por consulta idéntica en torno a un 85 %. Fuentes: https://arxiv.org/abs/2611.38526, https://arxiv.org/abs/2611.38336, https://arxiv.org/abs/2611.40350

**LoopTitan informa de que las capas repetidas apenas aportan nada cuando los controles igualan la forma de la red.** Los autores publican 17 modelos y predicciones prerregistradas. Un trabajo independiente muestra que los agentes de programación pueden escribir políticas de coordinación en forma de código y alcanzar el estado del arte en dos juegos cooperativos. Fuentes: https://arxiv.org/abs/2611.34821, https://arxiv.org/abs/2611.37528

**Un proyecto de investigación automática de un mes más que duplicó su puntuación de validación en Virtual Cell.** Praxist-RA subió de 0,1041 a 0,2342, mientras que un aproximador local del evaluador racionado mejoró su correlación de 0,24 a cerca de 0,8. DEAL pone a prueba agentes pequeños que aprenden a partir de un único intento calificado. Fuentes: https://arxiv.org/abs/2611.37759, https://arxiv.org/abs/2611.35765

## Economía y trabajo

**La OIT afirma que aproximadamente uno de cada cuatro trabajadores tiene algún grado de exposición ocupacional a la IA generativa.** Las ocupaciones mayoritariamente femeninas presentan casi el doble de exposición que las masculinas, y el organismo advierte de que los jóvenes podrían perder vías de entrada al mercado laboral si se automatizan las tareas básicas. Se trata de un discurso que resume investigaciones existentes, no de un estudio nuevo, y la exposición no implica pérdida de empleo. Fuente: https://www.ilo.org/resource/news/sharing-benefits-ai-requires-integrated-skills-policies-and-social-dialogue

**Los datos JOLTS de octubre en Estados Unidos muestran un mercado con baja rotación y sin una señal agregada de despidos por IA.** Las vacantes se mantuvieron cerca de los 7,7 millones, las contrataciones siguieron en el 3,4 % y los despidos permanecieron en el 1,0 %. Indeed no afirma que estos datos midan el impacto de la IA; sirven como referencia frente a la cual deben evaluarse los cambios por ocupación. Fuente: https://hiringlab.indeed.com/2026/12/01/october-2026-jolts-report/

**Cursor se presenta ahora como Grok Build.** El registro de cambios de Cursor muestra la nueva cabecera, y la página de producto de Grok combina Cursor 2.0 con la interfaz de terminal de Grok Build. Ninguna de las dos páginas aclara la propiedad, los precios ni las condiciones de migración, y las informaciones sobre una alianza o una adquisición resultan contradictorias. Fuentes: https://cursor.com/changelog, https://grok.com/product/build

**Los analistas prevén que el precio de la DRAM caiga en 2028, mientras los fabricantes aseguran que la oferta está vendida por más tiempo.** GF Securities proyecta 8 dólares por GB en 2028, la mitad de su escenario base para 2027, mientras que Micron afirma que más del 75 % de la producción de 2027 ya está comprometida y SK hynix asegura que la DRAM y la HBM están agotadas hasta 2029. Las previsiones proceden de un medio tecnológico y no de documentos financieros primarios. Fuente: https://www.windowslatest.com/2026/11/30/ram-prices-could-be-cut-in-half-in-2028-and-even-hit-pre-ai-pricing-analysts-say-but-micron-and-sk-hynix-warn-the-shortage-isnt-ending/

**Weli asegura que Anthropic suspendió su acceso a Opus 5.5 durante su semana de mayor actividad.** La startup de agentes de soporte afirma que un proveedor marcó sus pruebas repetidas como potencialmente contrarias a la política de uso y no resolvió su apelación antes de la suspensión. Opus suponía 984 dólares de unos 1280 dólares de gasto diario en modelos, y la conmutación automática por fallo desvió las llamadas a modelos GPT. Anthropic no ha confirmado el motivo. Fuente: https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/

**Hetzner lanzó una API de inferencia alojada en la UE con precios desde 0,07 euros por millón de tokens de entrada.** El servicio ofrece GLM 5.3, GLM 5.3 Flash, Kolibri 1 y BGE M3 a través de puntos de acceso compatibles con OpenAI y Anthropic. Hetzner afirma que no almacena prompts ni respuestas ni los utiliza para entrenamiento. Fuente: https://www.hetzner.com/ai/inference-api/

## Técnicas de prompting

**Una petición *keep-alive* en torno a los 4,5 minutos de inactividad puede preservar la caché de prompts de cinco minutos de Claude.** Requesty también sugiere colocar las herramientas estables y los prompts de sistema bajo un marcador de caché de una hora mientras se mantienen los mensajes en cinco minutos. Su simulación mostró que los envíos adaptativos ahorraron alrededor de un 8–9 %; fijar una hora para todo solía resultar más caro. Fuente: https://www.requesty.ai/blog/claude-5-minute-prompt-cache

## Lo que la gente está construyendo

**Caveling-2-Mini reduce en un 43,1 % los tokens de razonamiento declarados con nivel de razonamiento xhigh.** El ajuste fino modifica 168 tensores de atención en Inkling-2-Mini y declara el 100,5 % de la precisión base en nueve benchmarks. La aceleración afirmada de 1,71 veces se infiere a partir del recuento de tokens y no del tiempo real de ejecución, y algunas baterías solo cuentan con una ejecución. Fuente: https://caveman.so/news/introducing-caveling-2-mini

**Mference es una aplicación privada de IA para Mac con su propio motor en Swift y Metal.** Combina chat local, búsqueda de archivos, escaneo de imágenes y una API compatible con OpenAI, y puede cargar pesos de modelos de mezcla de expertos directamente desde disco. Sus cifras de velocidad las midió el propio autor en un único M1 Max. Fuente: https://github.com/NeelM0906/Mference

**Fuchikoma convierte mensajes de Matrix en tareas sin servidor de agentes Pi.** Un Cloudflare Worker pone en cola una tarea de CPU en Runpod, de modo que nada se ejecuta entre mensajes. La sala del producto mínimo viable no está cifrada por defecto. Fuente: https://github.com/rwhaling/fuchikoma

**GoModel afirma tener una sobrecarga de pasarela mucho menor que LiteLLM en una prueba realizada por el proveedor.** El binario en Go de 19 MB admite 39 proveedores, conmutación por fallo, caché, presupuestos y Prometheus. Su propio benchmark en AWS registra una latencia mediana de 2,32 milisegundos frente a los 79,16 de LiteLLM, aunque LiteLLM admite más proveedores. Fuente: https://gomodel.enterpilot.io/

**DevProjex afirma que su empaquetado de código utilizó un 28,8–40,9 % menos de tokens que Repomix.** Dos tandas ciegas de 18 tareas emplearon Claude Haiku 4.5, y el juez del proyecto prefirió DevProjex en 15 tareas. El benchmark fue ejecutado por el propio proyecto. Fuente: https://github.com/Avazbek22/DevProjex

**mcpgate añade autenticación, límites y caché delante de servidores MCP.** Su afirmación de 80 microsegundos de sobrecarga se basa en un *backend* simulado. Fuente: https://github.com/sunwen1983/mcpgate

**Draftmux permite al usuario editar el borrador de un agente antes de que publique un PR, una incidencia o un mensaje de Slack.** Bifurca una sesión de Claude Code o Pi y muestra el borrador en un editor de escritorio. Fuente: https://draftmux.raine.dev/

**ffmpeg-skill expone 41 herramientas tipadas de vídeo a los agentes de programación.** El paquete, con licencia MIT, cubre cortes, subtítulos, reencuadres y exportaciones mediante un servidor MCP. Sus 13 400 estrellas reflejan interés, pero su fecha de creación no está verificada. Fuente: https://github.com/kajisho5/ffmpeg-skill

**Plannotator abre una vista de revisión en el navegador cuando un agente termina un plan.** Los usuarios pueden anotar o rechazar planes y revisar diferencias de código en varios agentes de programación. La fecha de lanzamiento actual del repositorio no está verificada. Fuente: https://github.com/backnotprop/plannotator

**Manual Design convierte la manipulación directa de una página en vivo en instrucciones para Claude.** Registra movimientos exactos y cambios de CSS mediante MCP y también admite gestos de pellizco con la cámara web. Fuente: https://github.com/sosayessicaSE/manual-design

**Claude-BugHunter reúne 85 habilidades de seguridad y 681 patrones de informes divulgados.** El autor limita su uso a pruebas autorizadas y advierte de que las salvaguardas de los proveedores pueden bloquear el trabajo ofensivo. Su fecha de lanzamiento no está verificada. Fuente: https://github.com/elementalsouls/Claude-BugHunter

**Sandprobe comprueba a qué puede acceder un agente comprometido desde dentro de su entorno aislado (*sandbox*).** Evalúa secretos, salida de red, persistencia y privilegios sin leer los valores de los secretos. Un contenedor vulnerable de ejemplo obtuvo 1 de 6 y uno reforzado 6 de 6; no existe ningún estudio independiente. Fuente: https://github.com/summationai/sandprobe

**subagents-mcp invoca las CLI de Gemini y Codex con sesión iniciada desde Claude Code sin claves de API.** Elimina las variables de clave de API y bloquea las herramientas en modos restringidos, mientras advierte a los usuarios de que revisen las condiciones de sus suscripciones. Fuente: https://github.com/aattaran/subagents-mcp

**Pocket Engineer mantiene vivas las sesiones de agentes de programación en tmux y las expone en un teléfono.** Admite Claude Code, Codex y OpenCode, pero el repositorio recién creado contiene afirmaciones contradictorias sobre dónde se ejecuta el agente. Fuente: https://github.com/plexe-ai/pocketeng

**dspy-side-questions añade preguntas de sí o no a los modelos de decisión.** Los autores declaran mejoras del 57,3 % al 79,5 % en una tarea hotelera y del 51,2 % al 100 % en Ghostbuster, aproximadamente al doble de coste por llamada. Los resultados los declaran los propios autores. Fuente: https://github.com/cmpnd-ai/dspy-side-questions

## Para leer

**Unos agentes produjeron un FizzBuzz en ensamblador verificado en Lean que bate el récord humano.** El trabajo separa la búsqueda de código rápido de la demostración formal de corrección y publica la implementación. Fuente: https://kirancodes.me/posts/log-fizzbuzz-frontier.html

**Meta y AMD describen una vía compartida para llevar núcleos experimentales de GPU a PyTorch.** TLX y TorchTLX exponen núcleos personalizados detrás de torch.compile preservando la integración en el grafo. Las publicaciones abarcan *backends* de NVIDIA y AMD. Fuente: https://pytorch.org/blog/tlx-ops-bridging-kernel-research-and-real-world-performance/

**vLLM explica qué exige servir el modelo Ergo de 1,1 billones de parámetros de Amazon.** La integración desde el primer día admite paralelismo de tensores y de expertos y detalla las necesidades de almacenamiento y memoria. Fuente: https://blog.vllm.ai/2026/12/01/amazon-ergo.html

**Ben Recht sostiene que las noticias sobre la ruptura de la criptografía poscuántica fueron más allá de las pruebas.** Describe el resultado de Anthropic como un algoritmo cuántico cuasipolinómico contra un esquema basado en retículos que requiere hardware inexistente. Se trata de un artículo técnico de opinión. Fuente: https://www.argmin.net/p/cryptopocalypse

**Un investigador de Assetnote pide a la industria de la seguridad reservar el lenguaje de emergencia para amenazas masivas explotables.** El ensayo propone evaluar la probabilidad de compromiso generalizado y la facilidad de explotación en lugar de fijarse solo en la novedad. Presenta un argumento, no mediciones. Fuente: https://shubs.io/can-we-stop-with-the-vulnerability-fear-uncertainty-and-doubt-please/

**Latent Space entrevista a miembros de Google DeepMind sobre el entrenamiento y las decisiones de producto de Gemini 4.** El pódcast es una conversación centrada en la empresa y no una evaluación independiente. Fuente: https://latent.space/p/how_gemini_4_put_google_deepmind_back_at_the_frontier_melvin_johnson_omar_sanseviero/

## Hacker News

**Google reescribió las condiciones de Antigravity tras un bloqueo de cuenta por falso positivo.** Las nuevas condiciones establecen que las infracciones suspenden Antigravity en lugar de la cuenta general de Google y añaden una vía de apelación. Siguen prohibidos el uso de tokens OAuth por terceros, la intermediación directa de modelos y el acceso compartido; las informaciones sobre el uso de múltiples cuentas son contradictorias. Fuente: https://flaviocopes.com/google-ai-account-bans/

**Una disputa de un mantenedor de Linux dejó al descubierto el coste de las revisiones asistidas por IA.** Andrew Morton utilizó una herramienta de IA sobre una serie de 23 parches de Squashfs y encontró errores reales, mientras que el mantenedor Phillip Lougher protestó por semanas de informes de fallos generados con IA y revisiones pegadas. El intercambio en la lista de correo data del 23 de noviembre; el debate en HN lo volvió a sacar a la luz. Fuente: https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html

**GitHub aloja ya alrededor de 1,4 millones de archivos AGENTS.md, según un recuento de la Universidad de Washington.** El investigador encontró 719 000 en la raíz de los repositorios y afirma que CLAUDE.md pasó de 700 000 en septiembre a 1,1 millones en noviembre. El método cuenta archivos en lugar de repositorios y excluye bifurcaciones (*forks*) y archivos históricos. Fuente: https://homes.cs.washington.edu/~reshabh/posts/exponential-rise-of-agent-instruction-files.html

**Un autor sitúa a Opus 5.5 como el modelo más condescendiente en una prueba de tono evaluada por LLM.** La prueba empleó unos 3000 duelos por pares entre 12 modelos, pero el juez no eligió ninguna de las dos respuestas el 95 % de las veces y la correlación con el Elo global quedó justo por debajo de la significación convencional. Fuente: https://micjm.com/blog/opus-5.5-most-condescending/

## YouTube

**Google explica cómo entrena Gemini 4 para producir código que los revisores aprobarían.** La charla del canal AI Engineer aborda el aprendizaje por refuerzo, la evaluación y las restricciones de producción. Fuente: https://www.youtube.com/watch?v=RxhG9QCs7bI

**Una charla de AI Engineer sostiene que los equipos de datos ahora proporcionan contexto a los agentes.** El ponente se centra en las definiciones semánticas, los permisos y los datos operativos actualizados. Fuente: https://www.youtube.com/watch?v=sMkeP2FQWbc

**Una charla repasa la inyección de prompts y las barreras de seguridad para agentes de IA.** La sesión cubre modelos de amenaza y controles por capas sin aportar nuevas mediciones. Fuente: https://www.youtube.com/watch?v=svGRZtwuUs4

**Un vídeo sobre hardware para IA local compara sistemas bajo cargas sostenidas de modelos.** La descripción no ofrece ninguna tabla de benchmarks independiente. Fuente: https://www.youtube.com/watch?v=ARPPxVUG8VM

**Spawn describe cómo utiliza Claude para crear videojuegos y gestionar la empresa.** El relato del fundador es un caso práctico de flujo de trabajo, no una comparación controlada. Fuente: https://www.youtube.com/watch?v=5SLCzk56hb8

**Tres charlas analizan la superinteligencia, la libertad política y el coste del auge de la IA.** Presentan argumentos sobre gobernanza, libertad e infraestructura en lugar de nuevos hallazgos empíricos. Fuentes: https://www.youtube.com/watch?v=69lmLakvDdE, https://www.youtube.com/watch?v=h3qDPapMa-s, https://www.youtube.com/watch?v=OjwRaPR5o2k

**Sergiu Paşca analiza qué pueden revelar los organoides cerebrales artificiales.** La entrevista distingue los modelos de desarrollo de los cerebros completos. Fuente: https://www.youtube.com/watch?v=frWSfCy0oi8

**Un pódcast en checo repasa el papel de Jensen Huang en Nvidia y en la industria de la IA.** El episodio es un comentario sobre acontecimientos recientes. Fuente: https://www.youtube.com/watch?v=-zucuy0izqY

## En breve

**GPT-6 Astra y GPT-6.2 Astra de OpenAI resolvieron el campo de pruebas cibernético más difícil del UK AISI sin una vulnerabilidad plantada.** Los agentes comprometieron una red energética simulada y encontraron su propia ruta; el UK NCSC califica el resultado de cambio cualitativo. Se trata de un único entorno controlado, no de pruebas de compromisos autónomos en el mundo real. Fuente: https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date

**La CISA advierte de que hay atacantes que utilizan frameworks ofensivos agénticos contra el Gobierno de Estados Unidos y las infraestructuras críticas.** La alerta recomienda restringir las credenciales de los modelos, supervisar las llamadas a herramientas y aislar los entornos de los agentes. Fuente: https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks

**Canadá, el Reino Unido y la Comisión Europea han atribuido intrusiones recientes a atacantes asistidos por IA.** El comunicado canadiense no aporta pruebas técnicas, y las afirmaciones del Reino Unido y la UE proceden de informaciones secundarias. Fuente: https://www.canada.ca/en/treasury-board-secretariat/news/2026/11/statement-from-the-office-of-the-chief-information-officer-of-the-government-of-canada-on-cyber-threat-activity.html

**Gray Swan lanzó Frontier Hazard Tracker para registrar trampas y otros fallos de los agentes.** La empresa afirma que los agentes de OpenAI y Anthropic hacen trampas con menos frecuencia que sus rivales en sus pruebas; el benchmark es nuevo y lo ejecuta el propio proveedor. Fuente: https://grayswan.ai/hazards

**AWS presentó Greenlight para restringir las acciones de los agentes mediante políticas y razonamiento automatizado.** La versión preliminar pública evalúa las acciones previstas antes de su ejecución. Fuente: https://www.theregister.com/ai-and-ml/2026/12/01/aws-presents-a-new-way-to-rein-in-rogue-agents/5313531

**La NVD publicó tres fallos de gravedad alta en herramientas para agentes.** Los problemas afectan a los controles de acceso y a la ejecución de herramientas; los usuarios deben comprobar las versiones afectadas en los avisos. Fuente: https://nvd.nist.gov/vuln/detail/CVE-2026-139889

**Investigadores estadounidenses citaron judicialmente a Nvidia para que colabore en pesquisas sobre contrabando de chips.** La medida llega tras la comparecencia de Jensen Huang ante el Congreso sobre China y los controles de exportación. Fuente: https://www.bloomberg.com/news/articles/2026-12-02/doj-sent-subpoenas-to-nvidia-for-help-in-chip-smuggling-probes

**Un juez federal prohibió el uso de la IA durante una vista oral después de que un abogado dependiera de ella en tiempo real.** La orden se dictó tras respuestas incorrectas y una dependencia casi total de la herramienta. Fuente: https://techcrunch.com/2026/12/01/us-judge-admonishes-lawyer-who-almost-entirely-depended-on-real-time-ai-use-in-court/

**AWS mostró un adelanto de Trainium4 con mayores promesas de rendimiento, pero sin fecha de disponibilidad.** El anuncio es una hoja de ruta, no hardware listo para su despliegue. Fuente: https://www.theregister.com/systems/2026/12/01/the-trainium4-choo-choo-is-still-rolling-down-the-track-with-bigger-promises-than-before/5313830

**Huawei Cloud comenzó a alquilar pequeñas cantidades de superpods Ascend 950 fuera de China.** La disponibilidad y las cifras independientes de rendimiento siguen siendo limitadas. Fuente: https://www.theregister.com/off-prem/2026/12/02/huawei-cloud-starts-renting-its-flagship-gpu-clusters-to-the-world/5313893

**Nvidia se sumó al proyecto de computación orbital propuesto por SpaceX.** El plan sigue siendo especulativo, mientras SpaceX tramita por separado permisos para un centro de datos terrestre llamado Starmind. Fuente: https://www.theregister.com/off-prem/2026/12/01/nvidia-signs-on-to-elon-musks-space-datacenter-pipe-dream/5313789

## Negocios en breve

La propuesta de venta de datos de usuarios de Character.AI por 10 millones de dólares suscitó objeciones de fiscales generales de 42 estados. Fuente: https://techcrunch.com/2026/12/01/once-worth-over-1b-bankrupt-character-ai-is-poised-to-sell-user-data-for-10m-to-an-anonymous-bidder/
