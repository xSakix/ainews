+++
title = "Resumen diario de IA – 12 de diciembre de 2026"
slug = "resumen-diario-de-ia-12-de-diciembre-de-2026"
description = "Dos tercios de los centros de datos de Texas que solicitaron suministro eléctrico declararon no tener clientes. OpenAI lanzó GPT-6.3 Astra y Google fijó un nuevo precio para guardar en caché los prompts de Gemini 4."
tags = ["business", "models", "agents", "research"]
date = 2026-12-12T04:06:48+01:00
draft = false
+++

## Lo más destacado

**En Texas, 286 de los 429 centros de datos que solicitaron conexión a la red eléctrica declararon no tener clientes.**

ERCOT, el operador de la red eléctrica de Texas, preguntó a los promotores qué parte de la capacidad de cómputo prevista tenía ya comprador. Las 286 instalaciones que declararon no tener clientes concentraban el 61 % de la potencia eléctrica solicitada por el grupo. Otras 104 declararon tener clientes para toda su capacidad y 39 para una parte.

Para quienes planifican la red, una solicitud de conexión y un compromiso de compra de capacidad de cómputo responden a preguntas distintas. ERCOT se basó en las respuestas de los propios promotores. Una auditoría independiente del sondeo dio luz verde a 344 proyectos sin preguntar por los clientes al grupo que ya había pasado por un estudio de red. Los dos informes ofrecen perspectivas distintas sobre cuánta de la demanda prevista se materializará.

Fuentes: https://www.ercot.com/files/docs/2026/12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf, https://www.ercot.com/files/docs/2026/12/10/Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf

**OpenAI triplica la cuota de uso de Astra incluida en las suscripciones y mantiene las tarifas básicas de la API.**

GPT-6.3 Astra llegó a ChatGPT, Codex y la API el 11 de diciembre. Los suscriptores de Plus, Pro y Business disponen del triple de la cuota que incluía su plan para el modelo anterior. Las tarifas estándar de la API parten de 8 dólares por millón de tokens de entrada, 0,40 dólares por los de entrada en caché y 40 dólares por los de salida. Según OpenAI, el servicio procesa las solicitudes un 25 % más rápido.

Con el nivel de razonamiento máximo, Astra obtuvo 64 puntos en el Artificial Analysis Intelligence Index, uno menos que Claude Fable 5.2. La empresa de pruebas comparativas (*benchmarks*) midió un costo de 6,13 dólares por tarea frente a los 26,54 dólares de Claude. Las entradas en caché supusieron 4,28 dólares de la factura de Astra. La empresa también detectó más alucinaciones en su prueba de conocimientos. OpenAI mantuvo la calificación de riesgo «Critical» en ciberseguridad e informó de que el modelo se ciñe peor a lo solicitado por el usuario al ejecutar acciones.

Fuentes: https://openai.com/index/introducing-gpt-6-3-astra/, https://deploymentsafety.openai.com/gpt-6-3-astra, https://developers.openai.com/api/docs/changelog, https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence, https://openai.com/index/introducing-gpt-6-3-astra, https://news.ycombinator.com/item?id=50857431, https://news.ycombinator.com/item?id=50859326, https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/, https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/

**Google fija un recargo del 25 % por escribir en la caché de Gemini 4.**

A partir del 12 de enero de 2027, guardar tokens en la caché de *prompts* (instrucciones) de Gemini 4 costará 1,25 veces la tarifa básica de entrada del nivel de servicio contratado. A cambio, Google conservará las entradas por defecto durante al menos cinco minutos. Leer un token en caché cuesta el 5 % de la tarifa básica. Google permite desactivar la opción.

La factura dependerá de si la aplicación vuelve a leer el mismo contenido. Un prompt de sistema que se repite puede beneficiarse del descuento de lectura en solicitudes posteriores. Si se guarda una sola vez y nunca se reutiliza, se paga el recargo sin obtener ese ahorro. Un participante en Hacker News calculó un aumento del 9 % a partir de su historial de tráfico. La estimación corresponde a una sola carga de trabajo.

