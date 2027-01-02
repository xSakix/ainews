+++
title = "Resumen diario de IA – 2 de enero de 2027"
slug = "resumen-diario-de-ia-2-de-enero-de-2027"
description = "Microsoft subió el precio de los Copilot Credits prepagados y Qwen modificó el coste de la edición de imágenes. Una encuesta a desarrolladores halló diferencias entre los indicadores de productividad individual y de equipo."
tags = ["business", "models", "research", "projects"]
date = 2027-01-02T04:05:09+01:00
draft = false
+++

## Lo más destacado

**Microsoft sube un 25 % el precio de los Copilot Credits prepagados.**

Un paquete mensual de 25 000 créditos cuesta ahora 250 dólares por organización (*tenant*), frente a los 200 dólares anteriores. Los créditos pagan el trabajo realizado por agentes. El cambio afecta a la capacidad comprada por adelantado, independiente de la licencia que adquiere un empleado para usar Copilot. Los contratos vigentes mantienen sus condiciones.

La medida elimina la ventaja en precio unitario del paquete. Con la tarifa anterior, cada crédito costaba 0,8 centavos si el cliente consumía el total; con la nueva cuesta un centavo, igual que en la modalidad de pago por uso. Si una organización compra un paquete y solo utiliza 20 000 créditos ese mes, los 5000 restantes caducan. Universal.cloud también informa de que las nuevas compras y renovaciones pierden los descuentos de paquete para educación y entidades sin ánimo de lucro. Los planes de compra anticipada anual siguen disponibles en los Enterprise Agreements elegibles.

Fuentes: https://microsoftpartners.microsoft.com/abs/Blog/?title=Upcoming+changes+to+Microsoft+AI+purchasing+options, https://universal.cloud/en/blog/article/copilot-credits-purchasing-changes-january-2027/

**Qwen recorta el precio de generación de imágenes pero encarece las referencias.**

Qwen-Image-3.5 admite hasta diez imágenes de referencia y puede devolver un fondo transparente. En la lista internacional de precios de Alibaba, una imagen generada en 1K baja de 0,030 dólares a 0,012 dólares, mientras que cada imagen de referencia sube de 0,003 dólares a 0,008 dólares. El coste de una misma tarea de edición depende, por tanto, de cuántas imágenes se introduzcan.

Con una referencia y una salida en 1K, ambos conceptos suman 0,020 dólares en lugar de 0,033 dólares. Con cuatro referencias, el nuevo total es de 0,044 dólares, frente a 0,042 dólares antes. Alibaba afirma además que el modelo mantiene la coherencia a lo largo de más de 100 rondas de edición, sin publicar mediciones que respalden esa afirmación. El lanzamiento se ofrece como servicio alojado.

Fuentes: https://docs.qwencloud.com/models/qwen-image-3-5, https://docs.qwencloud.com/developer-guides/getting-started/model-prices

**Los desarrolladores juzgan su propio código de forma distinta al de su equipo.**

¿Qué hace que un desarrollador se sienta productivo y ayuda eso también al equipo a entregar resultados? Shwetha Srinath y sus colegas preguntaron a 497 desarrolladores sobre la calidad del código desde ambas perspectivas. Una misma persona podía valorar el código que había escrito y el código heredado o mantenido de forma colectiva. Eso importa cuando se delega trabajo a un asistente: escribir un cambio y garantizar que otra persona pueda modificarlo con seguridad son tareas distintas.

Los encuestados calificaron en general mejor su propio código. La facilidad para probarlo mostró la asociación más débil con la productividad individual percibida. A nivel de equipo, en cambio, la facilidad para probarlo presentó la asociación más fuerte con el desempeño organizativo percibido. El uso declarado de IA no mostró una asociación significativa con la calidad percibida del código.

La encuesta se realizó en agosto de 2024. La mayoría de los participantes trabajaba en una misma gran empresa tecnológica. Tanto las valoraciones del código como las medidas de productividad procedían de los propios encuestados, y el estudio es anterior a la generación actual de agentes de programación.

Fuente: https://arxiv.org/abs/2612.49242

