+++
title = "Resumen diario de IA – 11 de diciembre de 2026"
slug = "resumen-diario-de-ia-11-de-diciembre-de-2026"
description = "Adobe prevé un estancamiento de sus suscripciones creativas tras un año de crecimiento. Google lanza dos modelos de transcripción y Ai2 presenta un adelanto del próximo Olmo."
tags = ["business", "models", "agents", "research"]
date = 2026-12-11T04:05:55+01:00
draft = false
+++

## Lo más destacado

**Adobe prevé que el crecimiento de las suscripciones creativas se estanque.**

Las suscripciones a los productos de Creativity de Adobe, que incluyen Photoshop y Premiere Pro, generaron 11 890 millones de dólares en el ejercicio fiscal 2026, un aumento del 9 %. En la conferencia de resultados del jueves, la dirección afirmó que esperaba aproximadamente los mismos ingresos en el ejercicio fiscal 2027. El último trimestre aún mostró un crecimiento del 6 %.

La empresa alcanza ya los 140 millones de usuarios mensuales en sus ofertas gratuitas, un incremento del 70 %. Cuántos pagarán por pasar a una versión superior sigue siendo una incógnita. Adobe señaló que los ingresos procedentes de productos impulsados por IA se habían más que triplicado hasta superar los 450 millones de dólares. Ejecutar esas funciones también cuesta dinero. La dirección prevé que los mayores costes de nube e inferencia resten alrededor de un punto porcentual al margen bruto.

Fuentes: https://www.sec.gov/Archives/edgar/data/0000796343/000079634326000177/adbeex991q426.htm, https://www.fool.com/earnings/call-transcripts/2026/12/10/adobe-adbe-q4-2026-earnings-call-transcript/

**Los entrevistados por Anthropic vieron más beneficios económicos para sí mismos que para los demás.**

Anthropic entrevistó a 490 074 personas en octubre. Entre quienes describieron el efecto de la IA en su propia situación económica, el 76 % afirmó que les había ayudado. Cuando los participantes hablaron de otra persona, más de cuatro de cada cinco anécdotas describieron una pérdida.

Esos porcentajes miden cosas distintas. Una misma persona puede hablar de varios conocidos, y un revés llamativo puede ser más fácil de recordar que una jornada laboral sin incidentes. Las personas de los sectores de artes, diseño y medios tuvieron el doble de probabilidades que el resto de señalar un perjuicio personal. La participación fue voluntaria. Las cifras publicadas no permiten establecer cuántos trabajadores de la población general ganaron o perdieron ingresos.

Fuente: https://institute.anthropic.com/your-thoughts-on-ai

**Google lanza modelos de transcripción distintos para llamadas y grabaciones.**

Gemini Transcribe Live 1 procesa el habla a medida que llega en 88 idiomas. Google lo ajustó para el audio de 8 kHz habitual en las líneas telefónicas. El otro modelo, Gemini Transcribe 1, acepta grabaciones de hasta ocho horas de duración en 93 idiomas y devuelve una marca de tiempo para cada palabra.

Ambos modelos admiten hasta 1000 términos, de modo que un equipo de atención al cliente puede suministrar los nombres de productos que probablemente mencionarán quienes llamen. Google cita tasas de error de palabras del 2,6 % en transmisión en directo y del 2,2 % en audio grabado en Artificial Analysis. Las dos pruebas abarcan condiciones diferentes. El anuncio no especifica precios ni límites de uso.

Fuente: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/

**Ai2 entrenó su próximo Olmo con 14 billones de tokens en 17,8 días.**

El Allen Institute for AI empleó 3072 chips Google Cloud TPU v4 para preentrenar un modelo de 72 600 millones de parámetros. Por cada token, activa 4100 millones de ellos. Solo una de cada ocho capas atiende a toda la secuencia mediante atención completa convencional.

