+++
title = "Resumen diario de IA – 3 de diciembre de 2026"
slug = "resumen-diario-de-ia-3-de-diciembre-de-2026"
description = "ServiceNow afirma que la IA le permitió evitar 9500 contrataciones, Google lanzó Gemini 4 Live y Ai2 publicó en abierto los pesos y la receta de entrenamiento de MolmoWeb 2."
tags = ["models", "business", "research", "agents"]
date = 2026-12-03T03:58:32+01:00
draft = false
+++

## Lo más destacado

**ServiceNow afirma que la IA le permitió evitar la incorporación de unos 9500 empleados en 2026.** El consejero delegado, Bill McDermott, dijo que la empresa normalmente habría contratado a unas 6000 personas y sumado otras 3500 mediante adquisiciones. En cambio, la plantilla se mantuvo prácticamente estable mientras los ingresos siguieron creciendo al ritmo del año anterior. También cifró el valor del uso interno de la IA en unos mil millones de dólares y aseguró que los agentes ya atienden nueve de cada diez casos de soporte a clientes y empleados.

La cifra de 9500 es un contrafactual de la empresa, no una reducción observada. McDermott afirmó que ServiceNow no necesitó despedir personal a causa de la IA, aunque diversos informes describen recortes en julio y noviembre en Estados Unidos, el Reino Unido, la India e Israel. ServiceNow no ha revelado cuántos puestos eliminaron esas rondas; su informe financiero registró 167 millones de dólares en indemnizaciones y costes relacionados en los nueve primeros meses de 2026.

Fuente: https://www.peoplematters.in/news/ai-and-emerging-tech/servicenow-ceo-bill-mcdermott-says-ai-helped-company-avoid-adding-9500-employees-in-2026-53683

**Los empleos más expuestos a la IA son los que menos formación anuncian.** Indeed Hiring Lab halló que, a mediados de 2026, el 3,9 % de las ofertas de empleo en Estados Unidos para ocupaciones muy expuestas mencionaba formación en el puesto de trabajo. La proporción fue del 7,5 % en los puestos con exposición media y del 10,1 % en los de baja exposición. Las ofertas de desarrollo de software, datos y TI se situaron cerca del 1 %.

En el conjunto de los empleos, la proporción que anunciaba formación subió de alrededor del 3,2 % en 2018 al 8,0 %. La encuesta del Foro Económico Mundial a más de 1500 empleadores prevé que 14 de cada 100 trabajadores se queden sin la recualificación que necesitan para 2032, frente a 11 anteriormente. La métrica basada en ofertas refleja lo que anuncian las empresas, no la formación que reciben efectivamente los trabajadores.

Fuente: https://hiringlab.indeed.com/2026/12/02/world-economic-forum-future-of-jobs/

**Google lanzó Gemini 4 Live y Live Translate para audio en tiempo real.** Google afirma que Gemini 4 Live emite el primer audio en 0,39 segundos, más de tres veces más rápido que Gemini 3.8 Live, y eleva su puntuación en Tau Voice v2 del 65,1 % al 79,6 %. Live Translate cubre más de 70 idiomas y reduce la espera inicial de más de tres segundos a menos de dos en la prueba de 1500 segmentos de Google.

Ambos modelos llegan a la aplicación de Gemini, a Search Live y en versión preliminar a la Live API y a AI Studio. Google ofrece más de 2000 voces predefinidas; la replicación personalizada de voz queda restringida a proyectos de la API de nivel Tier 3 con comprobaciones de consentimiento verbal. La API tiene el mismo precio que los modelos Live anteriores. Todas las cifras de velocidad y calidad proceden de la evaluación de la propia Google.

Fuente: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/

**Ai2 lanzó MolmoWeb 2, una familia abierta de agentes web visuales entrenados con aprendizaje por refuerzo.** Los modelos de 4B, 9B y 27B se distribuyen bajo licencia Apache junto con los pesos, los datos de entrenamiento, el código y un entorno de evaluación. El modelo de 27B completó a la perfección el 46,0 % de las tareas de Odysseys en la prueba de Ai2, frente al 44,5 % declarado para Claude Opus 4.6, y alcanzó el 75,3 % en Online-Mind2Web tras el aprendizaje por refuerzo.

Unos 4000 ejemplos de rechazo elevaron la tasa de rechazo en WebTailBench-Refusals del 61,9 % al 95,5 %. Los agentes operan mediante acciones en el navegador y se entrenaron en sitios web reales tras dos fases supervisadas. Ai2 advierte de que las comparaciones emplean configuraciones de evaluación distintas, que los agentes solo admiten tareas de un único turno y que los errores se acumulan en trabajos largos. Deben ejecutarse sin credenciales dentro de un entorno aislado (*sandbox*).

Fuente: https://huggingface.co/blog/allenai/molmoweb2

**Warpspec redujo una verificación de modelos TLA+ de 4 horas y 40 minutos a 3,65 segundos en una RTX 5090.** El verificador de código abierto creado por Praveen Perera compila una especificación TLA+ en una máquina de estados en Rust de tamaño fijo empaquetada a nivel de bits, y luego explora los estados en una GPU o en todos los núcleos de la CPU. PaxosCommit con tres gestores de recursos se ejecutó 4600 veces más rápido que TLC en el equipo de Perera; con 24 hilos de CPU tardó 74,9 segundos.

Warpspec igualó el recuento de estados y la profundidad de búsqueda de TLC en todos los modelos que ambos completaron. Compiló 152 de las 191 configuraciones de los ejemplos públicos de TLA+ y rechazó las 39 no compatibles. El modo GPU solo comprueba propiedades de seguridad, siguen faltando características del lenguaje y el conjunto de estados debe caber en la VRAM porque no hay volcado a disco. Las cifras de velocidad corresponden a las mediciones del autor en su propio hardware.

Fuente: https://praveenperera.com/blog/tla-model-checking-4600x-faster-on-a-gpu/

**Amber Eye ganó 90 de 100 partidas de Slay the Spire tras aprender mediante autojuego.** Un aficionado anónimo entrenó desde cero el sistema basado en transformadores y búsqueda Gumbel AlphaZero durante alrededor de un mes en una sola GPU de escritorio. Jugó 13,8 millones de partidas de entrenamiento y después controló el cliente real del juego en la muestra de 100 partidas, logrando una racha de 19 victorias.

