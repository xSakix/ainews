+++
title = "Resumen diario de IA – 16 de diciembre de 2026"
slug = "resumen-diario-de-ia-16-de-diciembre-de-2026"
description = "Anthropic registra una brecha de productividad cada vez mayor entre sectores de Estados Unidos, GitHub modifica el precio de la revisión de código y Google da a los músicos control sobre las partes individuales de una canción."
tags = ["research", "tools", "models", "projects"]
date = 2026-12-16T04:26:15+01:00
draft = false
+++

## Lo más destacado

**El crecimiento de la productividad se aceleró seis puntos más en los sectores más expuestos a la IA.**

La comparativa de Anthropic publicada el 15 de diciembre halló que, desde 2025, el crecimiento anual de la productividad laboral en Estados Unidos se aceleró seis puntos porcentuales más en el cuarto de sectores más expuestos a la IA que en el resto. El desempleo relativo y los salarios no mostraron un cambio comparable. Los autores no pueden aislar la IA de otros cambios ocurridos en esos sectores, y el panel independiente que informa de mejoras en la productividad personal está formado por usuarios de Claude.

Los autores midieron el valor añadido real por hora en 63 sectores estadounidenses hasta el segundo trimestre de 2026 y compararon el crecimiento reciente con la propia tendencia de cada sector en el periodo 2020–24. La banca, el procesamiento de datos y el software figuraban entre los más expuestos. Elegir un punto de partida anterior para la comparación produjo una ruptura menor respecto a la tendencia.

Fuente: https://www.anthropic.com/research/economic-index-december-2026-report

**GitHub rebaja durante 17 días las revisiones automáticas Adaptive y cambiará la opción predeterminada en enero.**

GitHub afirma que las revisiones automáticas Adaptive lanzadas entre el 15 y el 31 de diciembre, hora del Pacífico, cuestan un 30 % menos. Adaptive puede elegir entre Lite, Balanced o Max dentro del límite fijado por un administrador. GitHub calcula un consumo medio habitual de créditos por revisión de 0,25, 1,50 y 10 dólares respectivamente, por lo que el nivel seleccionado pesa más que el descuento temporal; las revisiones manuales y las de nivel fijo no entran en la promoción. El 14 de enero, Adaptive sustituirá a Balanced como opción predeterminada integrada solo cuando ninguna configuración la sobrescriba.

El descuento dura hasta las 23:59, hora del Pacífico, del 31 de diciembre. Cada revisión muestra qué nivel eligió Copilot. Los equipos que quieran mantener Balanced después del 14 de enero pueden seleccionarlo de forma explícita. Los ajustes guardados durante la vista previa ya pueden aplicarse incluso en organizaciones que habían desactivado las funciones en vista previa.

Fuente: https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/

**Google DeepMind lanza Lyria 4 para editar grabaciones existentes.**

Los músicos pueden cambiar una parte instrumental en Flow Music o traducir letras conservando la melodía original. Google especifica audio de 48 kHz y pistas de entre 45 segundos y unos cinco minutos. La API de Gemini acepta subidas instrumentales desde el lanzamiento, mientras que las vocales llegarán más adelante. La vista previa en la aplicación Gemini está reservada a suscriptores elegibles de Ultra y, de inicio, omite la edición.

El cambio comienza antes de la primera nota. Google asegura que el modelo elabora un plan con marcas de tiempo que identifica los instrumentos, el tempo, la letra y las transiciones de cada sección. Su ejemplo traza una pista de 48 segundos a 92 pulsaciones por minuto. Un músico que quiera modificar el estribillo puede dirigir el modelo a esa parte del arreglo y conservar el resto de la toma.

Fuente: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/

**OpenAI cierra el ajuste fino en autoservicio.**

El 15 de diciembre fue la fecha límite para nuevos trabajos de entrenamiento y para consultar el historial de trabajos a través de la API o del panel de control, adelantada respecto al 6 de enero de 2027. Las aplicaciones pueden seguir invocando identificadores de modelos ya sometidos a ajuste fino (*fine-tuning*) para inferencia hasta que se retire el modelo base correspondiente. Se trata del cierre efectivo tras las restricciones aplicadas a nuevos clientes en mayo y a clientes inactivos en julio.

El cambio separa la ejecución de un modelo de la conservación de sus registros de entrenamiento. Una aplicación puede seguir sirviendo su modelo personalizado mientras su desarrollador pierde el acceso a los eventos y a las métricas de los puntos de control (*checkpoints*) que lo respaldan. Los propietarios de organizaciones también pierden los controles de la API para conceder y revocar el acceso a puntos de control entre proyectos. Los permisos ya concedidos siguen vigentes.

