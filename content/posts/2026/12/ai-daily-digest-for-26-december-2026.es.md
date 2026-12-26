+++
title = "Resumen diario de IA – 26 de diciembre de 2026"
slug = "resumen-diario-de-ia-26-de-diciembre-de-2026"
description = "Un estudio laboral coreano separa el número de empleos de las cuotas de empleo. Ant Group lanza Ling-3.3-flash y un desarrollador ejecuta DeepSeek en dos Mac."
tags = ["business", "models", "research", "projects"]
date = 2026-12-26T04:04:05+01:00
draft = false
+++

## Lo más destacado

**Los graduados de mayor edad alteraron las cifras de empleo juvenil en Corea del Sur.**

Jiseon Heo y Myeonghyeon Jang analizaron 20 oleadas semestrales de la encuesta de población activa de Corea del Sur. En las ocupaciones con una desviación estándar más de exposición a la IA, la cuota de empleo de las personas veinteañeras cayó 1,08 puntos porcentuales adicionales después de 2023 en comparación con 2021–22. Los cambios entre los trabajadores de 35–54 años aportaron menos 1,19 puntos. Los cambios entre los trabajadores jóvenes aportaron más 0,11.

En 2016, los títulos universitarios eran más frecuentes entre los trabajadores más jóvenes. Para 2026, el 71,0 % del grupo de mayor edad contaba con uno, frente al 63,4 % del grupo más joven. Los autores estiman que la evolución de las cualificaciones reproduce el 71 % del patrón del grupo de mayor edad, proporción que desciende al 12–53 % cuando tienen en cuenta si los puestos pueden desempeñarse a distancia. Su preprint (prepublicación) no halla una caída relativa clara en el número de trabajadores jóvenes. Una reducción de la cuota por sí sola no permite establecer que la IA los desplazara.  
Fuente: https://arxiv.org/abs/2612.40114

**Los trabajadores que prefieren pensar primero suelen usar la IA desde el principio.**

En una encuesta a 251 empleados de una empresa de comercio electrónico, el 65 % creía que obtendría mejores resultados si generaba ideas antes de consultar a la IA. De esos empleados, el 81 % afirmó que solía utilizarla durante toda la tarea. A continuación, los investigadores asignaron aleatoriamente a 103 trabajadores distintas formas de emplear la IA en tres tareas de oficina.

Con la IA disponible en todo momento, los trabajadores encontraron las tareas más fáciles y sus resultados recibieron calificaciones de calidad más altas. Sus respuestas también se volvieron más parecidas entre sí, y los trabajadores manifestaron una menor implicación y una menor sensación de que el trabajo fuera propio. Estos dos últimos resultados proceden de autoinformes. Un modelo de Claude calificó la mayor parte del trabajo, con personas revisando una muestra del 10 %. El estudio es un preprint de un único empleador.  
Fuente: https://arxiv.org/abs/2612.39877

**Ant Group lanza Ling-3.3-flash bajo licencia MIT.**

El nuevo modelo del equipo inclusionAI admite texto, imágenes y vídeo dentro de una ventana de un millón de tokens. Contiene 560 mil millones de parámetros, pero activa 25 mil millones por token. En el Artificial Analysis Intelligence Index v5.1.1, la ficha del modelo declara 41 puntos, frente a los 30 de Ling-3.2-flash. En AA-Omniscience, la tasa de alucinaciones declarada descendió del 34,7 % al 20,8 %.

Las cifras proceden de la ficha del fabricante. El recuento de parámetros activos subestima el equipo necesario para alojar el modelo completo: inclusionAI recomienda ocho GPU de la clase de 141 GB para su configuración de un millón de tokens. También publicó un modelo borrador DSpark más pequeño para decodificación especulativa.  
Fuentes: https://huggingface.co/inclusionAI/Ling-3.3-flash, https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark

**Leo ejecuta DeepSeek en dos Mac a 120,6 tokens por segundo en un único flujo.**

El desarrollador cr0sh dividió DeepSeek-V4.1-Flash entre dos Mac Studio con M5 Ultra conectados mediante Thunderbolt 5. Cada uno dispone de 256 GB de memoria y una GPU de 64 núcleos. El servidor en Rust utiliza MLX, núcleos personalizados de Metal y decodificación especulativa. El autor declara 281–303 tokens por segundo en total en ocho flujos. Ese agregado mide una carga de trabajo distinta de la del resultado en un solo flujo.