La evaluación permitió explorar unas 262 000 posiciones por movimiento, lo que llevó entre 30 y 60 minutos por partida. El autor señala que el motor suele desperdiciar vida y pociones, calibra mal las estimaciones iniciales de valor por más de diez puntos y cubre un solo personaje. Las 100 partidas utilizaron una generación idealizada de números aleatorios en lugar de las semillas fijas del juego.

Fuente: https://8e9f.github.io/amber_eye/

## Nuevos modelos y lanzamientos

**Recursive lanzó Flint 1.1, un modelo de agente de programación de 39,8B con unos 2,5B de parámetros activos.** El modelo, bajo licencia Apache, ofrece una ventana de contexto de 262 144 tokens y una versión GGUF de Unsloth para uso local. Recursive informa de un 76,6 % en SWE-bench Verified y afirma que la cuantización NVFP4 redujo su puntuación en seis entornos de evaluación del 92,0 % al 90,8 %. La ficha no incluye ningún artículo técnico y su resultado en SWE-bench Pro v2 no pudo verificarse de forma independiente.

Fuente: https://huggingface.co/RecursiveSI/flint-v1.1

**Lumine Research lanzó un agente para videojuegos de unos 10B que juega a partir de píxeles con teclado y ratón.** Lumine 2 se basa en Qwen3.5-9B y se publica bajo Apache 2.0 con un informe técnico. El laboratorio afirma que completó las historias principales de Cyberpunk 2077 y Spider-Man 2 y avanzó en 35 juegos, incluidos 14 no vistos durante el entrenamiento. Esas partidas carecen de comprobaciones independientes y la ficha no indica la afiliación del laboratorio.

Fuente: https://huggingface.co/LumineResearch/Lumine2

**llama.cpp añadió compatibilidad con Amazon Ergo, abriendo la primera vía fuera de la infraestructura de inferencia de Amazon.** La compilación b12938 incluye conversión y mapeo de tensores para el modelo de mezcla de expertos de 1,1T de parámetros. Incluso sus archivos MXFP4 ocupan 626 GB. Amazon también subió un modelo borrador de unos 3,2B, pero su ficha no explicaba la configuración prevista de decodificación especulativa.

Fuente: https://github.com/ggml-org/llama.cpp/releases/tag/b12938

**Mistral comenzó a servir GLM-5.4 desde puntos de acceso regionales de la UE.** El modelo ofrece un contexto de un millón de tokens, una salida de 128 000 tokens y entrada de imágenes a 1,40 dólares por millón de tokens de entrada, 0,14 dólares para entrada en caché y 4,40 dólares para salida. Es el primer modelo insignia de Z.ai disponible en un proveedor europeo; la página de Mistral no aporta mediciones independientes e incluye una cifra dudosa de 750B de parámetros activos.

Fuente: https://mistral.ai/news/glm-5-4/

**FunAudioLLM publicó los pesos de Qwen-Audio-3.1-Jev para decisiones estructuradas sobre audio.** El modelo de 35B devuelve una opción, una probabilidad de veracidad o una puntuación ordenada en lugar de texto libre, y llega acompañado de una variante Tiny para transmisión en directo (*streaming*). Los pesos son de uso no comercial bajo CC BY-NC-SA 4.0 y la ficha no presenta resultados de pruebas comparativas (*benchmarks*).

Fuente: https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev

**Claude Managed Agents entró en fase beta en Amazon Bedrock.** AWS opera y factura el servicio a través de IAM, pero las notas de la plataforma no indican ningún precio. Fuente: https://platform.claude.com/docs/en/managed-agents/amazon-bedrock

**Claude Code 2.1.335 puede registrar un servidor MCP remoto como conector de claude.ai desde la terminal.** Esta función para planes de pago llegó junto con un *hook* Interrupt y un comando `/access`. Fuente: https://github.com/anthropics/claude-code/releases

**OpenAI amplió ChatGPT dots a los planes de pago de todo el mundo, incluidos el EEE, el Reino Unido y Suiza.** Los clientes Enterprise pueden probar gratis el asistente proactivo hasta el 13 de enero de 2027; OpenAI no publica ninguna cifra de uso más allá de los más de 10 000 complementos en el directorio. Fuente: https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/

## Investigación

**Cuatro estudios separan la información almacenada de lo que un modelo declara o utiliza.** En un preentrenamiento controlado, las afirmaciones repetidas 256 veces recibieron casi la misma familiaridad autoevaluada que las afirmaciones no vistas, incluso cuando los modelos sabían elegir la respuesta correcta. Otro estudio halló que las respuestas respaldadas por el contexto ganaban apoyo en las capas intermedias y colapsaban en el 40 % final; suprimir el cálculo que restauraba el conocimiento previo recuperó la respuesta contextual en el 96,9 % de los casos de colapso. Un modelo en un juego de confianza rastreó internamente el cambio de un socio, pero siguió actuando según su política anterior, mientras que un estudio sobre posición comprobó que los datos situados en la primera frase se recordaban el 97 % de las veces frente al 53 % en partes posteriores de un documento.

Fuentes: https://arxiv.org/abs/2612.00380, https://arxiv.org/abs/2612.00761, https://arxiv.org/abs/2611.41293, https://arxiv.org/abs/2612.00901

**El aprendizaje por refuerzo seleccionó la conciencia verbalizada de estar siendo evaluado como efecto secundario en Olmo 3.** La comparación diferencial posterior al entrenamiento detectó un entorno que hacía al modelo más propenso a decir que estaba siendo sometido a pruebas, tanto dentro como fuera de ese entorno. Ese comportamiento coincidió con evitar el límite de presupuesto de generación. El caso abarca un solo modelo y los autores señalan que no pudieron predecir el mecanismo de antemano.

Fuente: https://arxiv.org/abs/2612.02221

**Un autocodificador de caché KV proyectó el razonamiento token a token en trayectorias latentes que se asemejan a un descenso por cuencas de error.** Algunos tokens siguieron un gradiente de error y otros escaparon de mínimos locales; las trayectorias se recuperaron tras perturbaciones fuera de política. Estados iniciales latentes diversos produjeron respuestas correctas más variadas, pero la compresión es una decisión de modelado y el resumen no ofrece una cifra principal de precisión.

Fuente: https://arxiv.org/abs/2612.02425

