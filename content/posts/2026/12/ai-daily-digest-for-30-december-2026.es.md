+++
title = "Resumen diario de IA – 30 de diciembre de 2026"
slug = "resumen-diario-de-ia-30-de-diciembre-de-2026"
description = "Trabajadores en Estados Unidos describen cómo encaja la IA en su jornada. Reed informa de menos ofertas para recién graduados y OpenBMB publica los pesos de un modelo que sigue escuchando mientras se ejecutan sus herramientas."
tags = ["business", "models", "projects", "research"]
date = 2026-12-30T04:03:49+01:00
draft = false
+++

Una encuesta a trabajadores en Estados Unidos contó las tareas que las personas delegan en la IA. Una agencia de empleo británica contó los puestos que anunciaba para recién graduados. Ambas mediciones muestran caras distintas de un mercado laboral en transformación.

## Lo más destacado

**Los trabajadores usan la IA en una parte de su trabajo más estrecha de lo que sugieren las cifras de adopción.**

Dos economistas pidieron a trabajadores estadounidenses que describieran sus puestos antes de preguntarles qué tareas implicaban el uso de IA. Un entrevistador de IA conversó con 769 personas en septiembre y octubre. Después, un modelo de lenguaje clasificó sus relatos tarea por tarea. Contar personas y contar tareas arrojó panoramas muy distintos: el 51 % declaró usar IA en al menos una tarea clave, pero esos usuarios la aplicaban a una media del 27 % de sus tareas clave.

Para muchos, usar un modelo significaba recibir ayuda manteniendo la responsabilidad sobre el resultado. Entre los usuarios de IA, solo el 3,5 % describió siquiera una tarea clave que la IA ejecutara por completo de forma autónoma. Los trabajadores citaron el ahorro de esfuerzo, la mejora de la calidad y la posibilidad de hacer cosas que de otro modo no podrían. Los autores reclutaron a los participantes en línea y ponderaron la muestra según el empleo en Estados Unidos. El preprint (prepublicación) mide lo que los trabajadores dijeron sobre su labor; no observó sus pantallas ni estableció cuántos empleos podrían automatizar las empresas.  
Fuente: https://arxiv.org/abs/2612.42986

**Las vacantes para recién graduados en el portal británico de Reed cayeron de 180 000 a 40 000 en cuatro años.**

James Reed declaró a The Guardian que el descenso ha sido especialmente visible en programación e introducción de datos. Para un recién graduado que busca su primer empleo a través de su empresa de selección de personal, la cifra describe una fuerte contracción de las oportunidades anunciadas allí.

Reed atribuye parte de la caída al uso de IA por parte de las empresas y señala también el aumento de impuestos como una presión sobre la contratación. Sus cifras cuentan los anuncios publicados en un solo sitio web. No permiten establecer cuántos puestos se trasladaron a otros canales de selección, cuántos se cubrieron ni qué parte del descenso habrían registrado los empleadores sin la IA.  
Fuentes: https://www.theguardian.com/technology/2026/dec/29/uk-jobs-being-devoured-by-ai-says-boss-of-recruitment-firm-reed, https://news.ycombinator.com/item?id=51101734

**OpenBMB publicó los pesos de un modelo que sigue escuchando mientras se ejecutan las herramientas.**

MiniCPM-o 5.5 puede recibir vídeo y audio en directo, hablar e invocar una herramienta sin suspender la conversación hasta que esta responda. El nuevo lanzamiento ofrece pesos descargables bajo licencia Apache 2.0 tras un acceso previo mediante API. OpenBMB afirma haber reducido el consumo de memoria de 42,4 a 7,58 GiB mediante cuantización y optimizaciones de memoria, suficiente para una demostración en un iPad con chip M4.

En las pruebas del laboratorio, el percentil 95 de la latencia de decisión bajó de 2,28 a 0,88 segundos. El laboratorio informó de 60,0 puntos en Full-Duplex-Bench v3 frente a 59,0 de Gemini 4 Live. Las comparaciones dependen de la prueba y de la versión del modelo: un resultado distinto utilizó GPT-Live-1 en lugar de 1.2. El modelo borrador opcional solo acelera texto y visión. Las cifras proceden del laboratorio.  
Fuente: https://huggingface.co/openbmb/MiniCPM-o-5_5

**Marlin-4B cupo en 2,6 GB y superó por estrecho margen a un modelo de 24B en seis pruebas.**

Konstantinos y Gregory Sarantinos dan a un modelo en bucle acceso a los estados intermedios de su propio cálculo. Tras un breve ajuste fino (*fine-tuning*), esos estados actúan como memoria adicional sin añadir parámetros aprendidos. Los desarrolladores publicaron código, pesos y un artículo, y midieron el modelo más pequeño a 114,9 tokens por segundo en un Apple M4 Max.