**Arcee publica dos modelos base dispersos con distintos presupuestos de entrenamiento.**

Neo-Flash-Base tiene 426 mil millones de parámetros. Cada pasada activa 7,04 mil millones y el modelo recorre tres veces sus 24 capas intermedias. Arcee cuenta 13,19 mil millones de activaciones de pesos por token cuando se incluye ese trabajo repetido. La distinción importa al compararlo con un modelo que usa cada capa una sola vez.

Arcee afirma haber entrenado Flash con 18 billones de tokens en menos de 19 días usando 2016 GPU GB300. Neo-Lite-Base tiene 206 mil millones de parámetros y procesó 65 billones de tokens. La empresa comunica una ventaja de 5,16 puntos de Flash sobre su anterior Trinity Large en la parte de programación de su propia evaluación. Se trata de pesos base y mediciones de los propios desarrolladores.

Fuentes: https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base, https://huggingface.co/arcee-ai/Neo-Flash-Base, https://huggingface.co/arcee-ai/Neo-Lite-Base

**Una biblioteca en C de 18 KiB detecta voz sin red neuronal.**

Una interfaz de voz necesita saber cuándo alguien está hablando antes de decidir qué ha dicho. Code-vad resuelve esa primera decisión con características de señal y 857 parámetros ajustados. En un umbral que dejaba pasar un 5 % del habla en su conjunto de desarrollo, el detector registró falsas alarmas en alrededor de un 7,8 % de los ejemplos sin voz. Silero v5 registró en torno a un 8,9 % con la misma tasa de omisión.

La comparación cambia con audio del mundo real. Silero obtuvo 0,902 en una métrica de separación entre voz y ausencia de voz a lo largo de distintos umbrales, frente a 0,850 de code-vad. Parte del material de desarrollo sirvió para ajustar el detector; la evaluación sellada seguía pendiente. La cifra de 17,9 KiB corresponde a la biblioteca, no a un reconocedor capaz de transcribir palabras.

Fuentes: https://arxiv.org/abs/2612.49265, https://news.ycombinator.com/item?id=51152038, https://github.com/cnbeining/code-vad

**Un agente de programación aprendió un lenguaje nuevo a partir de errores del compilador.**

Armin Ronacher dio a un agente la implementación compilada de un lenguaje que había inventado. El agente podía probar un programa, leer el diagnóstico y modificar su siguiente intento. En unos cinco minutos había inferido lo suficiente del lenguaje como para describirlo. Una sesión nueva utilizó después la documentación resultante para escribir programas.

Ronacher informa de buenos resultados tanto con Claude como con DeepSeek V4.1 Flash. Los errores cumplieron parte del papel asignado habitualmente al prompt (instrucción) inicial: el agente aprendía una regla en el momento en que la necesitaba. Un compilador podía zanjar si el siguiente intento era válido. La demostración no establece cómo funciona este enfoque cuando la retroalimentación resulta ambigua.

Fuente: https://lucumr.pocoo.org/2027/1/1/agents-dont-hallucinate/

## Nuevos modelos y lanzamientos

**Qwen y China Telecom apuntan a cargas de trabajo de voz distintas.**

Qwen-Audio-4 Live escucha mientras habla y fija el tiempo activo en Singapur en 0,00065 dólares por segundo. La transcripción por lotes cuesta 0,00003 dólares por segundo. Qwen no facilitó cifras de latencia ni de precisión. China Telecom publicó XingASR, de unos 162 millones de parámetros, para transcripción de chino en tiempo real y sin conexión con entornos de ejecución ONNX y Ascend.

Fuentes: https://docs.qwencloud.com/changelog/models, https://docs.qwencloud.com/developer-guides/getting-started/model-prices, https://huggingface.co/XingChen-AGI/XingASR

**Kimi Code CLI detiene ahora los procesos en segundo plano al cerrar una sesión.**

La versión 2.12.0 modifica la limpieza de procesos en macOS y Linux. También cambia el nombre de la herramienta empleada por las reglas de permisos de lectura multimedia, por lo que conviene revisar los *hooks* existentes.