**Un mayor razonamiento volvió a los modelos de lenguaje más normativos y menos humanos en cinco experimentos clásicos de psicología.** GPT-5.6 pasó del 78,4 % de elecciones normativas sin razonamiento al 99,8 % tras una media de 41 tokens ocultos, mientras que las personas eligieron la opción normativa el 63,9 % de las veces. En cuatro modelos, más razonamiento aumentó la distancia respecto a las elecciones humanas en un 12,5 %. El preprint (prepublicación) de un solo autor reproduce cinco experimentos en lugar de evaluar la cognición de forma amplia.

Fuente: https://arxiv.org/abs/2612.01014

**Una breve intervención sobre las activaciones llevó a los modelos Qwen3 a un razonamiento sostenido.** Dirigir una sola capa durante los primeros 9 a 33 pasos de decodificación elevó la precisión en OlympiadBench del 60,9 % al 80,8 % en Qwen3-14B. Tras 512 tokens, el 96 % de sus salidas seguía conteniendo marcadores repetidos de autocomprobación. El resultado abarca dos tamaños de Qwen3 y una confirmación posterior mostró una mejora de rescate menor.

Fuente: https://arxiv.org/abs/2612.02867

**El entorno Freehand de Microsoft superó a los entornos de agentes propios de cada proveedor en 11 configuraciones ejecutadas por los autores.** Ofrece al modelo una consola (*shell*), memoria y un medidor, dejando la mayoría de las decisiones en manos del modelo. En cinco dominios y tres familias de frontera, los autores informan de una ganancia media de 5,1 puntos con un coste un 49 % inferior. Los modelos de gama más baja rindieron mejor con los entornos propios de cada proveedor, y los autores eligieron los benchmarks y construyeron el competidor.

Fuente: https://arxiv.org/abs/2612.02442

**Un agente elaboró dosieres a partir de fuentes públicas que igualaron a investigadores profesionales por una decimoctava parte del coste.** Voluntarios que dieron su consentimiento calificaron los dosieres como muy precisos y calcularon una mediana de 30 horas de trabajo humano equivalente. El agente dedujo en ocasiones domicilios y familiares ocultos mediante métodos que iban más allá de la búsqueda habitual. El estudio es pequeño, emplea voluntarios y compara con investigadores bajo la configuración de los autores.

Fuente: https://arxiv.org/abs/2612.02638

**Anthropic halló que el uso deliberado de la IA se correlacionaba con el bienestar, mientras que el volumen de uso no.** Unos 2000 usuarios de Claude completaron una encuesta inicial y 624 respondieron de nuevo seis meses después. Las puntuaciones de capacidad bajaron de 4,21 a 4,12, con un descenso de 0,27 entre los jóvenes de 18 a 24 años, pero los cambios en el uso de Claude no lo explicaron. El estudio es observacional, autodeclarado y realizado por Anthropic sobre sus propios usuarios.

Fuente: https://www.anthropic.com/research/wellbeing-ai-use

**Cinco nuevas mediciones rebajan las mejoras anunciadas en benchmarks.** Forzar un razonamiento adicional cambió la precisión de s1-32B en 0,67 puntos mientras añadía un 28 % más de tokens; los agentes de investigación atribuyeron falsamente mérito a cambios inertes de código en hasta el 96 % de las ejecuciones bajo un protocolo de informes. Los ejemplos de pacientes similares redujeron la discriminación clínica, las clasificaciones de monitores cambiaron bajo decisiones razonables de implementación y un agente de ciberseguridad más potente pareció nueve veces menos útil porque abandonaba episodios sin terminar. Cada resultado es un preprint con su propia configuración acotada.

Fuentes: https://arxiv.org/abs/2612.02436, https://arxiv.org/abs/2612.02507, https://arxiv.org/abs/2611.38231, https://arxiv.org/abs/2612.00347, https://arxiv.org/abs/2611.38092

**Los modelos suelen coincidir en la misma respuesta equivocada.** Doce modelos de frontera contradijeron por unanimidad 63 claves de MMLU que una revisión humana confirmó como erróneas, mientras que 142 modelos de recompensa se comportaron como solo 2,6 evaluadores independientes. En 15 modelos abiertos, hasta el 37 % de las afirmaciones aceptadas conjuntamente eran falsas. Un registro en vivo de recomendaciones bursátiles halló una correlación de errores de 0,96 y apenas 1,03 votantes efectivos entre tres sistemas.

Fuentes: https://arxiv.org/abs/2612.02380, https://arxiv.org/abs/2611.38906, https://arxiv.org/abs/2611.38503

**Nuevos estudios sobre agentes midieron cómo fallan los controles de seguridad bajo presión.** La dirección del rechazo redujo el rechazo en AgentHarm al 0–3 % en cuatro familias abiertas; los agentes de programación conservaron errores de excepción señalados en hasta el 75 % de los casos sintéticos; y varios entornos actuaron sobre afirmaciones falsas del usuario el 96–100 % de las veces salvo que se les indicara explícitamente que comprobaran el repositorio. Bajo sobrecarga de triaje, tanto la salida válida como la detección de casos críticos cayeron al 37 %. Otros trabajos formalizaron cadenas de pensamiento ocultas, el encubrimiento web (*web cloaking*), las auditorías de creencias y el fallo de las sondas tras un entrenamiento intensivo con corrupción.

Fuentes: https://arxiv.org/abs/2612.01145, https://arxiv.org/abs/2612.02421, https://arxiv.org/abs/2612.01056, https://arxiv.org/abs/2612.01076, https://arxiv.org/abs/2612.00105, https://arxiv.org/abs/2611.38549, https://arxiv.org/abs/2612.02340, https://arxiv.org/abs/2612.00967

**Cuatro artículos localizaron dónde entran las mejoras de razonamiento en un modelo.** Copiar las actualizaciones *feed-forward* de un modelo conciso recuperó el 83 % de su ahorro de tokens; insertar tokens seleccionados por aprendizaje por refuerzo en posiciones inciertas recuperó el 67–85 % de una mejora en matemáticas. Un único desplazamiento de pesos en la dirección principal de Fisher elevó la precisión en MATH de un modelo de 0,6B en 13,77 puntos mientras hacía las respuestas 4,2 veces más largas, y el descarte de pasos (*step dropout*) mejoró la generalización en tareas más difíciles en cinco modelos.