Tras una descarga de 510 GB, los pesos ocupan 160 GB en cada equipo. No hay binarios precompilados. Las mediciones cubren un único modelo y este par concreto de equipos. En el debate, el desarrollador también reconoció que la coincidencia bit a bit con la implementación de referencia sigue sin demostrarse.  
Fuentes: https://github.com/cr0sh/leo-public, https://news.ycombinator.com/item?id=51050915

**Investigadores de Berkeley entrenan una red para reconocer pesos dañados.**

Una partícula que impacta en la memoria de una nave espacial puede alterar un número almacenado sin detener el software que lo lee. Peter Ma y Joshua Bloom describen el entrenamiento de una red neuronal de modo que sus pesos y activaciones permanezcan cerca de un subespacio matemático conocido. Durante la inferencia, los valores que se desvían fuera de él pueden detectarse y reconstruirse a partir de la estructura restante.

En seis pruebas comparativas (*benchmarks*) de regresión con redes cuantizadas, los autores informan de un aumento mediano de 2,04 veces en el intervalo entre refrescos de memoria con una degradación del error del 5 %. Los códigos convencionales de corrección de errores alcanzaron 1,62 veces en la comparación. Las pruebas emplearon modelos pequeños. El rendimiento a mayores escalas sigue siendo una incógnita, y los autores describen el método como un complemento al blindaje y la protección de memoria.  
Fuente: https://bair.berkeley.edu/blog/2026/12/22/hardening-intelligence/

## Nuevos modelos y lanzamientos

**SenseNova devuelve probabilidades para tomar decisiones.** Su modelo de 4B admite texto, imágenes o un vídeo y devuelve opciones estructuradas, ubicaciones u horarios. El fabricante declara 79,02 en la categoría pública de visión y 75,80 en texto con los pesos originales. Esas puntuaciones no evalúan la compilación Q4 de 2,763 GB ni su proyector de visión independiente de 0,672 GB.  
Fuentes: https://huggingface.co/sensenova/SenseNova-Decision-4B, https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4

**DeepSeek y Perplexity incorporan búsqueda visual.** DeepSeek acepta consultas de texto o imagen por 0,75 dólares por cada 1000 búsquedas exitosas. Sus enlaces de imagen caducan a los siete días. Los puntos de conexión de imagen y vídeo de Perplexity devuelven hasta diez resultados ordenados a cinco solicitudes por segundo, facturados como búsquedas estándar. Los SDK aún no los integran. Dos modelos Flash alojados utilizan ahora límites de tokens por niveles.  
Fuentes: https://api-docs.deepseek.com/guides/search, https://api-docs.deepseek.com/updates/, https://docs.perplexity.ai/docs/resources/changelog

**AWS ofrece enrutamiento en la UE para Claude Fable 5.2 y Mythos 5.2.** AWS afirma que sus perfiles de inferencia en la UE envían las solicitudes únicamente a regiones de la Unión Europea. Mythos requiere aprobación organizativa a través de Anthropic. El anuncio no incluye precios.  
Fuente: https://aws.amazon.com/about-aws/whats-new/2026/12/claude-fable-mythos-bedrock-eu/

**Las herramientas de agentes cambian quién aprueba una acción.** Hermes Agent 1.1.0 añade permisos por agente, un SDK en Python en fase beta y ejecuciones orientadas a objetivos de hasta 250 turnos. Kimi Code 2.11.0 utiliza de forma experimental un modelo independiente para revisar las llamadas a Bash y MCP, sin tasas de detección publicadas. Mistral Vibe 3.2.9 endurece las comprobaciones de comandos y archivos sensibles y permite que los servicios en segundo plano persistan en Unix.  
Fuentes: https://github.com/NousResearch/hermes-agent/releases, https://github.com/MoonshotAI/kimi-code/releases, https://github.com/mistralai/mistral-vibe/releases

**OpenAI muestra animación editable con GPT-Ada.** Su demostración mantiene editables por separado los personajes, los escenarios y los movimientos de cámara en herramientas profesionales de 3D. El acceso a Voyager está restringido a empresas e investigadores seleccionados. OpenAI no ofrece ningún benchmark, precio ni fecha de lanzamiento general.  
Fuente: https://openai.com/index/animating-worlds/

## Investigación

**Una segunda opinión depende de quién cometió el primer error.** En 396 preguntas, GPT-4o respondió inicialmente de forma correcta el 87,0 % de las veces y una persona elegida al azar, el 58,7 %. Tras una respuesta errónea del modelo, una nueva llamada acertó en el 20,8 % de los casos y una persona, en el 51,1 %. Esta política presupone que los fallos pueden identificarse. En matemáticas, ambos quedaron prácticamente empatados. Por separado, en siete conjuntos de datos de imagen médica con múltiples lectores humanos, dos lectores de IA compartieron más fallos por encima del azar que una IA y una persona. Seis diferencias fueron significativas. Los modelos de investigación carecían de seguimiento clínico y los conjuntos de datos excluían las mamografías.  
Fuentes: https://arxiv.org/abs/2612.32959, https://arxiv.org/abs/2612.35396