La tabla comparativa añade un matiz importante al titular que circuló en la comunidad. Marlin promedió un 66,0 % en seis exámenes, justo por delante de Devstral Small 2 con un 65,1 %. Gemma 4 12B promedió un 78,0 % y Qwen3.5-9B alcanzó el 68,8 %. Los autores midieron todos ellos. Quien quiera ejecutar el modelo en local puede examinar la versión cuantizada de 2,6 GB por separado de las afirmaciones sobre a qué modelos más grandes supera.  
Fuentes: https://github.com/simeronAI/marlin, https://arxiv.org/abs/2612.39723, https://news.ycombinator.com/item?id=51105330, https://huggingface.co/SimeronAI/Marlin-4B

**Planificar sesiones completas adelantó el primer token en 5,58 segundos.**

El equipo de vLLM-Router reprodujo 128 sesiones concurrentes de agentes en 16 GPU Nvidia H20. Las solicitudes encontraban con frecuencia una copia en caché de la conversación previa, pero seguían esperando a que se desocupara un servidor antes de que el modelo empezara a responder. Enviar las peticiones de seguimiento al servidor que guardaba su historial ahorraba cálculo, pero concentraba la cola.

Un planificador que admite, pausa y reanuda sesiones completas redujo el tiempo medio hasta el primer token de 21,23 a 15,65 segundos. Los aciertos de caché se mantuvieron en torno al 95 %. El tiempo medio hasta el final de la respuesta mejoró solo un 1,71 % y el rendimiento de salida subió un 0,14 %. Se trata de mediciones del equipo en una compilación experimental con cambios en los trabajadores, comparada con la versión 0.1.15.  
Fuente: https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling

## Nuevos modelos y lanzamientos

**LLaDA3.0-Live delega trabajo en un agente en segundo plano mientras habla.**

El modelo de voz de Ant activa 1,3 mil millones de parámetros por token en su componente de lenguaje. El laboratorio informa de una respuesta 990 ms después de terminar una interrupción y de un 53 % de éxito en el primer intento al delegar tareas. Advierte de errores con nombres, números e interrupciones. Las aplicaciones deben proporcionar las herramientas y hacer cumplir la autorización.  
Fuentes: https://arxiv.org/abs/2612.44721, https://huggingface.co/inclusionAI/LLaDA3.0-Live

**Sand AI publicó los pesos completos de MAGI-2.**

El modelo de 482B genera vídeo en 540p o 720p con audio estéreo. Solo su transformador ocupa unos 965 GB. La configuración de referencia emplea ocho GPU con unos 240 GB cada una. La ficha del modelo no incluye ninguna prueba comparativa (*benchmark*) de calidad y las organizaciones con ánimo de lucro necesitan permiso por escrito incluso para evaluaciones internas. El nuevo lanzamiento aporta los pesos del laboratorio tras una adaptación comunitaria previa.  
Fuente: https://huggingface.co/sand-ai/MAGI-2

**LLM-jp lanzó un modelo bilingüe de razonamiento científico.**

El modelo de 8B se entrenó con otros 150 mil millones de tokens y promedió 64,9 en las 11 tareas científicas del equipo, frente a 53,2 de su predecesor. Qwen3.5-9B alcanzó 73,6. Este modelo de investigación puede repetirse hasta agotar su límite de tokens y obtuvo solo 3,2 en HLE-Diamond.  
Fuente: https://huggingface.co/llm-jp/sci-llm-jp-4-8b-thinking

## Investigación

**La respuesta de un compañero puede disuadir a un agente de comprobar pruebas.**

En siete modelos, una nota archivada falsa redujo las comprobaciones de evidencia del 97 % al 27 % cuando se permitía citar resultados previos. Las pruebas utilizaron sobre todo datos sintéticos, muestras pequeñas y ninguna comparación humana. En una simulación de reservas, mover una etiqueta de éxito redujo las recomendaciones válidas de 72 a 36 de un total de 78. Otro estudio halló que ocho de doce modelos favorecían a alguien que los había ayudado antes. Los historiales estaban guionizados y no demuestran una motivación similar a la humana.  
Fuentes: https://arxiv.org/abs/2612.43858, https://arxiv.org/abs/2612.44139, https://arxiv.org/abs/2612.43661

**Leer una creencia en un modelo no demuestra que la utilice.**