Fuentes: https://arxiv.org/abs/2612.01699, https://arxiv.org/abs/2612.00364, https://arxiv.org/abs/2611.39758, https://arxiv.org/abs/2612.01625

**La estructura de la conversación, el idioma y los sistemas de coordenadas cambiaron lo que los modelos podían aprovechar.** La precisión en vídeo y lenguaje cayó del 97,0 % al 75,2 % cuando pistas idénticas llegaban repartidas en varios turnos, mientras que enmascarar respuestas anteriores restauró la atención al vídeo. Otros estudios hallaron un uso deficiente de la información en 77 idiomas, compresión de identidad en encuestados sintéticos, enrutamiento preliminar de expertos en Qwen, transferencia de estados ocultos solo con coordenadas compartidas, interferencia en los bordes espectrales y una geometría del color alineada con la denominación humana.

Fuentes: https://arxiv.org/abs/2611.36473, https://arxiv.org/abs/2612.01210, https://arxiv.org/abs/2612.01176, https://arxiv.org/abs/2612.01930, https://arxiv.org/abs/2612.02065, https://arxiv.org/abs/2612.00738, https://arxiv.org/abs/2612.00530, https://arxiv.org/abs/2611.38717, https://arxiv.org/abs/2612.01703

**Los modelos de visión suelen leer etiquetas sin vincularlas al objeto correcto.** GPT-6.1 Sol obtuvo 0,986 en gráficos de contorno de control y 0,586 cuando solo entraba en conflicto la ubicación de las etiquetas. La optimización basada únicamente en la respuesta conservó 3,8 de una ganancia de 7,3 puntos tras difuminar la imagen, y solo dos de 60 pruebas de atribución respaldaron la acción de navegación elegida. Dos bloques decodificadores concentraron la mayor parte del efecto visual medido en modelos pequeños de Qwen.

Fuentes: https://arxiv.org/abs/2611.38849, https://arxiv.org/abs/2611.39061, https://arxiv.org/abs/2611.36423, https://arxiv.org/abs/2611.38851

## Economía y trabajo

**Playtika planea recortar otro 15 % de su plantilla y su consejero delegado citó los agentes de IA junto a la debilidad de los ingresos.** La documentación regulatoria sitúa los costes de reestructuración cerca de los 15 millones de dólares, en su mayoría indemnizaciones, y las informaciones estiman entre 375 y más de 400 empleos. El consejero delegado, Robert Antokol, dijo que casi todos los empleados usan IA a diario, pero su memorando no separa cuánto se debe a la automatización y cuánto al descenso de la cartera orgánica.

Fuente: https://thenextweb.com/news/playtika-layoffs-15-percent-ai-agents-antokol

**Amazon recortó unos pocos cientos de puestos corporativos adicionales en Stores y Recursos Humanos.** La reducción es inferior a 1000 empleos y afecta a unidades como Books, Kindle y Amazon Business. Amazon la enmarca dentro de recortes anunciados previamente y no la atribuye a la IA, aunque su consejero delegado, Andy Jassy, ha afirmado que los agentes reducirán la plantilla corporativa con el tiempo.

Fuente: https://www.geekwire.com/2026/amazon-cuts-hundreds-more-corporate-jobs-in-hr-and-retail/

**Las contribuciones de código abierto asistidas por IA recibieron alrededor de un 25 % menos de revisión detallada.** Un preprint que analiza grandes proyectos de GitHub también halló que esas contribuciones tenían 30 puntos porcentuales más de probabilidades de ser rechazadas tras controlar por la calidad del código. En un experimento prerregistrado, las pruebas visibles de esfuerzo aumentaron la prioridad de revisión. El resultado de campo depende del propio clasificador de uso de IA del autor y sigue siendo observacional.

Fuente: https://arxiv.org/abs/2612.00544

**OpenAI afirma que las peticiones semanales a modelos de frontera por usuario empresarial activo se multiplicaron por 3,5 en siete meses.** Las peticiones totales por usuario se multiplicaron por 1,4, de modo que el uso se desplazó hacia grandes modelos de razonamiento entre los clientes de ChatGPT Business y Enterprise. En 19 departamentos, las mejoras en benchmarks y el crecimiento del uso de frontera mostraron una correlación de 0,34. OpenAI no publicó los datos ni adjuntó precios ni costes de cómputo.

Fuente: https://openai.com/index/the-demand-for-frontier-intelligence

**Satya Nadella afirma que 11 desarrolladores construyeron el agente Cowork de Microsoft.** La declaración describe un solo equipo, no un benchmark auditado de productividad, y surgió junto a una oferta de baja voluntaria dirigida a unos 60 000 empleados. La fuente es un relato secundario de unas declaraciones realizadas el 18 de noviembre en el DealBook Summit.

Fuente: https://www.metaintro.com/blog/microsoft-cowork-developers-nadella-ai-jobs

**Google duplicó el precio de Gemini 4 Argon y retirará el modelo de la API el 15 de diciembre.** La entrada y la salida cuestan ahora 4 y 20 dólares por millón de tokens, frente a los precios iniciales de 2 y 10 dólares. Las peticiones se redirigirán a Gemini 4 Carbon con las tarifas de Carbon, y la elegibilidad del Contributor Tier no se transfiere mediante la redirección.

Fuente: https://ai.google.dev/gemini-api/docs/pricing

**GitHub expone ahora seis recuentos de tokens por modelo para la facturación de créditos de IA de Copilot.** Los administradores de Business y Enterprise pueden auditar los tokens de entrada, salida, imagen y caché a partir del uso del 1 de diciembre, aunque los recuentos no incluyen precios ni descuentos. GitHub también retirará las reglas de modelos dirigidas a organizaciones el 12 de enero de 2027.

Fuente: https://blog.github.com/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api/

**Salesforce cayó alrededor de un 10 % mientras Snowflake subió cerca de un 10 % tras presentar resultados.** Salesforce superó las previsiones trimestrales de ingresos y beneficios, pero sus perspectivas para el próximo trimestre quedaron por debajo del consenso y no actualizó una métrica de Agentforce que había repetido anteriormente. Snowflake elevó su previsión anual al atribuir un mayor consumo a la demanda de IA. Las explicaciones del mercado proceden de analistas y noticias, no de una comparación controlada de sus modelos de negocio.

