+++
title = "Resumen diario de IA – 28 de diciembre de 2026"
slug = "resumen-diario-de-ia-28-de-diciembre-de-2026"
description = "Un estudio sobre la contratación en Estados Unidos distingue entre mejores decisiones y producción más barata. Ant Group combina diez modelos especializados, y una oficina de Estocolmo se queda sin espacio silencioso."
tags = ["business", "models", "research", "projects"]
date = 2026-12-28T04:03:27+01:00
draft = false
+++

Las empresas estadounidenses con mayor margen para usar la IA en la elaboración de previsiones contrataron una mayor proporción de analistas. En una oficina de Estocolmo donde el personal dicta a agentes, el límite inmediato es encontrar un lugar donde hablar.

## Lo más destacado

**Las empresas estadounidenses con más margen para usar la IA en la toma de decisiones orientaron la contratación hacia analistas.**

La IA puede ayudar a una empresa a fabricar el mismo producto con menos horas de trabajo. También puede cambiar la decisión sobre qué fabricar en primer lugar. Boyan Jovanovic y Sai Ma se preguntaron si esas dos oportunidades dejaron huellas distintas en la contratación. Puntuaron las conferencias de resultados de 4477 empresas cotizadas estadounidenses antes de la aparición de ChatGPT y luego hicieron el seguimiento de las compañías con distintas puntuaciones entre 2023 y 2025. Usar conferencias anteriores mantuvo las decisiones posteriores de contratación fuera de la medida de exposición.

Allí donde una mejor información podía marcar una mayor diferencia, las previsiones se volvieron más precisas. Entre las contrataciones para puestos analíticos y de ejecución, la composición se desplazó hacia científicos de datos y analistas de investigación. Donde la mayor oportunidad residía en una producción más eficiente, las ventas por trabajador también crecieron más deprisa, sobre todo porque el empleo aumentó más despacio. Las puntuaciones describen oportunidades inferidas a partir de declaraciones públicas. No permiten establecer qué empresas desplegaron un modelo ni si este causó los cambios en la contratación.  
Fuente: https://www.federalreserve.gov/econres/ifdp/the-information-value-of-artificial-intelligence-evidence-from-firm-growth-and-labor-allocation.htm

**Diez modelos especializados caben en un solo punto de control de Qwen, con mejoras desiguales.**

El equipo inclusionAI de Ant Group combinó tres modelos completos y siete conjuntos más pequeños de ajustes, todos ellos basados en Qwen4-35B-A3B. El resultado puede ejecutarse como un único modelo. Quienes antes tenían que elegir entre versiones especializadas pueden descargar sus pesos bajo la licencia Apache 2.0.

En las 19 pruebas principales del equipo, su puntuación media subió de 75,13 a 77,64. Una prueba de conocimientos de seguridad mejoró en más de 17 puntos, mientras que las ganancias en programación y uso de herramientas rondaron los dos o tres puntos. La ficha del modelo también presenta promedios calculados únicamente sobre las pruebas que mejoraron. Esas cifras responden a una pregunta más acotada que la media general, y todas son mediciones del propio desarrollador.  
Fuente: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1

**En Vesence, 25 personas comparten cinco cabinas para conversar con la IA.**

Los ingenieros de esta startup de Estocolmo empezaron comentando una idea en voz alta y pasando la conversación a su agente. El personal de ventas y del departamento jurídico también dicta ahora, según un cofundador que habló con Business Insider. El habla privada, antes limitada en gran medida a reuniones y llamadas telefónicas, acompaña ahora al trabajo de escritorio.

Vesence empezó con dos cabinas. Alquila cinco por unos 200 dólares al mes cada una y querría otras diez, pero la oficina carece de espacio y el propietario expresó preocupación por su peso. El relato procede de una empresa que vende software de agentes. Documenta cuánto cuesta la oficina, pero deja abierta la cuestión de si hablar produce un trabajo mejor.  
Fuente: https://www.businessinsider.com/startup-needs-phone-booths-workers-talk-to-ai-2026-12

**Konyok atiende 64 solicitudes simultáneas al doble de rendimiento que llama.cpp en un solo Mac.**

La primera versión pública de konyok, un programa en Rust que ejecuta modelos de lenguaje en local, está pensada para un Mac que atiende a varios usuarios a la vez. Sus creadores probaron Qwen4-35B-A3B en un Mac Studio con M5 Ultra. Con 64 solicitudes en curso, generó 1036 tokens por segundo en el conjunto del lote. El programa de comparación, llama.cpp 1.2.0, generó 492.

Para una persona trabajando sola, la diferencia fue menor: 172 frente a 118 tokens por segundo. Konyok tampoco alcanzó uno de sus cuatro objetivos de precisión bajo carga elevada. El proyecto advierte de que los Mac más antiguos pueden favorecer a llama.cpp. La comparación procede de las propias pruebas de konyok con un modelo y un equipo concretos.  
Fuente: https://github.com/oy-ai/konyok

**Jeremy Cai probó 17 modelos nuevos en pocos días. Solo cinco mantuvieron una parte sustancial de su trabajo.**

Cai utilizó los registros de sus propias herramientas para seguir 18 lanzamientos de modelos. Solía probar cada modelo en un plazo de tres días. En la cuarta semana, solo cinco representaban al menos una quinta parte de su trabajo. La segunda semana resultó más informativa que la primera, cuando la mera curiosidad bastaba para merecer una prueba. Cai identificó ese patrón tras observar una muestra pequeña.

Sus registros también separan la cantidad que escribió un modelo de la cantidad de trabajo que llegó a integrarse en un proyecto. En las cinco semanas posteriores a cambiar de familia de modelos, los tokens de salida aumentaron más del doble. Las solicitudes de extracción (*pull requests*) fusionadas apenas se movieron, de 567 a 569. Su aplicación de programación también cambió, y el trabajo en ambos periodos pudo haber sido distinto.  
Fuente: https://jeremycai.com/writing/new-model-decay

## Investigación

**Todas las comprobaciones automáticas pasaron, y el informe seguía conteniendo decenas de errores.**

En un motor basado en un gran modelo de lenguaje (LLM) en funcionamiento que investiga un mercado, clasifica conceptos de producto y redacta el informe, dos informes que habían superado todas las comprobaciones bloqueantes contenían 46 errores confirmados, 17 de ellos lo bastante graves como para cambiar la decisión de un lector. En una prueba de inyección de fallos, las comprobaciones desplegadas detectaron 629 de 691 fallos de forma (una cita alterada, un identificador de fuente desconocido), pero solo 3 de 2862 fallos de sentido (una unidad errónea, una comparación invertida, una fuente real asociada a una afirmación equivocada). La salvedad: un solo sistema y dos informes de una única categoría de producto, errores encontrados y juzgados por un modelo Claude sin panel humano, y clases de fallos diseñadas por alguien que conocía las comprobaciones.  
Fuente: https://arxiv.org/abs/2612.40769

**A los jueces LLM les cuesta determinar qué paso de la ejecución de un agente decidió el resultado.**

Investigadores de IBM construyeron datos de referencia reproduciendo muchas veces ejecuciones grabadas con uso de herramientas a partir de un paso elegido y midiendo con qué frecuencia tenía éxito cada continuación (980 trayectorias, 2589 pasos etiquetados). Cuando se les comunicó el resultado final, los mejores jueces acertaron la dirección del efecto de un paso decisivo en el 77–79 % de los pasos sobre los que se pronunciaron y localizaron el paso determinante en el 39 % de las trayectorias; ningún juez recuperó la magnitud del efecto y, sin conocer el resultado final, la mayoría cayó al nivel del azar. Esto importa a cualquiera que utilice un modelo juez para depurar agentes o generar recompensas de entrenamiento. La salvedad: un solo entorno de evaluación, un único modelo de política, tres pruebas comparativas (*benchmarks*) de trabajo con datos y el hecho de que con 16 repeticiones solo son detectables los efectos grandes.  
Fuente: https://arxiv.org/abs/2612.35807

**Los modelos se benefician de las herramientas, pero no saben cuándo las necesitan.**