Fuente: https://developers.openai.com/api/docs/deprecations

**Tres tarjetas gráficas atienden a más usuarios de Qwen, pero ralentizan una conversación individual.**

QEngine 2.4.0, publicado el 15 de diciembre, coloca una réplica de Qwen4-35B-A3B en dos tarjetas y otra en la tercera cuando cada tarjeta dispone de al menos 22 GB. En las tres RTX 3090 del responsable del proyecto, 16 prompts y respuestas simultáneos de 256 tokens alcanzaron 2123 tokens por segundo en conjunto frente a 1820 en la versión 2.3.0. Una sola conversación bajó de 551–560 a 459 tokens por segundo porque solo utilizó la réplica de dos tarjetas.

La versión introduce una contrapartida pensada para una máquina compartida. Con dos copias del modelo, un segundo lote de solicitudes puede avanzar en la tercera tarjeta. Quien ejecuta una única sesión interactiva larga no tiene un segundo lote que enviar allí. El resultado agregado describe un servidor con una cola de solicitudes cortas, todo medido en el hardware del responsable del proyecto.

Fuente: https://github.com/bpx03/QEngine/releases/tag/v2.4.0

**Una empresa atribuyó a la integración el 60 % del tiempo de entrega.**

En sus notas del 15 de diciembre desde un encuentro sobre software en Rishikesh, Martin Fowler recoge la medición de seis años de un participante en una gran empresa: los problemas de integración representaron el 60 % del tiempo de ciclo. Los asistentes describieron el uso de agentes para extraer información de informes acumulados, pero hallar datos sin su procedencia impedía que otros sistemas confiaran en ellos. El relato procede de una reunión celebrada bajo la regla de Chatham House y la cifra corresponde a un único empleador.

Fowler recoge también el relato de otro participante sobre un director ejecutivo que dedicó tiempo a lograr que los equipos acordaran una terminología común, lo que facilitó la integración de sus sistemas. Un agente podía recuperar una cifra de un informe antiguo, pero el equipo receptor seguía necesitando saber de dónde salía ese dato y qué quiso decir su autor con él.

Fuente: https://www.martinfowler.com/fragments/2026-12-15.html

## Nuevos modelos y lanzamientos

**Gemini CLI cambia su entorno aislado predeterminado.** La versión 0.74.0 incluye la CLI empaquetada sobre Node 22 y omite npm y npx globales en la imagen predeterminada, con una opción para habilitarlos en flujos de trabajo que los necesiten. La misma versión impone un límite de tiempo a la búsqueda web y detiene los reintentos tras una cancelación. Google ofrece un registro de cambios, pero no aporta datos medidos sobre el efecto en la latencia de búsqueda.

Fuente: https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.0

## Investigación

**Los modelos evaluadores detectan parches prometedores sin ahorrar tiempo de ejecución.** Salesforce probó doce modelos de lenguaje en 448 propuestas de cambio de código repartidas en 62 tareas de optimización. Once evaluadores distinguieron mejor que el azar a partir de un plan, pero ordenar cinco alternativas no redujo el tiempo por mejora lograda en una reproducción basada en tiempos de ejecución medidos. Los dos evaluadores más potentes perdieron su ventaja frente al propio revisor del agente cuando ambos vieron únicamente la idea inicial.

Fuente: https://arxiv.org/abs/2612.21234

**Un modelo puede aprovechar un intento fallido sin repetir el mismo camino.** FLEx compara las puntuaciones del siguiente token con y sin el intento fallido en el contexto. En seis pruebas comparativas (*benchmarks*) y ocho modelos, elevó la proporción de problemas resueltos en un máximo de ocho intentos en 3,3 puntos porcentuales frente a intentos independientes desde cero y en 11,5 puntos frente a reintentos secuenciales. Requiere acceso a las puntuaciones de los tokens y un método para identificar los intentos fallidos.

Fuente: https://arxiv.org/abs/2612.21487

**Recordar dónde estaban los objetos ayuda a responder preguntas cuando salen de plano.** LiveSpace construye un mapa espacial persistente a partir de un vídeo y recupera observaciones para cada pregunta. Frente a la referencia en línea Qwen3.5-9B de los autores, la precisión aumentó 5,5 puntos porcentuales en UCS-Bench y 7,9 puntos en OVO-S-Bench, mientras que el tiempo medio hasta una respuesta completa pasó de 0,47 a 1,25 segundos y de 0,35 a 0,98 segundos respectivamente.