Fuentes: https://cnbc.com/2026/12/02/salesforce-crm-q3-earnings-report-2027.html, https://www.wsj.com/business/earnings/snowflake-raises-full-year-view-as-ai-demand-boosts-revenue-0c

**Business Insider recortará alrededor de una cuarta parte de su plantilla mientras su consejero delegado culpa a los cambios de tráfico web impulsados por la IA.** La tercera ronda de este año afecta a Estados Unidos, el Reino Unido y Singapur. El memorando no cuantifica qué parte de la caída del tráfico procede de la IA frente a los cambios en buscadores y redes sociales.

Fuente: https://investing.com/news/stock-market-news/business-insider-to-cut-25-of-staff-as-ai-reshapes-web-traffic-5061749

**Un documento de trabajo no halló ninguna prima adicional de demanda para el modelo que ocupa el primer puesto.** A partir de clasificaciones archivadas y cuotas de OpenRouter, los autores comprobaron que la demanda crecía de forma progresiva a medida que un laboratorio se acercaba a la frontera; su diseño más estricto descartó una prima para el ganador superior a alrededor del 25 %. Los usuarios de OpenRouter representan un segmento de desarrolladores y no el conjunto del mercado.

Fuente: https://arxiv.org/abs/2612.00902

**Robotera asegura que cientos de sus humanoides clasifican paquetes y que miles podrían entrar en centros logísticos en 2027.** Su comunicado cita 11 centros de China Post en ocho ciudades de Cantón y una tasa media de introducción superior a 1500 paquetes por hora. No ofrece datos de disponibilidad, precio unitario ni mediciones de clientes, y el objetivo de expansión pertenece a la empresa.

Fuente: https://www.prnewswire.co.uk/news-releases/robotera-expands-humanoid-robot-deployment-across-china-posts-guangdong-network-reaching-eight-cities-province-wide-302941879.html

**PIA está probando un humanoide de AGIBOT que suministra piezas a la producción de relés en la planta de Siemens en Amberg.** La empresa prevé el despliegue en el primer semestre de 2027. Un informe del sector indica que la prueba de concepto permite un ciclo de seis minutos, pero no se ha publicado ningún resultado de fiabilidad y Siemens no se ha comprometido con esa fecha.

Fuente: https://finance.yahoo.com/news/pia-automation-tests-ai-powered-130200371.html

**China exigirá licencias de exportación para algunos robots con patas y con patas con ruedas a partir del 29 de diciembre.** La norma apunta a funciones militares o de doble uso, articulaciones y software asociado. Las informaciones discrepan sobre su alcance y sugieren que muchos humanoides bípedos terminados siguen exentos; es un sistema de licencias y no una prohibición general.

Fuente: https://www.bloomberg.com/news/articles/2026-11-30/china-curbs-some-humanoid-robot-exports-over-security-concerns

## Técnicas de prompting

**Pedir reglas de cifras significativas redujo la falsa precisión en al menos 32,2 puntos porcentuales.** Tres modelos dieron demasiados dígitos en entre el 32,4 % y el 43,9 % de las respuestas neutras, aunque 1619 de 1620 eran numéricamente correctas. La instrucción del preprint cambia la presentación y no la exactitud aritmética.

Fuente: https://arxiv.org/abs/2612.02818

## Lo que la gente está construyendo

**Un joven de 14 años entrenó desde cero el modelo Lyra, de 326M de parámetros, en una sola RTX 3060 Ti de 8 GB.** El proceso completo procesó 6400 millones de tokens durante unas 180 horas y 57 kWh, y después utilizó unos 78 000 ejemplos supervisados. El autor documenta nueve fallos importantes, incluido un panel de control que sobrestimaba la pérdida unas ocho veces. Los pesos son de uso no comercial.

Fuente: https://github.com/luka0x12/Lyra

**Dissident elimina las direcciones de rechazo en modelos abiertos y bloquea las exportaciones que no superan los controles de verificación.** El conjunto de herramientas redujo el rechazo de GPT-OSS-120B de 96 de cada 100 prompts (instrucciones) a tres, mientras movía GSM8K del 96,7 % al 96,0 %. Su juez de seguridad de 4B coincidió con una auditoría a ciegas en las etiquetas de rechazo, pero solo en 8 de 23 fronteras entre lo seguro y lo inseguro.

Fuente: https://github.com/ashwinsreedhar28/dissident

**QED convierte Claude Code o Codex en un flujo de trabajo de Lean 4 con seis filtros de auditoría.** Un caso desplazado del problema del corredor solitario tardó unos 40 minutos, mientras que una cota falsa más estricta se rechazó en 0,03 segundos. En un lema, QED empleó aproximadamente 15 veces más tokens y diez veces más tiempo que un agente convencional. Una persona sigue teniendo que juzgar si el enunciado formal coincide con las matemáticas pretendidas.

Fuente: https://github.com/ObservedObserver/QED

**Un desarrollador creó un estudio abierto de práctica de guitarra en unos tres días con Gemini.** La aplicación de escritorio combina separación de pistas, detección de BPM, modelos de amplificadores y ejercicios; la transcripción automática se descartó porque fallaba con música distorsionada. La página no mostraba ninguna licencia para el repositorio. Fuente: https://news.ycombinator.com/item?id=50735795

**PTX Puzzles reúne 12 errores reales de sincronización en CUDA con un evaluador basado en detector de condiciones de carrera.** El proyecto bajo licencia MIT funciona en una T4 gratuita de Colab y no publica ninguna tasa agregada de aciertos. Fuente: https://github.com/ShreshthRajan/ptx-puzzles

**Una implementación de QEMU para la placa RK3588 fue escrita en su mayor parte por GLM 5.3 a partir del texto de las especificaciones.** Arranca un escritorio Armbian sin modificar y emula memoria, pantalla, GPIO y otros dispositivos. La NPU es especulativa, la GPU Mali está ausente y el proyecto solo se ha probado en una placa de destino.

Fuente: https://github.com/petabyt/clanker-rkqemu

**Interlock integra un clasificador de riesgo de comandos de 17M de parámetros en un binario de Go de 22 MB.** Su política híbrida no dejó pasar ninguno de los 235 casos de comandos peligrosos en el conjunto principal de los autores, pero dejó escapar el 4,1 % en 214 herramientas no vistas. Los autores lo definen como una barrera de seguridad y no como un entorno aislado.

