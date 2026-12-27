+++
title = "Resumen diario de IA – 14 de diciembre de 2026"
slug = "resumen-diario-de-ia-14-de-diciembre-de-2026"
description = "California exigirá a los empleadores identificar los empleos perdidos por la automatización. GitHub corrigió sus recuentos de uso de Copilot y DeepMind probó dos formas de aliviar las sobrecargas en la red eléctrica."
tags = ["business", "tools", "research", "agents"]
date = 2026-12-14T04:04:30+01:00
draft = false
+++

## Lo más destacado

**California exigirá a los empleadores identificar los empleos perdidos por la automatización.**

A partir del 1 de enero de 2027, cualquier empleador sujeto a la norma que atribuya un despido colectivo, una reubicación o un cierre total o sustancialmente a la automatización deberá identificarlo como desplazamiento tecnológico en su aviso WARN de California. Según el despacho de derecho laboral Littler, el aviso debe indicar cuántos empleos desplazó la tecnología, dónde trabajaban las personas afectadas, qué funciones desempeñaban y qué tipo de sistema las sustituyó.

La distinción importa para los trabajadores cuyo departamento cierra por completo, pero cuyos puestos desaparecen por motivos distintos. La ley deja en manos de los empleadores determinar qué constituye una contribución sustancial. El departamento estatal de empleo publicará resúmenes trimestrales. Esos registros mostrarán lo que declararon las empresas, con un nivel de detalle que rara vez ofrece un comunicado de prensa.

Fuentes: https://apcp.assembly.ca.gov/media/1199, https://www.littler.com/news-analysis/asap/california-amends-its-warn-act-again

**GitHub corrigió dos recuentos que los empleadores utilizan para seguir la adopción de Copilot.**

Antes, un desarrollador que usaba Copilot para revisar código podía aparecer en el recuento de usuarios del agente en la nube, incluso sin haber utilizado ese agente por separado. Además, una sola revisión podía lanzar varias sesiones en segundo plano, y cada una se registraba como una revisión distinta. GitHub corrigió ambas métricas a partir de los informes del 10 de diciembre. Por ello, un equipo puede mostrar una caída de actividad en esa fecha aunque sus desarrolladores sigan trabajando exactamente igual que antes.

Los días anteriores conservan las definiciones antiguas. Durante 28 días, los totales acumulados móviles pueden mezclar recuentos producidos con ambos criterios. GitHub afirma que los totales de tokens, las solicitudes, los créditos de IA y la facturación no se ven afectados. Por otra parte, señala que los suscriptores con acceso a GPT-6.3 Astra pagan el precio de tarifa del proveedor bajo facturación por uso. El registro de cambios no especifica ningún precio por token.

Fuentes: https://github.blog/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/, https://github.blog/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/

**DeepMind redujo las sobrecargas en líneas eléctricas en un 31 % en una red simulada.**

Un operador de transporte eléctrico puede redistribuir la energía sin construir una línea nueva. Una opción consiste en cambiar el ajuste de un transformador desfasador; otra, en abrir o cerrar un interruptor. DeepMind creó un modelo distinto para cada decisión y combinó sus predicciones con un solucionador que comprueba cómo fluye la electricidad por la red.

En una simulación con más de 1000 subestaciones y 29 transformadores ajustables, CANOS-PST igualó la reducción de sobrecargas de un optimizador convencional y se ejecutó entre 100 y 1000 veces más rápido. CANOS-Switch redujo las sobrecargas en un 21 %, frente al 10 % de una aproximación rápida y alrededor del 20 % de un solucionador más lento. Se trata de mediciones de DeepMind sobre redes sintéticas. Ninguno de los dos resultados mide el rendimiento en una sala de control real.

Fuentes: https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/, https://arxiv.org/abs/2612.08029

**Un desarrollador creó un mapa jugable de 144 km² de su localidad natal en Polonia.**

Bartosz Kotrys quería mostrar a los visitantes el centro de Kudowa-Zdrój, y sus hijas querían poder caminar hasta la casa de sus abuelos. Durante tres semanas de tiempo libre, utilizó un asistente de voz en un viejo Echo Dot para dirigir a un agente de programación, que construyó y probó un juego para navegador. El mapa se extiende ahora al otro lado de la frontera checa hasta un aeródromo.