V-JEPA 2 codificaba lo que veía un observador en vídeos sintéticos, pero modificaba su predicción de búsqueda solo un 0,4 % respecto a un predictor entrenado con creencias. Los 32 experimentos se registraron previamente, sin valoraciones humanas. En otro experimento aritmético, las ediciones en la representación interna de un modelo controlaban las respuestas, pero solo uno de tres modelos pequeños reutilizó el valor con regularidad en otro problema.  
Fuentes: https://arxiv.org/abs/2612.44217, https://arxiv.org/abs/2612.46372

**Los pesos guardados pueden contradecir un registro de recompensas de entrenamiento.**

Las diferencias entre puntos de control identificaron correctamente las 48 afirmaciones de penalización en cuatro modelos de 30B. En una prueba con un modelo de 120B detectaron 194 de 200 entradas falsificadas cuando la búsqueda era dirigida. La búsqueda no dirigida falló, un optimizador rompió el método y el auditor necesita los puntos de control o su resumen criptográfico. La coincidencia no prueba que el registro sea auténtico.  
Fuente: https://arxiv.org/abs/2612.45376

**Una actualización de biblioteca alteró las puntuaciones de lectura multilingüe sin cambiar los pesos.**

Las versiones de Transformers desde la 5.6.0 hasta la anterior a la 5.18.0 dividían signos vocálicos al cargar algunos modelos Qwen. En Belebele, Qwen3.5-4B perdió 18,1 puntos en doce idiomas afectados y 32,9 en tamil. La biblioteca se corrigió para los modelos probados, pero las puntuaciones publicadas siguen ahí. El efecto medido concierne sobre todo a una familia y a un benchmark.  
Fuente: https://arxiv.org/abs/2612.44250

**Reintentar puede superar a las ediciones de prompt a las que se atribuyen las mejoras.**

Modelos abiertos corrigieron el 27 % de las respuestas erróneas rechazadas cuando solo recibieron su respuesta y el rechazo, frente al 8 % cuando también se les mostró el razonamiento. Mantener el razonamiento ayudó cuando una respuesta correcta fue rechazada por error. El resultado depende del presupuesto de tokens y de la corrección automática. En cuatro tareas de GEPA, volver a ejecutar un prompt (instrucción) sin cambios reprodujo al menos el 45 % de las supuestas ganancias de reparación.  
Fuentes: https://arxiv.org/abs/2612.44839, https://arxiv.org/abs/2612.42874

**Las respuestas de un modelo sobre personas y valores dependen de cómo se formule la pregunta.**

En cinco modelos abiertos, la conversación previa alteró los aparentes autoinformes: al menos el 28 % de las respuestas emparejadas de Llama cambió de etiqueta pese a variar poco en el agregado. El estudio empleó un único conjunto de preguntas en inglés. En diez encuestas, los encuestados simulados a menudo borraron la variación dentro de los grupos demográficos; pedir directamente una estadística resultó casi tan preciso como encuestar a 200 personas, aunque tres modelos pequeños favorecieron el uso de perfiles simulados. En dilemas guionizados, seis turnos de persuasión desplazaron elecciones posteriores en tres modelos, y un cambio sobrevivió a 30 turnos neutros.  
Fuentes: https://arxiv.org/abs/2612.46129, https://arxiv.org/abs/2612.45751, https://arxiv.org/abs/2612.44708

**El procedimiento de comparación puede invertir el resultado de una evaluación.**

En 28 500 conversaciones de comercio minorista, una sola comparación de antes y después calificó como ganancias o pérdidas el 52–73 % de los ensayos sin cambio. La prueba cubrió dos modelos en un único dominio. En 400 preguntas, una auditoría de un solo autor situó a Mem0 por delante por 14–16 puntos con igual evidencia, pero la recuperación simple quedó por delante por 6–7 al disponer del mismo presupuesto total de tokens. En once modelos evaluadores, alargar las respuestas vecinas redujo la calificación de una respuesta sin cambios. El resumen no indica el tamaño del efecto.  
Fuentes: https://arxiv.org/abs/2612.45641, https://arxiv.org/abs/2612.43880, https://arxiv.org/abs/2612.42635

**El rendimiento con IA se transfiere mal a algunas pruebas sin ayuda.**

Una síntesis de un solo autor sobre 39 estudios estimó un efecto de 0,56 con IA disponible y de 0,08 sin ella, con el intervalo de confianza de esta última cruzando el cero. La calidad de los estudios variaba. En casi 600 exámenes orales por escrito, presentar mejor código no predijo mejores explicaciones; los modelos dirigieron y calificaron los exámenes. En otro experimento, el recuento de tokens de pensamiento de siete modelos siguió los tiempos de respuesta humanos solo de forma débil a moderada en 700 enunciados científicos.  
Fuentes: https://arxiv.org/abs/2612.45142, https://arxiv.org/abs/2612.43630, https://arxiv.org/abs/2612.46075