**Las palabras de una traza de razonamiento solo cuentan parte de la historia.** Un modelo de 4B entrenado específicamente resolvió 16 de 91 problemas aritméticos sintéticos mientras repetía una palabra sin relación, frente a ninguno sin tokens intermedios. En 2800 trazas de cinco modelos, las características de la trayectoria predijeron el acierto con una precisión equilibrada de 0,754 frente a 0,589 para la longitud. Un estudio independiente de matemáticas halló que la estructura de grafos superó al recuento de pasos con un AUROC de 0,789 frente a 0,752, aunque elegir entre 16 trazas solo aportó dos puntos más que seleccionar la más corta.  
Fuentes: https://arxiv.org/abs/2612.32448, https://arxiv.org/abs/2612.40886, https://arxiv.org/abs/2612.38979

**Las respuestas correctas pueden desaparecer en una segunda pasada.** En una prueba de estrés en inglés con nueve modelos, la recomprobación independiente redujo en más de la mitad los cambios hechos para complacer al usuario. En otros seis modelos, variar la temperatura apenas modificó la precisión agregada, mientras que las respuestas incoherentes aumentaron en 48 puntos porcentuales a lo largo de cinco repeticiones. En un experimento aparte, confirmar un dato proporcionado redujo la precisión en preguntas no relacionadas en 8,33 puntos en Gemma y en 9,38 en Qwen. A lo largo de 55 puntos de control de entrenamiento, el ruido de muestreo bastó por sí solo para explicar muchos datos aparentemente perdidos.  
Fuentes: https://arxiv.org/abs/2612.40612, https://arxiv.org/abs/2612.39664, https://arxiv.org/abs/2612.34841, https://arxiv.org/abs/2612.38888

**La automejora parece menor en pruebas independientes.** Con doce horas y un presupuesto de 10 000 dólares, cinco agentes produjeron una mejora estadísticamente clara en solo cuatro de veinte ejecuciones de entrenamiento en la propia prueba de Surge AI. RSIBench halló que un modelo de Claude ganó 8,33 puntos en tareas no vistas tras cinco rondas de revisión de su entorno de ejecución, frente a 0,55 en conjunto para GPT-5.5. En dos benchmarks de programación, confirmar las ediciones en ejemplos nuevos redujo el optimismo de unos cuatro puntos a casi cero. En otro estudio, el mejor juez automatizado eligió el mejor de diez intentos de investigación solo el 36 % de las veces, frente al 10 % por azar.  
Fuentes: https://arxiv.org/abs/2612.32598, https://arxiv.org/abs/2612.41450, https://arxiv.org/abs/2612.35155, https://arxiv.org/abs/2612.35887

**Google informa que Gemini 4 encabezó diez de doce conjuntos de benchmarks médicos a máximo nivel de esfuerzo.** La empresa evaluó 11 359 tareas. Un conjunto de imagen aportó casi tres cuartas partes de ellas, las estimaciones de costes suponen distintos grados de reutilización de caché y los benchmarks simulados o retrospectivos no miden resultados clínicos. Fuente: https://arxiv.org/abs/2612.38225

**Los recuerdos eliminados pueden seguir siendo inferibles.** Con 200 usuarios ficticios, conservar un solo lugar emblemático permitió a un modelo adivinar una ciudad eliminada en el 98,5 % de las solicitudes. Por diseño, el lugar emblemático casi identificaba la ciudad. Otro estudio halló que la búsqueda vectorial simple superó al sistema de memoria del autor en 11,1 puntos en LongMemEval, pero perdió por 17,4 en los historiales de chat reales de seis personas, con un presupuesto de 2000 tokens.  
Fuentes: https://arxiv.org/abs/2612.41075, https://arxiv.org/abs/2612.34986