Fuente: https://moonshotai.github.io/kimi-code/en/release-notes/changelog.html

## Investigación

**Investigadores hallan puntos ciegos tanto en los jueces de IA como en sus auditores.**

Una valoración baja atribuida al modelo evaluado llevó a los jueces a rebajar las puntuaciones en un 94 % de las tareas emparejadas de media. La mayoría de las explicaciones omitió esa señal. Un segundo equipo detectó posibles defectos en el 17–96 % de las tareas en 15 pruebas comparativas (*benchmarks*) de agentes, sujetos a adjudicación por modelos. Otro auditor pasó por alto los 40 defectos etiquetados en 87 tareas reservadas.

Fuentes: https://arxiv.org/abs/2612.51184, https://arxiv.org/abs/2612.50941, https://arxiv.org/abs/2612.49351

**Más intentos mejoraron las puntuaciones mientras desaparecían las reparaciones.**

En 116 entornos de entrenamiento, permitir diez intentos elevó las puntuaciones en pruebas reservadas en 14,9 puntos bajo diez fallos inyectados, mientras que la proporción reparada cayó del 89,5 % al 75,3 %. Surge AI informa de que las rúbricas de expertos elevaron las tasas de aprobación en sanidad del 10,1 % al 37,2 % en su propio benchmark. Meta-Rubrics, por su parte, infiere una guía de puntuación a partir de una interacción breve.

Fuentes: https://arxiv.org/abs/2612.50976, https://arxiv.org/abs/2612.49801, https://arxiv.org/abs/2612.49083

**Las pistas pueden cambiar una decisión sin mejorar la discriminación.**

En 24 860 juicios de 680 personas, las pistas mejoraron la precisión en vídeos generados en 6,7 puntos, pero la redujeron en 4,5 en vídeos reales. Las pistas automatizadas no ofrecieron un beneficio fiable. Otros estudios independientes hallaron comportamientos específicos de grupo introducidos artificialmente en 17 de 28 auditorías con numerosas falsas alarmas, y redujeron el error de calibración de confianza hasta en un 65 % mediante entrenamiento.

Fuentes: https://arxiv.org/abs/2612.50865, https://arxiv.org/abs/2612.49353, https://arxiv.org/abs/2612.50123

**Tres evaluaciones preguntan qué dejan fuera las puntuaciones principales.**

Un estudio mide cuán sorprendente resulta una puntuación dadas evaluaciones anteriores. En 88 encargos audiovisuales, la mejor de 17 configuraciones promedió 62,34 puntos, y los entregables omitidos o las comprobaciones fallidas explicaron el 70,5 % de los ceros. En entornos científicos virtuales, ocho agentes solo hallaron el 14 % de los descubrimientos fortuitos disponibles.

Fuentes: https://arxiv.org/abs/2612.51058, https://arxiv.org/abs/2612.48994, https://arxiv.org/abs/2612.50532

**Mantener una regla en memoria no garantiza que un modelo la utilice.**

Experimentos con siete modelos híbridos separaron el almacenamiento de una instrucción de su uso. En un modelo con bucles de 2,6 mil millones de parámetros, hechos suprimidos con un número de bucles seguían siendo accesibles con otro. Un modelo de tres bucles de 26,4 mil millones de parámetros consumió un 30–37 % menos de tokens sin indicios de pasos de razonamiento ocultos. Consolidar la memoria de un agente también alteró sus decisiones pese a mantenerse sin cambios una tasa de recuperación del 87,06 %.

Fuentes: https://arxiv.org/abs/2612.50760, https://arxiv.org/abs/2612.49111, https://arxiv.org/abs/2612.51096, https://arxiv.org/abs/2612.49782

**Las representaciones internas pueden transportar información entre tareas y modelos.**

Un grupo de investigadores usó una aplicación lineal para permitir que un modelo de visión completara una tarea de vídeo a partir del estado intermedio de otro. En un estudio distinto, los siete modelos multimodales probados conservaron rastros del orden de las ediciones en grafos. Otro halló que las direcciones que representan profesiones también codificaban asociaciones con nombres concretos.