Fuentes: https://aistudio.google.com/docs/changelog, https://news.ycombinator.com/item?id=50858149

**Thinking Machines publica los pesos del modelo base de Inkling 2 Mini.**

Esta versión del modelo, con licencia Apache 2.0, acepta imágenes y texto y genera texto. Tiene unos 26 400 millones de parámetros, de los que activa 5400 millones por token. Los investigadores pueden partir de esta etapa del modelo para estudiar los efectos del entrenamiento posterior o hacer un ajuste fino (*fine-tuning*) de su propia versión.

La arquitectura cambia la interpretación del número de parámetros. Doce de las 24 capas se ejecutan tres veces, de modo que cada token pasa por 48 aplicaciones de capas. La descarga, de unos 20 GB, combina varias precisiones numéricas. La ficha del modelo recomienda al menos 32 GB de memoria de video y no ofrece resultados de pruebas comparativas para la versión base.

Fuente: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base

**Trio registra 128 llamadas en vivo dentro de un proceso y 64 a través de su servidor.**

Un modelo de voz debe entregar cada fragmento de audio antes de que llegue el momento de reproducirlo. Trio programa en conjunto las etapas de todas las conversaciones activas y reparte entre ellas la memoria de la GPU. Sus desarrolladores midieron una latencia mediana de 46 milisegundos en 128 llamadas simultáneas en dúplex completo con una sola H100. Ninguna trama llegó tarde en esa prueba.

El paso por el servidor real influye. Con la misma tarjeta, el equipo informó de 64 llamadas a través de su servidor con unos 43 milisegundos de latencia, o unas 50 si las llamadas podían durar cualquier cantidad de tiempo. En otra comparación con una H200 se fijó un límite de 150 milisegundos. Las mediciones proceden de la versión preliminar que presentaron los desarrolladores para investigación.

Fuente: https://github.com/triody-ai/trio

**Cuatro agentes mejoraron sus resultados incluso cuando todos tenían las mismas pistas.**

Ben Burtenshaw y Kashif Rasul compararon equipos que se repartían un presupuesto de generación de 64 o 128 tokens por pregunta. Podían someter a votación cuatro respuestas independientes o escribir primero en una pizarra compartida. Los investigadores usaron un único modelo Qwen3-4B cuantizado y 60 preguntas reservadas para la prueba, sin variar el presupuesto total de tokens.

Cuando las pistas se repartieron entre los agentes, la pizarra les permitió resolver diez preguntas más que la votación por sí sola. Incluso con pistas idénticas, el grupo con pizarra acertó 29 preguntas frente a las 18 del que solo votó. Al ocultar la pizarra, los aciertos bajaron a 17. El resultado permite aislar una ventaja en esta pequeña prueba. Queda por saber si el beneficio sería igual de grande con un modelo mayor o con otra tarea.

Fuente: https://huggingface.co/blog/training-swarms-part-2

## Nuevos modelos y lanzamientos

**Dexter-1 guía el puntero del ratón a partir de un video de la pantalla.**

El modelo de Steelman Labs tiene 800 millones de parámetros y predice un objetivo y un gesto aproximadamente cada 133 milisegundos. El desarrollador lo combinó con un planificador de mayor tamaño en las evaluaciones, por lo que las puntuaciones corresponden al sistema conjunto.

Fuente: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B

**Cohere y Kakao lanzan modelos pequeños para tareas distintas.**

El modelo de Cohere, de 400 millones de parámetros, propone siete tokens a la vez para North Mini Code. Su ficha no cuantifica la ganancia de velocidad. El modelo de Kakao admite voz, imágenes y texto, y permite traducir en tiempo real entre coreano e inglés. Su componente lingüístico tiene 1290 millones de parámetros.