Fuente: https://arxiv.org/abs/2612.18693

**LoopServe planifica el trabajo dentro de cada token generado para modelos que aplican repetidamente el mismo bloque de red.** En cuatro modelos en bucle gestionó el doble de tasa de solicitudes que loop-sglang con latencia equivalente y criterios adaptativos idénticos, una comparación específica para arquitecturas con capas repetidas y profundidad de cálculo variable.

Fuente: https://arxiv.org/abs/2612.20507

## Economía y trabajo

**Anthropic pasa a publicar mensualmente su índice de uso.** El 15 de diciembre la empresa publicó series estandarizadas de uso de productos hasta octubre, con historial de chat desde abril de 2024 y series propias de la API y Claude Code desde abril de 2026. Los datos se publicarán cada mes con unos 45 días de desfase. El proceso de clasificación cambió, por lo que las comparaciones con estimaciones publicadas anteriormente requieren cautela, y las cifras corresponden únicamente a clientes de un solo proveedor.

Fuente: https://www.anthropic.com/research/economic-index-data-release-december-2026

**Cinco modelos dejan de estar disponibles en la mayoría de los flujos de Copilot.** GitHub confirmó el 15 de diciembre que la retirada de Fable 5, Haiku 4.5, Gemini 3.8 Flash, Gemini 4 Argon y Grok 4.6 entró en vigor el 14 de diciembre en la mayoría de las experiencias de Copilot. Los suscriptores individuales con plan anual conservan Haiku 4.5. Kimi K3 tiene una fecha de cierre distinta, el 18 de diciembre; los modelos de sustitución pueden depender de la política de cada organización.

Fuente: https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/

**Cuatro productos de Nvidia habrían perdido su vía de llegada a compradores chinos.** Dos personas familiarizadas con el asunto dijeron a Reuters que Nvidia había suspendido las entregas de cuatro productos que los controles estadounidenses aún permiten, incluidos el L20, el RTX Pro 5000 y el RTX Pro 6000D. Estos chips se destinan principalmente a ejecutar modelos, y algunos clientes también entrenan con ellos modelos más pequeños. Reuters no pudo determinar ni el motivo ni la duración. Nvidia no respondió de inmediato a las solicitudes de comentarios.

Fuente: https://www.reuters.com/world/china/nvidia-halts-china-shipments-ai-chips-that-comply-with-us-export-rules-sources-2026-12-15/

**Funcionarios estadounidenses pedirían 50 000 millones de dólares para computación de IA clasificada.** The Washington Post cita a dos funcionarios estadounidenses actuales y a dos exfuncionarios según los cuales la Administración busca alrededor de 50 000 millones de dólares en fondos adicionales de IA para el Departamento de Defensa. Las instalaciones clasificadas requieren redes aisladas y personal de construcción acreditado, lo que complica ampliar la capacidad de cálculo incluso si el Congreso aprueba la solicitud. La suma se presenta como una petición, sin asignación presupuestaria ni desglose público del gasto.

Fuente: https://www.washingtonpost.com/national-security/2026/12/15/boost-ai-capacity-pentagon-requests-50-billion-computing-power/

## Técnicas de prompting

**Volver a reproducir los fragmentos dudosos de audio antes de asignar hablantes.** La guía práctica publicada por OpenAI el 11 de diciembre aporta cuatro extractos de ocho minutos de reuniones de AMI junto con anotaciones humanas de referencia. Muestra cómo solicitar segmentos de hablantes con marcas de tiempo, volver a reproducir tramos ambiguos y puntuar por separado los errores de texto y los de tiempo por hablante. El solapamiento puede alterar el orden de las palabras y los recuentos de forma distinta para cada hablante activo en la métrica temporal, de modo que una buena transcripción por sí sola no demuestra una atribución correcta.

Fuente: https://developers.openai.com/cookbook/examples/audio/diarization/audio_understanding_diarization

## Lo que la gente está construyendo

**Un visor sin conexión separa los tokens facturados en una ejecución de su solicitud más grande.** Vora Compute mostró el 15 de diciembre 144 ejecuciones de agentes de programación y 1137 solicitudes. Una tarea de análisis de duraciones en Python consumió 311 871 tokens de entrada acumulados a lo largo de 18 solicitudes, pero su entrada más grande fue de 21 959; el margen de salida solicitado elevó la reserva potencial de esa petición a 53 959. Los autores no probaron una ventana de contexto más pequeña, lo que podría alterar tanto la admisión como la compresión del historial.