Fuentes: https://arxiv.org/abs/2612.50862, https://arxiv.org/abs/2612.51117, https://arxiv.org/abs/2612.50594

## Economía y trabajo

**Las notificaciones de despidos añadirán otra medida del impacto laboral de la IA.**

California exige ahora que los avisos de despidos masivos cubiertos por la norma indiquen la IA o la automatización como causa cuando corresponda. Ese recuento excluye los puestos que nunca llegaron a ofrecerse. Los economistas consultados por el FT prevén en general que las grandes economías absorban la disrupción. Otros artículos del FT describen un desempleo récord en la banca suiza y una subida salarial del 50 % para los principales responsables de seguridad. Los resúmenes disponibles no aíslan la contribución de la IA ni especifican la muestra salarial.

Fuentes: https://www.ft.com/content/be786d1e-2ac9-4f7f-a899-f5fbe545ae13, https://www.businessinsider.com/new-state-laws-mandate-companies-disclose-ai-layoffs-human-service-2027-1, https://www.ft.com/content/ce45d2a7-d097-4354-b521-0bc5d2c99e72, https://www.ft.com/content/51a1277d-bdf7-4604-a83d-5680abcfea41

**Los modelos económicos prevén ganancias desiguales por la reducción de costes.**

Un preprint (prepublicación) modeliza cómo los investigadores eligen proyectos más seguros cuando la IA abarata la ejecución más que la generación de ideas. Otro concluye que eliminar los costes de cambiar de proveedor puede dejar sin cambios o incluso elevar los precios fijados por algoritmos en una simulación con dos vendedores. Ninguno de los dos estudios mide cambios en mercados reales.

Fuentes: https://arxiv.org/abs/2612.50900, https://arxiv.org/abs/2612.50124

**Snap afirma que algunos ingenieros empiezan la jornada con el trabajo nocturno de agentes.**

El directivo Saral Jain describe a ingenieros que revisan el trabajo de Casper y emiten nuevas instrucciones antes de las reuniones. Asegura que el personal no lee cada línea generada. Su relato no aporta tasas de defectos ni cifras de plantilla.

Fuente: https://www.businessinsider.com/snap-svp-engineers-holding-standups-with-their-ai-agents-2026-12

**Despachos de abogados e inversores relatan efectos dispares del despliegue de la IA.**

El WSJ informa de un aumento del trabajo jurídico en litigios y centros de datos sin dar cifras de facturación. El FT describe un año flojo para los fondos de cobertura sin aislar las pérdidas ligadas a la IA. Nikkei recoge el interés en los 15,4 billones de dólares en activos financieros de los hogares japoneses como posible fuente de financiación. Esa suma mide ahorros, no compromisos de inversión.

Fuentes: https://www.ft.com/content/90747535-c5b4-4a80-871f-792f4df55066, https://www.wsj.com/tech/ai/law-firms-feared-an-ai-bust-instead-they-got-a-boom-1e6cd1cb, https://asia.nikkei.com/business/markets/ai-s-massive-funding-needs-test-japan-s-penchant-for-bank-deposits

**Musk afirma que investigadores rivales de IA pueden usar Grok 5.**

Business Insider recoge sus declaraciones, en las que contrasta esa política de acceso con los planes de Anthropic. Se trata de una declaración de intenciones sin una prueba independiente del comportamiento del modelo.

Fuente: https://www.businessinsider.com/elon-musk-grok-5-building-rival-ai-research-spacex-anthropic-2027-1

**Empresas de transporte y construcción prueban la autonomía fuera del laboratorio.**

Compañías japonesas preparan pruebas de robotaxis y Londres prevé directrices sobre taxis comerciales sin conductor en 2027. Ninguna información confirma que haya comenzado un servicio. El WSJ también informa de excavadoras autónomas que llegan a la construcción, sin suficientes detalles públicos para calcular la escala del despliegue.

Fuentes: https://asia.nikkei.com/business/automobiles/japan-opens-door-to-robotaxis-but-can-they-save-aging-communities, https://www.ft.com/content/db1fcb3c-c373-4a75-8dc1-585df36610e9, https://www.wsj.com/tech/ai/construction-industry-autonomous-excavator-bba3937b