Fuentes: https://huggingface.co/CohereLabs/North-Mini-Code-1.0-dspark, https://huggingface.co/kakaocorp/kanana-2-o-1.3b

**ACE Music apuesta por generar música en estéreo de forma local.**

La ficha del modelo describe pistas de hasta diez minutos a 48 kHz, con voces en 30 idiomas. Requiere unos 13 GB de espacio en disco y al menos 8 GB de memoria de GPU. Según el desarrollador, con una RTX 5090 el primer fragmento de audio tarda 4,4 segundos en llegar.

Fuente: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash

**Claude Code protege su instalación y Codex cambia el modelo predeterminado.**

Claude Code 2.1.346 deja su propio programa en modo de solo lectura dentro del entorno aislado de macOS y Linux. Los proyectos que actualicen ese paquete tendrán que hacerlo fuera de ese entorno. Codex 0.177.3 adopta GPT-6.3 Astra como opción predeterminada en el catálogo que incluye.

Fuentes: https://github.com/anthropics/claude-code/releases, https://github.com/openai/codex/releases

## Investigación

**Varios experimentos de destilación ponen a prueba qué aprenden los modelos alumnos de las respuestas de otros modelos.**

Una prepublicación apunta a que un razonamiento más corto tras la autodestilación puede ir acompañado de una pérdida de precisión en algunas tareas. En otro estudio con Qwen3.5-9B, el 97 % de los ejemplos de entrenamiento regenerados incluía Markdown, frente a ninguno de los originales. Esa diferencia dificulta atribuir la mejora a una mayor capacidad. Un pequeño experimento publicado en LessWrong examina si las normas escritas se transmiten de un modelo maestro a un alumno.

Fuentes: https://arxiv.org/abs/2612.17319, https://arxiv.org/abs/2612.10488, https://www.lesswrong.com/posts/FxBqLa9b3Kq2N5zM6/can-models-align-themselves

**Dos trabajos evalúan lo fácil que es engañar a un evaluador.**

Los autores de *D²* proponen entregar una posible demostración a modelos menos potentes y comprobar qué partes logran reproducir. Según *Probe Hygiene*, distintas decisiones de evaluación pueden llevar a conclusiones opuestas a partir de las mismas activaciones internas. Sus controles por pares redujeron drásticamente el rendimiento obtenido mediante atajos introducidos a propósito.

Fuentes: https://arxiv.org/abs/2612.15466, https://arxiv.org/abs/2612.16903

**Las pruebas visuales pueden premiar a un modelo por pasar por alto la imagen.**

En seis familias de modelos, los sistemas más grandes se apoyaron más en lo que cabía esperar por el lenguaje en dos de tres pruebas contrafactuales. Otro predictor, sin acceso a los fotogramas, alcanzó en la mediana de nueve pruebas de video el 79 % de la mejor puntuación publicada. Otro estudio halló que los artefactos de compresión pueden delatar si un video se reproduce al revés.

Fuentes: https://arxiv.org/abs/2612.12852, https://arxiv.org/abs/2612.11940, https://arxiv.org/abs/2612.17284

**Las notas breves ayudan más a recordar respuestas que a corregirlas.**

En 200 problemas sintéticos, la tasa de recuerdo llegó al 98 % con una nota de 32 caracteres, pero la de revisión cayó del 91 % al 57 % cuando cambió una premisa. Guardar la regla junto con los datos de entrada etiquetados mejoró la corrección en una comparación controlada. Otro estudio halló que las respuestas en caché persistían tras retirar la fuente. Según el componente encargado de escribir en la memoria, se conservaron entre 10 y 36 respuestas de un total de 43.

Fuentes: https://arxiv.org/abs/2612.16362, https://arxiv.org/abs/2612.12564

**Detener el muestreo en cuanto se repite una respuesta reduce el costo.**