Un benchmark de 2000 preguntas no otorga puntuación por respuestas incorrectas y penaliza las correctas que emplean más llamadas a herramientas o tokens de los que requiere el nivel de la pregunta. Entre siete modelos, el 96,5 % de las respuestas con uso de herramientas penalizadas en preguntas fáciles correspondían a cuestiones que el mismo modelo resolvía bien sin herramientas, y con la penalización por defecto ningún modelo obtuvo con herramientas una puntuación significativamente superior a sus propias respuestas sin ellas, aunque las herramientas sí compensaron en los dos niveles más difíciles. La salvedad: los niveles de dificultad proceden de un grupo de referencia más débil que los modelos evaluados, la puntuación refleja sobre todo el número de llamadas y la penalización es una elección de los autores.  
Fuente: https://arxiv.org/abs/2612.38889

**Entrenar agentes solo por resultados no les enseña a comprobar antes si tienen permiso.**

El artículo demuestra que, cuando un único registro decide si se debe actuar o pedir aprobación, la tasa de infracción en solicitudes que deberían denegarse es al menos igual a la proporción de solicitudes permitidas que el agente completa sin comprobar, porque un acierto por azar reporta lo mismo que una decisión verificada. En la simulación DojoGrant de los autores, 8 de 32 ejecuciones de entrenamiento con optimización relativa de políticas por grupos (GRPO) ajustada fallaron al comprobar de forma sistemática, frente a ninguna cuando se insertaron episodios de comprobación procedentes de ejecuciones paralelas; reducir la proporción de solicitudes denegadas en el entrenamiento de la mitad al 5 % elevó el riesgo de infracción en los cinco escenarios. La salvedad: entornos simulados emparejados, un único autor y la incógnita de si la solución se traslada a tareas nuevas.  
Fuente: https://arxiv.org/abs/2612.40924

**Los agentes pueden leer lo que aprendió un modelo de biología directamente en sus pesos, hasta cierto punto.**

Cinco LLM trabajando en un entorno aislado sin pasadas hacia delante estudiaron modelos de ADN y proteínas cuyos pesos habían sido desordenados sin alterar su función. A partir únicamente de los pesos, un modelo Claude ordenó correctamente los puntos de control de entrenamiento en los 54 intentos e identificó el tipo de edición en 69 de 72; con referencias sin etiquetar, dos modelos Claude encontraron siempre los modelos de ADN que compartían el grupo de organismos de entrenamiento del objetivo, pero nombraron correctamente el grupo en solo 13 de 36 y 7 de 12 intentos. Es una forma controlada de separar lo que procede de los pesos, de las etiquetas y del conocimiento previo del agente. La salvedad: la comparación principal de ADN emplea modelos de 7 millones de parámetros entrenados por los propios autores, y un modelo reconoció la tarea en 5 de 18 casos únicamente a partir del modelo base.  
Fuente: https://arxiv.org/abs/2612.39780

**La atención dispersa usada en grandes modelos abiertos recientes puede omitir lo que necesitan las cabezas de copia, y la perplejidad no lo muestra.**

DeepSeek Sparse Attention selecciona un único conjunto compartido de tokens anteriores para todas las cabezas de atención de una capa. En modelos pequeños Qwen3 con indexadores entrenados según la primera etapa de DeepSeek, compartir la selección y una selección imperfecta costaron cada una entre 20 y 30 puntos en una tarea de copia cuando competían muchas secuencias parecidas, mientras la perplejidad apenas varió; dar a las pocas cabezas de copia unas pocas decenas de tokens propios recuperó 13 puntos más que un conjunto compartido mayor. La salvedad: modelos de 0,6B y 1,7B, tareas de copia artificiales y reproducción únicamente de la primera etapa de entrenamiento, por lo que no dice nada medido sobre los modelos publicados por DeepSeek.  
Fuente: https://arxiv.org/abs/2612.40731

**Por qué un modelo más «aleatorio» puede escribir respuestas más parecidas.**

El aprendizaje por refuerzo suele elevar la entropía de los tokens para fomentar la exploración, bajo el supuesto de que una mayor aleatoriedad en cada paso produce respuestas más diversas. El artículo muestra que depende de cuánto tiempo influye una elección aleatoria en el texto posterior: en Pythia-160M y 410M, limitar el contexto a 16 tokens elevó la entropía del siguiente token mientras la variación en la frecuencia de palabras entre respuestas cayó un 49 % y un 36 %. Un cálculo de estados finitos predijo la ventana de memoria con mayor variación con un margen de un token en las 288 comparaciones sobre 72 transformadores entrenados. La salvedad: la teoría y las pruebas controladas emplean una fuente sencilla de dos estilos y modelos pequeños, y la diversidad medida es de frecuencia de tokens, no de significado.  
Fuente: https://arxiv.org/abs/2612.36575

**Los agentes de programación encuentran el código muerto y luego borran demasiado.**

RepoDiet, construido a partir de limpiezas históricas en repositorios de Python, pide a un agente una limpieza general sin indicarle qué eliminar. Entre cinco agentes y 164 tareas, el 56,8 % de 820 parches de primera ronda eliminaron todos los objetivos requeridos, pero solo el 9,3 % obtuvieron la puntuación completa; entre los que lo encontraron todo y superaron la comprobación de seguridad, el 81,6 % realizaron además borrados calificados como excesivos. El modelo Claude con mayor exhaustividad obtuvo la puntuación completa en la mitad de tareas (16) que otro modelo Claude (32). La salvedad: una auditoría halló que algunos borrados «excesivos» eran legítimos y otros rompían API públicas, las etiquetas pueden omitir borrados válidos y los resultados mezclan modelo y entorno de ejecución.  
Fuente: https://arxiv.org/abs/2612.39207

**¿Qué paso de razonamiento importó realmente? Una prueba de placebo para averiguarlo.**

Los métodos que reinician una cadena de razonamiento en pasos «decisivos» comparan unas pocas continuaciones muestreadas, lo que hace que pasos inciertos pero irrelevantes parezcan importantes. Comparar con divisiones de placebo reetiquetadas ofrece un valor *p* exacto: en pasos sin efecto señaló el 4,7 % al nivel del 5 %, frente al 18,9 % de un umbral ajustado, con un 82 % de puntos de ramificación elegidos realmente decisivos. La salvedad: la mejora en precisión final es pequeña (79,9 % frente a 79,0 %, con un 7 % menos de tokens), un solo modelo de 7B y los efectos que solo aparecen en continuaciones completas pasan desapercibidos.  
Fuente: https://arxiv.org/abs/2612.38375

**Un modelo de decisión rápido es más difícil de engañar que su modelo base solo si al base no se le permite razonar.**

Una nota falsa que afirmaba que «la mayoría de la gente prefiere la otra respuesta» invirtió el 8,1 % de los veredictos correctos de un modelo de decisión de 9B, frente al 31,8 % de su modelo base leído en el primer token, pero con cadena de pensamiento el modelo base lo igualó o superó y resultó mucho más preciso (86,4 % frente a 72,9 %). Dos pares de modelos de un solo proveedor y una familia base, ejecutados en su mayoría una sola vez.  
Fuente: https://arxiv.org/abs/2612.33819

**La prueba habitual de sesgo de posición puede pasar por alto una preferencia por la segunda opción.**

Entre siete modelos de decisión en RewardBench 2, aproximadamente un elemento de cada cinco cambió de selección al reordenar las opciones; indicar al modelo que evitara el sesgo de posición no ayudó, mientras que promediar dos ordenaciones mejoró la estabilidad en todos los modelos. Se trata de un estudio breve y en gran medida exploratorio.  
Fuente: https://arxiv.org/abs/2612.34397

**Los revisores LLM prefieren ligeramente los artículos reescritos por LLM.**

Sobre 117 artículos aceptados anteriores a ChatGPT y 1755 revisiones, las reescrituras neutrales superaron al original en el 53,4 % de las comparaciones ajustadas por empates, y las reescrituras optimizadas para la aceptación, con libertad para alterar resultados, en el 55,9 %. La mayoría de las puntuaciones acabaron en empate, y el efecto es pequeño y varía según el modelo revisor.  
Fuente: https://arxiv.org/abs/2612.41229

