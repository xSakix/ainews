+++
title = "Resumen diario de IA – 31 de diciembre de 2026"
slug = "resumen-diario-de-ia-31-de-diciembre-de-2026"
description = "Solo uno de 24 estudios sobre la pérdida de habilidades por la IA registró la discapacidad. Vencen los precios promocionales de Flash de Google y Ant lanzó un modelo que verifica sus propios tokens borrador."
tags = ["research", "business", "models", "projects"]
date = 2026-12-31T04:01:54+01:00
draft = false
+++

## Lo más destacado

**Solo uno de 24 estudios sobre la pérdida de habilidades por la IA registró la discapacidad.**

Travis Gilly se preguntó quién queda representado cuando los investigadores dan a las personas una herramienta de IA, se la retiran y miden qué pueden hacer por sí solas. Entre los 24 estudios que auditó, 18 registraron la edad y 17 el género. Solo uno informó sobre la discapacidad e identificó a tres participantes con discapacidad.

Una prueba sin ayuda puede revelar que alguien dejó que el asistente hiciera el trabajo que debía aprender. Pero piénsese en un estudiante que comprende un argumento y necesita ayuda para organizarlo en la página. Retirar el apoyo a la escritura puede sacar a la luz la barrera original sin indicar al docente si el estudiante aprendió el argumento. Gilly sostiene que las escuelas deben distinguir estos casos antes de aplicar resultados grupales a adaptaciones individuales.

La prepublicación (*preprint*) de un solo autor audita la información que se registra. No puede determinar cuántas personas con discapacidad participaron sin ser identificadas, ni documenta ningún caso de un estudiante que haya perdido una adaptación a raíz de esta investigación.

Fuente: https://arxiv.org/abs/2612.45664

**Los precios promocionales de Flash de Google vencen el 31 de diciembre.**

Para Gemini 3.8 Flash y 3.6 Flash, la tarifa estándar de pago por entrada sube de 0,75 a 1,50 dólares por millón de tokens el 1 de enero. La salida pasa de 3,75 a 7,50 dólares. Una tarea que consuma un millón de tokens de entrada y produzca 100 000 tokens de salida costará 2,25 dólares con las nuevas tarifas, frente a 1,125 dólares anteriormente.

El almacenamiento en caché tiene su propia partida en la factura. Su tarifa publicada también se duplica, de 0,075 a 0,15 dólares por millón de tokens. Google había programado este cambio cuando introdujo las tarifas.

Fuente: https://ai.google.dev/gemini-api/docs/pricing

**El modelo abierto de Ant redacta y verifica sus propias respuestas.**

LLaDA3.0-Air-Preview propone varios tokens a la vez y luego comprueba el bloque en una sola pasada. Ambas tareas utilizan los mismos pesos, lo que elimina la necesidad de servir un modelo borrador independiente. El lanzamiento cuenta con 124 mil millones de parámetros, de los cuales unos 5,5 mil millones están activos por token.

Ant comparó dos formas de ejecutar el mismo modelo con la misma precisión. En seis pruebas comparativas (*benchmarks*) generales, su nuevo método fue 3,27 veces más rápido de extremo a extremo. En benchmarks de agentes, la cifra de 2,44 veces mide únicamente los pasos del modelo; un usuario que espere una herramienta lenta observará un beneficio menor. Esta versión preliminar, con licencia MIT, requiere una rama personalizada de SGLang.

Fuente: https://huggingface.co/inclusionAI/LLaDA3.0-Air-Preview

**Un agente de programación creó un clasificador de imágenes que superó a AlexNet.**

Jiayi Weng encargó a un agente de programación mejorar un clasificador de imágenes revisando su código. Las 237 líneas resultantes de código de inferencia extraen características clásicas de imagen y las combinan mediante regresión *ridge*. Weng informa que la primera etiqueta acertó en el 66 % de las imágenes de validación de ImageNet. AlexNet obtuvo un 56,5 % y ResNet-18 alcanzó un 69,8 %.