En 15 pruebas comparativas con ocho modelos, el método se detuvo tras generar una media de 2,64 respuestas. Obtuvo el 79,5 % de la mejora que aporta el voto mayoritario por alrededor del 4 % de su costo. El ahorro es mayor cuando el modelo ya responde de forma consistente.

Fuente: https://arxiv.org/abs/2612.08857

**Las pruebas de investigación evalúan si un agente puede completar una serie de experimentos.**

Mini-Frontier-Lab encadena 29 tareas en un sistema de ocho GPU de modo que un error puede afectar al trabajo posterior. En OpticsLab, los procedimientos de los expertos resolvieron el 92–100 % de las tareas simuladas. El mejor de 18 modelos superó cerca de la mitad con una calibración estricta. El simulador se calibró con una sola medición real.

Fuentes: https://arxiv.org/abs/2612.17333, https://arxiv.org/abs/2612.13082

**El software que rodea a un modelo de programación puede cambiar la factura de una sesión.**

Tras analizar 504 sesiones, los desarrolladores de puq code informaron de que los cambios en su software redujeron el costo de una sesión de doce turnos en un 51 % con Claude Opus 5.5 y un 28 % con un modelo más pequeño. Algunos ahorros observados en tareas aisladas desaparecieron al medir sesiones completas. El equipo creó tanto el agente como la prueba que usó para compararlo.

Fuente: https://arxiv.org/abs/2612.11850

**Los agentes conservan viejos hábitos en tareas cambiantes.**

En juegos con recompensas variables, el contexto obsoleto podía perjudicar incluso a los mejores de los 20 modelos evaluados. Por separado, un estudio de partidas contra uno mismo constató que conservar los principios aprendidos elevó la puntuación de un modelo Qwen en 4,61 puntos. Solo se evaluaron Qwen y Gemma.

Fuentes: https://arxiv.org/abs/2612.16519, https://arxiv.org/abs/2612.14114

**FM-Pochi-32B obtiene 21 puntos de 42 en seis problemas de las Olimpiadas.**

Un experto humano calificó las soluciones del modelo a los problemas de la Olimpiada Internacional de Matemáticas de 2026 por encima de los 16 puntos necesarios para el bronce. Los pesos, los datos y los puntos de control del entrenamiento se publicaron antes de la competición. El resultado se basa en un solo evaluador y seis problemas.

Fuente: https://arxiv.org/abs/2612.17241

**Los investigadores ponen a prueba en ambos sentidos las explicaciones de las activaciones de los modelos.**

Un estudio modificó la tendencia de un modelo pequeño a rechazar solicitudes al volver a escribir dos frases en una representación interna. Por su parte, Anthropic afirma que leer varias capas mejoró sus explicaciones en la mayoría de las pruebas de una nueva serie con Qwen3-8B. El laboratorio indica que la investigación sigue en curso.

Fuentes: https://arxiv.org/abs/2612.08720, https://transformer-circuits.pub/2026/december-update/index.html

**Los evaluadores estudian los argumentos, el sesgo y la incertidumbre desde distintos ángulos.**

En 26 de 27 modelos, una medida de relevancia distinguió los argumentos sólidos de los defectuosos mejor que la probabilidad condicional. RAIL examinó cómo los grupos de agentes alteraban los sesgos del modelo subyacente. TrajECT siguió la evolución de la incertidumbre mientras modelos pequeños generaban respuestas en seis conjuntos de datos de preguntas y respuestas.

Fuentes: https://arxiv.org/abs/2612.12407, https://arxiv.org/abs/2612.10404, https://arxiv.org/abs/2612.16213

## Economía y trabajo

**Los empleados dicen que a menudo cuesta más revisar el trabajo de los agentes que hacerlo.**