Kotrys informa de unos 1000 jugadores en la primera semana. Su exportación de uso registró 7,54 mil millones de tokens en 370 hilos, incluidos 7,41 mil millones de tokens de entrada en caché. Pagó algo menos de 100 dólares por su suscripción y calcula que el trabajo recogido en la exportación costaría 2791 dólares con tarifas de API de contexto corto. Varios reinicios de límites de uso y un error de medición afectaron a la comparación.

Fuente: https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/

**Modal observó que el mayor rendimiento de Rubin aporta una ganancia menor por julio.**

En comparación con Blackwell Ultra, los ingenieros de Modal sitúan el rendimiento en FP4 denso en torno a 2,3 veces más alto y el ancho de banda desde la memoria de alto ancho de banda hasta las unidades de procesamiento en 2,4 veces más alto. El consumo eléctrico en el límite nominal también es aproximadamente 2,1 veces mayor. Los autores calculan una mejora de alrededor del 10 % en operaciones por julio.

El lugar desde el que un *kernel* lee sus datos importa. Modal midió 8,6 TB/s en lecturas locales frente a 3,6 TB/s cuando los datos cruzaban a la otra pastilla de silicio. En un paso de verificación, cambiar la ubicación redujo el tiempo de ejecución en un 4–5 % y el consumo energético en un 2–4 %. Modal vende servicios de inferencia y probó sus propias cargas de trabajo. Sus mayores ganancias correspondieron a *kernels* y tamaños de lote concretos.

Fuente: https://modal.com/blog/reprogramming-rubin

## Nuevos modelos y lanzamientos

**GitHub añadió modelos de decisión a la CLI y el SDK de Copilot.**

Una sola llamada puede plantear hasta 32 preguntas de opción múltiple o de puntuación sobre un material compartido y devolver una probabilidad para cada respuesta. La versión preliminar está disponible de forma programática en todos los planes. GitHub no ofrece ninguna prueba comparativa (*benchmark*), precio ni tamaño del modelo.

Fuente: https://github.blog/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/

**Claude Code 2.1.346 cambia lo que ven los sistemas de automatización cuando falla la construcción de un prompt (instrucción).**

Las ejecuciones en texto y JSON ahora terminan con código de salida 1 ante ese fallo. La versión también protege el programa instalado frente a escrituras dentro de su entorno aislado (*sandbox*) y corrige la finalización prematura de comandos con tiempos límite superiores a diez minutos.

Fuente: https://github.com/anthropics/claude-code/releases

**Nvidia publicó los pesos de EgoHand-v2-EA bajo una licencia de evaluación.**

La ficha identifica un ajuste fino (*fine-tuning*) de Cosmos3-Nano subido el 11 de diciembre. Sus metadatos públicos no indican descripción de la tarea, tamaño ni benchmark.

Fuente: https://huggingface.co/nvidia/EgoHand-v2-EA

## Investigación

**Un artículo tan corto como «an» puede transmitir el plan aparente de un modelo.**

En pruebas de completado de profesiones con Qwen3, reproducir el artículo intermedio replicó el 82–94 % del cambio medido en la probabilidad del primer token del sustantivo. Las intervenciones también detectaron un efecto interno cuando se mantenía fijo el artículo. El resultado atañe a esa tarea lingüística concreta.

Fuente: https://arxiv.org/abs/2612.17960

**Los bucles adicionales ayudaron a los modelos a recuperar hechos, pero rara vez a conectar dos hechos no vistos juntos.**

En 52 827 consultas factuales, los modelos con bucles probados tuvieron dificultades cuando ambos hechos nunca habían aparecido juntos. Un preprint (prepublicación) complementario mantuvo legibles las operaciones pendientes durante el entrenamiento y alcanzó una precisión del 99,92 % a 2048 saltos tras entrenarse con un máximo de dos. Ese resultado provino de tareas sintéticas con reglas controladas.

Fuentes: https://arxiv.org/abs/2612.17704, https://arxiv.org/abs/2612.15632

**Los modelos de visión igualaron la sensibilidad humana en algunos colores planos y se quedaron atrás en objetos 3D.**

Los investigadores aplicaron la misma prueba de discriminación del elemento distinto y los mismos umbrales a personas y a 22 configuraciones de modelos. En general, los modelos más grandes necesitaron diferencias de color menores. Ninguno igualó la sensibilidad humana global en objetos renderizados, y la prueba no permite identificar el mecanismo interno.

Fuente: https://arxiv.org/abs/2612.18387

**Un pequeño cambio de redacción deshizo el entrenamiento sobre lo que un hablante podía saber.**