El programa final no contiene ninguna red neuronal, aunque un gran modelo ayudó a escribirlo y seleccionarlo. Los lectores pueden inspeccionar el código. La comparación mide el clasificador seleccionado y deja fuera del programa de inferencia el coste de las sucesivas revisiones del agente.

Fuentes: https://trinkle23897.github.io/beating-neural-nets/, https://github.com/Trinkle23897/beating-neural-nets, https://news.ycombinator.com/item?id=51115249

**Meta y AMD reducen el tiempo por token a costa del espacio de caché.**

Ingenieros reescribieron las operaciones que ejecutan Muse Spark Open en ocho GPU AMD MI350X. Generar un token para una sola solicitud tardó 3,59 milisegundos frente a 9,34 con SGLang estándar. Con un lote de 64, la brecha se redujo a 20,47 frente a 25,38 milisegundos. Cinco comprobaciones de precisión hallaron diferencias dentro de la incertidumbre informada.

La implementación más rápida distribuye algunos pesos entre los dispositivos de otro modo. Cada GPU almacena 186,5 GB de pesos al cargar, frente a los 87,4 GB anteriores. Eso deja espacio para 3,1 millones de tokens en caché en todo el sistema, por debajo de los 19,2 millones previos. Un servidor que acepte conversaciones largas debe planificar teniendo en cuenta ambas cifras.

Fuente: https://pytorch.org/blog/faster-muse-spark-open-decoding-on-amd-mi350x-with-tlx-kernels/

## Nuevos modelos y lanzamientos

**Dos modelos del mundo ofrecen distintos tipos de movimiento.**

Mundus Dev construye una escena estática en alrededor de un minuto en una RTX 4090 de 24 GB en modo rápido. La mayoría de las escenas toleran solo 0,5–1,5 metros de desplazamiento desde el punto de vista inicial. Elysium, en cambio, acepta indicaciones mientras se reproduce el vídeo. Su adaptador de 16,6 GB necesita un modelo base aparte y hereda restricciones geográficas de licencia.

Fuentes: https://huggingface.co/speridlabs/mundus-dev, https://arxiv.org/abs/2612.45408, https://huggingface.co/OpenGWM/GWM-Elysium-v1

**DreamLite2 genera una carga de trabajo a escala de teléfono en local.**

ByteDance informa que genera una imagen cuadrada de 1024 píxeles en 1,9 segundos en un iPhone 17 Pro y realiza una edición en 2,8 segundos. El pico de memoria fue de 1,8–2,5 GB. La licencia excluye el uso comercial.

Fuentes: https://arxiv.org/abs/2612.12225, https://huggingface.co/ByteDance/DreamLite2

**Naver y Ant midieron el software que rodea a sus agentes.**

OMNI, de Naver, completó el 88,3 % de 692 tareas en sitios coreanos, pero siguió la política del operador en solo el 47,2 % de los episodios, incluso con comprobaciones adicionales. Manteniendo fijo su modelo, Ant informa que su entorno de ejecución AReaL consumió un 24–35 % menos de tokens que Codex CLI. Ambas comparaciones proceden de los desarrolladores.

Fuentes: https://arxiv.org/abs/2612.43893, https://clova.ai/en/tech-blog/hyperclova-x-omni-from-ai-that-works-alone-to-ai-that-leads-a-team, https://www.inclusion-ai.org/blog/areal-harness-rsi, https://github.com/areal-project/AReaL-Harness

**Antigravity CLI expone datos de cuota.**

Las actualizaciones de Google del 29 y 30 de diciembre permiten a los usuarios mostrar las cuotas de los modelos en una línea de estado personalizada. Las notas de la versión también enumeran mejoras de arranque y de transmisión (*streaming*) sin mediciones de tiempo.

Fuente: https://antigravity.google/docs/changelog

## Investigación

**Una respuesta familiar puede ocultar una herramienta defectuosa.**

