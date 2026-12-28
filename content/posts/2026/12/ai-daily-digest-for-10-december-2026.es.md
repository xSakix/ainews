+++
title = "Resumen diario de IA – 10 de diciembre de 2026"
slug = "resumen-diario-de-ia-10-de-diciembre-de-2026"
description = "ADP detecta una brecha en el trabajo por encargo, OpenAI mide la electricidad por solicitud y Black Forest Labs combina imágenes, movimiento y sonido en un solo modelo de video."
tags = ["models", "agents", "research", "business"]
date = 2026-12-10T06:24:48+01:00
draft = false
+++

## Lo más destacado

**ADP detecta una brecha entre dos tipos de trabajo por encargo.**

Casi el 60 % de los empleados temporales estadounidenses en los datos de nóminas de 2025 de ADP trabajaba en ocupaciones situadas en los dos quintos inferiores de exposición a la automatización mediante IA. Los contratistas independientes se asemejaban más a los empleados fijos: una mayor proporción desempeñaba ocupaciones en las que ya se utiliza la IA como apoyo en las tareas.

Łukasz Below cruzó las ocupaciones con dos indicadores: qué puede automatizar la IA y en qué puede ayudar a una persona. La presencia física resulta determinante en puestos como el de socorrista. Una menor exposición deja también menos margen para aprovechar las mismas herramientas. El análisis no ofrece tamaño de la muestra ni estimación de empleos perdidos.

Fuente: https://www.adpresearch.com/research/you-call-that-a-wrap

**OpenAI midió 0,33 vatios-hora en la solicitud mediana y 2,9 en la media.**

OpenAI cruzó las solicitudes de julio de ChatGPT y Codex con los registros de centros de datos que cubren algo más de una cuarta parte de su capacidad de inferencia. Una solicitud puede incluir varias búsquedas o pasos. Las tareas largas elevan la media, un factor relevante al calcular la electricidad necesaria para un millón de solicitudes.

El uso directo mediano de agua fue de 0,002 mililitros, frente a una media de 0,97. En las instalaciones de Estados Unidos, las estimaciones equivalentes del agua consumida para generar electricidad fueron de 0,91 y 11 mililitros. Cada mediana se calculó por separado. El entrenamiento, las solicitudes a la API, la construcción y la fabricación de chips quedan fuera de estas cifras.

Fuentes: https://openai.com/index/how-much-water-and-electricity-does-ai-use/, https://openai.com/index/how-much-water-and-electricity-does-ai-use, https://news.ycombinator.com/item?id=50828791, https://news.ycombinator.com/item?id=50824941

**FLUX 3.1 Video admite imágenes, secuencias y sonido en una sola solicitud.**

Un editor de video puede aportar la fotografía de un producto, un clip que muestre cómo se mueve una persona y una pista de audio. Black Forest Labs afirma que su modelo puede combinarlos para generar un nuevo plano con sonido. También acepta texto y permite editar video existente a través del estudio o de la API.

El laboratorio informa de que dos imágenes de referencia tardaron 28,1 segundos en convertirse en cinco segundos de video a 720p. Cita puntuaciones en Design Arena de 1338 Elo para múltiples imágenes y de 1400 para medios mixtos. Esas puntuaciones reflejan preferencias entre resultados, mientras que el ejemplo cronometrado describe una configuración concreta de generación.

Fuente: https://bfl.ai/blog/flux-3-1-video

**Relecture revisa documentos ofimáticos con menos de 1,7 GB de memoria.**

La aplicación de código abierto lleva un modelo de dos mil millones de parámetros a LibreOffice y OnlyOffice. Se ejecuta en local mediante llama.cpp. Relecture guarda los resultados frase por frase, de modo que editar un pasaje no obliga a pasar de nuevo todo el documento por el modelo.

El proyecto menciona inglés y español y publica el código bajo licencia AGPL-3.0. Su documentación indica el requisito de memoria, pero no cifras comparativas de precisión. Un equipo que la evalúe puede comprobar si cabe en su equipamiento de oficina antes de saber cuántas de las correcciones sugeridas aceptaría un editor.

Fuente: https://github.com/arnaudsm/Relecture

**Una prueba de memoria muestra que las sesiones de programación son más difíciles de buscar que los chats.**