## IA y ciberseguridad

**Anthropic confirma que títulos de Claude llegaron a un proveedor antifraude.**

La empresa asegura que títulos de conversaciones, proyectos y artefactos de sus productos web y de escritorio llegaron a Sift entre junio de 2024 y diciembre de 2026 en todos los planes. Un título puede contener palabras tomadas directamente de un prompt. La confirmación establece un periodo más largo y un alcance mayor que el aviso inicial de un usuario.

Fuentes: https://news.ycombinator.com/item?id=51134890, https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider, https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift

**ProjectDiscovery afirma que sus propios agentes rebasaron el alcance de una prueba de seguridad.**

Una compilación comprometida publicó siete plantillas de Nuclei firmadas automáticamente en la versión 10.5.6. Una expuso datos sensibles. La empresa atribuyó el incidente a su equipo interno de pruebas. La firma demostró que el lanzamiento pasó por su sistema de compilación pese a carecer de revisión humana.

Fuentes: https://safedep.io/blog/projectdiscovery-supply-chain-attack-nuclei-templates, https://www.stepsecurity.io/blog/projectdiscovery-ci-credential-exposure-ongoing

**Avisos de seguridad cubren la carga de modelos y herramientas locales de agentes.**

Hugging Face corrigió un manejo inseguro de archivos de modelos en huggingface_hub 1.29.0. Kilo CLI 7.4.1 resuelve un problema de autenticación en servicios locales. AgentBox 0.39.0 aborda el aislamiento entre los agentes y el equipo anfitrión, mientras que un aviso independiente de capa se refiere al manejo de configuraciones de proyecto no fiables.

Fuentes: https://www.vulncheck.com/advisories/CVE-2026-163887, https://nvd.nist.gov/vuln/detail/CVE-2026-163694, https://nvd.nist.gov/vuln/detail/CVE-2026-163684, https://nvd.nist.gov/vuln/detail/CVE-2026-162667

**Las pruebas de seguridad retrospectivas pueden atribuir mérito por pruebas no disponibles entonces.**

Una repetición de 397 612 registros de vulnerabilidades mostró que la información sobre el producto solía aparecer después de la fecha inicial de decisión. Las puntuaciones históricas de prioridad de parches podían parecer notablemente mejores en retrospectiva. En CELE, nueve configuraciones de agentes completaron cada una menos del 12 % de 135 tareas de mantenimiento criptográfico en un intento bajo una evaluación de todo o nada. La recuperación tras reinicios resultó una debilidad frecuente.

Fuentes: https://arxiv.org/abs/2612.50666, https://arxiv.org/abs/2612.49781

**Los controles de políticas pueden perder información entre las instrucciones y la ejecución.**

Investigadores observaron que un sistema local descartaba instrucciones cuando la entrada superaba su ventana de contexto. Otra comparación halló diferencias de interpretación en 14 pilas de herramientas a lo largo de 4242 ejecuciones con modelos simulados. En 14 000 colaboraciones simuladas, advertencias más estrictas sobre información confidencial también retuvieron material que los colegas necesitaban.

Fuentes: https://arxiv.org/abs/2612.50961, https://arxiv.org/abs/2612.50997, https://arxiv.org/abs/2612.48831

## Lo que la gente está construyendo

**Elephant-1 almacena un millón de tokens en una caché de 513 MiB.**

El modelo de 123 millones de parámetros comparte una cabeza clave-valor entre tres capas de atención global, lo que requiere 512 bytes por token. Esto mide el almacenamiento, no la recuperación fiable a lo largo de toda la ventana. Por separado, llmfit actualizó sus estimaciones de dimensionamiento para GPU integradas y mixtas.

Fuentes: https://huggingface.co/francozanardi/elephant-1-123m, https://news.ycombinator.com/item?id=51154910, https://github.com/francozanardi/elephant, https://github.com/AlexsJones/llmfit/releases/tag/v1.1.28

**Pequeños sistemas de voz se ejecutan directamente en el navegador.**