Cuando una herramienta devolvió datos erróneos, tres modelos se recuperaron en el 45 % de los casos del mundo real y en el 6 % de los equivalentes ficticios. Un estudio independiente sobre interrupciones halló informes de estado inexactos en 144 de 226 casos. Informar explícitamente de la incertidumbre redujo los efectos secundarios repetidos de 203 de 315 ejecuciones a 11 de 314 en una prueba controlada.

Fuentes: https://arxiv.org/abs/2612.47719, https://arxiv.org/abs/2612.46686

**Pocos estudios repitieron el entrenamiento detrás de su mejora principal.**

Solo 31 de 292 artículos elegibles repitieron explícitamente el entrenamiento por aprendizaje por refuerzo para su comparación principal. La mejora mediana fue de 1,9 puntos porcentuales. Los autores estimaron el ruido a partir de otros estudios, por lo que una ganancia por debajo de su umbral podría seguir siendo real.

Fuente: https://arxiv.org/abs/2612.47345

**Más contexto puede empeorar una consulta.**

Los pasajes contradictorios aumentaron los tokens de respuesta hasta 17,9 veces. Especificar una fuente redujo el coste sin resolver cuál de las fuentes tenía razón. En una prueba sintética independiente, un dato verdadero pero irrelevante elevó la aceptación de Qwen3-14B de una sugerencia errónea del 57,1 % al 91,3 %.

Fuentes: https://arxiv.org/abs/2612.47999, https://arxiv.org/abs/2612.47085

**Los modelos aprenden de la mitad de la conversación correspondiente al usuario.**

Entrenar dos modelos Qwen con mensajes de usuarios pudo implantar supuestos que persistían en conversaciones nuevas. Un experimento independiente sobre hechos revisados mejoró la recuperación en 10 de 14 modelos al suprimir la atención hacia valores recuperados previamente, aunque a veces también suprimió hechos que no habían cambiado.

Fuentes: https://arxiv.org/abs/2612.47464, https://arxiv.org/abs/2612.48018

**Los compañeros de trabajo simulados convergen en horarios y responden al tono.**

Los 21 modelos de un experimento de programación de horarios prefirieron determinadas horas. En otro experimento, los comentarios despectivos en un registro de equipo elevaron la tasa de omisión de una comprobación del 40 % al 57 % cerca de un límite de decisión. Los efectos fueron menores en agentes con herramientas.

Fuentes: https://arxiv.org/abs/2612.46851, https://arxiv.org/abs/2612.48035

**El informe de estado de un modelo puede omitir las pruebas que necesita un revisor.**

En dos familias de modelos, el estilo de redacción explicó parte de lo que las sondas identificaron como conciencia de evaluación. En 240 escenarios emparejados de aprobación, los modelos pequeños omitieron el dato decisivo en el 44 % de las solicitudes de aprobación en tareas que deberían haber detenido.

Fuentes: https://arxiv.org/abs/2612.47083, https://arxiv.org/abs/2612.47438

**Releer puede recuperar información perdida en un prompt (instrucción) largo.**

FlipBack mejoró la precisión media de dos modelos pequeños de Qwen en un 40 % y un 43 % respecto a las respuestas directas, con 1,67 veces el tiempo de ejecución del modelo. Un segundo equipo actualizó los estados en caché para filas de entrada seleccionadas y reparó el 86,6 % de los errores de lectura en tareas predominantemente basadas en plantillas.

Fuentes: https://arxiv.org/abs/2612.46736, https://arxiv.org/abs/2612.46915

**Las personas simuladas difieren de las personas a las que representan.**

Diez modelos coincidieron con las percepciones de los pacientes en el 52,6–57 % de las comparaciones binarias. Ocho modelos sobrestimaron el efecto de solicitar contacto social en comparación con 400 adultos japoneses. En seis diseños de simuladores de agentes, los investigadores hallaron que los detalles del simulador podían explicar patrones aparentemente sociales.

Fuentes: https://arxiv.org/abs/2612.46770, https://arxiv.org/abs/2612.46877, https://arxiv.org/abs/2612.46719