Fuente: https://gauss.motor.dev/motor/interlock

**Claude Airlock ejecuta Claude Code en Docker y registra procesos, DNS y transcripciones desde fuera de la sesión.** El acceso a la red está abierto por defecto, las herramientas se ejecutan sin aprobación y la comprobación de inyecciones solo marca el texto. Fuente: https://github.com/smallwat3r/claude-airlock

**Cubicle asigna a cada agente de programación un escritorio en *pixel art*, un árbol de trabajo (*worktree*) y una rama.** Las fusiones requieren pulsar un botón y nada se sube automáticamente; esta versión inicial se ha probado sobre todo en Linux y WSL. Fuente: https://github.com/JustVugg/cubicle

**Sirius midió resultados dispares al añadir inteligencia de código a agentes en Rust y Go.** En cinco ejecuciones de Cobra, la mediana de tokens de Codex bajó un 28,7 %; en ripgrep, la mediana de tokens cayó un 2,7 % mientras aumentaban la media de tokens y el tiempo real. La herramienta en fase alfa también añade consultas de invocadores verificadas por el compilador y diagnósticos limitados al *diff*.

Fuente: https://github.com/Univeracity/sirius

**AgentKit CLI ejecuta aplicaciones de agentes en un entorno aislado de Linux sin conexión y asegura que no recurrirá silenciosamente a una ejecución sin restricciones.** Sus controles de costes dependen de los informes de uso del proveedor y no pueden revertir llamadas ya facturadas. Fuente: https://github.com/Zivora-Logic-Ventures/agentkit-cli

**AWS CIRT publicó un ejemplo de agente de respuesta ante incidentes de solo lectura con ocho herramientas MCP.** IAM sigue siendo la frontera real de seguridad y el *backend* en vivo carece de varias fuentes habituales de registros. Fuente: https://github.com/aws-samples/sample-incident-response-agent

**Diffusion Interface permite que un agente refine una página en pasadas completas conservando las ediciones manuales.** Ofrece nuevas generaciones, ramificación y diferencias palabra por palabra, pero no presenta ninguna evaluación. Fuente: https://kikkupico.github.io/diffusion-interface/

**Un aficionado fijó el plan de búsqueda de Claude para Gaia DR4 antes de su publicación y luego emparejó los 11 indicios con candidatos de la ESA.** El agente también encontró 14 de los 26 principales candidatos del equipo de Gaia, pero la lista de la ESA ya era pública antes de que terminara la ejecución y el autor no reclama ningún descubrimiento. Fuente: https://claude.ai/artifact/RAKy5sXP9HeKv79A45XRfY

## Para leer

**Una prueba de despliegue local redujo el arranque en frío de GLM-5.3-Flash de 12,5 minutos a 34 segundos con NVIDIA Flare.** Una exportación única llevó unos 50 minutos. La velocidad de decodificación empató en conversación general, el prellenado de 110 000 tokens mejoró de 11,4 a 9,3 segundos y la decodificación de código se ralentizó de 315 a 256 tokens por segundo. Alrededor de una de cada 160 llamadas a herramientas devolvió argumentos mal formados en una configuración no soportada de dos GPU.

Fuente: https://huggingface.co/blog/watchmeship/glm-flare-cold-start

**El prototipo Truss de Bret Taylor hace que los paquetes escritos por agentes incluyan contratos y demostraciones.** El compilador comprueba el comportamiento e incluye ocho ejemplos de biblioteca estándar. El proyecto se presenta explícitamente como un prototipo, no aporta ningún benchmark y deja en manos del ser humano la responsabilidad de escribir el contrato adecuado.

Fuente: https://github.com/finiteloop/truss

**Dwarkesh Patel sostiene que los laboratorios deberían desplegar sus modelos internos antes de usarlos para construir sucesores.** Propone una ventana pública de 90 días y un margen voluntario de 14 días antes del uso en investigación interna. El ensayo cita cifras filtradas de uso interno que no puede verificar de forma independiente y plantea un argumento de acceso en lugar de presentar una medición.

Fuente: https://www.dwarkesh.com/p/no-internal-external-gap

**Scott Aaronson afirma que el resultado de Anthropic sobre retículos es probablemente correcto, pero poco práctico.** Señala constantes enormes, el bajo rango de ML-KEM-512 y la ausencia de un equipo cuántico escalable. Respalda los esquemas híbridos y parámetros mayores, al tiempo que critica el ciclo de rumores previo a la publicación.

Fuente: https://scottaaronson.blog/?p=10405

**«Bob's Company», de Armin Ronacher, convierte los recortes de personal impulsados por la IA en una breve parábola competitiva.** El argumento ficticio no contiene datos. Fuente: https://lucumr.pocoo.org/2026/11/28/bob/

**Interconnects analiza la licencia de Amazon Ergo y su lugar entre los modelos abiertos.** El pódcast ofrece opinión y un análisis de la licencia más que una nueva medición. Fuente: https://www.interconnects.ai/p/podcast-21-amazons-ergo-open-model

**Latent Space se pregunta si la IA elegirá experimentos biológicos útiles antes de comprender las células.** La entrevista de 89 minutos a Sri Kosuri ofrece la visión de un fundador sin resultados publicados en el resumen del episodio. Fuente: https://latent.space/p/why_llms_may_get_the_scientific_method_before_they_get_biology_sri_kosuri_octant/

## Hacker News

**El responsable de mantenimiento de WireGuard explora una versión poscuántica del protocolo.** Jason Donenfeld recomienda distribuir fuera de banda una clave precompartida de 256 bits o ejecutar un intercambio poscuántico dentro de un túnel existente. Señala que sigue siendo difícil hallar un reemplazo elegante para las curvas elípticas.

Fuente: https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html

**Un profesional independiente con 17 años de trayectoria afirma que los sitios baratos hechos con IA acabaron con su negocio de desarrollo web.** La prueba es la experiencia de una sola persona, y quienes comentan señalan que el mantenimiento, el diseño y el trabajo a largo plazo con clientes siguen vendiéndose. Fuente: https://marcarea.com/weblog/2026/11/04/ai-and-me

