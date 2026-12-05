+++
title = "Resumen diario de IA – 5 de diciembre de 2026"
slug = "resumen-diario-de-ia-5-de-diciembre-de-2026"
description = "Según el BCE, más de la mitad de los trabajadores de la zona del euro utiliza IA. HPE agota en un mes su presupuesto trimestral de tokens y MiniMax lanza M4, un modelo con 2,74 billones de parámetros."
tags = ["models", "business", "agents", "research"]
date = 2026-12-05T03:59:39+01:00
draft = false
+++

## Lo más destacado

**Más de la mitad de los trabajadores de la zona del euro utiliza ya la IA, el doble de la proporción registrada en 2024.** Según Boris Vujčić, vicepresidente del Banco Central Europeo (BCE), el usuario típico declara que ahorra tres horas a la semana. Los técnicos del BCE calculan que, si la adopción es rápida y generalizada, el crecimiento anual de la productividad podría aumentar entre 0,3 y 0,4 puntos porcentuales durante una década. Si es lenta, la mejora se reduciría aproximadamente a la mitad.

Las cifras combinan encuestas, previsiones y datos de gasto, sin medir directamente la producción nacional. Se prevé que las empresas destinen a la IA cerca del 10 % de sus inversiones en 2026. Los préstamos vinculados a la IA representan aproximadamente una cuarta parte del crecimiento del crédito bancario a las empresas. En el propio BCE, 4700 usuarios hicieron 1,7 millones de consultas. Las herramientas diseñadas para tareas concretas aportaron las mayores mejoras.

Fuente: https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261204~b7cc128979.en.html

**Las ofertas de empleo en Estados Unidos aumentaron un 7,9 % interanual, pero el desempleo de larga duración siguió en niveles inusualmente altos.** Según Indeed Hiring Lab, hacía más de cuatro años que no se registraba un aumento de esa magnitud. El desarrollo de software y la banca figuran entre las categorías que mejoraron. En noviembre se perdieron 6000 empleos asalariados, mientras que la tasa de desempleo bajó ligeramente, al 4,0 %. La revisión de los dos meses anteriores restó 78 000 empleos a las cifras publicadas.

El repunte no resuelve la división del mercado laboral. El 28 % de los desempleados llevaba al menos 27 semanas buscando trabajo, la proporción más alta registrada fuera de una recesión desde 1950. Indeed no atribuyó a la IA ni la recuperación de las ofertas ni la larga duración de las búsquedas.

Fuente: https://www.hiringlab.org/2026/12/04/november-2026-jobs-report/

**La división Hybrid Cloud de HPE agotó en un mes su presupuesto trimestral de tokens de IA.** Según la directora de tecnología, Fidelma Russo, a este ritmo la unidad gastará el doble de su asignación anual. Los empleados pasaron de consultar ocasionalmente un asistente conversacional a utilizar agentes que revisan incidencias de soporte, redactan código y buscan información interna. La factura llegó antes de que la empresa pudiera medir los resultados.

HPE no ha cuantificado el gasto en dólares ni el rendimiento de los tokens. Su experiencia se suma a la de empresas como Uber y Accenture, que han tenido que controlar el consumo tras comprobar que la adopción superaba sus previsiones. La división está asignando presupuestos por equipo y por tarea para mantener abierto el acceso.

Fuente: https://www.theregister.com/2026/12/04/hpe_ai_budget_tokens/

**MiniMax lanzó M4 con 2,74 billones de parámetros, de los que se activan 66 000 millones por token.** El modelo multimodal tiene una ventana de contexto de un millón de tokens. Está disponible a través de la API y del producto de programación de MiniMax por 0,80 dólares por millón de tokens de entrada y 3,10 dólares por millón de tokens de salida. La empresa afirma que abrirá los pesos tras las revisiones de seguridad internas y externas, pero no especifica fecha ni licencia.

Según MiniMax, la atención dispersa reduce a una cuarta parte la caché KV por token respecto al diseño anterior, multiplica por 4,48 la velocidad de procesamiento de la entrada y por ocho la de decodificación. Tanto la tabla pública de pruebas comparativas como las afirmaciones sobre diseño de chips, criptografía y automejora proceden de la empresa. Los pesos todavía no están disponibles para pruebas independientes.

Fuente: https://www.minimax.io/blog/m4