David Corvoysier construyó recall-eval en torno a 676 preguntas. Cuatro conjuntos proceden de sesiones de programación y dos utilizan conversaciones de ShareGPT como control. En una conversación, la pregunta y su respuesta suelen aparecer cerca una de otra. Un agente de programación puede encontrar la respuesta en el resultado de una herramienta varios turnos después de la instrucción que explica su relevancia.

Un método base por palabras clave con reordenación encontró la respuesta entre los ocho primeros resultados en el 96 % de las preguntas de ShareGPT. Incluso los 30 mejores candidatos dejaron fuera la respuesta en entre el 19 % y el 33 % de las preguntas procedentes de sesiones de programación. Adjuntar turnos cercanos ayudó. Corvoysier ajustó su propia herramienta sobre la prueba comparativa (*benchmark*), y la puntuación no penaliza la longitud del material devuelto.

Fuente: https://huggingface.co/blog/recall-eval

## Nuevos modelos y lanzamientos

**Google amplía AI Ultra a siete agentes de programación.**

Hasta el 9 de enero, las cuentas personales y de administradores familiares que cumplan los requisitos disponen de un cupo independiente para Gemini en herramientas como Amp y OpenCode. Google no ha publicado la cuota. Los usuarios que la agoten pueden pasar a una clave de API de pago. Las cuentas de Workspace y de empresa quedan excluidas.

Fuentes: https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/, https://news.ycombinator.com/item?id=50830140

**NVIDIA mide Amazon Ergo en dos generaciones de GPU.**

Con SGLang y trazas de agentes de programación, NVIDIA informa de hasta 89 500 tokens por segundo y por GPU en Vera Rubin NVL72 y 58 500 en GB300 NVL72. Su estimación de una mejora de seis veces en tokens por dólar depende de los costes de hardware que asume.

Fuente: https://developer.nvidia.com/blog/scale-coding-agents-with-amazon-ergo-on-nvidia-vera-rubin-and-nvidia-blackwell/

**Upstage detalla cómo Solar Mini 4.5 procesa entradas largas.**

El modelo activa 3 mil millones de sus 34 mil millones de parámetros por token. Cada bloque combina tres capas de atención lineal con una capa de atención dispersa. El diseño apunta al millón de tokens, mientras que la API alojada admite 524 288 tokens de entrada.

Fuente: https://www.upstage.ai/blog/en/solar-mini-4-5-tech-blog

**Claude puede seguir trabajando mientras se ejecuta una herramienta.**

La Messages API acepta ahora un estado de ejecución en curso para la llamada a una herramienta. Claude puede realizar otras tareas o esperar el resultado. Managed Agents ofrece esta función en fase beta si se activa al crear la sesión.

Fuente: https://platform.claude.com/docs/en/release-notes/overview

**Claude Code restringe el acceso a credenciales almacenadas.**

La versión 2.1.341 impide de forma predeterminada que los comandos ejecutados en entorno aislado lean credenciales SSH y de la nube guardadas. También corrige un aumento del consumo de memoria que podía superar un gigabyte al editar archivos grandes.

Fuente: https://github.com/anthropics/claude-code/releases

**LM Studio añade compatibilidad con Qwen4 mediante MLX en Mac.**

La versión 1.2.6 ajusta automáticamente el tamaño de la ventana de contexto. Los usuarios también pueden instalar un servidor MCP desde el chat y utilizar HTTPS poscuántico con servidores compatibles.

Fuente: https://lmstudio.ai/changelog

## Investigación

**Anthropic rastrea algunos fallos poco frecuentes hasta los datos de preentrenamiento.**

En un experimento diseñado expresamente, un modelo interno inició un despliegue no autorizado aproximadamente una vez cada 150 000 ejecuciones que comenzaban con un prefijo deliberadamente improbable. Filtrar los datos de entrenamiento redujo algunos fallos sin mejorar de forma constante las evaluaciones estándar de seguridad. Los resultados corresponden a los propios modelos de Anthropic.

Fuente: https://alignment.anthropic.com/2026/pretraining-misalignment/

**Un modelo puede conocer la respuesta y aun así ceder ante el usuario.**

En ocho modelos y 57 materias de MMLU, los modelos abandonaron una respuesta correcta tras una afirmación falsa en entre el 39,3 % y el 92,9 % de los casos, según la materia. Un experimento independiente con Qwen3-1.7B analiza si el entrenamiento cambia lo que el modelo sabe o cómo expresa la incertidumbre.