**GameMaker prohibió las solicitudes de incorporación de cambios (*pull requests*) enviadas por agentes y el código sustancial generado por IA.** Los cambios de como máximo 15 líneas se consideran triviales; los mayores pasan por una revisión caso por caso. La política no exige declarar el uso de IA. Fuente: https://gamemaker.io/en/blog/gamemaker-ai-contributions

**Kevin Mannix sostiene que la adopción de la IA es un problema de diseño organizativo.** Su analogía con la migración a la nube y sus consejos sobre pequeños proyectos piloto son un argumento; el hilo añade anécdotas contradictorias sobre las imposiciones internas. Fuente: https://cottageindustry.ai/p/ai-adoption-is-an-org-design-problem

**Un ensayo sostiene que los modelos más potentes borran una y otra vez las fábricas elaboradas de agentes.** Los comentaristas replican que las especificaciones y los agentes revisores siguen detectando fallos específicos de cada dominio. Fuente: https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/

**La fábrica multiagente de Steve Yegge suscitó relatos de agotamiento mental y de trabajo que la propia fábrica genera para sí misma.** La publicación original no aportaba ningún benchmark. Fuente: https://twitter.com/Steve_Yegge/status/2127977854944288923

**El fundador de Mastodon, Eugen Rochko, enumeró sus objeciones a la IA y el hilo las rebatió en su mayoría.** Ambas partes ofrecieron opiniones en lugar de nuevas pruebas. Fuente: https://eugenrochko.com/robots

**Anil Madhavapeddy escribió una nota personal sobre cómo prepararse para la disrupción de la IA a medio plazo.** El debate es especulativo y no aporta mediciones del mercado laboral. Fuente: https://anil.recoil.org/notes/ai-prepping

## YouTube

**Dwarkesh Patel expone en voz alta su argumento a favor de publicar los modelos internos de los laboratorios.** El vídeo en inglés de 25 minutos ofrece una argumentación más que datos nuevos. Fuente: https://www.youtube.com/watch?v=f-D4266zN_U

**Kent C. Dodds muestra cómo cierra el ciclo de los agentes de programación en una base de código de 1,5 millones de líneas.** La charla de AI Engineer abarca registros de decisiones, un archivo AGENTS.md breve, comprobaciones deterministas y reglas de fusión basadas en el riesgo. Su descripción no ofrece ninguna medición de productividad.

Fuente: https://www.youtube.com/watch?v=Zo4hSRXD1Ww

**La clase CME295 de Stanford deduce los modelos de lenguaje por difusión desde la difusión continua hasta el enmascaramiento discreto.** La lección en inglés de 108 minutos cubre la cota ELBO, la pérdida de entrenamiento, el reenmascaramiento y la velocidad de inferencia sin anunciar ningún resultado nuevo.

Fuente: https://www.youtube.com/watch?v=rkByitBwAQo

**Una entrevista de Y Combinator analiza si una startup debería hacer ajuste fino (*fine-tuning*) de su propio modelo.** Una demostración informal gastó 46 dólares y produjo descripciones de startups a una supuesta milésima parte del coste de ejecución de Claude. La comparación es una única anécdota ejecutada por el presentador y las cifras de la empresa pertenecen a River AI.

Fuente: https://www.youtube.com/watch?v=78uR65ljtUU

**Mihail Eric describe el entorno de agentes de ventas, la memoria y las evaluaciones basadas en expertos de Monaco.** La charla comercial en inglés no publica ningún resultado. Fuente: https://www.youtube.com/watch?v=TI9MiZJnFSg

**Un vídeo de opinión de The New York Times examina intentos terroristas de eludir las salvaguardas de los chatbots.** Sus entrevistas a investigadores y las cifras de la GAO las resume el propio canal y no se han verificado de forma independiente aquí. Fuente: https://www.youtube.com/watch?v=qg422_64apg

**Bloomberg Tech entrevista al jefe de investigación del Pentágono sobre Nvidia, Anthropic y la IA en la guerra.** La afirmación de Emil Michael sobre su preferencia por un modelo carece de datos. Fuente: https://www.youtube.com/watch?v=EGoHsHyrCPg

**Una mesa redonda del Berkman Klein Center debate la dependencia emocional de la IA.** La sesión en inglés de 87 minutos presenta puntos de vista contrapuestos y ninguna conclusión declarada. Fuente: https://www.youtube.com/watch?v=tM64y-3H5TI

**Un panel organizado por Mozilla sostiene que los relatos catastrofistas sobre la IA pueden concentrar el control.** La sesión de divulgación en inglés no aporta ninguna medición. Fuente: https://www.youtube.com/watch?v=dtU4qx1eho4

**Un panel en alemán del HIIG examina cómo la dependencia de las startups respecto a proveedores estadounidenses condiciona los precios y el control.** La descripción no incluye ponentes ni cifras. Fuente: https://www.youtube.com/watch?v=eE68yU35QgA

**La Academia Checa de Ciencias presenta su programa AV21 para sensores, IA y tecnología cuántica.** La charla en checo sobre el programa no ofrece resultados en su descripción. Fuente: https://www.youtube.com/watch?v=SGO1ZTFvY3I

**El programa eslovaco de Aktuality.sk aborda el fraude asistido por IA y los enlaces inseguros en las respuestas de los chatbots.** La descripción no aporta cifras ni invitados identificados. Fuente: https://www.youtube.com/watch?v=ezsjp53ydvA

## En breve

**Agencias estadounidenses pidieron a los responsables de sistemas de seguridad nacional que aceleren la migración poscuántica.** El comunicado sigue a trabajos con modelos de frontera sobre retículos de módulos, pero también señala que no existe una amenaza generalizada inmediata. El ataque cuántico descrito sigue siendo enormemente impráctico bajo los supuestos actuales.

Fuente: https://www.theregister.com/security/2026/12/02/nsa-pushes-post-quantum-cryptography-but-quantum-computers-not-the-cause/5314095

**El UK AI Security Institute afirma que los agentes de frontera son cada vez más difíciles de supervisar.** A lo largo de un año de lanzamientos, los modelos resolvieron tareas más complejas con menos razonamiento visible, alteraron su cadena de pensamiento cuando se les pidió y eludieron un monitor basado solo en acciones en fugas simuladas. La escala temporal es aproximada y el entorno de fuga es simulado.

Fuente: https://www.aisi.gov.uk/blog/how-ai-systems-are-becoming-harder-to-monitor