Ai2 asegura que las puntuaciones preliminares igualan o superan a Olmo 3 32B con aproximadamente un 70 % menos de cómputo de entrenamiento. Ofreció pocos detalles de pruebas comparativas (*benchmarks*), y el posentrenamiento acababa de comenzar. Los investigadores que trabajen en proyectos no comerciales pueden solicitar puntos de control iniciales. Ai2 planea publicar los pesos, el código y los datos de entrenamiento a principios de 2027, momento en que otros equipos podrán examinar la comparación.

Fuentes: https://allenai.org/blog/google-cloud-neurips, https://huggingface.co/blog/allenai/google-cloud-neurips

**DiffCI envió el 58 % de los cambios de vuelta al conjunto completo de pruebas.**

Un agente de programación puede ejecutar una prueba para la función que editó y pasar por alto un fallo en un paquete que la invoca. DiffCI Core lee el cambio, el grafo de dependencias y la configuración de integración continua para sugerir qué pruebas ejecutar antes de subir el código. También puede recomendar ejecutarlo todo.

En la reproducción realizada por sus desarrolladores, las ejecuciones más acotadas seleccionaron el 2,2 % de los archivos de prueba y redujeron el tiempo de pruebas en un 93 %. Ninguno de los cambios de ese subconjunto contenía una prueba fallida, por lo que los tiempos no permiten establecer con qué fiabilidad la selección detecta regresiones. En una comprobación aparte sobre el propio proyecto de los desarrolladores, una de 142 decisiones de omitir pruebas pasó por alto un fallo. La herramienta de código abierto ofrece recomendaciones y deja la decisión final en manos del proyecto.

Fuente: https://github.com/DiffCI/core

**Epoch calcula que cada gigabyte de caché almacena 2,3 veces más tokens cada año.**

Jason Li examinó los archivos de configuración de 79 modelos de pesos abiertos publicados desde julio de 2023. Calculó cuánta memoria necesita cada capa para conservar información sobre tokens anteriores. La mejora anual en tokens por gigabyte se situó entre 1,9 y 2,7 veces en el intervalo *bootstrap* del 90 % de Epoch.

El cálculo supone una caché de ocho bits. Un servidor también necesita memoria para los pesos del modelo y los cálculos temporales, y los modelos difieren en su número de capas. Un comprador no puede multiplicar por 2,3 cada año el contexto utilizable de una máquina concreta. La estimación describe un componente del coste de mantener disponible una conversación larga.

Fuente: https://epoch.ai/data-insights/context-cache-efficiency-open-models

## Nuevos modelos y lanzamientos

**Zyphra prueba un modelo que redacta y verifica código en una sola pasada.**

ZAYA1.5-8B-Diffusion aceptó 2,2 de siete tokens borrador por pasada. En los 478 prompts de Zyphra, la aceleración de decodificación en FP8 reportada cayó de 2,1 veces a 1,4 veces con 128 solicitudes simultáneas. Los pesos bajo licencia Apache 2.0 son públicos y queda pendiente un informe completo.

Fuentes: https://www.zyphra.com/our-work/zaya1.5-8b-diffusion, https://news.ycombinator.com/item?id=50843159

**Qwen publica pesos para generar gráficos vectoriales.**

Qwen-SVG se centra en dibujos descritos en código SVG. Usuarios de Hacker News compararon sus resultados con los de modelos Qwen de propósito general a partir de ejemplos individuales, sin una comparación controlada.

Fuentes: https://news.ycombinator.com/item?id=50837516, https://github.com/QwenLM/Qwen-SVG

**Dos proyectos de voz publican pesos para uso local.**

Los modelos LongCat-AudioDiT2 de Meituan, con licencia MIT, generan voz en chino e inglés a 24 kHz. TranscribePsy2, de QVAC y bajo licencia Apache, reconoce 25 idiomas europeos con 627 millones de parámetros u ocho con 254 millones.

Fuentes: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B, https://huggingface.co/blog/qvac/transcribepsy2

**NVIDIA enumera 72 conjuntos de datos detrás de siete modelos Nemotron.**

El catálogo abarca el preentrenamiento y las fases posteriores que moldean las respuestas. NVIDIA atribuye 9,1 billones de tokens de la mezcla de entrenamiento de Ultra a Nemotron-CC, sobre un total aproximado de 20 billones.