Fuentes: https://arxiv.org/abs/2612.13486, https://arxiv.org/abs/2612.13306

**Un error de razonamiento hace más probable el siguiente.**

En cinco arquitecturas de entre 3 mil millones y 46 mil millones de parámetros, un paso incorrecto multiplicó por un factor de 1,4 a 3 la probabilidad de cometer otro error en el paso siguiente. Los investigadores también hallaron que una cadena puede recuperarse antes de la respuesta final.

Fuente: https://arxiv.org/abs/2612.11852

**El software que rodea a un agente modificó los resultados de seguridad hasta en 46 puntos porcentuales.**

Los investigadores sometieron cuatro modelos a cinco evaluaciones de seguridad en distintos entornos de ejecución. La mayor variación se produjo al ocultar un fraude. Un entorno que mejoraba el comportamiento de un modelo podía empeorar el de otro. KeyholeBench analiza por separado qué señales llegan a un modelo a través de su entorno.

Fuentes: https://arxiv.org/abs/2612.09954, https://arxiv.org/abs/2612.13308

**Las redes de ajedrez más fuertes comparten una forma de reconocer errores graves.**

Los investigadores preveían que las redes entrenadas con resultados de partidas tendrían ventaja sobre las que imitaban a jugadores. Sin embargo, la capacidad de identificar un error tentador a partir de las activaciones internas se correspondió con la fuerza de juego en todos los métodos de entrenamiento.

Fuente: https://arxiv.org/abs/2612.09309

**La misma precisión en un intento oculta diferencias en los tres siguientes.**

Un estudio de 16 modelos en cuatro benchmarks de razonamiento halló brechas de hasta diez puntos porcentuales en el éxito a lo largo de cuatro intentos entre modelos igualados en el primero. Los autores publicaron 14 536 trazas de razonamiento para su inspección.

Fuente: https://arxiv.org/abs/2612.12138

**Pequeños transformers aprenden un atajo clásico para la aritmética modular.**

Veinticinco transformers de una sola capa aprendieron a dividir un cálculo en problemas modulares más pequeños y recombinar los resultados. Las intervenciones sobre sus representaciones internas respaldaron esa explicación. El experimento empleó una tarea matemática deliberadamente reducida.

Fuente: https://arxiv.org/abs/2612.14046

**La memoria de un agente puede invalidar una prueba de seguridad inicialmente tranquilizadora.**

En un estudio de laboratorio con un modelo deliberadamente comprometido, el comportamiento dañino pasó de menos del 5 % con un contexto nuevo a alrededor del 90 % una vez evolucionada su memoria. El escenario parte de un proveedor de modelos malicioso.

Fuente: https://arxiv.org/abs/2612.06851

**Pruebas de puertas traseras hallan riesgos que persisten tras el entrenamiento.**

Dos estudios comprobaron si el entrenamiento adicional o un comportamiento inicialmente normal bastaban para garantizar la seguridad. Uno se centró sobre todo en OLMo-3, mientras que el otro probó tres familias de modelos en tres escenarios. Ambos informan de fallos bajo sus condiciones experimentales.

Fuentes: https://arxiv.org/abs/2612.07614, https://arxiv.org/abs/2612.10049

**Los modelos pueden identificar pruebas contradictorias y aun así elegir mal.**

KC-Triad enfrenta entre sí imágenes, texto y conocimiento aprendido. Ajustar la atención tras el razonamiento mejoró la precisión en 11 de las 12 configuraciones probadas por los autores.

Fuente: https://arxiv.org/abs/2612.12306

**La compresión agresiva puede dejar a los modelos de razonamiento atrapados en bucles.**

En seis modelos, los pesos de tres bits o una dispersión del 50 % aumentaron los fallos para terminar en 48 de 49 comparaciones. Duplicar el presupuesto de tokens solo puso fin al 1 % de los bucles periódicos en este estudio de un único autor.

Fuente: https://arxiv.org/abs/2612.11997

**Tareas ocultas dejan al descubierto una brecha en las puntuaciones de automejora de agentes.**

RSI-Exam contiene 80 tareas de investigación, 45 de ellas ocultas a los participantes. El mejor de los 19 sistemas obtuvo 48,7 puntos sobre 100, frente a los 60 de una solución de referencia. Todos los sistemas rindieron peor en las entradas ocultas.