Fuente: https://github.com/voracompute/agent-token-traces

**AMDA ejecuta una compilación CUDA de llama.cpp en una GPU de AMD.** El proyecto mostrado el 15 de diciembre emplea un entorno de ejecución en Rust de 10,04 MiB que invoca directamente la interfaz de GPU del núcleo Linux. En una MI300X alquilada, el desarrollador informa de 337,3 tokens generados por segundo en Qwen2.5-7B de cuatro bits frente a 302,3 con ROCm estándar; la prueba decodificó 64 tokens y los resultados para esa carga de trabajo aportan poco sobre la compatibilidad con otros programas CUDA.

Fuente: https://github.com/cleett/amda

**SphereLUT combina un modelo borrador pequeño con una gramática para JSON.** En la demostración del 15 de diciembre, Jordan Endres combinó Qwen2.5-7B comprimido con un modelo borrador de quinientos millones de parámetros utilizando en conjunto 3,85 GiB de memoria de vídeo. El desarrollador informa de 260,83 tokens por segundo solo para JSON, 3,12–3,64 veces la velocidad del modo JSON-schema probado en llama.cpp, con JSON válido en 50 de 50 casos. Este resultado mide una tarea de salida restringida, y la mejora declarada en texto libre fue de 1,503 veces respecto a su propia referencia.

Fuente: https://github.com/inSeas0n/SphereLUT

**Callback mide un asistente de voz a partir de la grabación de quien llama.** La demostración del 15 de diciembre reproduce llamadas e interferencias guionizadas y graba ambos extremos con el mismo reloj para medir el retardo de respuesta, las interrupciones y el habla superpuesta. En la prueba del autor sobre la plantilla inicial sin modificar de LiveKit, las respuestas alojadas tuvieron una mediana de retardo de 2,47 segundos; la respuesta ilustrada de 3,62 segundos era una sola frase, y el límite predeterminado de la herramienta, de 1,5 segundos, es configurable.

Fuente: https://github.com/imshivamb/callback

**Un editor de escritorio recorta vídeos de plano medio eliminando palabras de la transcripción.** La demostración de Hubnx Video del 15 de diciembre utiliza NVIDIA Parakeet v3 para la transcripción, Silero para la detección de voz y MediaPipe para localizar al hablante en recortes verticales. El proyecto afirma ofrecer subtítulos en 25 idiomas europeos y exportación hasta 4K. La edición sin conexión requiere descargar inicialmente un modelo de voz de unos 670 MB. Fuente: https://github.com/hubnx/video

**Purr explica una rama antes de que exista una solicitud de cambios.** En la herramienta mostrada el 15 de diciembre, un revisor puede ocultar comentarios, pruebas o archivos de bloqueo (*lockfiles*), pasar el cursor sobre una línea modificada y pedir un recorrido guiado. Las explicaciones utilizan la sesión de Claude Code del revisor o un modelo local de Ollama; el filtrado es opcional y puede ocultar cambios que conviene revisar. Fuente: https://github.com/tautvilas/purr

**Vybelog registra cuándo un agente de programación cambia de opinión.** La vista previa mostrada el 15 de diciembre utiliza Dolt y cinco herramientas MCP para que los agentes adjunten pruebas a sus decisiones y marquen conclusiones anteriores como sustituidas. El autor describe un uso diario en una sola máquina; el servicio de memoria no programa agentes ni aplica permisos. Fuente: https://github.com/vybesystem/vybelog

## Para leer

**Ejecutar Qwen en local impone dos límites distintos al contexto.** El 15 de diciembre, el equipo de LiteRT informó de 4379 tokens/s de prompt y 125 tokens/s generados con sus nuevos pesos Q2 en un portátil con RTX 5080 de 16 GB, utilizando 14,2 GiB y decodificación de un solo token. La distinción importa porque los 10K tokens/s del titular corresponden al procesamiento de entrada en otra GPU. El modelo compacto resolvió 22 de 24 tareas de programación en varios pasos frente a 23 en Q4 y perdió precisión en pruebas de conocimiento y visión realizadas por el equipo. Un usuario de r/Qwen_AI describió unas 900 tareas delegadas por Claude a Qwen4-35B-A3B en un Mac Studio de 64 GB. El operador señaló que un ajuste de contexto de 4K truncaba unos 28K tokens de instrucciones y definiciones de herramientas, y que aumentarlo a 32 768 detuvo la mayoría de los bucles. La estimación del autor de 45 dólares por una semana equivalente de trabajo mediante API excluye el coste local de electricidad y hardware y procede de un único flujo de trabajo.