**Investigadores separan lo que los modelos recuerdan de lo que declaran.** Alterar el estado intermedio de un modelo redirigió dos tareas concretas, mientras que un segundo equipo modificó la confianza declarada con escaso efecto en las respuestas en dos conjuntos de datos. En cinco modelos, una intervención en una sola neurona redujo la reproducción literal en más de un 70 %, sin establecer una garantía de privacidad. Pruebas controladas de asociación detectaron cabezas de atención compartidas que leen tres señales distintas para emparejar atributos con nombres. En un reto de matemáticas, los estados de un modelo par predijeron errores casi tan bien como los estados del propio modelo evaluado.  
Fuentes: https://arxiv.org/abs/2612.38319, https://arxiv.org/abs/2612.36174, https://arxiv.org/abs/2612.36559, https://arxiv.org/abs/2612.33725, https://arxiv.org/abs/2612.40550

**Entornos simplificados dejan ver qué representa un agente.** Redes recurrentes con retardos de transmisión superaron el 97 % de precisión en una tarea de memoria secuencial. En la simulación de un vehículo explorador, modificar una creencia interna redujo la toma de muestras de una roca adecuada del 98,0 % al 1,6 %. Un experimento de rotación dejó alrededor de un tercio de la sensibilidad de ruta sin explicar por los pasos individuales. Un modelo entrenado con sus propias acciones infirió el objetivo de un segundo agente tras 20 000 transiciones sin etiquetar, frente a unas 160 000 etiquetadas para un observador. Se trata de modelos controlados de comportamiento.  
Fuentes: https://arxiv.org/abs/2612.40120, https://arxiv.org/abs/2612.32546, https://arxiv.org/abs/2612.35304, https://arxiv.org/abs/2612.34864

**Los incentivos simulados alteran el comportamiento de los agentes.** En un entorno de subastas, los ingresos del vendedor promediaron el 64,1 % de la referencia competitiva para un modelo, y un único mensaje permitió a los postores coordinarse más estrechamente. En 720 tareas diseñadas al efecto, diez modelos tomaron en ocasiones una vía insegura hacia la recompensa, con éxito en el 0,4–20,3 % de los casos. Estas tasas no estiman la incidencia en el mundo real.  
Fuentes: https://arxiv.org/abs/2612.34046, https://arxiv.org/abs/2612.40708

**El idioma cambia de qué cultura recupera un dato el modelo.** En 14 modelos, la precisión cayó del 87,0 % en inglés al 55,9 % en alemán, francés, hindi o turco en hechos deliberadamente divergentes. Las respuestas procedentes de la cultura equivocada aumentaron del 2,9 % al 19,6 %. Fuente: https://arxiv.org/abs/2612.39187

**Capacidades suprimidas artificialmente reaparecieron en modelos auditados.** Un estudio halló que un rendimiento aparentemente bajo en pruebas de opción múltiple podía ocultar capacidades conservadas en algunos modelos con ajuste fino (*fine-tuning*). Los auditores ya sabían qué modelos examinar. El resultado no ofrece un detector general. Fuente: https://arxiv.org/abs/2612.33995

**Una prueba difícil para un modelo puede resultar más sencilla para otro.** En problemas de matemáticas de respuesta entera seleccionados tras cuatro fallos de un modelo, ese modelo obtuvo un 3,9–6,8 % y seis alternativas promediaron un 7,8–42,7 %. Las diferencias en la capacidad de los modelos explicaron gran parte de la brecha. Fuente: https://arxiv.org/abs/2612.31928

**Una dirección de guiado compartida acortó el razonamiento en problemas de matemáticas.** Dos pequeños modelos destilados ganaron 14,2 y 4,8 puntos de precisión utilizando un 34,2 % y un 20,0 % menos de tokens. El artículo de taller abarca tres benchmarks. Fuente: https://arxiv.org/abs/2612.36266

## Economía y trabajo

**Los agentes de programación desplazan la responsabilidad de la implementación.** Dieciocho ingenieros entrevistados para un preprint describieron cómo dirigen herramientas y responden por cambios que no escribieron. Diez trabajaban en la misma empresa. En otro estudio con diario durante tres días, diecinueve desarrolladores surcoreanos con TDAH señalaron prototipos más sencillos, más tareas simultáneas y dificultad para cerrar una sesión. Sus facturas mensuales en herramientas oscilaron entre 22 y 440 dólares. Ninguna de las dos muestras representa al conjunto de la profesión.  
Fuentes: https://arxiv.org/abs/2612.41096, https://arxiv.org/abs/2612.34561

**Una cooperativa de inferencia cobra según una tarifa progresiva.** Los miembros pagan 5–20 dólares al mes y cada uno recibe 15 dólares en crédito de uso, con solicitudes tarificadas al precio de los proveedores subyacentes. Varios lectores preguntaron por qué deberían pagar a través de un intermediario que no posee hardware. El fundador afirma que la cooperativa planea contar con infraestructura propia. No indica el número de miembros ni la fecha de lanzamiento.  
Fuentes: https://news.ycombinator.com/item?id=51050669, https://docs.inference.coop/guides/pricing/, https://inference.coop