En una encuesta de EY a 21 500 empleados de más de 70 países, el 58 % señaló este problema y el 35 % dijo que su empresa había rediseñado los flujos de trabajo. EY vende servicios de consultoría en este ámbito. Por su parte, Bryan Bonnet, ingeniero de Google, parte de su experiencia personal para plantear una hipótesis sobre el desgaste que supone pasar de una tarea de supervisión a otra.

Fuentes: https://www.theregister.com/ai-and-ml/2026/12/09/most-workers-say-babysitting-ai-agents-is-more-hassle-than-just-doing-the-job/5315621, https://research.google/pubs/why-agentic-coding-feels-more-draining-than-manual-coding/

**Las vacantes de Anthropic en ciencias de la vida pasaron de cuatro a 25.**

Epoch AI contó los anuncios publicados entre marzo y el 3 de diciembre. Las vacantes muestran en qué áreas busca personal una empresa. No permiten saber a cuántas personas contrató.

Fuente: https://epoch.ai/data-insights/anthropic-life-sciences-hiring

**GitHub cambia el denominador de los informes de uso de Copilot.**

Desde el 10 de diciembre, cada revisión de código cuenta como una sesión y las revisiones dejan de computar como actividad de los agentes en la nube. Las solicitudes sin un identificador de sesión válido quedan fuera del recuento de sesiones. Según GitHub, la facturación y el total de tokens no cambian. El informe de los últimos 28 días combinará temporalmente ambos métodos.

Fuente: https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/

**Los ingresos por servidores casi se duplicaron y las unidades despachadas aumentaron un 30,7 %.**

Según las cifras de IDC publicadas por The Register, las ventas del tercer trimestre ascendieron a 227 600 millones de dólares, un 97,3 % más que un año antes. Los sistemas acelerados por GPU aportaron 130 400 millones de dólares. El ingreso medio por servidor subió alrededor de un 51 %, por lo que el aumento del volumen de envíos solo explica parte de la facturación.

Fuente: https://www.theregister.com/systems/2026/12/11/server-industry-revenue-nearly-doubles-as-ai-sucks-the-life-out-of-everything-else/5316095

**Especialistas en criptografía piden a los laboratorios que restablezcan el acceso para investigar.**

Más de 100 firmantes sostienen que las restricciones a los modelos avanzados también frenan la investigación académica con fines defensivos. El comunicado pide a OpenAI y Anthropic que reconsideren las condiciones de acceso y expone los argumentos de los investigadores a favor del cambio.

Fuentes: https://www.theregister.com/ai-and-ml/2026/12/11/crypto-wizards-beg-openai-and-anthropic-for-access-to-latest-super-models/5316228, https://cryptography-letter.ai/

## Técnicas de prompting

**OpenAI explica cómo aprovechar períodos de razonamiento más largos.** La guía de GPT-6.3 Astra describe un modo beta que puede trabajar hasta 24 horas en un problema. OpenAI informa de una mejora en su conjunto interno de problemas matemáticos difíciles, mientras que Artificial Analysis observó mayores costos en tareas con tiempo limitado. Fuentes: https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra, https://developers.openai.com/api/docs/guides/persistent-reasoning

## Lo que la gente está construyendo

**Dos proyectos de modelos locales cambian la forma de representar la información.**

Pioupiou JEPA explora la predicción de representaciones con un modelo de unos 2000 millones de parámetros. El laboratorio austríaco DASLab publicó versiones de Qwen4-35B-A3B con cuantización no uniforme para inferencia local.

Fuentes: https://huggingface.co/Ricuicui/pioupiou-jepa-1.8, https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

**Tres proyectos abordan la interfaz de los agentes de programación.**

OpenCola busca que los modelos locales más lentos mantengan una respuesta ágil. Charm lanzó la versión 1.0 de Crush, su agente para terminal, y Verre reúne 22 agentes en una ventana de escritorio. El desarrollador de Verre cifra el consumo de memoria en reposo en unos 40 MB.

Fuentes: https://github.com/francescobianco/opencola, https://github.com/charmbracelet/crush/releases/tag/v1.0.0, https://github.com/EveningStudy/verre