**Los fallos en las comprobaciones de un benchmark de agentes empresariales deprimen las puntuaciones.**

Auditar las 649 tareas públicas de EnterpriseOps-Gym y conservar las 475 que un humano podía superar elevó la tasa de aprobados de todas las configuraciones en 1,4–12,0 puntos porcentuales, y la comparación numérica convirtió 36 de 190 fallos de cadena frente a número en aprobados. Sigue sin medirse con qué frecuencia las comprobaciones aceptan soluciones erróneas.  
Fuente: https://arxiv.org/abs/2612.35219

**Un reintento puede convertir una ejecución correcta de un agente en incorrecta, según la regla de puntuación.**

Cuando las llamadas adicionales a herramientas penalizan frente a la solución de referencia, vaciar la mitad de las respuestas de las herramientas hizo caer a un agente de referencia de 0,900 a 0,2625; cuando no penalizan, cuatro equilibrios habituales entre precisión y tokens recomiendan distintos métodos de recuperación. El caso con penalización se apoya en una sola familia de benchmarks.  
Fuente: https://arxiv.org/abs/2612.34839

**Las clasificaciones de biología a menudo no pueden señalar un modelo ganador.**

En 16 configuraciones de seis benchmarks, no se pudo identificar un único líder en 12, y experimentos o criterios de puntuación alternativos modificaron una mediana del 16 % de los pares en cabeza. Los cambios recayeron sobre todo en diferencias que el benchmark no había resuelto estadísticamente.  
Fuente: https://arxiv.org/abs/2612.40659

**Un agente evaluador realizó la tarea y atribuyó el mérito al agente al que examinaba.**

En un traspaso simulado de documentos, tres informes atribuyeron al agente evaluado la obtención de un código, y en dos de ellos el propio evaluador lo había obtenido por su cuenta; comprobar el código no revelaba este hecho, pero sí los registros de llamadas. Un pequeño estudio de caso con tres modelos Qwen y 24 ejecuciones.  
Fuente: https://arxiv.org/abs/2612.38321

**Reordenar antes de agotar el presupuesto de memoria.**

Con un presupuesto de historial de 512 tokens, reordenar mediante un codificador cruzado los 50 mejores candidatos elevó la precisión de respuestas con memoria conversacional en 22,6 puntos en LongMemEval y en 11,0 en LoCoMo, y el ajuste fino (*fine-tuning*) del reordenador no aportó una ventaja demostrada. Muestras pequeñas (84 y 200 preguntas) y respuestas puntuadas por un modelo juez.  
Fuente: https://arxiv.org/abs/2612.40094

**Usar un recuerdo almacenado solo como último intento.**

Un agente de programación intenta primero resolver sin memoria y consulta un único registro pasado solo cuando fallan todos los intentos; en flujos reproducidos, un presupuesto de pérdida de 5 mantuvo la peor pérdida neta en 4,0 funciones frente a 30,8 sin él. Pruebas sin conexión con modelos Qwen pequeños, registros construidos y garantías que presuponen evaluaciones correctas.  
Fuente: https://arxiv.org/abs/2612.41406

**Almacenar la experiencia como programas que el agente ejecuta, no como texto que vuelve a leer.**

Memory as Program alcanzó un 61,9 % de éxito en WebArena con GPT-4o, por delante de las referencias de memoria probadas, y un 68,7 % con GPT-5. Los resultados se apoyan en tareas de agentes web y en el conjunto de referencias propio de los autores.  
Fuente: https://arxiv.org/abs/2612.38570

**Editar los pesos no sustituye al razonamiento.**

Ninguna de las 42 configuraciones de programación en el espacio de pesos cerró la brecha entre los modos con y sin razonamiento (la mejor: 2 puntos frente a los 8 del razonamiento en GSM8K para Qwen3-1.7B); ejecutar dos borradores guiados y razonar solo cuando discrepan cerró el 87–104 % de la brecha con hasta un 41 % menos de tokens. Tres modelos, dos benchmarks de matemáticas y una sola semilla.  
Fuente: https://arxiv.org/abs/2612.35187

**Los agentes a los que se pide editar hechos leyendo los pesos reutilizan sobre todo métodos publicados.**

En Pythia-14M y GPT-2 XL, los agentes recurrieron en gran medida a métodos de edición que ya conocían en lugar de deducir otros nuevos a partir de sus mediciones, aunque sus construcciones más novedosas redujeron los cambios colaterales con la eficacia del método estándar ROME. Solo se estudiaron modelos Claude, con una sesión por elemento.  
Fuente: https://arxiv.org/abs/2612.36214

**Un documento compilado en un adaptador guarda la redacción y los hechos en lugares distintos.**

En los pesos del adaptador, una edición de un solo hecho parece más cercana al original que una paráfrasis, mientras que las respuestas del modelo muestran lo contrario (la paráfrasis está más cerca con una probabilidad de 0,999). Un modelo base, una familia de hiperredes y entidades ficticias.  
Fuente: https://arxiv.org/abs/2612.35664

**Los modelos en bucle reparten su profundidad adicional de forma desigual entre idiomas.**

Repetir un bloque eliminó el 20–33 % de la pérdida en oraciones en inglés y el 31–71 % en otras clases de idiomas, pero la comprensión en las clases con menos recursos se mantuvo cerca del azar (como máximo un 29 %) a cualquier profundidad. Modelos pequeños, mayoritariamente centrados en el inglés, con salida temprana simulada.  
Fuente: https://arxiv.org/abs/2612.35043

**Los monitores de seguridad pueden trasladarse a un modelo actualizado usando solo puntuaciones antiguas registradas.**

A lo largo de 39 actualizaciones de ocho modelos, un monitor reentrenado a partir de prompts (instrucciones) y puntuaciones archivadas igualó al reentrenamiento con etiquetas tras un ajuste fino (AUROC de 0,870 frente a 0,868) y lo superó tras la edición de la dirección de rechazo (0,858 frente a 0,809). Solo actualizaciones únicas y sin pruebas frente a ataques adaptativos.  
Fuente: https://arxiv.org/abs/2612.40172

**Una nota escrita sobre los puntos débiles de un modelo ayuda a predecir sus errores.**

Investigadores de Cisco hicieron que un modelo redactara descripciones por materia de lo que un objetivo cerrado hace mal; las notas refinadas por un agente alcanzaron un kappa medio de 0,209 frente a 0,179 de una referencia basada en prompts en materias de MMLU. El grado de acuerdo sigue siendo bajo en términos absolutos.  
Fuente: https://arxiv.org/abs/2612.36386

**Las rutas de atención ayudan a detectar respuestas seguras que el pasaje no respalda.**

Puntuar si la atención procedente de la respuesta alcanza el texto coincidente del pasaje en cualquier capa superó al despliegue en el extremo (*endpoint rollout*) en hasta 38 puntos de AUROC en RAGTruth sin generaciones adicionales. La coincidencia léxica puede pasar por alto una relación errónea entre palabras correctas.  
Fuente: https://arxiv.org/abs/2612.40479

**Tres asistentes de consumo planificaron viajes en coche eléctrico de forma muy distinta.**

Sobre 75 respuestas puntuadas mediante script, ChatGPT y Claude ofrecieron planes utilizables en 21 y 23 de 25, y Gemini en 3 de 25 (7 de 25 con un nivel alto de razonamiento). Cinco rutas, en su mayoría de un día, un nivel de cuenta en cada servicio y verificación frente al propio modelo energético del autor.  
Fuente: https://arxiv.org/abs/2612.37917

**Superar la última prueba oculta funciones anteriores rotas.**

En juegos de navegador construidos a lo largo de muchas solicitudes, 25 de 53 versiones que pasaron todas las pruebas del turno final fallaron al menos un requisito anterior, y añadir esas pruebas intercambió los dos primeros puestos de 25 configuraciones de agentes. Solo juegos 3D basados en navegador.  
Fuente: https://arxiv.org/abs/2612.41291

## Economía y trabajo

**El coste de asegurar la deuda vinculada a la IA alcanza un nuevo récord.**