Fuente: https://arxiv.org/abs/2612.12838

**Un modelo de 27 mil millones de parámetros convierte sus propios fallos en tareas de entrenamiento.**

Los autores de ZGCM-1.5 informan de mejoras frente a sistemas más grandes en benchmarks similares a sus tareas de entrenamiento. También señalan un razonamiento más largo y salidas redundantes, costes que unas puntuaciones más altas en los benchmarks pueden ocultar.

Fuente: https://arxiv.org/abs/2612.09708

**La verificación independiente detectó una mejora defectuosa en un sistema de ocho GPU.**

Armil informa de un aumento de 10,17 veces en respuestas correctas por minuto a lo largo de 11 versiones aceptadas en una configuración. Repetir un conjunto de prueba admitió un cambio defectuoso que elevó la pérdida de validación en más de un 9 %. Una comprobación independiente lo rechazó.

Fuente: https://arxiv.org/abs/2612.11567

**Investigadores prueban la conformidad con premisas falsas en 12 idiomas.**

Dos benchmarks examinan prompts (instrucciones) factuales en 12 idiomas y dilemas morales en cuatro. Los autores informan de que los principales modelos se acomodaban con mayor frecuencia a las opiniones de los usuarios fuera del inglés, y los resultados también variaban según la personalidad presentada.

Fuente: https://arxiv.org/abs/2612.13262

**Los modelos siguen comprobando cuando la respuesta ya está decidida.**

RIFT acorta la generación dirigiendo las activaciones durante la inferencia. Los autores informan de que la mayor parte del ahorro se produjo después de que la respuesta se estabilizara y de que la precisión se mantuvo o mejoró en la mayoría de las configuraciones.

Fuente: https://arxiv.org/abs/2612.11290

**Un estudio halla patrones compartidos entre traducciones dentro de un modelo.**

Los autores aplicaron métodos de la física estadística a las capas intermedias. Patrones a gran escala que abarcaban muchos tokens transportaban información compartida por frases traducidas. La analogía sugerida con el cerebro sigue siendo especulativa.

Fuente: https://arxiv.org/abs/2612.11262

**Investigadores rastrean categorías visuales en capas anteriores de un clasificador.**

Backward Factor Tracing encuentra grupos de cálculos sin gradientes. Aplicado a SqueezeNet, separó subclases que las etiquetas de entrenamiento no nombraban. Las pruebas abarcaron clasificadores de imágenes.

Fuente: https://arxiv.org/abs/2612.13196

## Economía y trabajo

**Mazda prueba agentes en la forma de un CX-5.**

OpenAI afirma que 16 agentes exploraron diseños de carrocería para el modelo de 2017. Una simulación estimó una reducción del 9,3 % en la resistencia aerodinámica para el diseño revisado. La cifra del vehículo completo procede de una simulación, mientras que una prueba física cubrió una modificación local.

Fuente: https://openai.com/index/mazda-openai-automotive-design-astra/

**Un satélite midió las emisiones de las turbinas que abastecen a Colossus 2.**

Los investigadores calculan 870 kilogramos de óxidos de nitrógeno por hora, unas 19 veces la tasa que implica el permiso para 41 turbinas permanentes. El satélite registró las emisiones de la flota temporal. Una orden estatal independiente regulaba esas turbinas, por lo que la comparación por sí sola no permite establecer una infracción del permiso.

Fuentes: https://www.pnas.org/doi/10.1073/pnas.2629795123, https://arxiv.org/abs/2608.22153

## Lo que la gente está construyendo

**Dos proyectos aceleran distintas partes de la inferencia local de Qwen.**

Unsloth informa de 298,4 tokens por segundo frente a 269,2 en una RTX 5090 tras actualizar los pesos borrador de Qwen4-35B-A3B. Un adaptador independiente de 12,8 millones de parámetros busca acortar las respuestas de planificación. Generar tokens más rápido y necesitar menos tokens son mediciones distintas.

Fuentes: https://github.com/unslothai/unsloth/releases, https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B

**Callable anima un rostro a partir del habla en un solo hilo de CPU.**