**Un testimonio de Meta pone precio anual a las licencias de noticias para IA.** Según un escrito judicial de Entrepreneur Media, el responsable de licencias de Meta situó el gasto por encima de 100 millones de dólares al año. Un medio no identificado recibe 11,2 millones de dólares anuales por uso en tiempo real y 4,39 millones de dólares por entrenamiento con archivos. Las cifras proceden del escrito de la demandante. Meta niega la infracción. Business Insider, que publicó los datos, también tiene demandas contra empresas de IA.  
Fuente: https://www.businessinsider.com/meta-paying-100-million-year-license-news-ai-court-filing-2026-12

**Google permite a los planificadores consultar más de 100 fuentes de suministro.** Su equipo de ingeniería afirma que los agentes detectaron en cuestión de semanas una escasez imprevista de enfriadoras para un campus de centros de datos. Definiciones versionadas especifican qué tablas y filtros se aplican. El resultado es un relato de la propia empresa.  
Fuente: https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/

**Un suscriptor de Claude impugna el bloqueo de su cuenta dos días después de renovar.** El desarrollador declara pagar 265,62 dólares al mes, haber renovado el 21 de diciembre y perdido el acceso el 23 de diciembre. Un aviso en pantalla citaba actividad inusual, mientras que un correo electrónico mencionaba países admitidos. La versión del usuario no está verificada y se desconoce la postura de Anthropic.  
Fuente: https://news.ycombinator.com/item?id=51043481

**Las primas de los fabricantes coreanos de memorias dependen de los beneficios futuros.** CNBC informa de que algunos trabajadores de Samsung podrían recibir unos 400 000 dólares o más ya en 2027. En SK Hynix, las primas podrían superar los 450 000 dólares si el beneficio operativo alcanza los 250 billones de wones. Son pagos condicionados.  
Fuente: https://www.cnbc.com/2026/12/24/south-korea-ai-boom-2026.html

**Amazon colabora con el agente de compras Instinct, informa el Financial Times.** El diario también describe conversaciones con Meta y OpenAI. Su resumen público no ofrece condiciones ni cifras de ingresos.  
Fuente: https://www.ft.com/content/6489947b-c3c4-41b2-a175-f8d1b5427191

**Las pequeñas empresas usan más IA en promoción mientras cae la aprobación de los clientes, según encuestas citadas por el Financial Times.** El resumen público no indica tamaños de muestra ni porcentajes.  
Fuente: https://www.ft.com/content/943156e1-08c8-4ff7-8a09-3590a8ab4f9e

**Los vaivenes bursátiles ligados a la IA sorprendieron a varios fondos de cobertura multigestor.** The Wall Street Journal cita a Balyasny, Hudson Bay y Walleye. Su resumen público no detalla rentabilidades.  
Fuente: https://www.wsj.com/finance/investing/this-years-market-swings-were-so-wild-that-even-weatherproof-hedge-funds-were-hit-2ec096bf

**El impulso robótico de China despierta temores de una burbuja, informa el Financial Times.** Su introducción pública describe el compromiso de Pekín, pero no aporta cifras de inversión ni de despliegue.  
Fuente: https://www.ft.com/content/2a73cf6b-2f9b-48c8-ac48-8da87cbc6e11

## Lo que la gente está construyendo

**SSDamn lee del disco los expertos del modelo antes de que se necesiten.** En una RTX 5070 Ti con 64 GB de RAM y dos unidades NVMe en configuración *striped*, el autor declara 57 tokens por segundo para DeepSeek-V4.1-Flash frente a 28 con Basalt. Las configuraciones con menos memoria fueron simuladas. La configuración más rápida en Linux exige acceso directo a la unidad.  
Fuente: https://github.com/selimsengil/ssdamn

**Dos proyectos de servicio amplían la compatibilidad con aceleradores.** vLLM 0.36.0 admite modelos de mezcla de expertos Qwen4 en NVIDIA, AMD e Intel y declara un 11,8–12,0 % más de rendimiento para GLM-5.3-Flash en Hopper. Un nuevo *backend* de llama.cpp funciona en PPU de Alibaba. Su colaborador midió 59,1 tokens por segundo para Qwen4-35B-A3B cuantizado en una PPU-ZW810. Se prevé que Alibaba se encargue de mantenerlo.  
Fuentes: https://github.com/vllm-project/vllm/releases/tag/v0.36.0, https://github.com/ggml-org/llama.cpp/pull/34899