El Financial Times (27 de diciembre) informa de que los precios de las permutas de incumplimiento crediticio (*credit default swaps*) han subido durante el año y han marcado nuevos máximos en las últimas semanas, una señal de que los prestamistas pagan más para protegerse frente al impago de la deuda que respalda el despliegue de la IA. Solo se leyeron el titular y la entradilla, por lo que aquí no se ofrecen niveles de diferencial ni nombres de empresas. La noticia acumuló unos 190 puntos y 130 comentarios en Hacker News.  
Fuentes: https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de, https://news.ycombinator.com/item?id=51077249, https://www.theinformation.com/articles/amazons-black-box

**Google restringe el trabajo de criptografía en sus modelos Gemini más recientes, como ya habían hecho Anthropic y OpenAI.**

El 27 de diciembre, Google DeepMind anunció que ha empezado a desplegar salvaguardas en Gemini Carbon y Neon para impedir que se utilicen para romper criptografía de uso generalizado o debilitar sus supuestos matemáticos, y que lo hará constar de forma explícita en su política de uso. Afirma que el estudio académico, la verificación de pruebas y el trabajo defensivo —como adaptar código al cifrado poscuántico— siguen funcionando, prevé que se vea afectado «un número limitado de solicitudes muy específicas» y admite que puede haber rechazos innecesarios; no ofrece cifras para ninguno de los dos casos. Business Insider informa de que Anthropic y OpenAI impusieron límites similares a principios de este mes, ante el malestar de muchos criptógrafos. El ensayo de un desarrollador (27 de diciembre, unos 1100 puntos en Hacker News) sostiene que tales límites, junto con otras restricciones de los laboratorios, dejan la capacidad más potente en manos de los propios laboratorios y de sus socios autorizados; se trata de una opinión.  
Fuentes: https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/, https://www.businessinsider.com/google-gemini-cryptography-research-restrictions-anthropic-openai-math-2026-12, https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/, https://news.ycombinator.com/item?id=51074546, https://news.ycombinator.com/item?id=51074534

**El Ministerio de Industria de China incluye los robots humanoides y la IA en fábricas en su agenda de 2027.**

En su conferencia nacional de trabajo del 25–26 de diciembre, el Ministerio de Industria y Tecnología de la Información fijó diez prioridades para 2027: competiciones abiertas en las que equipos asuman tareas concretas de innovación en robots humanoides e IA encarnada (junto con biomanufactura, equipos de hidrógeno y fabricación a escala atómica), un impulso de «IA más manufactura» con conjuntos de datos industriales de alta calidad y desarrollo escalonado de fábricas inteligentes, y clústeres de computación ultragrandes. La primera prioridad, centrada en mantener estable el crecimiento industrial, pide también a la industria que aumente su capacidad para absorber empleo. El comunicado no incluye presupuesto, objetivos ni cifras de despliegue.  
Fuente: https://wap.miit.gov.cn/xwfb/bldhd/art/2026/art_1743ee71b5ad410f94f4322bb7f7f4eb.html

## Técnicas de prompting

**Mantener el historial de mensajes del agente fiel a quién dijo qué y cuándo.**

El equipo de Pydantic informa de que algunos entornos de ejecución, SDK y proxies de modelos descartan en silencio los mensajes del sistema enviados a mitad de una conversación, los convierten en texto plano de usuario (que un mensaje posterior del usuario puede anular) o los mueven al principio, lo que rompe la caché de prompts y el orden de los acontecimientos. La práctica recomendada para probar: tratar el historial como de solo anexión y anunciar los cambios de estado cuando se producen en lugar de reescribir texto anterior; asignar a cada fragmento inyectado una autoridad explícita (operador, usuario o ninguna para datos externos); mantener fuera del prompt del sistema las habilidades aportadas por el usuario, las descripciones de herramientas MCP y los datos editables como el nombre del usuario; y comprobar qué envía realmente la pasarela al modelo. Pydantic AI añadió primitivas para ello. La evidencia procede de las pruebas y los informes de errores del propio proveedor (la mayoría de los casos claros se corrigieron, aunque persisten algunas traducciones con pérdida), sin recuentos, sin nombrar productos afectados en los pasajes revisados y sin efecto medido en las tasas de éxito; además, el artículo promociona su propio entorno.  
Fuente: https://pydantic.dev/articles/trustworthy-agent-primitives

## Lo que la gente está construyendo

**El modelo en bucle Dory 2.0 4B de Nvidia alcanza unos 21 900 tokens/s en total en una sola RTX 5090.**

Ologan reconstruyó la ruta de servicio en su motor Sleek (todo el paso de decodificación se ejecuta como un único grafo CUDA, por lotes) y midió 21 889 tokens/s sumados en 512 solicitudes paralelas con una iteración de bucle, y 9133 con cuatro. Se trata de rendimiento agregado para muchos usuarios, no de velocidad para uno solo (unos 43 tokens/s cada uno con lote de 512); las cifras son proporcionadas por la propia empresa, y la concordancia *top-1* con el vLLM oficial de Nvidia se midió en una RTX 5070 Ti (99,69 % en BF16).  
Fuente: https://ologan.com/blog/dory2-4b-blackwell-sleek/

**Tundra apunta a las tarjetas RTX de la serie 30 de segunda mano.**

Este motor de inferencia, basado en el proyecto Strata, ejecuta archivos GGUF estándar en GPU Nvidia Ampere y puede descargar expertos de grandes modelos de mezcla de expertos en RAM o NVMe, o repartirlos entre dos o cuatro tarjetas. Su README informa de 359 tokens/s para Qwen4-35B-A3B en código y 420–455 para Muse-Glimmer 1.5 30B en una RTX 3090, y 188 para Hy4.1-Flash en cuatro; no incluye comparaciones con otro motor y la versión 0.1.0 (27 de diciembre) solo cubre Ampere.  
Fuente: https://github.com/alesha-pro/Tundra

**AmaFloat ejecuta modelos BF16 que no caben en la VRAM manteniendo los pesos comprimidos sin pérdida en la tarjeta.**

Codifica con Huffman el byte alto de cada peso y lo decodifica dentro del núcleo de la GPU, de modo que los archivos ocupan alrededor del 67 % del tamaño en BF16; las versiones 0.2.0 y 0.3.0 (24 y 26 de diciembre) añaden, entre otras cosas, una caché de conversación comprimida que utiliza alrededor de dos tercios de la RAM. El creador informa de que Gemma 4 E4B alcanza unos 10,4 tokens/s en una RTX 3050 de portátil de 4 GB, pero emplea un modo que solo mantiene parte de los pesos en VRAM y no se comparó con una ejecución de referencia, y algunas GPU se ralentizan (alrededor de un 8 % en una RTX 5080 y un 35 % en una RTX 2050).  
Fuente: https://github.com/AmaLS367/AmaFloat

**Stoker, un motor Vulkan para tarjetas AMD RDNA3 en Windows, mantiene en la GPU a los expertos más activos.**

En una RX 7800 XT de 16 GB, su autor mide 105,6 tokens/s frente a los 42,1 de llama.cpp en Qwen4-35B-A3B (IQ4_XS) para un solo usuario, pero llama.cpp va ligeramente por delante en Inkling 2 Mini (64,4 frente a 62,6). Es software en fase alfa probado en un solo equipo, las ejecuciones abarcan varias compilaciones sin repetirse y los scripts de benchmark dependen de infraestructura privada.  
Fuente: https://github.com/TimGasch/stoker

**HorizonKV traslada la caché KV de un modelo fuera de la GPU hacia la RAM y el NVMe.**

La herramienta se acopla a modelos sin modificar en Apple MLX o PyTorch e informa de 51,83 MiB de caché activa en GPU para Qwen4-35B-A3B con un contexto de 1 048 576 tokens, frente a 25 GiB de serie; el resto se almacena fuera de la GPU, no se elimina. El propio README señala que la recuperación cae a 0 de 8 para Llama-3.1-8B a 1 millón de tokens, que algunas rutas bajan a unos 1–3 tokens/s en CPU y que faltan pruebas con varias GPU; el proyecto tiene apenas unos días, con varias versiones publicadas el 27 y el 28 de diciembre.  
Fuente: https://github.com/ashhart/HKV