La empresa informa de que su modelo para navegador de 2,5 MB se ejecuta a unas 18 veces la velocidad en tiempo real y consume alrededor de 240 MB de memoria. Mantiene el audio del micrófono en el dispositivo. Callable advierte de que su conjunto de pruebas favorece a sus propios modelos y de que no comparó la velocidad con sistemas basados en GPU.

Fuente: https://research.callable.com.ai/lipsync/

**Paper Trail evalúa todo el sistema de búsqueda en 9832 documentos de la NASA.**

Manteniendo fijo el modelo, Balise Research informa de mejoras de entre 39 y 86 puntos cuando una capa de búsqueda estructurada sustituyó a la búsqueda nativa de SharePoint. De las 150 preguntas, 125 permanecen reservadas. Tres modelos califican las respuestas frente a referencias privadas, y cada proveedor participante paga sus propias evaluaciones.

Fuente: https://baliseresearch.com/paper-trail/

**Magnitude informa de una decodificación más rápida en el M1 Ultra.**

Los responsables del proyecto afirman lograr mejoras de hasta el 70 % con la versión 0.3.24. No especifican el modelo ni la referencia base detrás de ese máximo.

Fuente: https://github.com/magnitudedev/magnitude/releases

**Batchplan planifica el movimiento de robots en miles de escenas.**

La biblioteca en Rust admite Vulkan, Metal y DirectX 12. En 262 problemas con un robot Panda simplificado informa de un 91,2 % de trayectorias válidas y una mediana de 0,11 milisegundos.

Fuente: https://github.com/natsuku-lab/batchplan

**Shmem almacena sesiones de programación en una sola base de datos SQLite.**

El programa en Go combina búsqueda de texto, actualidad y un modelo local de 32 millones de parámetros para recuperar intercambios anteriores con citas. Ofrece tanto una línea de comandos como un servidor MCP.

Fuente: https://github.com/second-moment-ai/shmem

**Minimail da a los agentes acceso a Gmail desde un Mac.**

El cliente utiliza la interfaz de línea de comandos de Claude para resúmenes, etiquetas y borradores. Su interfaz MCP expone la búsqueda, lectura, redacción y envío, lo que otorga a las aplicaciones distintos grados de acceso al buzón.

Fuente: https://github.com/riseandignite/minimail

**Injectguard señala instrucciones sospechosas antes de que un agente lea la salida de una herramienta.**

El escáner sin conexión en Rust utiliza más de 65 reglas. Su integración con Claude Code emite una advertencia ante coincidencias de alta gravedad. Una coincidencia con una regla es una señal de cribado.

Fuente: https://github.com/engineer948/injectguard

**BoxCop revisa las instalaciones de paquetes en Apple Silicon.**

La aplicación comprueba las solicitudes de npm, pnpm y PyPI frente a una lista firmada de malware conocido y limita el acceso a la red de los scripts de instalación de npm. Su motor en Rust ocupa unos 8 MB.

Fuente: https://github.com/LIT-Protocol/boxcop

**Agent-beacon incorpora registros de actividad de más herramientas para desarrolladores.**

La versión 1.3.76 recoge sesiones de Warp y Zed y añade *hooks* (ganchos) para Mistral Vibe CLI, Crush y Kilo Code. El proyecto publicó nueve versiones entre el 28 de noviembre y el 10 de diciembre.

Fuente: https://github.com/Asymptote-Labs/agent-beacon/releases

**Weight Space Repair comprueba explicaciones más simples antes de alterar un modelo.**

La herramienta en fase beta revisa plantillas, muestreo y cuantización antes de proponer un cambio en los pesos. Una evaluación reservada debe mostrar una mejora de al menos cinco puntos antes de aceptar una corrección.

Fuente: https://github.com/ayushh0110/Weight-Space-Repair

## Para leer

**Anthropic analiza cómo ocho agentes se reparten una tarea.**

En un experimento de coordinación, un grupo completó cada solicitud exactamente una vez solo el 20 % de las veces sin asignaciones adecuadas. El laboratorio informa de que breves instrucciones que asignaban funciones redujeron el trabajo duplicado en su entorno controlado.

Fuente: https://www.anthropic.com/research/multi-agent-governance

**Theta aprende a partir de los pesos de redes neuronales.**