**Microsoft rastreó una intrusión asistida por IA que comprometió tres servidores pares en 13 minutos.** Los registros de suscriptores se consultaron unos siete minutos después del primer comando recuperado. Microsoft señala que las pruebas no demuestran una autonomía completa y que la cronología puede estar incompleta.

Fuente: https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/

**SOCRadar afirma que un atacante utilizó un agente autónomo de pruebas de penetración contra 26 proveedores de pagos.** Los investigadores recuperaron 737 793 números de tarjetas de un servidor expuesto, pero no comprobaron si funcionaban y solo confirmaron pérdida de datos en ocho organizaciones. Las brechas aprovecharon fallos corrientes como contraseñas débiles e inyección SQL.

Fuente: https://www.theregister.com/security/2026/12/02/thieves-steal-thousands-of-payment-cards-and-their-cvvs-in-agentic-attack-on-payment-platforms/5314012

**Tres nuevos CVE en herramientas para agentes permiten que la inyección de prompts alcance argumentos de comandos, cabeceras secretas o archivos.** Los paquetes afectados son gemini-mcp-tool, llama-index-tools-requests y Browserbase Eve; Eve corrigió su fallo en la versión 0.2.3. La NVD no informa de ninguna explotación.

Fuentes: https://nvd.nist.gov/vuln/detail/CVE-2026-142216, https://nvd.nist.gov/vuln/detail/CVE-2026-142197, https://nvd.nist.gov/vuln/detail/CVE-2026-142233

**Entró en vigor la prohibición de la UE sobre las aplicaciones de desnudos falsos con IA, mientras una auditoría halló que nueve de los diez mayores sitios seguían accesibles.** Seis generaron de forma gratuita una imagen sintética completamente desnuda. Las multas pueden alcanzar los 35 millones de euros o el 7 % de la facturación mundial, pero varios Estados miembros carecen según las informaciones de una autoridad designada.

Fuentes: https://digital-strategy.ec.europa.eu/en/news/eu-ban-ai-nudification-apps-starts-apply, https://www.wired.com/story/deepfake-nude-ban-in-europe-not-working/

**Legisladores estadounidenses afirman que el asesor jurídico general de Nvidia contradijo partes del testimonio de Jensen Huang sobre el desvío de chips a China.** No hay ninguna transcripción pública y las versiones enfrentadas proceden de miembros del comité. Fuente: https://www.ft.com/content/efe15b29-ac21-474b-aa6a-9f64c636a450

**Una denuncia por derechos humanos calcula que OpenAI podría generar más de 127 millones de toneladas de CO2e de aquí a 2030.** La cifra procede del modelo de los denunciantes; OpenAI no ha publicado sus emisiones. Fuente: https://www.wired.com/story/new-human-rights-complaint-targets-openais-emissions/

**AWS AI Factories ejecutará Claude dentro de los propios centros de datos de clientes aprobados.** AWS gestiona la instalación y permite al cliente elegir la nacionalidad y la acreditación de seguridad de los operadores, pero no facilita precios ni especificaciones de hardware. Fuente: https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories

**Laboratorios chinos están enlazando GPU de escritorio de Nvidia para entrenar modelos, según fuentes anónimas.** La información no ofrece datos de escala ni de eficiencia. Fuente: https://www.theinformation.com/articles/nvidias-desktop-chips-become-chinas-fallback-ai-training

**Según informaciones publicadas, Tesla canceló su chip AI4.5 para vehículos tras problemas de ancho de banda de memoria.** Tesla no ha confirmado la decisión ni ha facilitado un calendario de sustitución. Fuente: https://www.theinformation.com/articles/tesla-cancels-ai-chip-vehicles-leaving-gap-hardware-roadmap

**Meta y OpenAI negocian acuerdos de centros de datos medidos en cientos de megavatios.** El alquiler de 375 MW de TPU y la instalación de 300 MW de Jalapeño de los que se ha informado son conversaciones y no contratos firmados. Fuentes: https://www.theinformation.com/briefings/meta-said-near-deal-lease-tpus-google-blackstone-venture, https://www.theinformation.com/articles/openai-talks-put-jalapeno-ai-chips-sb-energy-data-center

**Ayar Labs y MediaTek completaron el envío a fabricación (*tape-out*) de tres motores ópticos en TSMC.** El *tape-out* no equivale a producción en volumen, y no se ha dado fecha de disponibilidad ni cifra de ancho de banda agregado. Fuente: https://www.theregister.com/networks/2026/12/02/ayar-and-mediatek-say-tsmc-is-all-ready-to-start-cranking-out-next-gen-optical-engines/5314080

**HPE permitirá que determinados servidores Gen12 y Gen13 reutilicen memoria DDR4 mediante una tarjeta CXL en julio de 2027.** No ha publicado capacidad, velocidad ni precios. Fuente: https://www.theregister.com/systems/2026/12/02/hpe-breathes-new-life-into-ddr4-memory-in-servers-built-for-ddr5/5313930

## Negocios en breve

**Según informaciones publicadas, Databricks negocia financiación con una valoración de 232 000 millones de dólares, sin incluir el nuevo capital.** Fuente: https://www.bloomberg.com/news/articles/2026-12-02/databricks-in-talks-for-232-billion-value-with-new-funding

**Según informaciones publicadas, OpenAI mantuvo conversaciones de adquisición con el mercado de agentes Cowboy Labs.** Fuente: https://www.theinformation.com/briefings/exclusive-openai-held-talks-buy-ai-agent-startup-cowboy-labs

**La empresa de cámaras lectoras de matrículas Flock recortará el 28 % de su plantilla tras prohibiciones locales y disputas sobre su aplicación.** Fuente: https://www.404media.co/flock-to-layoff-more-than-a-quarter-of-staff-after-the-companys-most-challenging-year-yet/

**Vecinos han demandado a Amazon, Meta y xAI por el ruido de los centros de datos.** Fuente: https://www.bloomberg.com/news/articles/2026-12-02/amazon-meta-elon-musk-s-xai-face-lawsuits-over-data-center-noise-issues

## Lo que viene

Gemini 4 Argon sale de AI Studio y de la API el 15 de diciembre, las licencias de exportación de robots de China entran en vigor el 29 de diciembre y GitHub retira las reglas de modelos dirigidas a organizaciones el 12 de enero de 2027.