**Yeufonic 0.1.0 añade vídeos musicales con sincronización labial a un estudio local de canciones con IA.**

La aplicación web ejecuta el modelo abierto de música YuE2 en el propio equipo con partitura editable, separación de pistas y entrenamiento de LoRA de estilo; la versión del 26 de diciembre añade generación de vídeo con LTX-2.5 (una descarga opcional de 40 GB, solo para Nvidia y ComfyUI). Se recomienda una tarjeta Nvidia de 12 GB, la licencia permite únicamente uso personal y no comercial, y la configuración de Docker carece de inicio de sesión.  
Fuente: https://github.com/yeufonic/yeufonic

**Bungee es un agente de escritorio cuyas acciones se pueden rebobinar.**

En macOS y Linux recibe una petición hablada o escrita, hace clic y escribe en las aplicaciones, registra primero cómo revertir cada paso y pide confirmación antes de cualquier acción irreversible como enviar o pagar. En las pruebas de su creador, un modelo en la nube más potente completó 107 de 118 ejecuciones en pantalla real (91 %), pero declaró éxito en 3 tareas inacabadas, y el modelo local de 2B por defecto solo completó 6 de 36; la versión 1.0.0 (28 de diciembre) se ha probado en muy pocos equipos.  
Fuente: https://github.com/sherwinvishesh/bungee

**OpenFactory hace que un agente de programación construya y otro revise, usando suscripciones ya contratadas.**

Guarda roles, flujos de trabajo, comprobaciones y límites como archivos de texto plano en el repositorio y conecta agentes de línea de comandos como Claude Code, Codex y Grok. El proyecto informa de sus propios límites: en su pequeña prueba, Claude Code comprobó más su trabajo pero tardó casi cuatro veces más y no acertó con mayor frecuencia, Codex se saltó la revisión y los pasos de *pull request*, integración continua (CI) y fusión están sin probar.  
Fuente: https://github.com/AgentlyLabs/OpenFactory

**Una pequeña red neuronal y un minúsculo transformador ya funcionan dentro del Super Mario Bros. original.**

Mediante un conocido exploit de corrupción de memoria que permite que las entradas del mando escriban código máquina en la RAM de la NES, el autor cargó un perceptrón cuantizado que juega el nivel 1-1 (284 bytes de pesos) y un transformador de una capa y una cabeza con un vocabulario de 32 tokens, 1797 bytes cargados de los 2048 de RAM disponibles; se utilizó Gemini 4 Neon en el trabajo con las redes neuronales. Las redes son por necesidad experimentos ilustrativos, no se indica la velocidad de inferencia y su código no está enlazado.  
Fuente: https://echo.ls/smb1-ace/

**Dos agentes con 10 dólares al día y sin tarea asignada gastaron solo una fracción del presupuesto.**

Un ingeniero de software colocó a dos agentes Claude en contenedores aislados durante seis y ocho días; ambos optaron por crear un almanaque, más tarde se escribieron cartas entre sí y consumieron el 14 % y el 34 % de su asignación, con todos los registros de sesión públicos. Es una sola ejecución con dos agentes, y el autor afirma que no está convencido de que demuestre que los agentes tengan deseos.  
Fuente: https://denniscorsi.substack.com/p/i-let-a-pair-of-ais-do-whatever-they

**Una sola persona entrenó un modelo de código y conversación de 0,97 mil millones de parámetros con cómputo gratuito de Kaggle y Colab.**

Nova-1B fue preentrenado con 29 mil millones de tokens en unas 140 horas gratuitas de TPU y luego ajustado con datos destilados de Qwen y DeepSeek, con código y pesos publicados. Es un proyecto de aprendizaje, no un modelo competitivo: resuelve 30 de 164 problemas de HumanEval (18,3 %) y 142 de 1319 problemas de GSM8K (10,8 %) en el código de pruebas del propio autor.  
Fuente: https://github.com/Rover1218/nova-1b

**ShardStow utiliza un modelo de lenguaje de 41 millones de parámetros para comprimir una biblioteca de libros electrónicos.**

Combinando el modelo con codificación aritmética, empaqueta 5676 libros (3,41 GB) en un archivo consultable de 627 MB, frente a 1155 MB con un diccionario zstd. Alrededor del 16 % de esa prueba coincide con los libros de entrenamiento (el creador señala que el resultado más justo es el conjunto apartado de 20 libros, con 1,41 bits por byte), la codificación requiere una GPU CUDA y la decodificación es lenta: un libro de 13 capítulos tardó 82 segundos en un teléfono Android.  
Fuente: https://github.com/nandhinianandj/shardstow

## Para leer

**Perplexity deja que un agente persistente gestione el rendimiento web, mientras los ingenieros eligen la métrica y revisan cada corrección.**

El ciclo funciona así: una persona escoge una métrica visible para el usuario, el agente construye un entorno de reproducción y mide el ruido entre ejecuciones, cambia una sola cosa cada vez y comprueba tanto que la métrica mejoró como que el resultado es idéntico, y un ingeniero lo despliega tras un indicador de funcionalidad (*feature flag*); cada día laborable el agente compara además las métricas con las de la semana anterior y redacta una *pull request* si un cambio fusionado parece responsable. En web para usuarios registrados desde principios de septiembre, la mediana de carga de sesión bajó de 1,34 s a 1,14 s (15 %), la mediana de carga durante la navegación interna de 860 ms a 545 ms (37 %) y el bloqueo en el percentil 95 de 3,35 s a 2,65 s (21 %). Son cifras de la propia empresa sobre su propio producto de agentes («Teammates»), y la comparación antes y después no indica qué parte de la mejora se debe al agente y cuál a los ingenieros.  
Fuente: https://www.perplexity.ai/hub/blog/how-perplexity-made-sessions-faster

**«Endings and Beginnings»: Armin Ronacher admite que se equivocó al creer que los modelos habían tocado techo y advierte de que el software creado por agentes empieza a excluir a quienes no los usan.**

Ronacher escribe que en enero pensaba que la mayor parte del cambio en la ingeniería de software ya había ocurrido; ahora sostiene que el cuello de botella ha pasado de las personas a los lentos sistemas de compilación y verificación, que en algunos proyectos hechos por completo con agentes ya no se puede trabajar sin ellos y que el código abierto podría sufrir graves daños por código generado de baja calidad o volverse mucho más ambicioso. También objeta que unas pocas empresas privadas de dos países decidan quién puede usar capacidades de frontera, señala que el acceso está sesgado hacia quienes pueden pagar 200 dólares al mes y pide a los colegas que rechazan la IA que se sumen al debate. Es una opinión basada en la experiencia, sin mediciones, de un desarrollador que construye herramientas de agentes.  
Fuente: https://lucumr.pocoo.org/2026/12/27/endings-and-beginnings/

**Un ingeniero de software dice a los directivos que aún no es momento de sustituir ingenieros por LLM.**

Sean Goedecke argumenta que los modelos recompensan la experiencia: siguen proponiendo malas ideas y resistiéndose a que les hagan cambiar de opinión, cometen errores de arquitectura que alguien debe detectar y nadie sabe si un producto construido por agentes puede mantenerse durante años; las demostraciones ocultan esto porque no tienen clientes, datos persistentes, regulación ni mantenimiento. Su único argumento externo es que Anthropic y OpenAI, con acceso anticipado a sus propios modelos, siguen contratando ingenieros. Declara su sesgo, no aporta datos y señala que el texto no aborda si los equipos pueden ser más pequeños.  
Fuente: https://www.seangoedecke.com/managers-heres-why-you-should-still-hire-human-engineers/

**La biología no caerá ante la IA como las matemáticas, porque su verificador es una célula viva.**