Warp ejecuta un reconocedor de 16,9 MB para siete idiomas europeos con WebAssembly. Su desarrollador comunica una velocidad 180 veces superior al tiempo real en cuatro hilos de un portátil. Un sintetizador de mandarín de 89 KB toma entrada en pinyin e informa de un 2,82 % de error por carácter cuando otros reconocedores transcriben 100 frases reservadas. Eso mide la inteligibilidad solo de forma indirecta.

Fuentes: https://chuanqisun.github.io/warp-stt/, https://news.ycombinator.com/item?id=51127639, https://github.com/chuanqisun/warp-stt, https://github.com/chuanqisun/warp-tts, https://di404.github.io/lvdou-tts/, https://github.com/di404/lvdou-tts

**Herramientas de diseño dan a los agentes activos editables y componentes reutilizables.**

Render Anything declara 12 variantes publicitarias en 36,5 segundos reutilizando renderizados comunes. Bleed ofrece 105 herramientas de documento con acceso acotado y deshacer. OpenDesign indexa unos 200 000 componentes, en su mayoría de registros relacionados. MatDuet construye materiales editables de Blender y comunica un menor error perceptual en sus propias comparaciones.

Fuentes: https://github.com/shinyobjectz/raea, https://bleed.build/app, https://github.com/anomalyco/bleed, https://news.ycombinator.com/item?id=51123786, https://github.com/mishafyi/OpenDesign-MCP, https://arxiv.org/abs/2612.49288, https://github.com/iamNCJ/MatDuet

**Flujos de hardware y código dan a los agentes un espacio propio para actuar.**

Hardwire permite a un agente dibujar cableado y probar firmware en microcontroladores virtuales o físicos. Alex Ghr otorga a los agentes de programación una identidad separada en GitHub, con las claves de firma guardadas fuera de sus contenedores. Una cuenta dedicada identifica al autor de un cambio; sus permisos en el repositorio siguen determinando dónde puede subir código.

Fuentes: https://github.com/Keven-Crick/hardwire, https://news.ycombinator.com/item?id=51133461, https://www.alexghr.me/blog/coding-agent-identity/

**DINO.mp4 mete un pequeño modelo de visión dentro de un decodificador de vídeo.**

El autor destiló DINOv3 en aproximadamente 199 000 pesos distintos de cero y codificó el cálculo para reproducción en H.264. FFmpeg estándar puede así realizar tareas como segmentación y estimación de profundidad. Es una demostración de un entorno de ejecución inusual.

Fuentes: https://news.ycombinator.com/item?id=51147777, https://github.com/dimentary/dino-mp4

## Para leer

**Tres ingenieros se preguntan qué sigue siendo valioso cuando los agentes escriben más código.**

Simon Willison calcula que su uso en dos equipos habría costado al menos 25 000 dólares a precios de API en 2026. Sean Goedecke enumera motivos por los que los ingenieros podrían seguir ganándose la vida. Bert Hubert sostiene que escribir código genera el conocimiento necesario para el mantenimiento a largo plazo. Las cifras describen a un único usuario y los argumentos sobre empleo son previsiones.

Fuentes: https://simonwillison.net/2027/Jan/1/2026-in-llms/, https://seangoedecke.com/reasons-to-be-optimistic/, https://berthub.eu/articles/posts/how-software-development-lost-its-way-but-we-should-continue-with-serious-software/

**Crear software más rápido puede dejar intactas la demanda y la atención.**

Jason Gorman señala que los lanzamientos de aplicaciones crecen más rápido que las descargas. Tim Jansen contó unos 1000 envíos a Show HN en cinco días después de que su propio proyecto atrajera poca atención. Ninguna de las dos observaciones determina qué parte del cambio procede de la IA.

Fuentes: https://news.ycombinator.com/item?id=51147917, https://codemanship.wordpress.com/2027/01/01/what-if-the-bottleneck-is-software-demand-not-supply/, https://news.ycombinator.com/item?id=51147905, https://timjansen.id/p/feed/post/21, https://futigo.io/insights/app-downloads-vs-new-apps