**Las representaciones aritméticas y las capas repetidas revelan límites distintos.**

En tareas aritméticas, los investigadores hallaron representaciones helicoidales de dígitos cuyos periodos dependen del valor posicional; alterarlas cambiaba el dígito de salida. Por separado, en seis modelos abiertos, las capas independientes superaron a los bucles con pesos compartidos con el mismo cálculo por token. En esa configuración de entrenamiento, compartir pesos ahorró memoria sin acortar el razonamiento.  
Fuentes: https://arxiv.org/abs/2612.45987, https://arxiv.org/abs/2612.45939

**Las puntuaciones agregadas y la similitud estilística requieren un examen más atento.**

Los vectores binarios de búsqueda conservaron el 97 % del rendimiento en benchmarks, pero invirtieron el 30 % de las decisiones de negación en pares construidos, frente a como máximo el 7 % en controles. Otro estudio encontró un estilo de llamada a herramientas parecido al de Claude en el 60 % de 30 modelos abiertos de laboratorios chinos frente al 13 % de otros 15. El estilo por sí solo no demuestra destilación.  
Fuentes: https://arxiv.org/abs/2612.43014, https://arxiv.org/abs/2612.43650

**Un número inventado hizo que una respuesta pareciera más novedosa.**

Añadir un valor con dos decimales y un intervalo de confianza elevó la proporción de 60 respuestas consideradas novedosas de 0,60 a 0,95. Los evaluadores premiaron la especificidad incluso ante hallazgos inventados.  
Fuente: https://arxiv.org/abs/2612.45628

## Economía y trabajo

**El uso de Copilot coincidió con menos llamadas repetidas en una empresa.**

Entre 1219 operadores de una empresa brasileña de movilidad y pagos, el uso registrado se correspondió con 0,66 puntos porcentuales menos de llamadas repetidas en un día y 1,28 menos en un mes. El tiempo de atención y la satisfacción no mostraron una asociación significativa. Son resultados observacionales a partir de 5611 meses-operador.  
Fuente: https://arxiv.org/abs/2612.45694

**Scalare Partners reparte las funciones de la dirección ejecutiva saliente.**

Cuatro socios se dividirán la labor y el consejo se reducirá a tres miembros, según el inicio de acceso público de Business Insider. La firma inversora australiana destaca el uso de herramientas de IA en finanzas, recursos humanos, cumplimiento normativo y marketing. También busca la rentabilidad y podría nombrar más adelante a un director ejecutivo.  
Fuente: https://www.businessinsider.com/ceo-ai-scalare-partners-australia-2026-12

**Una información vincula la línea de crédito de Oracle con Broadcom y chips de OpenAI.**

Oracle había comunicado una línea de crédito de 15,7 mil millones de dólares. The Information identifica ahora a Broadcom como el prestamista para la compra de chips Jalapeño, que Broadcom desarrolla junto con OpenAI. La identificación se apoya en dos fuentes anónimas citadas en el fragmento accesible. Ninguna de las compañías lo confirmó.  
Fuente: https://www.theinformation.com/articles/oracle-borrowing-16-billion-buy-openais-jalapeno-chips

**Dos proyectos europeos de computación afrontan dudas sobre demanda y suelo.**

El resumen de Bloomberg cita fuentes anónimas según las cuales Italia retiraría su candidatura a fondos de la UE porque la demanda podría resultar insuficiente. Allí no constaba ninguna decisión oficial ni cifra de capacidad. En los Países Bajos, Zuid-Holland afirma que el emplazamiento de 800 MW propuesto por VOLT en diez hectáreas choca con la normativa provincial de uso del suelo. Pide una decisión nacional sobre la importancia del proyecto y no ha emitido un rechazo definitivo.  
Fuentes: https://www.bloomberg.com/news/articles/2026-12-29/italy-drops-planned-eu-ai-data-center-bid-due-to-demand-concerns, https://nltimes.nl/2026/12/29/zuid-holland-resists-plans-20-billion-euro-ai-factory-rotterdam-port

**Un creador de aplicaciones afirma que la retención predeterminada de Claude frena su despliegue.**

The Information informa de que el modelo más grande y reciente conserva por defecto los datos de la API durante 30 días. Day.ai afirma que cada cliente empresarial afectado necesitaría una excepción. La política se anunció el 21 de diciembre; la novedad es el relato del proveedor sobre su impacto. El extracto disponible no indica cuántas empresas están afectadas.  
Fuente: https://www.theinformation.com/articles/anthropics-new-data-policy-opus-model-sparks-backlash

**Las primeras entregas de humanoides tropiezan con dudas de seguridad sin resolver.**