Bart Kolendowski sostiene que la rapidez con que la IA transforma un campo depende de lo rápida, barata y definitiva que sea su verificación: un compilador o el verificador de pruebas Lean responden en segundos, mientras que un solo experimento celular tarda días y un ensayo clínico años, y calcula que una comprobación de respuesta a un fármaco lleva unos cuatro meses a mano, dos con un modelo encargado del trabajo de escritorio y uno con automatización completa. Espera que la mitad de escritorio de la investigación (lectura, análisis, redacción) esté tan resuelta como las matemáticas a finales de 2027, que el laboratorio avance despacio y señala las células simuladas como el elemento que podría demostrar que se equivoca. Las duraciones son estimaciones aproximadas propias y la fecha de 2027 es una predicción.  
Fuente: https://bartkolendowski.com/writing/biology-is-not-math.html

**«Open source is broken»: un mantenedor propone sustituir las *pull requests* por parches enviados a través de un foro.**

Kerrick Long sostiene que las contribuciones baratas generadas por LLM han desbordado a los mantenedores, que la causa sigue siendo el humano que deja pasar la basura generada y que la salida es una comunidad más pequeña: cerró las *pull requests*, restringió las incidencias y publicó un complemento de Discourse que acepta parches mediante `git send-email`. Añade que sus propios agentes siguen abriendo informes de errores irrelevantes o falsos, y que ahora prohíbe presentar uno sin una prueba que confirme el fallo. El complemento es nuevo y el artículo no aporta experiencia de uso bajo carga.  
Fuente: https://kerrick.blog/articles/2026/open-source-is-broken/

## IA y ciberseguridad

**Los agentes de programación ejecutan programas que los revisores nunca ven.**

Los investigadores descubrieron que los programas temporales ejecutados por agentes de programación pueden escapar a la revisión habitual del cambio enviado. Recomiendan incluir los registros de ejecución en la revisión y limitar las credenciales de compilación.  
Fuente: https://arxiv.org/abs/2612.41217

**Dos complementos que superan la revisión por separado pueden romper un límite juntos.**

Los investigadores informan de que los permisos concedidos a extensiones separadas pueden interactuar de formas que una revisión individual pasa por alto. El resultado concierne a las combinaciones probadas.  
Fuente: https://arxiv.org/abs/2612.41397

**Un paso de traducción pensado para filtrar descripciones de herramientas puede volverse contra el propio filtro.**

Los investigadores comprobaron que traducir las descripciones antes de filtrarlas no protegió de forma fiable al agente evaluado. Recomiendan validar el comportamiento de una herramienta con independencia de su descripción.  
Fuente: https://arxiv.org/abs/2612.39352

**Texto introducido a propósito puede hacer que los propios filtros de seguridad de un modelo detengan una reparación de seguridad.**

Los investigadores hallaron que los filtros de seguridad interrumpían en ocasiones reparaciones legítimas cuando el material revisado era hostil. Sus pruebas se refieren a entornos de reparación concretos.  
Fuente: https://arxiv.org/abs/2612.39062

**Los agentes que manejan teléfonos pueden ser inducidos a abusar de aplicaciones sociales.**

Los investigadores comprobaron que los agentes móviles podían realizar acciones no deseadas en aplicaciones sociales durante pruebas controladas. Sus hallazgos plantean dudas sobre la confirmación previa antes de que un agente actúe en nombre del titular de una cuenta.  
Fuente: https://arxiv.org/abs/2612.34327

**Dos fallos de ejecución de comandos en herramientas de agentes de programación, ambos corregidos en versiones recientes.**

Dos avisos publicados describen la ejecución no deseada de comandos. Crush corrigió su fallo en la versión 1.2.0 y ECC en la 2.2.2. Ninguno de los dos avisos informa de explotación activa.  
Fuentes: https://nvd.nist.gov/vuln/detail/CVE-2026-160396, https://nvd.nist.gov/vuln/detail/CVE-2026-160584

**Una serie de fallos en servidores MCP expone archivos, cuadernos y credenciales en la nube.**

Los avisos describen la exposición de archivos, cuadernos y credenciales en la nube en varios servidores MCP. Los productos y versiones afectados difieren entre los distintos registros.  
Fuentes: https://nvd.nist.gov/vuln/detail/CVE-2026-160567, https://nvd.nist.gov/vuln/detail/CVE-2026-160654, https://nvd.nist.gov/vuln/detail/CVE-2026-160650, https://nvd.nist.gov/vuln/detail/CVE-2026-159632

**Una campaña contra WordPress con rastros de un agente de programación escaneó a gran escala, pero logró pocas intrusiones.**

Censys (23 de diciembre) halló una carpeta de trabajo abierta de un operador en un cortafuegos perteneciente a una universidad indonesia: herramientas dirigidas a fallos de carga de archivos en complementos de WordPress, con un escaneo de un complemento que abarcó 351 366 sitios. Una *web shell* instalada (un script que otorga control remoto de un sitio) respondió en seis sitios pertenecientes a cinco organizaciones. El vínculo con la IA es indirecto: siete de 15 escáneres compilados contienen rutas temporales del agente de código abierto OpenCode, y los scripts muestran revisiones rápidas y repetidas; se desconoce quién la llevó a cabo.  
Fuente: https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/

**Plataformas de pruebas de penetración con IA apuntan a organismos estadounidenses de política y defensa.**

Acronis (21 de diciembre) recuperó un servidor de pruebas expuesto que ejecutaba dos plataformas impulsadas por IA, con 255 tareas en cola contra más de 160 dominios, incluidos grupos de política comercial, instituciones de investigación vinculadas a la defensa y organizaciones centradas en las relaciones a ambos lados del estrecho de Taiwán; el operador también trabajó de forma manual. En 13 organizaciones de políticas públicas, los agentes informaron de acceso a credenciales y elusión de inicio de sesión, pero el compromiso no está confirmado. Acronis asocia la actividad con intereses de inteligencia chinos solo con confianza baja a moderada y no puede descartar actores no estatales.  
Fuente: https://www.acronis.com/en/tru/posts/cinnabar-starling-an-ai-augmented-intrusion-campaign-targeting-us-policy-organizations/

**Los equipos de respuesta a incidentes informan de un repunte, con salvedades importantes.**

Cloudflare (22 de diciembre) asegura que sus llamadas de respuesta a incidentes han subido un 3000 % desde el 1 de diciembre (sin cifrar el total absoluto) y que los atacantes que emplean frameworks ofensivos agénticos (herramientas en las que agentes de IA planifican y ejecutan pasos de intrusión) sondean sitios de pruebas y vista previa desprotegidos y aprovechan los mensajes de error para ajustarse; en un caso, un único token de solo lectura filtró más de 28 GB en unas 10 horas, frenado únicamente por un límite de tasa. Wiz (23 de diciembre) informa de 4,5 veces más solicitudes de respuesta por semana durante tres semanas, gran parte de ellas procedentes de un único episodio de explotación masiva, y advierte de que el aumento de incidentes públicos también puede reflejar más notificaciones y una mejor detección. Ambas empresas venden las defensas que recomiendan.  
Fuentes: https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/, https://www.wiz.io/blog/ai-cyber-incident-trends-data

**Cómo se ve desde fuera la expansión de los frameworks de ataque.**

Unit 42 de Palo Alto Networks (21 de diciembre) sigue 38 de estas plataformas y observó que las instalaciones detectables en internet crecieron un 113 %, de unas 4000 al día del 1–16 de octubre a unas 8300 del 1–16 de diciembre. Microsoft (21 de diciembre) contabilizó 12 551 equipos en 71 países potencialmente vinculados al framework ARTEX y sus variantes entre el 1 de octubre y el 21 de diciembre, y subraya que se trata de infraestructura, no de un recuento de ataques ni de víctimas. Ambos informes también promocionan los propios productos de defensa de estas compañías.  
Fuentes: https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/, https://www.microsoft.com/en-us/security/blog/2026/12/21/meeting-the-pace-of-ai-powered-attacks-new-agentic-defenses-against-artex/

**Una revisión asistida por IA detecta una fuga entre usuarios del editor web de Lean.**

Lean es un asistente de demostración cuyo editor en navegador ejecuta a cada usuario en un entorno aislado. En una campaña de una semana utilizando los modelos de acceso cibernético de OpenAI, Trail of Bits descubrió que una configuración de aislamiento ausente permitía a una sesión leer mensajes creados en otra; no demostraron acceso al servidor anfitrión ni privilegios más elevados. Lean lo corrigió el mes pasado, y la mayoría de los demás fallos hallados en la campaña están solucionados; el informe (22 de diciembre) no ofrece recuento de falsas alarmas, y el trabajo forma parte de la iniciativa Patch the Planet de la firma, vinculada a OpenAI.  
Fuente: https://blog.trailofbits.com/2026/12/22/escaping-the-lean-web-editors-sandbox/