En cuatro modelos abiertos, la selectividad media cayó por debajo del 30 % cuando la descripción introducía un segundo conjunto de objetos. El entrenamiento con ejemplos emparejados logró un 100 % de selectividad en una configuración de 4B cuando el par era visible, frente a un 30 % de media con una dispersión de 25 puntos cuando los elementos aparecían por separado. Las pruebas abarcaron un único fenómeno lingüístico.

Fuente: https://arxiv.org/abs/2612.14399

**Un modelo pequeño aprendió de intentos fallidos incluso sin una recompensa graduada.**

En problemas difíciles de matemáticas, los investigadores informan de que Qwen3-4B resolvió más tareas en un máximo de 4096 intentos y llegó antes a una primera solución que el modelo congelado en las tareas que ambos lograban resolver. El resumen no ofrece el porcentaje de mejora ni una comparación con métodos de entrenamiento más potentes.

Fuente: https://arxiv.org/abs/2612.15433

**Las versiones cuantizadas pueden diferir del modelo original en pruebas sobre material olvidado.**

En un preprint sobre modelos pequeños y el benchmark TOFU, algunas versiones comprimidas recuperaron el 18–46 % de la caída previa en la probabilidad de respuesta, frente al 0,4 % con cuantización ordinaria. Solo uno de los tres métodos restauró una preferencia clara por las respuestas correctas. Comprobar el modelo empaquetado exige acceso a la versión de precisión completa.

Fuente: https://arxiv.org/abs/2612.13071

**Una sonda predijo fallos en código de optimización antes de su ejecución.**

Los autores informan de un AUROC de 0,85 y transferencia a un problema no visto. La prueba empleó heurísticas de optimización generadas. Fuente: https://arxiv.org/abs/2612.16837

**Investigadores enseñaron a modelos a revisar solo el razonamiento invalidado por una nueva instrucción.**

En conjuntos de datos fuera de dominio, los autores informan de mejoras de 4,1 a 8,6 puntos porcentuales respecto al modelo sin entrenar. La evaluación utilizó un flujo de datos sintéticos. Fuente: https://arxiv.org/abs/2612.17973

**Un optimizador utilizó sus estadísticas de gradiente almacenadas para reducir el olvido.**

Los autores informan de mejoras en varias arquitecturas, incluido GPT-2 preentrenado, sin volver a reproducir ejemplos antiguos. Almacenar el historial consume memoria y el resumen no indica la magnitud del efecto. Fuente: https://arxiv.org/abs/2612.16785

**Investigadores variaron la frecuencia de expresiones como «day to day» durante el preentrenamiento.**

Tanto la variedad de ejemplos como su distribución de frecuencias influyeron en la generalización. El estudio abarca una única construcción del inglés. Fuente: https://arxiv.org/abs/2612.17869

**Una prueba de EEG comparó 15 codificadores preentrenados con réplicas inicializadas al azar.**

Los autores informan de una correlación de 0,95 entre grupos separados de pacientes. Seis de ocho predicciones prerregistradas se mantuvieron tras la corrección por comparaciones múltiples. El índice se probó en modelos de EEG. Fuente: https://arxiv.org/abs/2612.16910

## Economía y trabajo

**Un modelo salarial explica por qué los sueldos por sí solos no muestran si los trabajadores subestiman la IA.**

Joshua Gans y su coautor modelan a trabajadores que eligen ocupaciones con distinta exposición a la automatización. Si las personas discrepan sobre el riesgo, las más optimistas pueden escoger los puestos más expuestos. El documento de trabajo del NBER ofrece una explicación teórica y no aporta nuevos datos salariales ni una estimación del tamaño del efecto.

Fuente: https://www.nber.org/papers/w36094

**Un operador móvil alemán asegura que 25 personas construyeron su servicio con cientos de agentes.**

El fundador de Simsalasim, Lars Hinrichs, dijo a Handelsblatt que su equipo desarrolló software de facturación y atención al cliente para una tarifa prevista de 10 euros al mes con datos ilimitados. Construir esos sistemas también deja el mantenimiento y la responsabilidad en manos del operador. El servicio aún no se había lanzado y el fundador no aportó mediciones de disponibilidad, costes ni fallos.

Fuente: https://www.handelsblatt.com/technik/it-internet/simsalasim-xing-gruender-baut-mobilfunkanbieter-mit-ki-agenten/100273730.html