Fuente: https://huggingface.co/blog/nvidia/open-data-behind-nemotron-models

**Claude Code reanuda flujos de trabajo interrumpidos y Codex añade búsqueda de complementos.**

Claude Code 2.1.345 puede reiniciar un flujo de trabajo sin repetir tareas de agente ya completadas. Codex 0.177.0 permite a los usuarios en la nube buscar complementos instalados y moverse entre conversaciones y tareas.

Fuentes: https://github.com/anthropics/claude-code/releases, https://github.com/openai/codex/releases

**llama.cpp añade soporte para DSpark.**

La compilación b13145 también modifica cómo DeepSeek41 procesa los prompts. Las notas de lanzamiento describen una optimización sin establecer una aceleración para todos los dispositivos.

Fuente: https://github.com/ggml-org/llama.cpp/releases

## Investigación

**Dos estudios hallan que las pruebas pueden exagerar cuánto olvidó un modelo.**

Un agente recuperó hechos inventados de 10 de 13 puntos de control editados de modelos pequeños. En TOFU, otro equipo descubrió que un modelo fallaba cuando se comprobaban los 20 autores, pero aprobaba en 189 de 190 pares posibles. Ambos experimentos se refieren a conjuntos de datos controlados.

Fuentes: https://arxiv.org/abs/2612.15395, https://arxiv.org/abs/2612.14433

**Un modelo puede codificar una conclusión y aun así elegir una respuesta distinta.**

En ToMA, los modelos inferían a veces correctamente las creencias de otra persona y luego actuaban de forma incoherente. En Corr2Cause, un clasificador alcanzó un 91,2 % de precisión equilibrada a partir del estado interno de Llama mientras el modelo respondía que no en todos los casos. El propio clasificador aprendió a partir de 4000 ejemplos.

Fuentes: https://arxiv.org/abs/2612.14374, https://arxiv.org/abs/2612.13667

**Los modelos de lenguaje se asemejan a las personas con los números y divergen en un juego de palabras.**

Pythia-12B reprodujo patrones de frecuencia numérica procedentes de su corpus de entrenamiento. En As One, las parejas de modelos solían converger en una palabra en dos o tres rondas, frente a unas ocho en el caso de las personas. Ninguno de los dos resultados demuestra un proceso mental compartido.

Fuentes: https://arxiv.org/abs/2612.13889, https://arxiv.org/abs/2612.15785

**Cambiar de idioma modifica lo que un evaluador puede observar.**

Un preprint (prepublicación) halla que razonar en tailandés y telugu requiere menos tokens de lo que predicen los recuentos simples de tokens. Otro informa de que un monitor detectó el 85–89 % de las solicitudes dañinas en inglés y el 45–60 % en kiñaruanda. En 17 modelos, un estudio aparte halló que más cómputo predecía la precisión de forma más fiable que la honestidad.

Fuentes: https://arxiv.org/abs/2612.13913, https://arxiv.org/abs/2612.15628, https://arxiv.org/abs/2612.15899

**Dos equipos de ingeniería informan de mejoras en condiciones de prueba acotadas.**

Hasta 20 agentes construyeron un motor de simulación molecular en 49 horas. Funcionó entre 3,8 y 4,4 veces más rápido que OpenMM en proteínas seleccionadas, después de que dos versiones anteriores hubieran superado pruebas inadecuadas. Por separado, Strata ejecutó un modelo de 188 GB a 30 tokens por segundo en una sola máquina de 128 GB cargando algunos expertos desde el almacenamiento.

Fuentes: https://arxiv.org/abs/2612.15283, https://arxiv.org/abs/2612.15161

**Investigadores prueban qué conservan los agentes tras pasos repetidos.**

Las herramientas que rediseñaron agentes de búsqueda produjeron ganancias desiguales a lo largo de las generaciones. LiTe redujo los pasos internos de razonamiento en un 30 % de media, mientras que CarryKV probó si conservar los estados en caché preservaba quién hizo qué en 120 pares de conversaciones sintéticas.