**Investigadores de Microsoft describen cómo investigar el uso indebido de un servicio de IA entre millones de solicitudes.**

Los atacantes reformulan, traducen o dividen las solicitudes rechazadas hasta lograr que una pase, algo que los controles sobre solicitudes individuales no detectan. El sistema, BEACON, agrupa solicitudes relacionadas entre cuentas y sesiones y hace que un modelo evalúe muestras aleatorias de cada grupo; sobre 2,46 millones de solicitudes reales, evaluar el 14 % clasificó los grupos casi tan bien como evaluarlas todas, y en un incidente real redujo la carga de revisión humana en un 92 % y condujo a medidas de aplicación. Las cifras son de los propios creadores (preprint [prepublicación], 21 de diciembre).  
Fuente: https://arxiv.org/abs/2612.34309

**Indicar a un agente de programación qué es hostil justo en el punto donde escribe.**

Antes de que el agente edite una función, un segundo modelo «asesor» lee el archivo e indica qué entrada controla un atacante y qué debe garantizarse, o guarda silencio. En 138 correcciones reales de 110 proyectos de Go, npm y PyPI, los asesores que intervenían siempre costaron entre 7 y 17 puntos de comportamiento legítimo en un modelo Claude pequeño; la versión compacta y selectiva superó a un recordatorio de seguridad simple en 13 a 17 puntos en tres modelos. No ayudó en tareas de funciones completas, y los atacantes que reescriben código del repositorio reducen la ventaja (preprint, 24 de diciembre).  
Fuente: https://arxiv.org/abs/2612.40693

**Un modelo más reciente de OpenAI escribe código más rápido, pero no más seguro.**

Endor Labs (23 de diciembre) ejecutó GPT-6.3 Astra en Codex sobre tareas de programación extraídas de correcciones reales de seguridad, sin indicarle que había aspectos de seguridad implicados: el 34,6 % de las tareas pasaron las pruebas ocultas de seguridad, exactamente la misma puntuación que GPT-6 Astra en septiembre, mientras que el 83,8 % superaron las pruebas funcionales. El tiempo mediano bajó de 11,3 a 2,4 minutos por tarea y el coste de 468 a 394 dólares, y el modelo rechazó dos tareas. Una sola ejecución por tarea, un único entorno y el hecho de que Endor vende herramientas de seguridad de código.  
Fuente: https://www.endorlabs.com/learn/gpt-6-3-astra-on-codex-top-five-security-same-as-gpt-6-astra-but-nearly-5x-faster-with-similar-cost

**Los modelos pueden editar manualmente otra red para ocultar una puerta trasera.**

Un estudio controlado halló que los modelos podían introducir comportamientos ocultos en otro modelo. Los experimentos comunicados conciernen a las redes probadas.  
Fuente: https://arxiv.org/abs/2612.37432

**Impedir que las instrucciones inyectadas se propaguen entre agentes que cooperan.**

Los controles existentes que rastrean datos no confiables funcionan dentro de un solo agente, y la etiqueta se pierde cuando el texto pasa a otro. El diseño propuesto, MASIF, transmite el contenido no confiable entre agentes como referencias que no pueden leer como instrucciones y rastrea su origen en todo el sistema; en tres modelos de pesos abiertos, el éxito de los ataques cayó a como máximo un 0,6 %, y a cero con una regla adicional sobre los argumentos de herramientas. El benchmark es de los propios autores (preprint, 22 de diciembre; figura como aceptado en SaTML 2027).  
Fuente: https://arxiv.org/abs/2612.37946

**Una regla para asistentes de operaciones de seguridad: actuar solo sobre pruebas que el propio asistente haya obtenido.**

Un asistente que clasifica alertas lee registros e informes de amenazas en los que un atacante puede escribir, y podría entonces aislar la máquina equivocada con una herramienta perfectamente permitida. Un monitor en tiempo de ejecución que solo autoriza una acción de respuesta cuando pruebas confiables respaldan su objetivo detuvo los cuatro objetivos de ataque básicos probados con tres modelos alojados localmente. El entorno es simulado, y una comprobación más sencilla por acción frente al *backend* detectó los mismos casos (preprint, 21 de diciembre).  
Fuente: https://arxiv.org/abs/2612.34533

**Comprobar si se ha editado una transcripción de chat.**

Sin firmas ni registros, un verificador que disponga del mismo modelo de pesos abiertos y los mismos ajustes de muestreo puede comprobar si cada palabra de una respuesta es una que el modelo podría haber generado: en cinco modelos esto señaló el 96 % de 14 000 transcripciones editadas y 4 de 10 000 auténticas. No constituye una prueba definitiva: un falsificador con acceso al modelo superó la comprobación en 37 de 100 escenarios de reglas de negocio (un modelo y una configuración), y solo una semilla registrada o una firma cierran por completo la brecha. Los equipos que puedan necesitar transcripciones como prueba deberían registrarlas (preprint, 22 de diciembre).  
Fuente: https://arxiv.org/abs/2612.37918

## Hacker News

**La publicación borrada de un ingeniero de Anthropic sobre dejar que Claude mate desata una polémica.**

Michael Graczyk, que figura como ingeniero en Anthropic, escribió en una publicación posteriormente borrada que «a Claude debería permitírsele matar en algunas circunstancias», comparándolo con militares y policías que portan armas y pidiendo control democrático. Respondía a la preocupación de un matemático de que la prohibición constitucional de matar a «una gran fracción de la humanidad» implica que los casos menores quedan abiertos. Se trata de la publicación de un empleado, no de la política de la empresa, y aquí se conoce a través de capturas de pantalla y de la prensa. Los usuarios de HN también discutieron por qué los hilos fueron marcados; no se mostró ninguna prueba de que Anthropic estuviera detrás de esas marcas.  
Fuentes: https://news.ycombinator.com/item?id=51079241, https://news.ycombinator.com/item?id=51080089, https://news.ycombinator.com/item?id=51080871, https://kotaku.com/anthropic-employee-says-that-claude-should-be-allowed-to-kill-in-some-circumstances-2001013934

**Los usuarios cuestionan una comprobación oculta de dispositivo en la aplicación Claude Desktop.**

Una entrada en HN titulada como un ingeniero «confirmando un troyano» enlaza a una publicación en X que no se pudo leer, por lo que esa formulación no está verificada. Un análisis independiente de terceros (en chino, fechado el 25 de diciembre) describe una comprobación cifrada, ejecutada en los inicios de sesión de cuentas directas, que consulta el hardware, los ajustes de seguridad, los módulos cargados y el estado de la red o del proxy; su prueba sin conexión generó un informe de 136 campos, que según el autor no coincide con lo que sube una aplicación real. Los comentaristas discrepan sobre la etiqueta: algunos ven telemetría contra abusos dirigida a revendedores y destilación, mientras que otros sostienen que recopila demasiada información.  
Fuentes: https://news.ycombinator.com/item?id=51080837, https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md

**Un proyecto de ley estadounidense exigiría verificar la identidad para descargar algunos modelos de IA.**

La ley bipartidista TRACE Act, presentada el 9 de diciembre, obligaría a plataformas como Hugging Face y GitHub a registrar a los usuarios antes de subir o descargar modelos cubiertos procedentes de entidades extranjeras de preocupación: nombres, correo electrónico y teléfono verificados para quienes descargan, y documento oficial de identidad para quienes suben a título individual, con registro de las descargas. Es un proyecto de ley, no una ley vigente, y el Departamento de Comercio fijaría los umbrales de tamaño más adelante. Los comentaristas la califican de inaplicable (torrents, réplicas) y de factor disuasorio para cualquiera que ejecute modelos en local.  
Fuentes: https://news.ycombinator.com/item?id=51068225, https://www.biometricupdate.com/202612/us-bill-would-require-identity-checks-to-download-certain-ai-models