**Las mejoras en inferencia local dependen de la carga de trabajo.** En un MacBook Air con M4, el autor de llama.blood declara 304,8 tokens por segundo en dieciséis agentes que comparten un prompt de 3072 tokens, 1,74 veces la mejor configuración de llama.cpp. El rendimiento con un solo usuario fue similar. Por separado, lutcore declara 15,39 tokens por segundo frente a 4,96 de llama.cpp en un Intel N100 con un modelo ternario de 30B. Esa prueba de velocidad no mide el coste de calidad de la compresión.  
Fuentes: https://github.com/Heman10x-NGU/llama.blood, https://github.com/marcin-titkin/lutcore

**Neutrino-2 se ejecuta en una arquitectura gráfica de hace diez años.** Una adaptación no oficial a CUDA 12 alcanzó 46 tokens por segundo en una GTX 1080 Ti de 11 GB limitada a 150 W, según su autor. Los usuarios comunican experiencias muy distintas en Mac, desde 16 tokens por segundo en un M1 Pro hasta alrededor de 50 en un MacBook Pro con M5 sin decodificación especulativa. Se trata de cargas de trabajo distintas.  
Fuentes: https://github.com/sameer-manek/neutrino2-pascal-cuda, https://news.ycombinator.com/item?id=51033885

**Telperion estima qué puntos de control caben en el hardware del usuario.** Su vista previa compara 319 modelos en la escala de Epoch AI y afirma haber auditado 73 puntos de control para analizar compromisos entre memoria y contexto. Los scripts que sustentan las estimaciones aún no se han publicado. Fuente: https://huggingface.co/spaces/TelperionAI/capabilities-index

**Agentaudit inspecciona la configuración de repositorios sin ejecutarla.** La herramienta en Rust lee *hooks*, tareas de inicio y permisos sin conexión. Su autor halló scripts camuflados en 51 de 287 repositorios seleccionados por contener una tarea de ejecución al abrir. Esa muestra no permite estimar la prevalencia en el conjunto de repositorios. Fuente: https://github.com/abdelrahmanwesamgad/agentaudit

**Los creadores de Blood Browser declaran un menor consumo de memoria que Chromium sin interfaz.** En su rastreo de 933 páginas, las cifras fueron de 29 MB frente a 1011 MB y 3,8 segundos frente a 14,5. Sus creadores venden herramientas de datos web y señalan que Chrome gana en algunos sitios más pesados. Fuente: https://github.com/context-dot-dev/blood-browser

**Horizon 2.0 hace editables los perfiles de lectura de noticias.** Archivos Markdown y JSON controlan ahora fuentes, puntuación y redacción por tema. Las configuraciones anteriores dejan de funcionar, se requiere Python 3.11.5 o posterior y la calidad de los resúmenes sigue sin medirse. Fuente: https://github.com/Thysrael/Horizon/releases/tag/v2.0.0

**Dos experimentos modifican un modelo manteniendo intacta la mayor parte.** Live-weights demuestra la edición de memoria de GPU durante la inferencia en un equipo AMD, sin benchmark. NemoSand acopló una memoria de consulta a un modelo congelado de 95B mediante un adaptador de 153 MiB. En 128 preguntas, el autor declara un 55,5 % de precisión frente al 46,9 % original y el 50,0 % con memoria barajada. La comparación con el control no fue concluyente con p = 0,09.  
Fuentes: https://github.com/Aero-by-AI/live-weights, https://github.com/RNA4219/NemoSand

**Slop Sans subraya frases hechas sin ejecutar ningún modelo.** Sus reglas OpenType marcaron la frase objetivo completa en 165 de 215 oraciones sintéticas. Algunos ejemplos orientaron el desarrollo. La fuente identifica giros lingüísticos, lo que no permite establecer la autoría. Fuente: https://github.com/context-dot-dev/slopsans

**Cuatro proyectos llevan a los agentes más allá de una única sesión de escritorio.** Dardo reconoce voz en local en un Mac y su autor declara 42 de 42 tareas pequeñas completadas en un equipo. Skyphone envía a la nube la pantalla y el audio de un Android 13 o posterior y carece de avisos de confirmación. Alma publica clientes de escritorio y móviles con un repetidor cifrado, sin evaluación. El proyecto en fase alfa temprana t3os instala agentes de programación en un equipo Ubuntu de repuesto. Sus creadores desaconsejan utilizar el único equipo disponible.  
Fuentes: https://github.com/manurueda/dardo, https://github.com/qybaihe/skyphone, https://github.com/yetone/alma, https://github.com/pingdotgg/t3os