Fuentes: https://arxiv.org/abs/2612.14010, https://arxiv.org/abs/2612.12902, https://arxiv.org/abs/2612.15230, https://arxiv.org/abs/2612.12575, https://arxiv.org/abs/2612.12618

**Estudios de robótica separan predecir el movimiento de ejecutarlo.**

En un experimento de aprendizaje continuo, los errores de acción se multiplicaron hasta por 35, mientras que un decodificador que leía futuros predichos se deterioró como máximo 2,1 veces. Por separado, EDIT modificó la política de control de un robot durante su funcionamiento para compensar sensores o actuadores degradados.

Fuentes: https://arxiv.org/abs/2612.13298, https://arxiv.org/abs/2612.14417, https://arxiv.org/abs/2612.13645

**Una segunda pasada por 22 capas igualó una ampliación mayor.**

En un modelo de 700 mil millones de parámetros, repetir el bucle añadió un 0,74 % más de parámetros. En tres benchmarks de agentes igualó un diseño que añadía un 38 %. La comparación abarca esas tareas y no demuestra costes de ejecución equivalentes.

Fuente: https://arxiv.org/abs/2612.13385

**Agentes de análisis señalaron patrones en 18 de 28 conjuntos de datos que no contenían ninguno.**

Un prompt de estadística y un registro continuo de hipótesis eliminaron por separado los falsos descubrimientos en 28 ensayos. El registro recuperó el 55,6 % de las señales introducidas, frente al 13,9 % del prompt. Los investigadores utilizaron bases de datos sintéticas en todo el experimento.

Fuente: https://arxiv.org/abs/2612.15333

**Tres estudios examinan qué miden las puntuaciones de los benchmarks.**

Nueve modelos de visión prefirieron representaciones occidentales en el 85 % de las comparaciones incluso con perspectiva equivalente. Una revisión de 5152 tareas de interfaz halló poca necesidad de recordar píxeles. En AfroBench, combinar varias señales de confianza redujo el error de predicción en la escala de Brier en un 60,3–92,2 % frente a la autoevaluación por sí sola.

Fuentes: https://arxiv.org/abs/2612.15029, https://arxiv.org/abs/2612.16433, https://arxiv.org/abs/2612.12449

**OpenAI prueba la reconstrucción de estructuras moleculares.**

En tres muestras estándar, GPT-6.2 Astra se situó a menos de 0,1 angstroms de las resoluciones depositadas, según OpenAI. La empresa desarrolló el benchmark de 100 tareas junto con Ligo Biosciences y probó su propio modelo.

Fuente: https://openai.com/index/reconstructing-molecular-structures-with-ai/

## Economía y trabajo

**Economistas de Anthropic modelan cómo la IA podría acelerar la investigación.**

Los autores estiman que la IA ya podría estar duplicando el ritmo de avance de las capacidades dentro de Anthropic. Sus proyecciones hasta 2028 dependen de la rapidez con que se automaticen las tareas de investigación y de cuánto frene el progreso el trabajo restante.

Fuente: https://www.anthropic.com/research/acceleration-in-ai-capabilities

**Spotify recorta unos 400 empleos mientras suben sus ingresos.**

Fortune informa de que los recortes afectan al 5 % de la plantilla, y otros 250 puestos podrían verse afectados en 2027. Los ingresos trimestrales aumentaron un 16 % hasta los 4970 millones de euros. El memorando de los directivos no estableció un vínculo explícito entre los despidos y la IA.

Fuente: https://fortune.com/2026/12/10/spotify-is-laying-off-5-of-its-staff-and-another-250-jobs-could-go-in-2027-as-its-co-ceos-confront-the-industrys-biggest-shift-since-piracy/

**Nscale deja en suspenso un proyecto en Virginia Occidental.**

Las informaciones atribuyen la pausa en el centro de datos previsto para Anthropic a dificultades de financiación. TechCrunch señala que la construcción podría permanecer suspendida hasta 2027 y que el consejo estudia una venta. La venta sigue sin decidirse.