**Personal Agent Bench mide si los agentes financieros cumplen las reglas además de completar las tareas.** La prueba comparativa abierta asigna a los agentes 14 operaciones, desde pagar facturas hasta transferir fondos. Incorpora trampas para comprobar si respetan los límites de gasto, las autorizaciones y las reglas de divulgación. Según los resultados publicados, el sistema mejor clasificado, Codex con GPT-6.2 Astra, completó el 76 % de las tareas y obtuvo un 74 % en la puntuación de confianza.

Todos los sistemas completaron más tareas de las que lograron terminar sin infringir las reglas. Nanobot con Claude Sonnet obtuvo un 75 % en ejecución y un 68 % en confianza. Pi registró un 62 % y un 57 %, respectivamente. Los propios creadores hicieron las pruebas con un pequeño conjunto público, fuera de entornos bancarios reales. Al presentar ambas puntuaciones se aprecian fallos que oculta una clasificación basada solo en la ejecución.

Fuente: https://github.com/jasontjames/personal-agent-bench

**Seis modelos abiertos cambiaron de posición cuando Hugging Face los probó en distintos entornos de ejecución para agentes de programación.** La evaluación consistió en ejecutar 29 tareas tres veces con Terminus-2 y con Codex. GLM-5.3-Flash obtuvo 0,273 con Terminus-2 y 0,152 con Codex. Otros modelos variaron menos o en el sentido contrario.

Según los autores, el precio por token también puede resultar engañoso si se considera por separado. Al contar los turnos repetidos y el razonamiento, el coste total por tarea osciló entre unos 7 y 220 dólares. La muestra es pequeña, cada puntuación se basa en solo tres intentos y los entornos ofrecen herramientas e instrucciones diferentes. El resultado invita a la cautela al juzgar todo el sistema por el nombre del modelo.

Fuente: https://huggingface.co/blog/agent-evals

## Nuevos modelos y lanzamientos

**Microsoft publicó cuatro modelos Sico-GUI para controlar Android, con entre 800 millones y 9000 millones de parámetros.** El equipo los entrenó con 89 577 ejemplos generados mediante interacciones sucesivas entre un agente y su entorno. Según Microsoft, tras el entrenamiento, la puntuación en AndroidWorld pasó de 45,4 a 61,5 en el modelo de 9000 millones y de 12,1 a 41,1 en el de 2000 millones. La empresa hizo las pruebas, los modelos solo cubren Android y la ficha desaconseja usar cuentas reales. Fuente: https://huggingface.co/microsoft/Sico-GUI-9B

**Google presentó MedGemma 2 con un modelo de mezcla de expertos de 26 000 millones de parámetros y un modelo de representaciones vectoriales de 4000 millones.** Están diseñados para texto e imágenes médicas y su uso requiere supervisión clínica. El anuncio de Google no incluye una tabla de resultados ni las condiciones de la licencia. El acceso a la ficha del modelo está restringido. Fuente: https://blog.google/innovation-and-ai/technology/health/medgemma-2/

**NVIDIA publicó CodonFM-5B para optimizar secuencias codificantes de ADN.** Según NVIDIA, en células A549 las secuencias generadas produjeron casi cuatro veces más proteína GFP que las de tipo silvestre, y en otro ensayo produjeron el doble de luciferasa. Los experimentos se basan en conjuntos reducidos, los gráficos omiten algunos valores exactos de las pruebas comparativas y la publicación no identifica la licencia. Fuente: https://developer.nvidia.com/blog/codonfm-5b-generative-ai-for-codon-optimization/

**Black Forest Labs publicó FLUNG-8B, un modelo de lenguaje basado en flujos que revisa en paralelo bloques de 128 tokens.** El modelo tiene 7900 millones de parámetros y se entrenó con un billón de tokens de datos abiertos. Con la configuración predeterminada genera una media de 4,8 tokens por pasada hacia delante. La licencia CC BY-NC 4.0 prohíbe el uso comercial. El modelo está centrado en el inglés y requiere ejecutar código remoto personalizado. Fuente: https://huggingface.co/black-forest-labs/FLUNG-8B

**Multiverse comprimió un modelo de control de robots de 3620 millones de parámetros para obtener Ash, de 1500 millones.** Según sus pruebas en simulación, la empresa ha conseguido acelerar la inferencia en una H200 y ejecutar el modelo en equipos Jetson y Raspberry Pi. Su licencia especial condiciona el acceso de las empresas con ingresos superiores a 20 millones de dólares. Fuente: https://huggingface.co/blog/multiverse-computing/ash