**Empresas chinas de robótica pagan a bailarines para repetir coreografías y obtener datos de entrenamiento.**

El South China Morning Post describe a intérpretes que repiten secuencias siete, ocho o a veces decenas de veces frente a sensores. Su reportaje contrasta movimientos pulidos de ballet con dificultades para manipular tazas o ropa. El relato accesible no ofrece cifras de remuneración ni tasas de éxito.

Fuente: https://www.scmp.com/tech/tech-trends/article/3377814/how-chinese-firms-breathed-life-dancing-robots-will-they-ever-outperform-humans

## Técnicas de prompting

**Un complemento de programación ayudó al modelo más débil y encareció el coste por incidencia del más potente.**

Ajay Chavda cita la prueba de Randal Olson sobre 42 incidencias. Con el complemento, la tasa de resolución del modelo más potente bajó del 65,5 % al 54,8 %, mientras su coste mediano subió de 0,75 dólares a 2,19 dólares. El modelo más débil mejoró del 27,4 % al 34,5 %. Por separado, Chavda informa de que comprobaciones externas al modelo bloquearon 3787 llamadas a herramientas en su propio sistema. Aún no ha probado sus propias instrucciones en el benchmark de Olson.

Fuentes: https://ajaychavda.com/blog/turn-off-superpowers-frontier-models, https://news.ycombinator.com/item?id=50872677

**Mopan convierte una especificación de arte de píxeles en comprobaciones que un asistente puede aplicar a capturas de pantalla.**

El equipo especifica un único lienzo, escalado por números enteros y una paleta de 32 a 48 colores. Su ciclo de caminata propuesto utiliza de seis a ocho fotogramas. La guía promociona su propia herramienta y no aporta mejoras medidas.

Fuente: https://mopan.ai/blog/how-to-make-real-pixel-art-games-with-ai

## Lo que la gente está construyendo

**Carillon repartió un modelo de 35B entre 16 máquinas con CPU alquiladas.**

Luca Persichini informa de 55–80 tokens por segundo para un usuario y 18,2 para cada uno de ocho usuarios sobre un enlace gigabit emulado. Una sola máquina de 64 núcleos fue más rápida en la comparación con un único usuario. El prototipo funcionó en Linux y todavía no se ha ejecutado en equipos físicos de oficina.

Fuente: https://github.com/lucapersichini/carillon

**Unos cabezales bifurcados (*fork heads*) respondieron cinco preguntas tras leer el contexto una sola vez.**

En 150 preguntas de SQuAD, un Qwen3 0.6B modificado alcanzó un 56,0 % de coincidencia exacta en 1,99 segundos, frente a un 56,7 % en 10,27 segundos con llamadas separadas. Los intervalos de precisión de los autores abarcan unos ocho puntos en ambos sentidos. Probaron respuestas cortas independientes en un solo equipo portátil.

Fuente: https://rev0.codes/research/subagents-are-inefficient

**Una optimización de Vulkan funcionó en una Radeon y no aceleró otra.**

El responsable de vk-evolve informa de una atención un 18–19 % más rápida con un prompt de 8192 tokens en una RX 6800 XT. Pruebas independientes en una RX 9070 no hallaron ninguna ganancia reproducible de extremo a extremo con cinco parches que superaron las comprobaciones de corrección. RDNA 3 sigue sin probarse.

Fuente: https://accursedgalaxy.github.io/vk-evolve/

**OXIL aceleró los prompts largos en un Apple M1 Max.**

El autor informa de 717 tokens por segundo para un prompt frío de 16K tokens, frente a 376 en oMLX. La decodificación sostenida se ralentizó a medida que el equipo se calentaba. La primera versión solo admite la arquitectura Qwen4-35B-A3B en formato MLX.

Fuente: https://github.com/zach0028/oxil

**KennelBench sigue a un agente de programación a lo largo de 18 revisiones de una API para guarderías caninas.**

Las pruebas ocultas incluyen recuperación tras una detención forzada y una carga de 50 solicitudes por segundo. El proyecto enumera 29 ejecuciones completadas. Tres ejecuciones por lenguaje dejan una incertidumbre considerable, y los costes citados para combinaciones no probadas son estimaciones.

Fuente: https://www.kennelbench.pet/

**Una GeForce 2 MX de 26 años ejecutó un pequeño modelo de lenguaje.**