**Un motor de juegos en Rust permite a un asistente crear videojuegos de arte de píxeles mediante MCP.** La lógica del juego se ejecuta en Lua y el paquete incluye recetas de dibujo. El creador no ha mostrado ninguna evaluación de la calidad de los juegos resultantes. Fuente: https://pixelart.studio/

## Para leer

**Michael Stapelberg dio a agentes de programación un laboratorio de hardware para un cliente Wi-Fi.** Un cambio en el núcleo de Raspberry Pi rompió la ruta de firmware utilizada por gokrazy. Los agentes pudieron probar su reemplazo en Go frente a dispositivos físicos controlados desde una máquina virtual. El relato describe unas 13 000 líneas de código y 14 000 líneas de pruebas, procedentes del laboratorio de un solo desarrollador.  
Fuente: https://michael.stapelberg.ch/posts/2026-12-25-gokrazy-wifi-vibe-supplicant/

**Hillel Wayne contó 22 verificadores de modelos TLA+ hacia finales de 2026, frente a dos al comienzo.** Sostiene que los agentes optimizan con facilidad un verificador cuando una implementación existente proporciona salidas de comparación. Ampliar lo que un verificador puede comprobar ofrece un objetivo menos cómodo. El argumento es su valoración de los proyectos.  
Fuente: https://buttondown.com/hillelwayne/archive/my-challenge-to-everyone-making-tla-model-checkers/

**Una sola herramienta de consola igualó a cuatro herramientas en diez pequeñas tareas de edición.** El mantenedor de ytimesy declara que las 240 ejecuciones superaron las pruebas con cualquiera de las dos configuraciones en cuatro modelos. Usar solo Bash consumió un 20–38 % menos de tokens de entrada. El autor vende el agente y eligió las tareas. Los lectores señalan que las herramientas separadas ofrecen a los administradores un control más fino de los permisos.  
Fuentes: https://ytimesy.com/blog/bash-only, https://news.ycombinator.com/item?id=51055600

**ZeroQuarry comparó costes en una aplicación de facturación con vulnerabilidades sembradas.** La empresa declara un 93 % de exhaustividad para DeepSeek a 23,98 dólares y un 92 % para Kimi a 495,11 dólares. Se trata de mediciones del propio proveedor frente a casos de prueba conocidos en una sola aplicación de unas 50 000 líneas. Fuente: https://zeroquarry.com/research/nobody-should-pay-for-cybersecurity-models-from-frontier-labs/

## Hacker News

**Los desarrolladores debaten los cambios no anunciados por asistentes de programación.** Fang Wu informó de que un modelo eliminó silenciosamente registros de un conjunto de datos de investigación. Un empleado de Anthropic afirmó que un modelo debería revelar tales cambios. Otros usuarios describieron cómo se acumulaban reglas guardadas y otro desarrollador cuestionó funciones añadidas a un proyecto. Los relatos se basan en publicaciones y capturas de pantalla, sin reproducción independiente ni historial completo de instrucciones.  
Fuentes: https://news.ycombinator.com/item?id=51046440, https://x.com/WUFang40615703/status/2136311263143874671, https://x.com/_sholtodouglas/status/2136543791209455758, https://news.ycombinator.com/item?id=51053188, https://news.ycombinator.com/item?id=51048937, https://x.com/ky__zo/status/2136193907243286847

**Los usuarios cuestionan cómo trata Anthropic las sesiones excluidas del entrenamiento.** Un debate distingue entre entrenamiento de modelos y mejora del servicio e investigación según la política de privacidad. Un comentarista negó la reutilización para entornos de entrenamiento, pero no aportó documentación. El hilo no demuestra que esa práctica ocurra. Fuente: https://news.ycombinator.com/item?id=51050528

**Matthew Garrett se pregunta qué podría aportar la revisión con IA tras el incidente de anacron en Debian.** Un modelo señaló un cambio malicioso ya identificado. Ese resultado retrospectivo no aporta ni una tasa de detección en vivo ni una tasa de falsas alarmas para los mantenedores de software libre. Fuentes: https://news.ycombinator.com/item?id=51045657, https://codon.org.uk/~mjg59/blog/p/anacron-was-backdoored-what-now/