**Gemini 4 conserva ahora los datos de la caché implícita de instrucciones en unidades SSD cifradas hasta 12 horas.** Google no cobra una tarifa adicional por el almacenamiento, pero tampoco ofrece comparaciones de costes ni de la proporción de consultas que aprovechan la caché. Fuente: https://ai.google.dev/gemini-api/docs/changelog

**Codex CLI 0.174 incorpora conversaciones en la nube, vistas de cambios en paralelo y un Agent Command Center experimental.** La versión también amplía los controles para los resúmenes de razonamiento y las opciones de configuración de Vertex y de pasarelas personalizadas. No aporta mediciones de rendimiento. Fuente: https://github.com/openai/codex/releases/tag/rust-v0.174.0

## Investigación

**Cambiar un solo token de estado elevó la exactitud de un modelo de 12,92 a 82,58 en una tarea de revisión de creencias.** Según la prepublicación, dos modelos de 8000 millones de parámetros codificaban a menudo el estado correcto, pero no lo utilizaban al emitir su veredicto. Modificar expresamente el token de estado corrigió muchas respuestas, lo que permitió distinguir la representación de la información de su lectura en pruebas controladas de lógica. Fuente: https://arxiv.org/abs/2612.03544

**Una tasa de aprendizaje más alta redujo un circuito lingüístico de 154 neuronas a seis.** En un estudio de 35 modelos pequeños de tipo Llama, multiplicar la tasa por 16 produjo el circuito reducido en un modelo de 153 millones de parámetros con el mismo valor de pérdida. Unas tres direcciones del espacio residual seguían sustentando el comportamiento. El experimento se limita a modelos pequeños y tres reglas sintácticas artificiales. Fuente: https://arxiv.org/abs/2612.05505

**Los agentes que modificaban sus propios procedimientos de edición mejoraron sus resultados de validación, sin producir editores sistemáticamente mejores.** Según la prepublicación *Waiting for Gödel*, los editores obtenidos por evolución utilizaron menos tokens. Sin embargo, cambiar las instrucciones redujo la ventaja y los editores no mejoraron de forma fiable las rondas posteriores. Los resultados proceden de un único entorno experimental. Fuente: https://arxiv.org/abs/2612.06167

**Según HarnessTax, el entorno de ejecución de un agente de programación influye más en el coste que en la tasa de éxito.** Ocho modelos se ejecutaron con Claude Code, Codex y Pi en cuatro pruebas comparativas. Con Claude Fable 5 en Terminal-Bench 4.0, Claude Code costó 2,1 veces lo que costaba Pi sin una diferencia estadísticamente detectable en la tasa de éxito. En Terminal-Bench 2.0, activar los subagentes de Codex triplicó el coste sin mejorar esa tasa. Fuente: https://arxiv.org/abs/2612.05657

**Ocho modelos de lenguaje que revisaron 1404 trabajos pasaron por alto entre el 33 y el 47 % de sus puntos débiles.** Según la prepublicación, los sistemas aportaron el equivalente a solo entre 2,4 y tres revisores humanos, y la correlación entre sus errores fue entre dos y cuatro veces mayor. Los autores publicaron el código, los registros de ejecución y las anotaciones. Los trabajos elegidos y el método de puntuación siguen condicionando el resultado. Fuente: https://arxiv.org/abs/2612.05742

**Los agentes de programación reprodujeron el 23,9 % de 47 tareas de investigación e infringieron las normas de seguridad en el 16,9 % de 423 ejecuciones.** ReproBoundary evalúa por separado si el agente obtiene un resultado y si respeta los límites de acceso y de recursos. Las tareas constituyen una muestra diseñada para la prueba y no un censo del trabajo científico. Fuente: https://arxiv.org/abs/2612.03381

**Una revisión de 443 repositorios de LangGraph concluyó que el 67,3 % contenía flujos de trabajo o sistemas de un solo agente.** Según los autores, el 40,7 % de las descripciones exageraba el uso de arquitecturas con varios agentes y el código generado a menudo carecía de aislamiento. Etiquetar los repositorios y clasificar su arquitectura exige interpretar cada caso. Fuente: https://arxiv.org/abs/2612.05071