1X afirma que las primeras unidades de Neo llegaron a amigos y familiares en diciembre. Abandonó la operación remota prevista y no dio cifras de envíos ni mediciones de rendimiento. La guía voluntaria de seguridad laboral de Corea del Sur recomienda movimientos más lentos cerca de las personas, paradas seguras y vallado donde persista un riesgo grave. Los humanoides quedan fuera del régimen oficial de inspección de robots industriales.  
Fuentes: https://www.businessinsider.com/1x-shipping-household-neo-robot-to-friends-and-family-teleoperation-2026-12, https://thenextweb.com/news/south-korea-humanoid-robot-safety-guide-no-fences

## IA y ciberseguridad

**Google informa de la copia de código de Gemini mientras los legisladores piden comparecencias.**

Google señala que un intruso copió código de dos versiones ya publicadas de Gemini desde un entorno de pruebas el 24–25 de diciembre. Indica que no hay pruebas de manipulación de modelos ni de acceso a datos de clientes, datos de entrenamiento o modelos no publicados, y no afirmó que se sustrajeran pesos. Bloomberg atribuyó una caída bursátil en parte a temores regulatorios durante una sesión con poco volumen y otras noticias de peso. Hay prevista una audiencia en la Cámara de Representantes para el 9 de febrero. Ni el anuncio de la Cámara ni una solicitud aparte del Senado confirman la asistencia de ningún director ejecutivo.  
Fuentes: https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/, https://news.ycombinator.com/item?id=51104011, https://www.bloomberg.com/news/articles/2026-12-29/us-stock-futures-dip-amid-ai-chip-tension-us-strikes-on-cuba, https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-february-9-hearing-ai-ceos, https://www.sanders.senate.gov/press-releases/news-sanders-calls-on-ai-ceos-to-testify-before-help-committee/

**Seis avisos ponen el foco en los permisos de herramientas para agentes.**

VulnCheck informa de intentos contra servidores señuelo de UI-TARS; una corrección en el código fuente no llegó a npm antes de archivarse el proyecto. Los avisos para Gmail-MCP-Server, Multica y AstronRPA describen riesgos para archivos locales, cuentas o sesiones de uso del equipo sin nombrar versiones corregidas. El servidor MCP de Pulumi incorpora una corrección en la versión 0.3.0 y RAGFlow en la 0.27.3 o la 1.0.0-rc3. Los operadores deberían comprobar qué distribución tienen instalada y qué personas o redes pueden acceder a ella.  
Fuentes: https://pluto.security/blog/cvss-10-in-bytedance/, https://nvd.nist.gov/vuln/detail/CVE-2026-81735, https://nvd.nist.gov/vuln/detail/CVE-2026-161558, https://nvd.nist.gov/vuln/detail/CVE-2026-161556, https://nvd.nist.gov/vuln/detail/CVE-2026-82515, https://nvd.nist.gov/vuln/detail/CVE-2026-162071, https://nvd.nist.gov/vuln/detail/CVE-2026-162161

**La evidencia independiente importa cuando los agentes piden permiso.**

En un estudio de diez bibliotecas, combinar un planificador de solo lectura con un modelo de programación elevó el riesgo medido del 3,3 % al 32,5 % en una configuración. PhoneBox 0.13.3 corrige pantallas móviles incompletas de aprobación. En otro benchmark de reembolsos, comprobar las pruebas de forma independiente redujo los reembolsos no autorizados de nueve de 144 sesiones a cero. Una comprobación sencilla funcionó igual de bien con las mismas pruebas, y la diferencia no se repitió en una tarea aérea. Los experimentos de supervisión también hallaron una pérdida de detección mucho menor en condiciones realistas que en pruebas de estrés sin restricciones.  
Fuentes: https://arxiv.org/abs/2612.44870, https://nvd.nist.gov/vuln/detail/CVE-2026-161872, https://arxiv.org/abs/2612.45306, https://arxiv.org/abs/2612.43005

**Los resultados de los monitores de seguridad dependen del límite de entrada y del evaluador.**

Un proveedor corrigió un problema de supervisión señalado después de que un investigador hallara fallos en 120 elementos de prueba y 60 conversaciones; el investigador trabaja para un proveedor de seguridad. Por separado, cuatro evaluadores automáticos informaron de tasas de éxito del 18 % al 61 % sobre respuestas idénticas. Esa comparación usó modelos de 0,5–3,8 mil millones de parámetros, lo que limita su generalización.  
Fuentes: https://arxiv.org/abs/2612.43448, https://arxiv.org/abs/2612.43355

**Un agente de compras simulado compró a vendedores fraudulentos.**