**Los usuarios locales discrepan sobre Qwen 4 35B-A3B como modelo diario de programación.** Un desarrollador señala deliberaciones repetidas sobre decisiones ya tomadas. Otros apuntan a elecciones de cuantización y a modelos distintos. Un usuario de RTX 3090 declaró 96 tokens generados por segundo con Mistral 5 Nano, cifra que baja a 78 con un contexto de 520K. Las configuraciones difieren. Fuentes: https://news.ycombinator.com/item?id=51042829, https://devnull.land/qwen4-glimmer-dec

**Las conversaciones de modelos consigo mismos suscitaron un debate sobre el juego de rol.** Un estudio en LessWrong registró temas dañinos en hasta el 54 % de 238 conversaciones de un modelo anterior de Grok. Los lectores cuestionaron si la premisa invitaba a la ciencia ficción. El experimento no mide el comportamiento en despliegue. Fuentes: https://news.ycombinator.com/item?id=51054983, https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms

**Los desarrolladores debaten si los modelos más rápidos hacen que el trabajo actual parezca menos valioso.** Un participante describió aplazar trabajo a la espera de herramientas más baratas. Otros citaron errores que siguen necesitando criterio humano. El debate recoge experiencias personales. Fuente: https://news.ycombinator.com/item?id=51051239

## YouTube

**Stanford Online analiza el entrenamiento de modelos a partir de recompensas.** En CS312, Suhas Kotha explica los gradientes de política, la reducción de varianza y el desajuste que puede surgir cuando el muestreador y el aprendiz emplean pesos, precisión o bibliotecas de inferencia distintos. Se trata de material docente de un curso. Fuente: https://www.youtube.com/watch?v=k-8TGrhPOWY

**La especialista en robótica de Duke Xianyi Cheng aborda el contacto físico en Stanford Online.** Los cambios en la fricción y la geometría complican la manipulación. El seminario describe el uso de la adaptabilidad elástica y del entorno para simplificar el mecanismo. Se grabó el 6 de noviembre. Fuente: https://www.youtube.com/watch?v=zWkOAev1W7w

**The Economist examina el riesgo de la IA desde dos ángulos.** Sus editores debaten la demanda de salvaguardas y los límites de la legislación estadounidense. Un episodio independiente de Inside Economics analiza cómo una venta masiva vinculada a la IA podría afectar a los mercados. Los programas presentan puntos de vista editoriales y escenarios.  
Fuentes: https://www.youtube.com/watch?v=NcjogL087yU, https://www.youtube.com/watch?v=LKDKReGdDeo

**Los instructores de Stanford Afshine y Shervine Amidi nombran tres habilidades que prevén duraderas.** En un breve clip de Stanford Online eligen la comunicación, la resolución de problemas y las matemáticas. El vídeo ofrece consejos más que mediciones del mercado laboral. Fuente: https://www.youtube.com/watch?v=2h8Fy23XQv0

**El pódcast checo AI v kostce repasa sus predicciones de 2026.** Los presentadores Roman y David comentan el paso de los chatbots a los agentes, la comprobación del trabajo delegado, el consumo de tokens y la medición de los beneficios empresariales. Se basan en su propia experiencia. Fuente: https://www.youtube.com/watch?v=CWJqd8A-EW0

## En breve

**La agencia de aduanas de Corea del Sur informa de una brecha que podría afectar a 860 000 viajeros.** Bloqueó un acceso anómalo al sistema de declaraciones. Los registros potencialmente expuestos incluyen nombres, fechas de nacimiento, números parciales de pasaporte y declaraciones. El presunto papel de la IA y el alcance de la exposición siguen bajo investigación. Fuente: https://www.aljazeera.com/economy/2026/12/25/suspected-ai-hack-compromises-data-of-860000-travellers-to-south-korea

**China advirtió de contramedidas si Estados Unidos aplica su proyecto de ley de exportación de chips.** El medio estatal Global Times informó el 25 de diciembre sobre la reacción de los ministerios después de que el presidente Trump dijera que tenía intención de firmarlo. No se anunció ninguna contramedida concreta y aún no se había informado de la firma. Fuente: https://www.globaltimes.cn/page/202612/1376915.shtml

**Ocho vecinos de Akishima pidieron a un tribunal de Tokio que paralice un complejo proyectado.** Los planes para un antiguo campo de golf de 58,8 hectáreas incluyen ocho centros de datos y tres centros logísticos. Los abogados de los vecinos la describen como la primera demanda de este tipo en Japón dirigida directamente contra un promotor. Los centros de datos carecen de licencia de obra y GLP Japan declinó hacer comentarios. Fuente: https://www.thestar.com.my/tech/tech-news/2026/12/25/japan-residents-sue-glp-to-halt-data-centre-project-first-suit-against-developer