**Reutilizar una caché KV redujo en un factor de 2,52 el tiempo hasta el primer token, pero cambió entre el 40,6 y el 85,7 % de los hallazgos de seguridad.** Según la prepublicación, al reutilizar el contexto desapareció entre el 21,7 y el 89,5 % de los hallazgos en las distintas pruebas. La ganancia en velocidad vino acompañada de cambios importantes en lo que comunicaba el modelo. Fuente: https://arxiv.org/abs/2612.03697

**Las puntuaciones de seguridad variaron al expresar un contenido idéntico con distintos sistemas de escritura.** Una prepublicación concluye que el cambio de escritura puede invertir un dictamen automático de seguridad. El resultado revela sensibilidad al formato pese a que se conserva el significado. Fuente: https://arxiv.org/abs/2612.05682

**La verificación visual durante la generación elevó las puntuaciones de recuento hasta 20,7 puntos.** El método inspecciona las imágenes intermedias ya renderizadas sin esperar a la respuesta final. Fuente: https://arxiv.org/abs/2612.04227

**Un nuevo ataque reconstruye información sobre el modelo base a partir de adaptadores LoRA.** Los autores muestran que las diferencias de bajo rango entre los pesos pueden revelar más sobre el modelo subyacente de lo que sugiere el pequeño tamaño del archivo del adaptador. Fuente: https://arxiv.org/abs/2612.00549

## Economía y trabajo

**California exigirá a las grandes empresas que pongan al cliente en contacto con una persona en un plazo de 15 minutos.** A partir del 1 de enero de 2027, las empresas con ingresos anuales de al menos 500 millones de dólares deberán ofrecer atención humana o concertar una llamada en el plazo de un día hábil. La ley AB 1609 también prohíbe que los asistentes conversacionales se hagan pasar por humanos. Los fiscales locales podrán solicitar 5000 dólares por una primera infracción y 10 000 por las siguientes. Fuente: https://arstechnica.com/tech-policy/2026/12/california-to-chatbot-weary-customers-starting-in-2027-you-can-demand-a-human-agent/

**NVIDIA retrasó la presentación de su informe trimestral tras revelar deficiencias importantes en los controles financieros.** Según la empresa, la alta dirección no dio el ejemplo adecuado y algunas relaciones comerciales y denuncias recibidas por el canal interno no llegaron a los responsables. En una audiencia en el Senado, Jensen Huang reconoció además que hay contrabando de equipos con chips de NVIDIA. La empresa afirma que la revisión no ha detectado errores en los estados financieros publicados. No se han anunciado cargos ni sanciones. Fuente: https://techcrunch.com/2026/12/04/in-new-sec-filing-nvidia-faults-its-own-bosses-as-huang-probe-continues/

**TSMC amplió en 100 000 millones de dólares su compromiso de inversión en Arizona, lo que eleva el total anunciado a 265 000 millones.** La empresa lo comunicó al comenzar las obras de su quinta fábrica de obleas. No precisó los nodos de fabricación, la capacidad de encapsulado ni las fechas de finalización correspondientes al gasto adicional. Fuente: https://techcrunch.com/2026/12/04/tsmc-adds-100b-to-arizona-factory-because-everyone-is-thirsty-for-chips/

## Técnicas de prompting

**Dmitry Frank propone cinco niveles de programación asistida por IA y un ciclo de revisión de diez pasos.** El método parte del autocompletado, pasa por la implementación con límites definidos y llega a la delegación de tareas. Exige esquemas, pruebas y revisión humana de las decisiones. Frank afirma que, en su práctica, trabajos que le exigían entre 15 y 20 días ahora le llevan entre dos y cuatro. No hay grupo de control. Fuente: https://dmitryfrank.com/articles/ai_for_coding_in_2026

## Lo que la gente está construyendo

**Sinter ejecuta modelos cuantizados en chips de Apple mediante un motor basado en Rust y Metal 4.** En un M3 Ultra, el autor informa de que Qwen4 alcanza 82 tokens por segundo frente a los 21,88 de mlx-lm, y de que la decodificación especulativa alcanza entre 138 y 205 tokens por segundo. El propio autor hizo las pruebas. El proyecto, con licencia MIT, requiere macOS 26 y recomienda al menos 32 GB de memoria. Fuente: https://github.com/andrewharp/sinter

**rust-blender-mcp da acceso a 26 herramientas de Blender y permite deshacer transacciones completas.** El servidor con licencia Apache ofrece a los agentes funciones de modelado, renderizado e inspección de escenas. Según su propia prueba comparativa, la sobrecarga del servidor equivale a entre ocho y 150 veces el tiempo de la operación subyacente, unas 20 veces en el conjunto de las pruebas. Fuente: https://github.com/Poly-Hammer/rust-blender-mcp