Fuentes: https://hnonline.sk/finweb/zahranicna-ekonomika/96317953-britska-firma-nscale-pozastavuje-vystavbu-datoveho-centra-pre-anthropic-dovodom-su-problemy-s-financovanim, https://techcrunch.com/2026/12/10/nscales-anthropic-data-center-on-hold-as-nvidias-austerity-bites/

**Broadcom registra 22 300 millones de dólares en ingresos trimestrales por chips de IA.**

Las ventas crecieron un 245 % respecto al año anterior, según la empresa. Su previsión de 125 mil millones de dólares para el próximo ejercicio fiscal cubre productos de IA y depende de pedidos futuros.

Fuente: https://www.theregister.com/systems/2026/12/10/broadcom-thinks-ai-labs-cant-afford-to-run-gpus-because-custom-chips-are-more-efficient/5315779

**NVIDIA revela debilidades en sus controles financieros.**

El documento presentado por la empresa el 9 de diciembre también describe una citación de un gran jurado relacionada con Megaspeed. Una solicitud de registros acredita una investigación y deja abierto su desenlace.

Fuente: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm

## Lo que la gente está construyendo

**Dos herramientas de memoria adoptan enfoques distintos para sesiones antiguas.**

Cocomem busca en registros sin procesar de cinco herramientas de programación mediante SQLite. Hindsight 1.3.2 extrae hechos y combina búsquedas semánticas, por palabras clave, en grafo y temporales, además de añadir soporte para Pydantic AI 2.x.

Fuentes: https://github.com/cocoindex-io/cocomem, https://github.com/hindsightai/hindsight

**RuleCheck pone a prueba instrucciones mientras context-mode limita la salida de herramientas.**

RuleCheck compara ejecuciones de Claude Code con y sin reglas de proyecto. Context-mode guarda los resultados completos en un índice de búsqueda local para que un agente pueda recuperar fragmentos más pequeños.

Fuentes: https://github.com/moelsaka01/rulecheck, https://github.com/mksglu/context-mode

**Asistentes de escritorio añaden opciones de modelos locales.**

Locally Uncensored 3.1.6 incorpora Qwen4-35B-A3B a su aplicación de escritorio. KrewBot, en macOS, guarda la memoria en Markdown y puede redactar correos electrónicos en varios proveedores.

Fuentes: https://github.com/PurpleDoubleD/locally-uncensored, https://github.com/krewbot-organization/LocalMuse

**Archify dibuja sistemas y a2a-gateway conecta agentes.**

Archify 3.3.5 valida datos estructurados antes de generar un diagrama HTML independiente. La pasarela en Rust gestiona el descubrimiento y límites de uso separados para clientes de Agent2Agent 1.0.

Fuentes: https://github.com/tt-a1i/archify, https://github.com/csa7mdm/a2a-gateway

**Dos proyectos en Rust llevan agentes a editores y terminales.**

GoshCoder puede delegar tareas en otros agentes de programación instalados. Romacs 0.1.0 mantiene los búferes del editor en Rust y traslada el trabajo exigente de Lisp a procesos independientes.

Fuentes: https://github.com/goshitsarch-eng/GoshCoder, https://thanosapollo.org/posts/romacs-intro/

**Dotdot da un nuevo uso a un viejo Echo Dot.** Una unidad de segunda generación puede funcionar como terminal de voz conectado a un equipo Linux que ejecute un sistema de voz local o el modo de voz de ChatGPT. Fuente: https://github.com/buddyh/dotdot

## Para leer

**Un desarrollador encontró instrucciones para agentes ocultas en páginas de incidencias de GitLab.**

Mubelotix rastreó el texto hasta GitLab 19.2 y lo halló en varios sitios alojados de forma independiente. GitLab reconoció que la redacción con la que promocionaba su herramienta de línea de comandos era demasiado insistente y propuso una revisión.

Fuentes: https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/, https://news.ycombinator.com/item?id=50843712

**Dos benchmarks de Rubin miden distintos tipos de velocidad.**