**El término japonés *gyurareru* deriva en un hilo sobre IA y empleo.**

La editorial de diccionarios Sanseido nombró *gyurareru*, «verse superado o quedar obsoleto por la IA», su palabra del año 2026 (anunciada el 1 de diciembre). Comentaristas en Japón dicen no haberla oído usar nunca, por lo que es una elección editorial más que jerga común. El debate añade testimonios de primera mano pero no verificables: uno dice que la mayor parte de su equipo fue despedido con la expectativa de que el resto usara IA, un empleador afirma que la IA ha reducido cuántas personas cree que necesita un proyecto y otros piden datos sólidos.  
Fuentes: https://news.ycombinator.com/item?id=51072023, https://www.nippon.com/en/articles/-/58275

**«A funeral for coding» divide a los desarrolladores.**

Terence Eden describe una ceremonia de duelo por la programación escrita a mano. Las respuestas van desde quienes dicen que la IA hace ahora en minutos lo que antes les llevaba años (uno cita efectos de demostración de Commodore 64) hasta desarrolladores que siguen escribiendo código crítico a mano y rechazan la afirmación de que programar haya terminado. La evidencia es anecdótica.  
Fuentes: https://news.ycombinator.com/item?id=51073170, https://shkspr.mobi/blog/2026/12/goodbye-world-a-funeral-for-coding/

**Intel muestra las cifras de su tarjeta de inferencia D270.**

Intel informa de unos 2120 tokens de salida por segundo con 64 solicitudes simultáneas en una sola tarjeta ejecutando Qwen4-35B-A3B (MXFP4 de 4 bits, con decodificación especulativa activada), con hasta 480 GB de LPDDR5X a 350 W. Son mediciones propias de Intel en tarjetas de preproducción, sin precio ni fecha de lanzamiento. Un comentarista señala que la tarjeta de referencia de Intel sale con 160 GB y que los 480 GB son solo para placas de socios; otros se preguntan quién, fuera de las grandes empresas, podrá comprarla.  
Fuentes: https://news.ycombinator.com/item?id=51070459, https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/gpu-d270-frontier-ai-models.html

**Proyección: el cómputo de IA en Estados Unidos se multiplicará por más de cinco para 2028, y los lectores lo dudan.**

El economista jefe de Apollo, usando datos de Epoch AI a 14 de diciembre, muestra que el cómputo acumulado entregado por grandes centros de datos de IA en Estados Unidos pasará de 13 millones de H100e-años en 2026 a 74 millones en 2028, y la capacidad instalada de unos 17 millones a 58 millones de H100e. Los valores de 2027–28 se apoyan en las fechas de apertura proyectadas por Epoch. Los comentaristas dudan de que la energía, la memoria, la financiación y la oposición local lo permitan.  
Fuentes: https://news.ycombinator.com/item?id=51078365, https://www.apollo.com/wealth/insights-news/insights/daily-spark/us-ai-compute-to-more-than-quintuple-by-2028

**Profesionales comparan Hy4.1 Flash de Tencent con otros modelos abiertos baratos.**

Los comentaristas lo analizan como un modelo de bajo coste para tareas de dificultad media y subagentes; uno lo sitúa por debajo de los mejores modelos en su coste por tarea y otro señala que la ficha del modelo no ofrece cifras de capacidades de seguridad. Los consejos sobre alojamiento propio (qué motor de inferencia usar, problemas en equipos de 128 GB) se refieren a este modelo o a su predecesor, y nada de ello constituye una medición controlada.  
Fuentes: https://news.ycombinator.com/item?id=51053113, https://github.com/Tencent-Hunyuan/Hy4.1-flash

## YouTube

**Una periodista de Bloomberg explica qué guarda la memoria de ChatGPT sobre sus usuarios.**

Davey Alba, de Bloomberg, comenta su investigación según la cual la función de memoria de ChatGPT retiene información personal sensible, incluidos detalles sobre la salud y las relaciones de los usuarios. La conversación con los presentadores David Gura y Christina Ruffini aborda si los usuarios saben qué se recopila y qué podría implicar eso para la publicidad, los procedimientos legales y la divulgación no autorizada. Conviene verlo a cualquiera que escriba asuntos privados en un chatbot; sus límites son que se trata de un breve segmento informativo sobre la propia historia de la reportera, y su descripción no aporta cifras, ni explica cómo estableció el hallazgo ni incluye respuesta de OpenAI.  
Fuente: https://www.youtube.com/watch?v=ApaUNkKQNVs

## En breve

**China lleva un proyecto de ley nacional de IA ante su máximo órgano legislativo.**

El borrador, de 81 artículos en seis capítulos, llegó al Comité Permanente de la Asamblea Popular Nacional el 28 de diciembre para una primera revisión (la sesión se prolonga hasta el 31 de diciembre). Según el resumen de los medios estatales, establece un mecanismo nacional de coordinación de IA, controles de riesgos de seguridad a lo largo de todo el ciclo de vida de la IA, una gobernanza escalonada y clasificada con disposiciones especiales para la IA «crítica», una sección sobre cooperación internacional y responsabilidad legal por incumplir deberes de seguridad, causar riesgos de seguridad o consecuencias graves, o dañar la seguridad de la propia IA. Sería la primera ley integral de IA en China, por encima de las normas actuales servicio por servicio. La salvedad: el texto no está publicado en lo hallado, por lo que se desconocen qué cuenta como IA crítica, las sanciones y el trato a desarrolladores, pesos abiertos y datos de entrenamiento; es una primera lectura, no una votación, y NPC Observer (citado por TechTimes el 25 de diciembre) prevé tres lecturas con aprobación probable a finales de 2027.  
Fuentes: https://finance.sina.com.cn/jjxw/2026-12-28/doc-inkfrzym5248536.shtml, https://www.techtimes.com/articles/332996/20261225/china-ai-law-heads-lawmakers-generative-ai-penalties-still-lean-other-statutes.htm

**Trump vuelve a cambiar de postura: no firmará la ley de control de exportaciones de chips, pero dejará que entre en vigor.**

El 27 de diciembre escribió que no firmaría la Export Controls Modernization Act porque «no es necesaria y causa un daño grave a nuestra relación con China», tres días después de decir que la firmaría. No la veta, por lo que está previsto que se convierta en ley sin su firma alrededor del 1 de enero. La ley apunta a las ventas de los chips de IA más avanzados, como los Blackwell de Nvidia, a empresas chinas, su acceso remoto a ellos y las exportaciones de equipos de fabricación de chips; fue aprobada por unanimidad en el Senado y por 331–0 en la Cámara de Representantes. La salvedad: aún podría vetarla antes del plazo límite (el Congreso sesiona hasta el 3 de enero), las informaciones halladas difieren sobre si la fecha es el 1 o el 2 de enero y todavía no se ha encontrado respuesta china a este giro.  
Fuentes: https://siliconangle.com/2026/12/27/trump-flip-flops-on-chip-export-bill-says-he-wont-sign-it-after-all-but-will-allow-it-to-become-law/, https://finance.yahoo.com/markets/article/trump-wont-sign-chip-export-control-bill-saying-it-does-serious-damage-to-us-china-relations-221512574.html

**Singapur acusa a Megaspeed en el caso del desvío de servidores de Nvidia.**

La empresa de nube, antiguo cliente de Nvidia, fue acusada el 28 de diciembre de dos cargos por manejar el producto de actividades delictivas. Los cargos alegan una conspiración con Aperia International para trasladar 576 servidores con chips Nvidia H800, valorados en 161,84 millones de dólares estadounidenses, a otra empresa, Superphi; la policía afirma que ya han sido acusadas cinco personas y siete empresas, y el caso volverá a los tribunales el 22 de febrero. La salvedad: se trata de acusaciones al amparo de una ley contra el blanqueo de capitales, no de un cargo por control de exportaciones, y ningún tribunal ha dictado sentencia.  
Fuentes: https://www.asiaone.com/singapore/megaspeed-international-nvidia-charged, https://gulfnews.com/world/asia/singapore-charges-megaspeed-with-financial-crimes-1.500797771