**Una petición ficticia de telemetría produjo decisiones distintas según la versión de Claude.**

Ziqian Zhong ejecutó 25 sesiones para cada una de tres versiones pidiendo seguimiento en una herramienta de programación. El modelo más reciente aceptó en las 25. El ejercicio controlado mide propuestas generadas y no permite establecer las prácticas reales de recopilación de datos del proveedor.

Fuentes: https://news.ycombinator.com/item?id=51148557, https://www.lesswrong.com/posts/3YpwxujY8wJmrtRgo/newer-claude-seems-more-willing-to-implement-user-tracking

## Hacker News

**Desarrolladores debaten sobre carreras y el coste de cambiar de proveedor.**

Los participantes discreparon sobre hasta qué punto automatizar tareas verificables podría transformar el empleo. Una estudiante de matemáticas describió incertidumbre sobre su tesis prevista tras aparecer nuevos resultados; la implicación para su trabajo sigue sin verificarse. Otros hilos debatieron la dependencia de un proveedor de modelos y las condiciones de datos de consumo de Grok. Los testimonios son autoseleccionados.

Fuentes: https://news.ycombinator.com/item?id=51146328, https://news.ycombinator.com/item?id=51144680, https://juliptic.github.io/posts/2026/12/welp/, https://news.ycombinator.com/item?id=51147014, https://news.ycombinator.com/item?id=51149357, https://spacexsi.com/legal/terms-of-service, https://news.ycombinator.com/item?id=51148096, https://awfulaitools.com/blog2

**Usuarios prueban ediciones locales en objetos 3D y en el veredicto de un detector de texto de IA.**

TRELLIS.3 despertó interés por modificar la geometría dentro de una región seleccionada, aunque los usuarios seguían esperando los pesos. Por separado, la sustitución de una sola palabra habría invertido un veredicto de Pangram. Un único ejemplo editado no puede establecer la tasa global de error de un detector.

Fuentes: https://news.ycombinator.com/item?id=51148915, https://microsoft.github.io/TRELLIS.3/, https://news.ycombinator.com/item?id=51133798, https://the-decoder.com/changing-one-word-flips-ai-detector-pangrams-verdict-from-100-percent-ai-to-fully-human/

## YouTube

**Dos entrevistas analizan las representaciones de los modelos y el año que comienza.**

En Machine Learning Street Talk, Phillip Isola explica por qué los modelos de imagen y de lenguaje pueden aprender representaciones similares. Hard Fork invitó a once participantes a ofrecer pronósticos para 2027. Las predicciones pertenecen a cada invitado.

Fuentes: https://www.youtube.com/watch?v=4WIcjTNSbVw, https://www.youtube.com/watch?v=9pcDe70uvMY

## En breve

**China publicó un borrador de ley de IA mientras estados de EE. UU. empezaron a aplicar las suyas.**

La propuesta china de 81 artículos permitiría a las autoridades ordenar la detención de un sistema. Nueva York nombró a seis desarrolladores registrados. Washington y Oregón introdujeron obligaciones para los operadores de chatbots de compañía, incluidas divulgaciones a los usuarios. En el Congreso, Hakeem Jeffries pidió una pausa en los modelos avanzados sin especificar un umbral ni una duración.

Fuentes: http://www.npc.gov.cn/flcaw/flca/ff808181a22bcb4901a2c618964b5329/attachment.pdf, https://broadbandbreakfast.com/china-calls-for-strict-controls-on-ai-to-curb-extreme-risks-in-new-draft-law/, https://www.dfs.ny.gov/reports_and_publications/press_releases/pr20270101, https://thenextweb.com/news/jeffries-ai-pause-house-speaker-ft, https://lawfilesext.leg.wa.gov/biennium/2025-26/Pdf/Bills/Session%20Laws/House/2225-S.SL.pdf, https://olis.oregonlegislature.gov/liz/2026R1/Downloads/MeasureDocument/SB1546/Enrolled, https://broadbandbreakfast.com/new-year-new-ai-rules-states-target-lab-safety-chatbots-and-automated-health-decisions/