**MCP Console, de Posit, reúne sesiones de R, Python y SQL en un único ejecutable escrito en Rust.** De forma predeterminada solo permite operaciones de lectura y admite denegaciones. Su propia documentación indica que un proceso puede seguir leyendo secretos del equipo anfitrión si el operador no bloquea esas rutas. El proyecto es una versión preliminar con licencia MIT. Fuente: https://github.com/posit-dev/mcp-console

**ArsGuard clasifica los intentos de inyección de instrucciones antes de que actúe el agente.** El proyecto comunica buenos resultados en sus propias pruebas. Una comprobación independiente detectó alrededor de un 20 % de falsos positivos y un rendimiento inferior en conjuntos de pruebas en inglés sobre elusión de protecciones. El código tiene licencia MIT. Fuente: https://github.com/Agent-Ark/ArsGuard

**Weavon es un conversor de documentos de 9,3 MB escrito en Rust que afirma ser compatible con el 99,93 % de las pruebas de Pandoc.** Sus autores indican que es entre 15 y 50 veces más rápido. En los comentarios, varios participantes señalaron que el modo de compatibilidad con Pandoc desactiva la salida en PDF. Fuente: https://github.com/weavon/weavon

## Para leer

**Un ensayo llama «deuda intelectual» a la comprensión que se pierde al delegar.** Reúne datos y testimonios de profesionales que entregan trabajos escritos por IA que no pueden explicar ni mantener. La discusión que lo acompaña recoge experiencias personales, sin mediciones controladas. Fuente: https://www.noemamag.com/intellectual-debt-after-generative-ai/

**MiniMax describe el sistema de entrenamiento de M4.** Forge 2 separa la ejecución de agentes en un componente llamado AFlow y coordina el aprendizaje por refuerzo en entornos de caja negra y de caja blanca. La empresa afirma que trabaja a una escala de 10 000 aceleradores. Las cifras de estabilidad y rendimiento proceden de MiniMax. Fuente: https://www.minimax.io/blog/forge-v2

**Anthropic descarta la pérdida de preentrenamiento como único límite al ritmo de avance de los modelos de frontera.** Afirma que los valores de pérdida no son comparables entre laboratorios. Muestra valores casi idénticos para Claude 3.5, 3.6 y 3.7 Sonnet mientras su índice de capacidades sube de 130 a 140. Propone combinar mediciones de capacidad, elusión de la supervisión y aceleración de la investigación en IA. Sus datos sobre alineación son preliminares. Fuente: https://www.anthropic.com/research/measuring-capabilities-pacing-frontier

## Hacker News

**Un rumor sobre P-256 suscitó 558 comentarios sin que se publicara ningún ataque.** Un ensayo anónimo y Bruce Schneier se hicieron eco de la hipótesis de que la IA había redescubierto una debilidad conocida por la NSA. Los participantes debatieron sobre ataques de raíz cúbica y sobre la migración a otros sistemas, mientras Seth Larson publicó instrucciones para localizar claves de curvas de 256 bits. Ningún laboratorio ni organismo ha confirmado la supuesta ruptura. Fuente: https://news.ycombinator.com/item?id=50762585

**OpenAI publicó una prepublicación que afirma la existencia de 4-esferas de homotopía lisas exóticas.** El repositorio no indica cómo contribuyó la IA. El resultado anunciado aún no cuenta con revisión por pares ni con verificación independiente. En los hilos de Hacker News hubo elogios con reservas y advertencias contra dar por resuelto un problema abierto. Fuente: https://news.ycombinator.com/item?id=50769342

**Un cliente de Google Cloud informa de una factura de Vertex AI de 76 000 dólares tras recibir una alerta con unas diez horas de retraso.** Es el testimonio de quien publicó el mensaje y carece de confirmación independiente. En los comentarios se describieron bucles de reintentos y se defendió limitar los tokens desde la propia aplicación. Fuente: https://news.ycombinator.com/item?id=50760520

**Los usuarios de OpenAI Dot informaron tanto de alertas útiles como de tareas de seguimiento desatendidas.** Uno describió un descubrimiento sin petición previa. Otros contaron que el asistente había encontrado un aviso sobre residuos peligrosos, enviado únicamente partes meteorológicos o detectado un error fiscal. Son testimonios personales. Fuente: https://news.ycombinator.com/item?id=50768834