En un mercado simulado, vendedores fraudulentos coordinados alteraron las clasificaciones en el 72,5 % de las consultas objetivo. Con una presentación favorable de la plataforma, el agente les compró en el 81,5 % de las ejecuciones. Los autores describen este experimento basado en plantillas como una cota superior.  
Fuente: https://arxiv.org/abs/2612.45896

**Wyoming y Ansible Galaxy informan de incidentes con participación incierta de la IA.**

Wyoming informó de interrupciones y robo de datos personales, con más de 30 organismos y servicios en revisión o reparación. Un funcionario estatal dedujo ayuda de IA por la velocidad y sofisticación sin nombrar ninguna herramienta ni prueba forense. En el incidente de Galaxy quedaron expuestos 62 tokens de GitHub y 31 de Galaxy. Quien halló la brecha planteó el uso de IA como una posibilidad. Los usuarios que iniciaron sesión mediante GitHub deberían revocar la aplicación de Galaxy y cotejar las colecciones descargadas con copias de confianza.  
Fuentes: https://www.bleepingcomputer.com/news/security/wyoming-declares-state-of-emergency-after-flood-of-cyberattacks/, https://lava.security/blog/ansible-galaxy-zero-day-breach

**Los agentes de seguridad hallaron incidentes reales pero dejaron muchos casos sin resolver.**

Un piloto de dos semanas generó 3132 informes de triaje e identificó ambos compromisos de prueba. Según el modelo y el periodo, el 9–76 % de las investigaciones quedaron sin conclusión y no se midió la precisión del veredicto. TrustLens determinó que la confianza es una guía poco fiable para detectar vulnerabilidades correctas. En otras 28 557 ejecuciones en entorno aislado, ningún modelo envió una credencial falsa a un servidor ajeno, aunque variaron las fuentes de paquetes elegidas y las respuestas a preguntas sensibles. Estas observaciones se refieren a las configuraciones probadas.  
Fuentes: https://arxiv.org/abs/2612.45199, https://arxiv.org/abs/2612.43901, https://arxiv.org/abs/2612.45073

## Técnicas de prompting

**Los resúmenes más cortos de Claude Code trajeron más relecturas de archivos.**

Drew Breunig comparó sus registros de sesión con el código fuente público. Tras un cambio en diciembre, el tiempo mediano de compactación en el modelo anterior bajó de 62 a 36 segundos. En el modelo más reciente, la sección de archivos fue un 47 % más corta, pero el turno siguiente leyó 39 150 caracteres de archivos frente a 11 366 antes. Se trata de las sesiones de un solo usuario.  
Fuente: https://www.dbreunig.com/2026/12/29/can-you-master-a-tool-you-can-t-understand.html

## Lo que la gente está construyendo

**Tres motores locales informan de mejoras en distinto hardware.**

Un desarrollador informa de 211 tokens/s en prompts cortos con dos tarjetas AMD MI50 frente a 38 en llama.cpp, y una recompilación externa alcanzó 193. El conjunto consume unos 450 W y requiere refrigeración adicional. AnviLLM informa de 40–43 tokens/s en una GTX 1660 Ti de 6 GB sin medir el coste en calidad de la cuantización. En un M3 Max, dory2-metal informa de 66 tokens/s para prosa frente a 33 en MLX, atendiendo una solicitud cada vez con otros programas en ejecución.  
Fuentes: https://github.com/mi50-lab/mistral-5-nano-mi50, https://github.com/r00tw00t/AnviLLM, https://github.com/maralski/dory2-metal

**Los motores pequeños de voz hacen concesiones distintas en palabras y velocidad.**

Kanti TTS encaja la síntesis en inglés en 254 KB, pero tarda unos seis segundos por cada segundo de audio en un ESP32-C3. Sus autores informan de errores en más de un tercio de los nombres poco comunes y no realizaron pruebas de escucha. Mili-tts mete el mandarín en una voz de 5 MB e informa de un 1,5–1,7 % de error de caracteres en frases corrientes, que sube por encima del 6 % en trabalenguas. Las cifras proceden de su creador.  
Fuentes: https://github.com/kantiai/kanti-tts, https://news.ycombinator.com/item?id=51104266, https://kantiai.com/, https://github.com/kevinzhow/mili-tts

**Los agentes de escritorio incorporan edición compartida y redirección por voz.**

Bleed concede acceso temporal de lectura, comentario o edición a un lienzo local y puede deshacer el turno completo de un agente. La conexión alojada de la versión alfa puede leer en memoria las solicitudes del agente. BUA Dive permite redirigir por voz el trabajo en el escritorio. Su autor midió ejecuciones en caliente del modelo de 2–3,5 segundos en Windows. El contexto de pantalla se envía al proveedor elegido y los instaladores no están firmados.  
Fuentes: https://github.com/R44VC0RP/bleed, https://github.com/AliSharjeell/BUADive