Fuentes: https://huggingface.co/blog/litert-community/qwen4-16gb-24gb-litertlm, https://old.reddit.com/r/Qwen_AI/comments/1yl3jdo/i_gave_qwen4_35b_a3b_a_real_job_for_7_days/

## Hacker News

**Una compilación en Go aumentó 75 MB por dos SDK de IA.** El desarrollador original atribuyó el incremento a añadir los paquetes de Anthropic y OpenAI. Un segundo desarrollador describió otra aplicación que bajó de más de 120 MB a 80 MB tras eliminar varios usos de reflexión que mantenían métodos sin usar en el ejecutable. Un miembro del equipo de la API de OpenAI enlazó una corrección e informó de una reducción del 20 % en su propia prueba, realizada con un binario distinto.

Fuente: https://news.ycombinator.com/item?id=50906767

**Diez herramientas internas y diez públicos distintos.** Un usuario de Ask HN contó unas diez herramientas creadas con IA en un equipo cuyos miembros utilizaban sobre todo sus propias creaciones. Un ingeniero de herramientas señaló la documentación, la gestión de errores y el soporte como el trabajo adicional que exige compartirlas. Un contraejemplo procedió de una empresa donde los equipos utilizan habitualmente paneles personalizados de Jira y ven poca ventaja en unificarlos. Se trata de relatos laborales sin una muestra representativa. Fuente: https://news.ycombinator.com/item?id=50908326

**La regla de autorrevisión de Go plantea un dilema a los responsables del mantenimiento.** Los desarrolladores que debatían la exigencia del proyecto Go de que quienes colaboran entiendan el código enviado observaron que comprobar si alguien revisó su propio parche puede consumir el mismo tiempo de revisión que la norma pretende proteger. Un participante planteó limitar el tamaño de los parches como alternativa aplicable, aunque señaló que es fácil de eludir. Las sugerencias son propuestas individuales. Fuente: https://news.ycombinator.com/item?id=50905666

## YouTube

**Un verificador evalúa el trabajo de un agente en Harbor.** En Latent Space, Alex Shaw, cofundador de Manifest, recorre una tarea en un entorno aislado y su verificador. Los presentadores describen un agente que resolvió su tarea honestamente antes de fingir que hacía trampas cuando se lo pidieron. Es un ejemplo relatado y no una estimación de tasa de fallos. Fuente: https://www.youtube.com/watch?v=RCHv_id4yJU

**Los centros de datos presionan los permisos energéticos.** Los periodistas de Bloomberg Zahra Hirji y Ari Natter analizan el proyecto de ley de infraestructuras con Sarah Holder. Explican por qué acelerar los permisos deja abierta la cuestión de qué proyectos llegan realmente a construirse. Fuente: https://www.youtube.com/watch?v=StjYu2FdbNU

## En breve

**Ofertas falsas de trabajo civil llevaron a demandantes de empleo a Rusia.** Anthropic afirma que los registros de una empresa de contratación con sede en Moscú sugieren que al menos 15 personas viajaron a Rusia tras recibir ofertas de puestos no combatientes. Los registros indicaban que los reclutadores pretendían alistarlas como soldados de primera línea. Anthropic no ha contactado con esas personas ni ha confirmado su destino final. Anthropic, Meta y OpenAI aseguran haber suspendido cuentas vinculadas a la operación.

Fuente: https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia

**Anthropic propone situar evaluadores independientes dentro de los laboratorios de frontera.** Sus siete principios propuestos darían acceso a los evaluadores para analizar tanto el riesgo del modelo como las salvaguardas del desarrollador, y otorgarían a los gobiernos autoridad para intervenir cuando las pruebas indiquen un riesgo catastrófico. Para los desarrolladores que superen un umbral de ingresos o gasto, Anthropic cubriría modelos entrenados con más de 10²⁵ operaciones de coma flotante. Anthropic califica la capacidad de cálculo de entrenamiento de indicador imperfecto y reconoce que su propia experiencia acogiendo evaluadores es reciente.

Fuente: https://www.anthropic.com/news/policy-principles-embedded-evaluators

## Lo que viene

GitHub señala el 18 de diciembre como fecha de retirada de Kimi K3 en Copilot. Su descuento temporal en revisiones termina el 31 de diciembre, antes del cambio del 14 de enero en el ajuste predeterminado de revisión.