**Open WebUI y ComfyUI añaden funciones para equipos e imágenes.**

Open WebUI 0.14.0 permite compartir carpetas, modelos y bases de conocimiento dentro de un equipo. ComfyUI 0.48.0 incorpora Ideogram 4.6 y un nodo de atención dispersa para NVIDIA y AMD. Las notas de la versión no incluyen mediciones de velocidad para ese cambio.

Fuentes: https://github.com/open-webui/open-webui/releases/tag/v0.14.0, https://github.com/comfyanonymous/ComfyUI/releases/tag/v0.48.0

**Dos sistemas de memoria conservan distintos tipos de pruebas.**

AmpUp Memory extrae recomendaciones de las ejecuciones satisfactorias de los agentes y devuelve una habilidad pertinente antes de una ejecución posterior. Engram guarda el material original por separado de las afirmaciones revisadas en un grafo de conocimiento en Markdown con control de versiones en Git.

Fuentes: https://github.com/A79-ai/ampup-memory, https://github.com/kasimlohar/engram

**Pandra empaqueta las instrucciones de los agentes junto con sus dependencias.** Un solo archivo de configuración define el agente, las herramientas y los puntos de extensión. Un archivo de bloqueo registra las dependencias para que el mismo proyecto pueda ejecutarse desde una herramienta de programación existente como Claude Code o Codex. Fuente: https://github.com/pandra-io/pandra/

**Los agentes de voz reconocieron mejor las emociones expresadas con palabras que con el tono.** Cekura informa de un 100 % de aciertos cuando los interlocutores nombraron la emoción y un 2 % cuando la transmitieron solo con el tono. El proveedor probó siete agentes en 280 llamadas en inglés estadounidense con 23 actores remunerados. No publicó las puntuaciones de cada modelo ni el grado de acuerdo entre evaluadores. Fuente: https://news.ycombinator.com/item?id=50840628

**Sublock ajusta el comportamiento del modelo durante la inferencia.** El conjunto de herramientas modifica las activaciones internas sin alterar los pesos. Los autores afirman que el modo de edición de datos factuales admite hasta 2500 cambios simultáneos. La cifra procede de las pruebas del propio proyecto. Fuente: https://github.com/ramongougis/sublock

**Una prueba comparativa en Java aísla la sobrecarga del entorno de desarrollo.** Con un servidor controlado mediante un guion en lugar de la API de un modelo, Helios registra 107 434 sesiones por minuto para su propio *framework* y 103 924 para LangChain4j. Las pruebas duraron diez minutos con 50 sesiones simultáneas y excluyeron el tiempo de inferencia del modelo. Fuente: https://github.com/standardapplied/helios-benchmark

## Para leer

**Investigadores buscan las capas donde se decide la respuesta a una pregunta sobre hechos.** Fields Institute AI Safety probó intervenciones en el mecanismo de atención de doce modelos de pesos abiertos con entre 32 y 94 capas. Los experimentos piden completar enunciados sobre hechos y examinan cuándo empieza el tema de la pregunta a influir en la respuesta final. Fuente: https://www.lesswrong.com/posts/jorjAyedpfN4fgBLM/decision-layers-in-llms

**Nathan Lambert ofrece consejos para iniciar una carrera en aprendizaje automático.** En la versión escrita de su charla en un taller de NeurIPS, Lambert defiende la publicación de trabajos que otros puedan examinar. También explica por qué los consejos profesionales de un investigador consolidado pueden servirle más a él que a quien empieza. Fuente: https://www.interconnects.ai/p/advice-for-new-people-in-ml

**Un pódcast examina el costo de la atención en la generación de video.** En TWIML, Mohsen Ghafoorian, investigador de Qualcomm, atribuye más del 86 % de los cálculos de Wan 14B a la autoatención. Explica cómo su equipo combina métodos de atención y reduce el tamaño de un modelo para usarlo en equipos más modestos. Fuente: https://twimlai.com/podcast/twimlai/hidden-attention-tax-ai-video-generation