Meta y NVIDIA informan de que las mejoras de software duplicaron el rendimiento de entrenamiento en la plataforma anterior antes de que el nuevo hardware volviera a duplicarlo. Una prueba aparte de vLLM informa de hasta 8,08 veces más rendimiento por GPU al servir un modelo de 2,78 billones de parámetros en trazas de agentes.

Fuentes: https://pytorch.org/blog/meta-and-nvidia-accelerate-a-muse-spark-open-pretraining-workload-4x-on-vera-rubin-nvl72-with-torchtitan/, https://vllm.ai/blog/2026-12-10-kimi-k31-pro-vera-rubin

**Investigadores publican las ejecuciones individuales detrás de las puntuaciones de seguridad.**

Hugging Face y EvalEval publicaron 16 de 19 benchmarks de un estudio de la UE. Un experimento automatizado elevó el índice F1 de detección de 0,6 a 63,2, con mejoras menores en tareas desconocidas. Por separado, Latent Space probó tres modelos en 1135 llamadas a herramientas.

Fuentes: https://huggingface.co/blog/evaleval-eu-ai-office, https://www.lesswrong.com/posts/StkNQJqrpQjzswHE2/automated-monitor-researcher-1, https://latent.space/p/decision-models-security/

**Un ensayo se pregunta qué dejan fuera los experimentos sintéticos.** Los autores comparan unas 13 propiedades de los datos naturales, incluidas la localidad y la composición, con los patrones que conservan los ejemplos artificiales. Fuente: https://www.lesswrong.com/posts/BXLhEvq9cnQQLCN3M/interpretability-needs-a-model-of-natural-data-structure

**Eugene Spafford vincula fallos recién descubiertos a antiguas decisiones de software.**

El profesor de Purdue sostiene que las revisiones asistidas por IA sacan a la luz décadas de reparaciones aplazadas. Los lectores debaten cómo pueden los responsables de mantenimiento absorber el aumento de informes.

Fuentes: https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf, https://news.ycombinator.com/item?id=50842801

**Un desarrollador de iOS se pregunta qué necesita un agente de una aplicación.** Sam Henri Gold parte de su trabajo con App Intents en The New York Times en 2024 para examinar qué exigiría a los desarrolladores un rediseño propuesto. Fuente: https://samhenri.gold/blog/20261209-rebuild-what-exactly/

**Cloudflare publica su proceso de revisión de código.** Los scripts dividen y vuelven a ensamblar el trabajo. Revisores con acceso de solo lectura inspeccionan cada unidad dos veces antes de que una pasada independiente rastree los problemas entre archivos. Fuentes: https://blog.cloudflare.com/new-security-audit-skill/, https://github.com/cloudflare/security-audit-skill

## Hacker News

**Los desarrolladores discrepan sobre cómo medir la productividad.**

Una consultora afirma multiplicar por más de diez su producción anterior. Un segundo debate plantea si las pruebas automatizadas pueden sustituir partes de la revisión de solicitudes de incorporación (*pull requests*). Los ejemplos proceden de equipos concretos.

Fuentes: https://news.ycombinator.com/item?id=50835699, https://news.ycombinator.com/item?id=50780860

**Los lectores examinan el proyecto de ley estadounidense SAFE AI Act.** La propuesta de la Cámara de Representantes exigiría aviso y pruebas antes del despliegue y crearía nuevas responsabilidades legales para los desarrolladores. El debate trata sobre legislación propuesta. Fuentes: https://news.ycombinator.com/item?id=50833479, https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf

**Un ingeniero de Google explica su dimisión.** Tras 14 años en Google, Jeff Klingner cita preocupaciones sobre los usos militares de la IA y los sistemas que se mejoran a sí mismos. Su relato expone sus motivos para marcharse. Fuentes: https://news.ycombinator.com/item?id=50839045, https://whyileftgoogle.ai/

**Open Executive ofrece alojamiento por 100 dólares al mes.** Los lectores cuestionan qué decisiones de gestión debería delegar una empresa en un agente. El proyecto también ofrece su código. Fuentes: https://news.ycombinator.com/item?id=50780803, https://openexecutive.ai