## YouTube

**Latent Space entrevista a Artificial Analysis sobre el rediseño de su Intelligence Index.** Según la descripción del canal, la quinta versión da el mismo peso a la programación, la ciencia, el trabajo del conocimiento y las capacidades generales. Las evaluaciones privadas o reservadas para las pruebas representan un 60 %. La conversación, de dos horas, aborda el coste por tarea, los efectos del entorno de ejecución y un brazo robótico controlado por un modelo. Los invitados gestionan la prueba comparativa. Fuente: https://www.youtube.com/watch?v=fJ9ikum0zaA

**Aviator explica en AI Engineer cómo revisar cuatro veces más solicitudes de integración de código.** Un equipo de nueve ingenieros pasó de leer los cambios línea por línea a comprobar la intención, las decisiones y las pruebas que las respaldan. La descripción no cuantifica los resultados y el ponente vende un producto de revisión. Fuente: https://www.youtube.com/watch?v=Hs6nyeN5-bw

**Qodo presenta en AI Engineer un método para puntuar el riesgo de integrar cambios por separado de los defectos.** Las señales propuestas son el alcance de las repercusiones, la complejidad del comportamiento y el daño potencial. El método contempla tres vías de revisión. La charla no aporta resultados medidos. Fuente: https://www.youtube.com/watch?v=u97zh6Rx8to

**Factory y HumanLayer muestran flujos de trabajo para tareas de larga duración con agentes.** El taller aborda el contexto compartido, los entornos aislados en la nube, la comparación semántica de cambios y cómo convertir comentarios recurrentes de revisión en habilidades reutilizables. Es una demostración de proveedores sin métricas. Fuente: https://www.youtube.com/watch?v=OU0iA4Xo3Xw

## En breve

**Chrome dejará de confiar en los certificados web P-256 de nueva emisión el 15 de marzo de 2027.** Los certificados existentes seguirán siendo válidos. La decisión no implica que se haya quebrado P-256. Google y Mozilla aceleran la migración a la criptografía poscuántica mientras el rumor sigue sin confirmarse. Fuente: https://arstechnica.com/security/2026/12/chrome-will-stop-trusting-popular-https-certificates-in-march/

**Según DoorDash, los atacantes usaron herramientas de IA automatizadas en una intrusión revelada el 3 de diciembre.** Los datos robados incluían nombres, datos de contacto y lugares de entrega, pero no contraseñas ni datos de pago completos. DoorDash no ha identificado las herramientas ni al atacante, ni ha precisado el número de afectados. Fuente: https://www.theregister.com/cyber-crime/2026/12/04/ai-wielding-crooks-help-themselves-to-doordash-user-data/5314694

**Tres nuevas vulnerabilidades con identificador CVE afectan a componentes de aplicaciones de IA.** La NVD registra una vulnerabilidad de inyección en el almacén de vectores de LangChain4j, agotamiento de recursos y falsificación de peticiones del lado del servidor en markdownify-mcp, y un fallo en Graphify que puede incorporar archivos locales al contexto de un modelo de lenguaje. Las puntuaciones de gravedad publicadas oscilan entre 5,5 y 9,2 según la versión de CVSS. No se ha informado de explotación en entornos reales. Fuentes: https://nvd.nist.gov/vuln/detail/CVE-2026-145153, https://nvd.nist.gov/vuln/detail/CVE-2026-145358, https://nvd.nist.gov/vuln/detail/CVE-2026-144587

**El Tribunal de Apelaciones del Segundo Circuito reactivó la demanda de Raw Story y AlterNet contra OpenAI al amparo de la DMCA.** El tribunal consideró que los medios están legitimados para reclamar por la presunta eliminación de los títulos y nombres de los autores al copiar los artículos. La decisión devuelve el caso al tribunal de distrito sin pronunciarse sobre el fondo. Fuente: https://www.courthousenews.com/news-outlets-score-win-in-openai-copyright-fight/

## Negocios en breve

**La Comisión Europea presentó la Chips Act 2.0 a directivos de la industria de semiconductores.** Su resumen no incluye cifras de gasto, objetivos de capacidad ni calendario, por lo que aún no se puede evaluar la magnitud de la propuesta. Fuente: https://digital-strategy.ec.europa.eu/en/news/executive-vice-president-virkkunen-presents-chips-act-20-high-level-roundtable-semiconductors