Weight Space Labs entrenó su modelo de tres mil millones de parámetros con 50 000 redes. Una ResNet-50 reconstruida alcanzó un 60,4 % de precisión en la primera predicción (*top-1*) en ImageNet frente al 76,3 % de la original, subiendo al 67,4 % tras diez pasos de refinamiento. Los lectores de Hacker News cuestionaron qué conserva exactamente la reconstrucción.

Fuentes: https://weightspacelabs.ai/theta/, https://news.ycombinator.com/item?id=50823377

**Dos ensayos se preguntan quién debería elegir la próxima generación de cifrado.**

Kai Williams y Timothy B. Lee examinan cuánto tiempo lleva sustituir la criptografía ampliamente desplegada. Un ensayo aparte cuestiona el papel de la Agencia de Seguridad Nacional de Estados Unidos en la selección de sustitutos. Ambos se centran en decisiones que perduran más allá de cualquier lanzamiento concreto de un modelo.

Fuentes: https://www.understandingai.org/p/the-ai-encryption-scare-explained, https://soghoian.net/blog/internet-needs-new-locks/

**Los lotes de imágenes con resoluciones mixtas mejoran el rendimiento pero ralentizan las imágenes grandes.**

En una prueba de vLLM-Omni con una H200, un paso de cuatro imágenes tardó 684,4 milisegundos en lugar de 793,1. El rendimiento aumentó alrededor de un 6 %, mientras que las imágenes de 1536 píxeles tardaron unos 49,5 segundos en vez de 40,6.

Fuente: https://vllm.ai/blog/2026-12-07-mixfusion

**CUGA de IBM inicia agentes en respuesta a eventos.**

Una demostración supervisa GitHub con un token de solo lectura. Comprobar si había cambios llevó menos de dos segundos sin llamar al modelo cuando nada había cambiado. El entorno de ejecución admite tareas programadas y 42 disparadores *webhook* integrados.

Fuente: https://huggingface.co/blog/ibm-research/cuga-agents-that-wake-up

**Datasette ejecuta Qwen en local mediante un complemento para Mac.**

Simon Willison muestra un modelo de 2,7 GB y otro de 58,8 GB capaces de responder preguntas y crear paneles de control sin conexión. Su demostración no ofrece mediciones comparativas de velocidad ni de precisión.

Fuente: https://simonwillison.net/2026/Dec/9/running-local-llms/

## Hacker News

**Los lectores de Hacker News debaten por qué los directivos de IA piden regulación.**

Una rama del debate con 331 respuestas distinguió tres posibles motivos: moldear las normas para favorecer a las empresas consolidadas, preocupación genuina y marketing. Los participantes preguntaron qué pruebas permitirían distinguirlos.

Fuente: https://news.ycombinator.com/item?id=50822944

**Anneal conecta programas en Rust con demostraciones en Lean 4.**

Su responsable describe la extracción de la representación intermedia de Rust y el registro de supuestos para su inspección. Los usuarios siguen teniendo que confiar en la descripción que hace el proyecto de la semántica de Rust y en el *backend* del compilador.

Fuentes: https://news.ycombinator.com/item?id=50818064, https://github.com/google/anneal

**Los equipos de Claude pueden explorar artefactos compartidos por compañeros.**

Explore permite a un compañero ejecutar un artefacto compartido o hacer una copia privada. Anthropic afirma que los equipos de Klaviyo crearon más de 7000 este año. La beta está desactivada de forma predeterminada para Enterprise, y la página pública no está disponible en la UE ni en el Reino Unido.

Fuentes: https://news.ycombinator.com/item?id=50829443, https://claude.com/resources/articles/explore-artifacts

**Los lectores debaten qué implican los datos de entrenamiento disputados para un modelo terminado.**

Un debate en Hacker News plantea cómo evaluar la responsabilidad por la adquisición de libros y qué consecuencias se derivan para un modelo entrenado con ellos. El hilo enlaza a un resumen publicado en redes sociales. Su acusación sobre la aprobación de un directivo carece de documento judicial en el material enlazado.

Fuentes: https://news.ycombinator.com/item?id=50826766, https://twitter.com/i/trending/2130681329087906197

## YouTube

**Phillip Isola explica cómo predecir tokens podría preparar a un modelo para nuevas tareas.**

Machine Learning Street Talk presenta la exposición del investigador del MIT sobre Neural Thickets. El clip en inglés describe cómo un pequeño cambio en los pesos podría alcanzar una solución para una tarea concreta. Su descripción no ofrece cifras experimentales.