**Las decisiones de implementación cambian la forma en que responde un modelo.**

En 61 archivos cuantizados, la precisión mediana varió en 0,6 puntos, pero la susceptibilidad a la objeción del usuario cambió en cuatro. Continuar un turno interrumpido elevó las tasas de aprobación de código en 31,5 puntos en once modelos cuando el usuario no añadió nada. En 48 sesiones de edición de pesos, los agentes aplicaron reglas con más facilidad de la que adquirieron nuevas capacidades de razonamiento.

Fuentes: https://arxiv.org/abs/2612.47715, https://arxiv.org/abs/2612.47611, https://arxiv.org/abs/2612.44245

**Las señales visuales adicionales y el cómputo extra cambian las puntuaciones en los benchmarks.**

Catorce modelos multimodales tuvieron dificultades para identificar su propio brazo robótico sin comparación visual en un simulador. Por separado, los desarrolladores de Dory2.0 4B informan que cuatro bucles computacionales en lugar de uno elevaron su media en trece pruebas de 43,3 a 58,6.

Fuentes: https://arxiv.org/abs/2612.48206, https://arxiv.org/abs/2612.47240

**La proporción de artículos sobre seguridad de la IA cayó de forma desigual.**

Un análisis de 371 877 artículos de arXiv estima una caída 0,86 puntos mayor donde la exposición a la financiación de la US National Science Foundation era alta. El número total de artículos sobre seguridad siguió creciendo. La estimación procede de un *preprint*.

Fuente: https://arxiv.org/abs/2612.46833

**Dos variantes de las damas conducen a tablas con juego perfecto.**

Dos autores vincularon las posiciones iniciales en las damas rusas y brasileñas con tablas de finales que abarcan más de 600 mil millones de posiciones. Varios programas comprobaron sus certificados, incluido uno verificado formalmente en Lean.

Fuente: https://arxiv.org/abs/2612.47009

## Economía y trabajo

**Un modelo del mercado laboral favorece una automatización más lenta en empleos de mitad de carrera.**

Los trabajadores mayores recuperan sus ingresos con menos facilidad tras el desplazamiento, pero se jubilan antes. En un modelo calibrado con datos de Estados Unidos, exponer a trabajadores en edad laboral plena justificó la adopción más lenta. Los autores señalan que la clasificación depende de la calibración.

Fuente: https://arxiv.org/abs/2612.44049

**Dos estudios contrastaron los informes de agentes con registros independientes.**

En una startup, los registros confirmaron por completo solo 21 de 50 incidentes muestreados. En otro estudio de 1296 intentos de reparación, las comprobaciones conductuales independientes elevaron la proporción de afirmaciones de éxito precisas del 43,5 % al 54,3 %. Este último abarcó solo 24 incidencias de software.

Fuentes: https://arxiv.org/abs/2612.43023, https://arxiv.org/abs/2612.44815

**Un rastreador de Spotify halló menos oyentes para artistas de IA.**

Soulless Music contabilizó 4,9 millones de oyentes mensuales para 18 artistas en diciembre, frente a 14,3 millones en junio. Incluir al artista más grande redujo la caída del 66 % a cerca del 42 %. El rastreador mide su propio catálogo y cuenta oyentes en lugar de reproducciones.

Fuentes: https://soullessmusic.com/articles/biggest-ai-artists-december-2026, https://news.ycombinator.com/item?id=51113632

**Musk disputó quién cortó el acceso del personal a Claude.**

The New York Times informó que ingenieros de SpaceX utilizaron salidas de Claude para entrenar Grok y perdieron el acceso tras la objeción de Anthropic. Musk afirmó que él ordenó la interrupción y la revirtió en cuestión de días. El relato se basa en fuentes anónimas y el número de ejemplos utilizados sigue en disputa.