## Hacker News

**Los lectores debaten cómo afectaría el proyecto de ley TRACE Act a los modelos abiertos.**

Un comentarista sostiene que los requisitos de registro podrían alcanzar a las plataformas que distribuyen ciertos modelos y sus derivados. Los lectores discrepan sobre cómo se harían cumplir. Un archivo anónimo también suscitó dudas sobre su procedencia. El alcance del proyecto sigue sujeto a la interpretación del texto legislativo.

Fuentes: https://news.ycombinator.com/item?id=50852005, https://news.ycombinator.com/item?id=50847856, https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants, https://news.ycombinator.com/item?id=50850418, https://openface.co/

**Un lingüista examina el lenguaje atribuido al razonamiento interno de Claude.** El autor identificó palabras parecidas a las de lenguas existentes y propuso una traducción en el debate. Que un pasaje se pueda descifrar no basta para explicar por qué lo generó el modelo. Fuente: https://news.ycombinator.com/item?id=50847550

**Un testimonio sobre una negativa relacionada con Kindle abre un debate sobre el control del usuario.** Un participante contó que Claude Code interrumpió una tarea con libros adquiridos. Otros aportaron versiones contradictorias sobre solicitudes similares. El debate recoge anécdotas y carece de una evaluación sistemática de las negativas. Fuente: https://news.ycombinator.com/item?id=50855390

**Los desarrolladores debaten quién debe pagar por los agentes de programación.**

El servicio Radius de Earendil suscitó preguntas sobre cómo financian su trabajo los creadores de Pi. En otro debate, varios usuarios describieron cómo canalizan la actividad de los agentes a través de las cuentas de sus empleadores para mantener los datos y los costos de la empresa bajo un mismo contrato.

Fuentes: https://news.ycombinator.com/item?id=50853931, https://news.ycombinator.com/item?id=50856699, https://earendil.com/posts/radius/, https://github.com/charmbracelet/crush/releases/tag/v1.0.0, https://news.ycombinator.com/item?id=50848919

**Los lectores cuestionan la comparación en la que se basan las cifras de seguros de Waymo.** Según los datos de Swiss Re citados en el debate, las reclamaciones por daños materiales fueron un 93,7 % inferiores y las de lesiones personales un 95,2 % inferiores a las de conductores humanos en los mismos códigos postales. Los lectores preguntaron hasta qué punto el criterio geográfico tiene en cuenta las diferencias de rutas y condiciones de conducción. Fuentes: https://news.ycombinator.com/item?id=50857341, https://www.swissre.com/reinsurance/insights/waymo-safety.html

## YouTube

**El curso CS230 de Stanford sigue el recorrido de un modelo hasta su integración en un producto operativo.** En la octava clase, Kian Katanforoosh aborda las cadenas de prompts, la recuperación de información y los agentes. La descripción publicada explica en qué puntos puede un ingeniero evaluar por separado las etapas del sistema. Fuente: https://www.youtube.com/watch?v=4nqAwz7TXtE

**Dos entrevistas examinan qué les falta aún a las empresas de IA.**

En a16z, Nicole Fitzgerald, directora de Tacit Labs, sostiene que el trabajo científico exige documentar mejor los experimentos. Benedict Evans y Steven Sinofsky comentan la distancia entre el uso ocasional y el frecuente de la IA. Ambas entrevistas recogen las valoraciones de los participantes.

Fuentes: https://www.youtube.com/watch?v=MlasZDbo5YQ, https://www.youtube.com/watch?v=RN0RgOeBXNE

**Bloomberg y The Economist analizan los chips y la atribución de responsabilidades.**