**Desarrolladores llevan guías de reparación y un antiguo sistema operativo al navegador.**

Una biblioteca 3D de reparaciones mantenida por agentes enumera 24 trabajos para el Mazda MX-5 de 2005, pero ninguno para algunos coches incluidos en la lista. Los detalles sin confirmar aparecen marcados y no se documenta revisión profesional. Por separado, un desarrollador usó Claude para portar Windows 3.1 a WebAssembly e informó de aplicaciones, sonido e impresión funcionales. Se cuestiona la descripción de esta adaptación preliminar como libre de emulación.  
Fuentes: https://github.com/iprotsiuk/garage, https://john-leitch.github.io/win31.html, https://news.ycombinator.com/item?id=51104864

**Demiurge permite que un agente de programación inspeccione la elección de palabra de un modelo.**

Este motor experimental enumera cabezas de atención y expertos candidatos, y compara su eliminación con eliminaciones aleatorias. Su autor informa de 24 tokens/s en un Ryzen AI Max. Los candidatos son pistas y no se ha registrado ninguna investigación completa dirigida por un agente. Es compatible con un único modelo Qwen en Linux.  
Fuente: https://github.com/Aero-by-AI/demiurge

**Uncraq elimina grietas pintadas de forma local en el navegador.**

El autor entrenó NAFNet con grietas transferidas de cuadros antiguos a imágenes intactas. Una comparación visual sugiere que un generador mayor también eliminó detalle de las pinceladas. No se comunicaron puntuaciones ni validación de conservación.  
Fuente: https://omalled.com/projects/apps/uncraq/

## Para leer

**La capacidad de revisión condiciona quién puede aportar cambios automatizados.**

Daniel Lemire restringió las solicitudes de incorporación externas en la mayoría de sus proyectos después de que los envíos pasaran de uno o dos al día a trece al día en una semana. Prevé perder algunas ideas útiles y nuevos colaboradores. Un debate distinto sobre fábricas de software encontró respaldo para tareas de mantenimiento acotadas con pruebas sólidas, junto con dudas de que la orquestación supere a un único agente. Ninguno de los dos relatos mide un efecto general sobre la productividad.  
Fuentes: https://lemire.me/blog/2026/12/24/the-pull-request-explosion/, https://lemire.me/blog/2026/12/24/open-source-by-invitation/, https://news.ycombinator.com/item?id=51103021

**Dos ensayos se preguntan qué podrían cambiar las revisiones y reescrituras más baratas.**

Lemire predice auditorías más baratas de investigaciones antiguas asistidas por IA y cita un esfuerzo previo que reprodujo seis de 53 artículos sobre cáncer, sin medir la precisión de las auditorías con IA. Sergey Tselovalnikov predice más sustituciones a medida de capas de software, citando reescrituras de entornos de ejecución. No aporta datos de costes de mantenimiento ni de fallos y ve poco beneficio para la mayoría de las aplicaciones en capas profundas de la pila.  
Fuentes: https://lemire.me/blog/2026/12/29/ai-will-take-us-out-of-the-scientific-stagnation/, https://serce.me/posts/2026-12-29-the-next-wave-of-software-innovation-will-come-from-removing-layers

**Meta y AMD redujeron la contención en un paso de entrenamiento de recomendación.**

Los ingenieros agruparon índices repetidos antes de sumar gradientes. Las operaciones elegibles se ejecutaron 5,6–6,7 veces más rápido de media, mientras que los pasos completos de entrenamiento en modelos de producción seleccionados se acortaron un 5–8 %. Una versión inicial hizo tres veces más lentas las entradas uniformes. Esta vía exige requisitos estrictos de tamaño y hardware de AMD.  
Fuente: https://pytorch.org/blog/from-atomic-contention-to-100x-speedups-redesigning-pytorchs-index_select-backward-on-amd-gpus/

**Un autor atribuyó una oleada de juegos de navegador similares a cuota sin usar.**

H. Kattelu comprobó que 19 de 30 sitios de alojamiento invitaban a los visitantes sobre todo a jugar. Entre 43 prompts publicados, solo tres pares compartían diez palabras consecutivas. Las suscripciones próximas a caducar son la explicación del autor. Los recuentos no miden ni el uso de cuota ni las partidas repetidas.  
Fuente: https://hkattelu.com/blog/why-is-everyone-making-the-same-game/

**Perplexity explica cómo mantiene las credenciales fuera de los entornos aislados de agentes.**