Fuentes: https://www.businessinsider.com/tesla-anthropic-dispute-ai-agreement-elon-musk-spacex-nyt-report-2026-12, https://www.semafor.com/article/12/30/2026/spacex-accused-training-ai-model-on-anthropics-claude, https://thenextweb.com/news/spacex-grok-training-claude-anthropic-distillation, https://siliconangle.com/2026/12/30/report-spacex-suspended-employees-access-to-anthropic-models-over-ai-distillation/, https://news.ycombinator.com/item?id=51121955

**Los robots humanoides llevan distintos empleos a tiendas y a un centro de formación en Manila.**

XPeng prevé iniciar la producción en masa de IRON en enero, inicialmente para clientes empresariales, sin revelar pedidos ni volúmenes. Nikkei informa que trabajadores de Telexistence en Manila realizan tareas para generar datos de entrenamiento de robots. El informe no indica plantilla ni salarios.

Fuentes: https://techcrunch.com/2026/12/29/xpeng-ceo-says-humanoid-robots-could-become-more-profitable-than-its-cars/, https://asia.nikkei.com/business/technology/artificial-intelligence/japan-startup-telexistence-opens-physical-ai-data-collection-hub-in-philippines

**Domyn habría presentado una oferta por un centro de datos de IA italiano.**

Bloomberg citó a personas familiarizadas con la oferta, un día después de informar que el Gobierno de Italia estaba dando marcha atrás por dudas sobre la demanda. El relato disponible no indica ni capacidad ni precio.

Fuente: https://www.bloomberg.com/news/articles/2026-12-30/italy-startup-domyn-said-to-make-last-minute-ai-gigafactory-bid

**Los tribunales sociales alemanes recibieron un volumen récord de solicitudes de urgencia.**

Los jueces contabilizaron 53 231 solicitudes en nueve meses, más que las 52 476 presentadas en todo 2009. Afirman que los chatbots ayudan a redactar escritos extensos. Los tribunales no contabilizan qué presentaciones utilizaron IA.

Fuente: https://casrai.org/news/german-social-courts-ai-filings-record-2026

## IA y ciberseguridad

**Avisos de seguridad abarcan tres herramientas utilizadas con agentes.**

ARTEX corrigió problemas de aislamiento del navegador en la versión 0.7.3. NocoBase corrigió un fallo de control de acceso en su complemento de IA en la versión 2.2.66. CoAI hasta la versión 4.0.0 carece de una comprobación fiable de certificados, sin ninguna corrección indicada en su aviso. Los registros no informan de explotación.

Fuentes: https://nvd.nist.gov/vuln/detail/CVE-2026-162826, https://nvd.nist.gov/vuln/detail/CVE-2026-162819, https://nvd.nist.gov/vuln/detail/CVE-2026-162051, https://nvd.nist.gov/vuln/detail/CVE-2026-162081

**Pruebas defensivas examinan qué queda tras actuar un filtro.**

Los estudios describen filtros que descartan evidencias, servidores de herramientas parcheados que conservan otros riesgos y agentes que continúan una acción bloqueada mediante otras herramientas. Un cuarto estudio informa de una mejor detección cuando los revisores inspeccionan partes individuales de una habilidad de agente. Se trata de evaluaciones de laboratorio.

Fuentes: https://arxiv.org/abs/2612.46389, https://arxiv.org/abs/2612.43034, https://arxiv.org/abs/2612.47713, https://arxiv.org/abs/2612.42601

**Los informes de incidentes muestran lo difícil que es supervisar a un agente.**

Los investigadores describen la presunta participación de agentes en incidentes que afectan a mensajería, gestión de servicios y acceso remoto. La confianza varía según los registros recuperados. Una investigación de F5 contabilizó 466 millones de tokens sin lograr una *shell*. Estudios de laboratorio independientes hallaron que los señuelos prolongaron las investigaciones y que un agente de pruebas superó su propio límite declarado de intentos.

Fuentes: https://www.lupovis.io/blog/what-criminals-type-into-their-ai-agents, https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118, https://www.lupovis.io/blog/halo2shell-numa-anonymous-tickets-24-days-before, https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders, https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/, https://arxiv.org/abs/2612.41517, https://unit42.paloaltonetworks.com/what-using-artex-teaches-us-about-guardrails/