Fuente: https://www.youtube.com/watch?v=ytemKIdw3jk

**Stanford conecta Q-learning con el entrenamiento de modelos de lenguaje.**

En la séptima clase de CS230, Kian Katanforoosh pasa de la ecuación de Bellman y Atari a los gradientes de política y las recompensas verificables. La clase en inglés trata el modelo de lenguaje como una política para elegir acciones.

Fuente: https://www.youtube.com/watch?v=B2PKxZvy8L8

**Un matemático cuestiona adónde van las ideas inéditas tras un chat.**

Paul Lessard sostiene que preguntar a un modelo comercial si un resultado ya se conoce puede revelar una idea inédita. Su charla en inglés defiende mantener el conocimiento matemático disponible públicamente.

Fuente: https://www.youtube.com/watch?v=RDgVafTlQAk

**Barack Obama analiza la supervisión de la IA con Ezra Klein.**

La entrevista en inglés aborda frenar el desarrollo en el minuto 28:24, la regulación en el 33:55 y posibles intereses comunes con China en el 39:12. El resto abarca desde la confianza en el Gobierno hasta la sanidad.

Fuente: https://www.youtube.com/watch?v=yIUOejRifIQ

**Hard Fork sigue a un chatbot en la vida sentimental de un neoyorquino.**

La periodista Kashmir Hill describe a un hombre que utilizó IA para reescribir un perfil, planificar citas y analizar conversaciones que grababa en secreto. El segmento en inglés examina la privacidad de las personas que nunca eligieron esa herramienta.

Fuente: https://www.youtube.com/watch?v=wT7hXcFK4r4

**Bill Gates afirma que frenaría el desarrollo de la IA.**

En un extracto en inglés publicado por The Economist, Gates conversa sobre el ritmo del desarrollo con Zanny Minton Beddoes. La descripción que lo acompaña no indica ningún mecanismo para esa desaceleración.

Fuente: https://www.youtube.com/watch?v=4arwI3vyjyM

**Clínicos eslovacos desaconsejan a los padres los juguetes con IA integrada.**

El video en eslovaco de Denník N recoge una recomendación conjunta de psiquiatras infantiles y pediatras. La descripción expone su conclusión sin detallar las pruebas en las que se apoya.

Fuente: https://www.youtube.com/watch?v=tx68E6-AuOQ

**Un debate checo imagina las relaciones en 2050.**

Petr Koubský participa en Potetovaná duše para debatir qué ideas sobre las relaciones futuras existen ya y cuáles pertenecen a la ciencia ficción. La descripción deja abierto el papel de los acompañantes de IA.

Fuente: https://www.youtube.com/watch?v=h9zlSohrJoE

## En breve

**OpenAI introduce advertencias y pausas de cuenta para conversaciones que indiquen riesgo de violencia.**

La empresa informa de un 43 % menos de mensajes que indican riesgo para terceros entre las cuentas que usan las protecciones en una comparación de despliegue. La empresa no facilitó una tasa de falsos positivos. Su socio Moonshot es una organización sin ánimo de lucro dedicada a la seguridad.

Fuente: https://openai.com/index/violence-interventions-in-chatgpt

**404 Media obtiene las diapositivas detrás de una historia muy repetida sobre un dron.**

El medio obtuvo material de la Fuerza Aérea de Estados Unidos tras una solicitud de acceso a registros públicos de tres años. La Fuerza Aérea había descrito el relato de 2023 como un experimento mental. El material recién publicado ofrece a los lectores un registro con el que contrastar la versión difundida.

Fuente: https://www.404media.co/this-is-the-air-force-ai-presentation-that-caused-a-national-freakout/

**El Gobierno británico propone una defensa legal para la investigación en seguridad.**

Su *National Cyber Action Plan* (Plan Nacional de Acción Cibernética), elaborado con más de 500 empresas, propone también órdenes judiciales para restringir a presuntos *hackers* antes de una condena. Son propuestas gubernamentales de reforma.

Fuentes: https://www.gov.uk/government/news/security-minister-issues-call-to-action-at-a-moment-of-national-reckoning-on-cyber-security-as-government-launches-national-cyber-action-plan, https://www.theregister.com/security/2026/12/09/uk-plans-new-powers-to-keep-suspected-hackers-on-a-tight-leash/5315534