Bloomberg Originals aborda los esfuerzos de China por desarrollar chips avanzados pese a las restricciones a la exportación. The Economist pregunta al director de Anduril, Brian Schimpf, quién responde por las decisiones en las que intervienen armas autónomas.

Fuentes: https://www.youtube.com/watch?v=rXipBpQDQBM, https://www.youtube.com/watch?v=SWKQIBD2AQc

**Varios programas en alemán examinan los riesgos de la IA y el dictado local.**

El documental de ARTE compara las opiniones de Geoffrey Hinton, Yoshua Bengio y Yann LeCun. El programa c’t 3003 de Heise prueba herramientas de dictado local como Handy y OpenWhispr. Estos resúmenes se basan en las descripciones de los programas.

Fuentes: https://www.youtube.com/watch?v=v5h4Jp_IzbQ, https://www.youtube.com/watch?v=Nh_Onwb4ONk

**Programas en checo y eslovaco analizan cómo se usa la IA.**

En AI v kostce, Tom Krcha presenta un espacio visual de trabajo para agentes. En Aktuality.sk, el divulgador científico Samo Kováčik habla de la sobrecarga informativa y de cómo decide la gente qué afirmaciones creer.

Fuentes: https://www.youtube.com/watch?v=ntJKNIPlPhE, https://www.youtube.com/watch?v=M9keLpz0NNw

## En breve

**Mozilla informa de 146 errores en Firefox en unas tres semanas.**

El proyecto identificó 17 problemas de gravedad alta en una revisión asistida por IA. Los ingenieros comprobaron los hallazgos y un segundo ingeniero revisó los parches antes de integrarlos. Los resultados proceden de Mozilla y de su proveedor de modelos.

Fuente: https://openai.com/business/customer-stories/mozilla-firefox-security

**GitHub revisa el alcance de la intrusión de mayo.** Según GitHub, el incidente afectó a unos 4300 repositorios internos y alcanzó una clave para firmar actualizaciones de Enterprise Server. GitHub sustituyó la clave el 26 de mayo. Entre los registros copiados había datos de contacto de algunos clientes. GitHub afirma que los repositorios alojados en las organizaciones de sus clientes no resultaron afectados. Fuente: https://blog.github.com/security/update-on-the-may-2026-github-security-incident/

**Las autoridades europeas abordan la corrección de software y las actualizaciones de dispositivos médicos.**

La Comisión Europea anunció un concurso dotado con 15 millones de euros para corregir vulnerabilidades con ayuda de la IA. Por su parte, la MHRA británica abrió una consulta sobre una propuesta que permitiría a los fabricantes de dispositivos médicos acordar durante la certificación una serie de cambios futuros en el software. Las directrices están en fase de borrador.

Fuentes: https://digital-strategy.ec.europa.eu/en/news/commission-launches-challenge-ai-powered-cybersecurity, https://www.gov.uk/government/news/mhra-seeks-views-on-software-and-ai-medical-devices-improvements

**El IEEE aprueba el estándar Ethernet de 1,6 terabits por segundo.** Ocho canales transportan 200 gigabits por segundo cada uno. Varios proveedores ya ofrecen componentes compatibles. La aprobación por sí sola no indica el grado de despliegue ni de interoperabilidad. Fuente: https://www.theregister.com/networks/2026/12/11/newly-approved-p8023dj-standard-spins-ethernet-to-16-terabits-per-second/5316002

**Un centro de datos de Arizona obtiene el permiso sin condiciones adicionales.** Según 404 Media, los comisionados del condado de Cochise no pudieron incorporar las condiciones propuestas tras una reunión de nueve horas, con unas cuatro horas de intervenciones del público. La información amplía los detalles de la autorización recogida el 11 de diciembre. Fuente: https://www.404media.co/arizona-county-approved-elon-musks-50-billion-data-center-after-9-hour-meeting/

## Lo que viene

Las nuevas condiciones de Google para la caché de Gemini 4 entran en vigor el 12 de enero de 2027.