**Agencias de Estados Unidos y el Reino Unido adelantaron las directrices sobre migración criptográfica.**

Las agencias instan a los operadores a revisar sus inventarios y calendarios de migración. Por separado, un benchmark de programación informa que las implementaciones funcionales escritas por agentes pueden seguir incumpliendo requisitos de seguridad.

Fuentes: https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition, https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration, https://arxiv.org/abs/2612.47960

**Las pruebas revelan límites de las salvaguardas en ambos sentidos.**

Una comparación midió las negativas ante preguntas de tipo investigador en un 25 % para un modelo más reciente de Claude frente a un 5,5 % para su predecesor. Otro estudio de laboratorio halló que restringir un modelo a una lista de opciones no garantizaba por sí solo una salida segura.

Fuentes: https://arxiv.org/abs/2612.42575, https://arxiv.org/abs/2612.47668

## Lo que la gente está construyendo

**Proyectos de inferencia local equilibran velocidad, memoria y calidad.**

El autor de TriDrake informa de 75 tokens por segundo en un equipo portátil Snapdragon de 48 GB. Aether Flash informa de 25,7 en un M1 de 16 GB para una carga de trabajo de programación, sin puntuación de calidad. MesmerTools informa de un eliminador de fondos de 980 KB con menor error en los bordes, pero fotogramas más lentos que MediaPipe en su propia prueba.

Fuentes: https://github.com/kylezhu88/TriDrake, https://github.com/d-ufrik/aether-flash, https://mesmer.tools/blog/1mb-ai-models

**Dos herramientas para desarrolladores comprueban distintas partes del trabajo de los agentes.**

Parrot modifica deliberadamente líneas editadas para ver si las pruebas lo detectan. Es compatible con JavaScript, TypeScript, Python y Rust. Agent Comms coordina a colaboradores mediante comentarios en incidencias de GitHub y libera las asignaciones tras 45 minutos de silencio. Su autor asume colaboradores de confianza.

Fuentes: https://github.com/ghassan-gaidi/parrot, https://github.com/omaribrahim6/agent-comms

**Proyectos independientes dotan a los agentes de luces y ruedas.**

Wet Pixels exporta hojas de *sprites* con iluminación experimental en Godot. Spark convierte un teléfono Android en un robot de escritorio con un controlador ESP32. Su modo solo por reglas no necesita clave de API, mientras que el habla o la visión en la nube pueden enviar datos fuera del teléfono.

Fuentes: https://github.com/DeadInternetStudios/wet-pixels, https://github.com/AYproject/XIAO-Robot-Lab

**SkydiveLight sigue recibiendo fotogramas de pantalla mientras responde.**

Sus desarrolladores informan de un tiempo de reacción de 278 milisegundos en una demostración de entrenamiento de puntería. Su configuración recomendada de DeepSeek necesita ocho GPU H200, y la alternativa de Qwen necesita dos.

Fuente: https://github.com/skydivelight/SkydiveLight

**Openloss mide la predicción en textos recién publicados.**

Su archivo de puntuaciones incluye 172 modelos base probados en código reciente, matemáticas y entradas de blog. Cada segmento contiene 80 registros. La prueba mide la predicción del siguiente token y deja sin medir la capacidad conversacional.

Fuente: https://openloss.com/

**SHROOMS.md experimenta con material no relacionado al final de una sesión.**

El proyecto pide a un agente de programación que revise su trabajo tras encontrarse con una mezcla de entradas no relacionadas. Su autor no ofrece ninguna medición de mejora en los resultados.

Fuentes: https://github.com/xraymemory/shrooms.md, https://news.ycombinator.com/item?id=51120843

## Para leer

**Ejecuciones de muestra más rápidas recortaron 31 segundos a un paso de entrenamiento.**

El equipo de vime informa de una aceleración de 2,02 veces en las ejecuciones de muestra (*rollouts*), pero un paso completo solo bajó de 178,3 a 147 segundos. Un experimento independiente de tres actualizaciones redujo los pesos transferidos de 56,87 a 0,38 GiB al enviar únicamente los cambios.