Mike Ayles informa de 8,4–8,6 tokens por segundo con su modelo de 27,8 millones de parámetros y 27 respuestas correctas en 30 preguntas fijas. La demostración necesita hardware adicional y el equipo público solo está disponible cuando permanece encendido.

Fuente: https://www.mikeayles.com/geforce2llm/

**Pirate Face distribuye archivos de modelos mediante BitTorrent.**

El proyecto afirma que su cliente verifica los archivos con los hashes de Hugging Face y puede localizar copias compartidas tras desaparecer una ficha. La disponibilidad continua depende de las semillas (*seeders*). Fuente: https://github.com/pirateface/pirateface_cli

**Turbo.cpp carga un modelo cuantizado de 3B en 140 milisegundos en la prueba de su desarrollador.**

El motor x86-64 preliminar igualó la salida voraz (*greedy*) durante los primeros 20 tokens aproximadamente. Su README no ofrece comparación de velocidad de generación con llama.cpp. Fuente: https://github.com/rithvik-708/turbo.cpp

## Para leer

**Eugene Yan muestra cómo una misma evaluación puede arrojar puntuaciones distintas.**

En 23 ejecuciones de una misma configuración de LiveMCPBench, los resultados oscilaron entre el 57,9 % y el 76,8 %. Yan, que trabaja en Anthropic, se apoya en mediciones de otros equipos para defender la auditoría de evaluadores y el seguimiento de la revisión humana y el retrabajo.

Fuente: https://eugeneyan.com/speaking/neurips-2026

**Joan Cabezas modela qué exigiría otro salto en los ingresos de la IA.**

Sus escenarios sitúan los ingresos anualizados de diciembre de 2027 cerca de 500 mil millones de dólares sin otro repunte y en 1 billón de dólares con uno más fuerte. Esto último requiere aproximadamente 5,7 veces más capacidad de cómputo o más ingresos por unidad. El ajuste especulativo se apoya en dos repuntes observados, ambos impulsados por un solo laboratorio, y en ingresos parcialmente estimados.

Fuente: https://epochai.substack.com/p/what-happens-if-ai-revenue-growth

**Simon Willison montó un video de 30 segundos con Astra y seis imágenes generadas.**

El código produjo sonido y animación sin un modelo de video. En una prueba aparte con Blender, la cara de un loro se desincronizó de su cuerpo. Los experimentos reflejan la suscripción de 200 dólares de una sola persona y no ofrecen una comparación controlada.

Fuente: https://simonwillison.net/2026/Dec/13/astra-is-a-beast/

**Apify afirma que pagó más de 2 millones de dólares a desarrolladores de herramientas en octubre.**

En Latent Space, el director ejecutivo Jan Curn situó los pagos en alrededor de cuatro veces el nivel del año anterior. Se trata de una cifra no auditada facilitada por el operador del mercado.

Fuente: https://latent.space/p/apify/

**Shot-scraper ahora puede grabar una sesión de navegador a partir de una lista de acciones.**

El comando de Simon Willison acepta YAML que puede escribir un agente. El lanzamiento no aporta mediciones sobre cuánto tiempo ahorra una grabación a un revisor. Fuente: https://simonwillison.net/2026/Dec/13/shot-scraper-video/

## Hacker News

**Un debate sobre el volumen de texto generado por IA gira en torno a qué palabras se cuentan.**

SID Research estima que para diciembre los modelos habrán generado alrededor de 1,7 veces el acervo de todo el texto digital humano. La estimación extrapola a partir de 2024 y cuenta la producción generada aunque nadie la lea ni la guarde. Lectores de Hacker News cuestionaron si esos volúmenes son comparables. Fuentes: https://news.ycombinator.com/item?id=50879862, https://www.sid.ai/research/llm-output-vs-human-text

**Armin Ronacher se pregunta quién leerá los lenguajes que los agentes diseñen unos para otros.**

Sostiene que Rust ofrece a un agente retroalimentación útil antes de la ejecución, mientras que sus tiempos de compilación y uso de disco lastran el trabajo concurrente. El texto es un argumento de ingeniería; su relato sobre la migración de otra empresa es de segunda mano. Fuentes: https://news.ycombinator.com/item?id=50878383, https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody/

**Un modelo musical de pesos abiertos suscitó peticiones de herramientas que los músicos puedan dirigir.**