## YouTube

**AI Engineer celebra dos sesiones sobre revisión de código.**

Philipp Schmid, de Google DeepMind, construye un revisor de *pull requests* con credenciales separadas. Andrew Finch, de Sonar, analiza las comprobaciones posteriores al despliegue. Las descripciones de las sesiones no ofrecen tasas comparativas de defectos.

Fuentes: https://www.youtube.com/watch?v=8y9S9nh60zQ, https://www.youtube.com/watch?v=c3Zw3I_aowU

**Dos fundadores debaten cómo los agentes transforman el trabajo de software.**

En Latent Space, Fabian Hedin, de Lovable, explica cómo su equipo elige entre intentos paralelos. En No Priors, Scott Wu, de Cognition, expone sus perspectivas para los empleos de ingeniería. Ambos hablan de su propio sector.

Fuentes: https://www.youtube.com/watch?v=BSh9_j5MtOA, https://www.youtube.com/watch?v=NDv2pe5dN9w

**Stanford combina técnicas de aprendizaje con cuestiones de derechos de autor.**

En dos clases de CS193T, Cynthia Bailey examina cómo los estudiantes pueden usar la IA para practicar habilidades difíciles y cómo se aplica la ley estadounidense de derechos de autor al material de entrenamiento.

Fuentes: https://www.youtube.com/watch?v=RMt6D0oxBDg, https://www.youtube.com/watch?v=QCv-HMzsJ9U

**Investigadores de Oxford informan de más errores en chatbots amigables.** Un vídeo del Oxford Internet Institute describe 400 000 respuestas y hasta un 30 % más de errores. La breve descripción ofrece demasiado poco detalle para verificar el máximo de forma independiente. Fuente: https://www.youtube.com/watch?v=4LXsmDZpUjQ

**Un vídeo alemán analiza el paso a nuevos estándares de cifrado.** En c’t 3003, Malte Kirchner examina un llamamiento conjunto para acelerar la transición. La descripción deja sin resolver una afirmación sobre RSA. Fuente: https://www.youtube.com/watch?v=eOL8i1YAMoM

## En breve

**Anthropic revisa su evaluación de riesgos mientras investigadores británicos publican un borrador de directrices.**

Anthropic califica ahora de incierto el riesgo derivado de la investigación automatizada en IA y de bajo el riesgo de desalineación catastrófica. Atribuye el cambio al aumento de las capacidades. El UK AI Security Institute publicó tres propuestas para debate.

Fuentes: https://www.anthropic.com/news/risk-report-updates, https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices

**TensorFlow pasa a fase de mantenimiento con la versión 2.22.** The Register informa de que Google planea correcciones críticas y actualizaciones de dependencias, sin fecha anunciada para el fin del soporte. Fuente: https://www.theregister.com/ai-and-ml/2026/12/10/pour-one-out-for-tensorflow-as-google-stops-working-on-its-groundbreaking-ml-library/5315937

**Las propuestas de centros de datos afrontan decisiones locales de urbanismo y red eléctrica.**

Tom’s Hardware informa de una votación urbanística de 7–2 a favor de una instalación propuesta de 6 GW en Arizona. Data Center Dynamics señala 75,8 GW en la cola de conexión británica y 1,7 GW en construcción. Esas cifras proceden de resúmenes de titulares y corresponden a fases distintas.

Fuentes: https://www.tomshardware.com/tech-industry/data-centers/spacex-wins-vote-for-controversial-usd50-billion-6-gigawatt-colossus-3-ai-data-center-in-arizona-despite-huge-public-opposition-residents-boo-approval-after-nearly-10-hour-hearing-which-saw-concerns-raised-over-water-power-and-wildlife, https://www.datacenterdynamics.com/en/news/ofgem-uk-data-center-queue-totals-758gw-with-only-17gw-under-construction/

## Lo que viene

Ai2 planea publicar los pesos, los datos y el código del próximo Olmo a principios de 2027.