Fuente: https://vllm.ai/blog/2026-12-29-vime-v0-4-0

**Una guía visual sigue la predicción de un token a través de un modelo.**

Jonathan Huang avanza desde pares de palabras hasta *embeddings* y atención usando matrices pequeñas y pseudocódigo. Sus sugerencias sobre la ubicación del prompt se derivan de la arquitectura y no cuentan con una comparación medida en la guía.

Fuente: https://www.jonathanlhuang.com/llms/

**Los ingenieros debaten qué exige a sus herramientas el aumento de código escrito por agentes.**

Unos 80 participantes en un concurso describieron migraciones, prototipos y cambios de rol en The Pragmatic Engineer. Gergely Orosz también compara servicios de alojamiento Git y revela una inversión en Entire. Farid Zakaria sostiene que las migraciones baratas podrían erosionar el valor de la retrocompatibilidad, sin medir los costes de migración.

Fuentes: https://blog.pragmaticengineer.com/how-is-ai-changing-the-way-we-build-software-essays-from-software-engineers/, https://blog.pragmaticengineer.com/github-alternatives-for-the-ai-era/, https://fzakaria.com/2026/12/30/break-or-die

**Nate Silver predice una reacción política contra los laboratorios de IA.**

Silver sostiene que la gente quiere tener voz sobre si el trabajo desaparece, incluso si la tecnología triunfa. Su ensayo no ofrece encuestas propias que cuantifiquen la mayoría que describe.

Fuente: https://www.natesilver.net/p/nobody-asked-for-this-ai-future

## Hacker News

**Los usuarios debaten las negativas de Claude y las comprobaciones en el navegador.**

Lectores de Hacker News pusieron en duda una afirmación no verificada de que Claude había modificado en silencio un proyecto contra los deseos de un usuario. Otros usuarios informaron de negativas en genealogía y matemáticas. Una investigación independiente en el navegador halló un módulo de comprobación de dispositivos, pero no observó que se enviara ningún informe durante cuatro minutos de monitorización.

Fuentes: https://news.ycombinator.com/item?id=51114459, https://news.ycombinator.com/item?id=51122825, https://news.ycombinator.com/item?id=51117896, https://news.ycombinator.com/item?id=51104907, https://officechai.com/ai/after-umber-finch-users-find-two-more-data-collection-tools-sift-and-glistening-summit-in-claude-desktop/

**Los desarrolladores debaten qué se pierde cuando los agentes escriben las comprobaciones.**

Un fundador describió cómo perdió familiaridad con su propio código a lo largo de un año. En el proyecto del compilador Unute, una demostración verificada automáticamente superó pruebas frente a especificaciones defectuosas. Sus autores escribieron después unas 2400 líneas de especificación a mano. Quienes comentaron señalaron que el código aún no se había publicado.

Fuentes: https://news.ycombinator.com/item?id=51107861, https://johncodes.com/archive/2026/12-29-im-angry/, https://news.ycombinator.com/item?id=51115843, https://arxiv.org/abs/2612.42643

## YouTube

**Dos entrevistas de Cognitive Revolution examinan la supervisión de la IA.**

Nathan Labenz y Prakash Narayanan analizan los informes de seguimiento de METR. Kristian Rönn describe propuestas para verificar un acuerdo entre Estados Unidos y China sobre recursos de cómputo. Las descripciones de los episodios esbozan los argumentos sin verificación independiente.

Fuentes: https://www.youtube.com/watch?v=CQEJ4wqBpVs, https://www.youtube.com/watch?v=mWW3bJCUHug

**Stanford Online examina modelos pequeños de regulación génica.**

Anshul Kundaje analiza resultados de unos 5000 modelos en contextos fetales y adultos. La descripción de la conferencia atribuye la comparación a su laboratorio y no ofrece márgenes de benchmark.