En el debate de Hacker News sobre Ace Music V1 Flash, algunos participantes prefirieron la conversión de audio a MIDI e instrumentos controlables a la generación de canciones completas. La conversación no aporta mediciones comparativas. Fuentes: https://news.ycombinator.com/item?id=50874344, https://github.com/ACE-Music/ACE-Music-V1-Flash

**Los modelos de observabilidad de Grafana despertaron preguntas sobre qué pueden ver quienes investigan incidentes.**

Un lector cuestionó la posición de los modelos en la propia tabla de clasificación de Grafana. Otro señaló el código y el historial de incidencias necesarios para investigar fallos. Son objeciones de comentaristas al lanzamiento del proveedor. Fuentes: https://news.ycombinator.com/item?id=50843120, https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/

## YouTube

**Baseten muestra cómo mantener un cliente de programación y cambiar el proveedor de inferencia.**

En AI Engineer, Francisco Javier Arceo sigue una solicitud a través de un cliente y un servidor vLLM que gestiona herramientas y el estado de la conversación. La charla incluye una demostración con Codex. Fuente: https://www.youtube.com/watch?v=8qaJcrhTraA

**Ivan Leo describe cómo trasladar la preparación repetida de contexto a herramientas reutilizables.**

En su charla en AI Engineer, el ingeniero de Google DeepMind muestra su flujo de trabajo en Antigravity y reserva la definición de objetivos y la verificación para las personas. Fuente: https://www.youtube.com/watch?v=GURwzKssTnk

**Ingenieros de Databricks muestran una revisión de código que puede desembocar en una corrección probada.**

En AI Engineer, Elise Gonzales y Bradford Chang presentan Omnigent con GitHub Actions, políticas de revisión configurables y aprobación humana. Fuente: https://www.youtube.com/watch?v=TqWEJhxcWzk

**El responsable de Microsoft AI pide legislación en Estados Unidos el próximo año.**

En Bloomberg Tech, Mustafa Suleyman expresa preocupación por el engaño y describe una estrategia de modelos especializados más baratos. Se trata de las opiniones y planes de un actor del mercado. Fuente: https://www.youtube.com/watch?v=JQBUv2zvEIU

**Bloomberg informa de que Goldman Sachs estudia recortar la contratación de personal júnior.**

El segmento de Bloomberg Tech sitúa la reducción contemplada en al menos un 10 % y no aporta la plantilla de referencia. Goldman no ha anunciado esa política. Fuente: https://www.youtube.com/watch?v=rPQfWxO8dNY

**Bloomberg informa de una subida anual del 22 % en el alquiler mediano de San Francisco.**

Sarah Holder atribuye parte del aumento a la riqueza generada por la IA en Bloomberg This Weekend. El segmento ofrece la interpretación de una periodista sobre la causa. Fuente: https://www.youtube.com/watch?v=jbcH7crKutI

**The Cognitive Revolution analiza agentes que operan con capital real.**

El episodio comenta un experimento de Andon Labs en el que modelos autónomos no lograron obtener beneficios. Una predicción más amplia sobre la captura de valor económico por la IA corresponde a los analistas cuyo argumento debaten los presentadores. Fuente: https://www.youtube.com/watch?v=11fgc9bbytM

**Yanis Varoufakis aboga por cambiar los derechos de propiedad sobre máquinas y datos.**

Su charla en el Institute of Art and Ideas presenta un argumento político sobre algoritmos de recomendación y publicidad. Fuente: https://www.youtube.com/watch?v=tjHAQEyXVF4

**Aktuality.sk pregunta qué decisiones empresariales deberían delegar los directivos eslovacos.**

El segmento en eslovaco de Živé distingue entre procesar una factura y asesorar a la dirección. Su descripción no aporta cifras de adopción. Fuente: https://www.youtube.com/watch?v=ViFwfEhuyJw

**Jack Clark presenta la charla que Anthropic ofrece a los nuevos empleados.**

El episodio de Inside Anthropic de la empresa ofrece el relato de un cofundador sobre la organización. La descripción pública aporta pocos detalles sobre la charla. Fuente: https://www.youtube.com/watch?v=RgXOg5SzkWM

## En breve

**AIR Research Lab informa de que una campaña alcanzó más de 400 repositorios.**

El proveedor de seguridad contabilizó unas 50 cuentas afectadas hasta el 10 de diciembre y señala que el registro público de búsquedas está incompleto. No pudo establecer qué información llegó al operador. Los hallazgos corresponden a ese momento. Fuente: https://www.air.security/blog-posts/ai-hulud