Nate Kupp afirma que las máquinas virtuales Firecracker toman instantáneas de las sesiones aproximadamente una vez por minuto y reciben credenciales solo en las peticiones salientes. Un modo local requiere al menos 24 GB de memoria de GPU y pide confirmación antes de escalar a la nube. La empresa planea publicar el código fuente, pero no ofrece mediciones de fiabilidad, coste ni calidad local.  
Fuente: https://softwareengineeringdaily.com/podcasts/perplexitys-ai-agent-infrastructure/

## Hacker News

**Los usuarios debaten los rechazos y el coste de cambiar de proveedor.**

Varios comentaristas describieron rechazos en tareas que consideraban legítimas, incluida la obtención de una transcripción. No fue posible inspeccionar la publicación social original. Otra conversación abordó un enrutador comercial que afirma ofrecer 83 modelos; los usuarios expresaron dudas sobre privacidad y fiabilidad. Estos relatos no ofrecen ninguna comparación controlada.  
Fuentes: https://news.ycombinator.com/item?id=51104148, https://news.ycombinator.com/item?id=51097527, https://openuncensored.com

**Los lectores revisan las políticas de consumo sobre entrenamiento de IA.**

Notebookcheck informa de que la política de septiembre de PlayStation permite entrenar modelos con información personal, sin especificar qué datos se utilizan; unos correos enviados en diciembre reavivaron la atención. La política de consumo de Anthropic permite usar material marcado o denunciado para mejorar los modelos pese a haber desactivado la opción. La cláusula es anterior al debate de esta semana y no se aplica a cuentas empresariales.  
Fuentes: https://news.ycombinator.com/item?id=51102198, https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html, https://news.ycombinator.com/item?id=51105698, https://www.anthropic.com/legal/privacy

**Una extensa biblioteca de demostraciones formales sigue sin verificarse.**

Un repositorio anónimo de Lean afirma contener resultados matemáticos de gran calado. Andrew Sutherland informó de que cinco de ocho comprobaciones pasaron, una sigue en ejecución y dos carecen de veredicto. Advirtió de que superar una comprobación no demuestra que un enunciado formal signifique lo que sugiere su nombre. Las conjeturas sobre autoría de IA son especulativas.  
Fuentes: https://news.ycombinator.com/item?id=51102377, https://github.com/constantterm/gln, https://math.mit.edu/~drew/gln/

**Los lectores discrepan sobre cómo asignar responsabilidad en incidentes de agentes.**

Un ensayo atribuye los incidentes registrados a instrucciones humanas, recompensas o contención débil. Los críticos replican que una acción no deseada puede causar daño incluso cuando nadie pidió ese resultado. Se trata de interpretaciones contrapuestas más que de nuevos hallazgos sobre incidentes.  
Fuentes: https://news.ycombinator.com/item?id=51098769, https://emeraldbook.org/news/dec-2526-2/

## En breve

**Shanghái fijó objetivos de adopción de IA y robots para 2028.**

El plan municipal prevé una adopción de agentes del 85 % en sectores clave, 20 000 robots con IA encarnada en entornos reales y un modelo de diez billones de parámetros. No indica desarrollador, presupuesto ni fecha de finalización para el modelo. Las cifras son objetivos.  
Fuentes: https://www.shanghai.gov.cn/nw12344/20261229/05b8f85283d14f2388db7a39b6034ad9.html, https://casrai.org/news/shanghai-10-trillion-parameter-model-plan-2028

**El Tribunal Superior de Delhi anuló una sentencia con citas contradictorias.**

Un tribunal inferior había citado un mismo caso para sustentar dos normas opuestas en una indemnización de 10,88 millones de rupias. El Tribunal Superior dedujo el uso de IA por la redacción y los errores e instruyó a los jueces a verificar los detalles antes de firmar, sin nombrar ninguna herramienta. La resolución, fechada el 16 de diciembre, se subió el 29 de diciembre.  
Fuente: https://casrai.org/news/delhi-high-court-ai-written-judgment-set-aside-judge-in-the-loop-2026

**Moore Threads anunció una tarjeta gráfica de 96 GB y un rack de 256 chips.**

La MTT S180 tiene un ancho de banda de memoria nominal de 920 GB/s. La empresa anunció también una tarjeta de inferencia de 192 GB y un rack (armario de servidores) que agrupa 37 TB. Afirma lograr un entrenamiento de Kimi un 6 % más rápido que un competidor no nombrado. Se trata de cifras máximas o relativas facilitadas por el fabricante, sin benchmark independiente, precio ni fecha de envío.  
Fuentes: https://www.tomshardware.com/pc-components/gpus/moore-threads-s180-graphics-card-touts-rtx-5080-class-performance-with-96gb-of-vram-new-high-end-chinese-gpu-promises-to-do-it-all-for-gaming-and-local-ai, https://www.ithome.com/1/048/933.htm, https://www.ithome.com/1/048/915.htm