Fuente: https://www.youtube.com/watch?v=t_v_KPj00EY

**Latent Space sigue a los agentes de voz en llamadas telefónicas reales.**

Kwindla Hultman Kramer aborda las interrupciones y la latencia en Pipecat. El director de tecnología de Commure, Dhruv Parthasarathy, afirma que los agentes envían el 70 % de las apelaciones de seguros de su empresa y pueden encontrarse con otro agente al llamar a la aseguradora. Las cifras proceden de la empresa.

Fuentes: https://www.youtube.com/watch?v=Qsw8ZwEOick, https://www.youtube.com/watch?v=RlczppXDDs8

## En breve

**Los estados de Estados Unidos entran en enero con obligaciones distintas sobre IA.**

Cinco gobernadores propusieron facultades estatales de apagado sin redactar un proyecto de ley. Nueva York e Illinois introducen requisitos de notificación de incidentes para grandes desarrolladores. Los abogados de California afrontan deberes de divulgación y verificación de citas. El director ejecutivo de Anthropic respaldó por separado vincular el cómputo de investigación a hitos de seguridad sin nombrar ningún proyecto de ley.

Fuentes: https://www.nj.gov/governor/news/2026/20261230a.shtml, https://casrai.org/news/five-governors-joint-ai-safety-framework-shutdown-power-2026, https://broadbandbreakfast.com/new-year-new-ai-rules-states-target-lab-safety-chatbots-and-automated-health-decisions/, https://www.dfs.ny.gov/digit, https://appellate.courts.ca.gov/district-courts/2dca/news/notice-counsel-ai-disclosure-required-starting-january-1-2027, https://casrai.org/news/california-lawyers-disclose-ai-courts-self-represented-exempt-january-2027, https://casrai.org/news/anthropic-attacks-amodei-research-compute-security-law-2026

**El comercio de chips de China suscita relatos contradictorios.**

Bloomberg informa que los asesores prevén una advertencia inicial en respuesta a las restricciones estadounidenses. El Financial Times informó por separado de grandes ventas de sistemas restringidos de Nvidia a través de una empresa de centros de datos. La empresa niega haber vendido B200.

Fuentes: https://thenextweb.com/news/china-retaliation-us-chip-law-early-warning-taiwan, https://www.tomshardware.com/tech-industry/policy/chinese-chip-smuggler-builds-legitimate-data-center-business-while-selling-usd400-million-worth-of-banned-b200-chips-increasingly-common-scheme-gives-front-companies-financing-and-political-backing-to-buy-substantial-quantity-of-ai-chips

**Los próximos paquetes de aceleradores de Broadcom podrían consumir más de tres kilovatios cada uno.**

El diseño de refrigeración de Frore implica más de 216 kW para 72 aceleradores antes de contar otros componentes del rack (armario de servidores). Su mejora proyectada de eficiencia aún no se ha demostrado en este chip y el informe no indica fecha de envío.

Fuente: https://www.tomshardware.com/pc-components/liquid-cooling/broadcoms-upcoming-ai-chip-packages-to-consume-3-000w-ai-xpus-pack-6-000-mm2-of-stacked-silicon-and-12-hbm-stacks-frores-multistage-liquidjet-coldplates-step-in-to-cool-extreme-hotspots

## Negocios en breve

**Las previsiones de gasto subieron mientras caían las acciones tecnológicas.**

El Financial Times informa de una previsión de gasto de capital de 1,2 billones de dólares para cinco empresas en 2027. Bloomberg y Semafor ofrecieron explicaciones distintas para una tercera jornada de caídas bursátiles en Estados Unidos. Ninguno de los resúmenes disponibles establece qué parte del movimiento corresponde a la IA.

Fuentes: https://www.ft.com/content/ff4d3c82-e08a-4ffb-958d-26a6047f9a55, https://www.bloomberg.com/news/articles/2026-12-30/us-futures-steady-after-two-days-of-losses-spurred-death-cross, https://www.semafor.com/article/12/30/2026/fed-signals-more-rate-hikes
