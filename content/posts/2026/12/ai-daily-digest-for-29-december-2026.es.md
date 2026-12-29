+++
title = "Resumen diario de IA – 29 de diciembre de 2026"
slug = "resumen-diario-de-ia-29-de-diciembre-de-2026"
description = "Los beneficios del sector electrónico chino se duplicaron mientras los fabricantes de automóviles perdieron terreno. Un banco israelí prevé salidas voluntarias y un desarrollador mide lo que puede hacer una tarjeta gráfica de 12 GB."
tags = ["business", "models", "projects", "research"]
date = 2026-12-29T03:59:53+01:00
draft = false
+++

Una gran parte del crecimiento de los beneficios industriales de China procedió de un solo sector. En Israel, el plan de plantilla de un banco muestra cuán diferente debe ser el recuento entre una salida confirmada y una previsión de pérdida de empleos.

## Lo más destacado

**La electrónica aportó diez puntos al crecimiento del 14,8 % de los beneficios industriales de China.**

La Oficina Nacional de Estadística de China sitúa el crecimiento de los beneficios de las grandes empresas industriales en el 14,8 % entre enero y noviembre. Los beneficios de la electrónica se duplicaron y aportaron diez puntos porcentuales a ese aumento. La oficina señala la demanda de chips de computación, dispositivos, automatización industrial y materiales como parte de la explicación. Los beneficios de la fabricación de fibra óptica subieron un 660 %.

La tabla por sectores muestra por qué la media nacional resulta una mala guía para cada fábrica en particular. Los beneficios de los fabricantes de automóviles cayeron un 28,5 % y los de productos minerales no metálicos retrocedieron un 44,5 %. El aumento general de noviembre por sí solo fue del 4,9 %. La oficina atribuye parte de la divergencia a la demanda de IA; las cuentas miden beneficios sin aislar una contribución específica de la IA.  
Fuentes: https://www.stats.gov.cn/sj/sjjd/202612/t20261227_1966159.html, https://www.stats.gov.cn/sj/zxfb/202612/t20261227_1966160.html

**Bank Hapoalim prevé otras 600 salidas voluntarias.**

El banco israelí Bank Hapoalim concluyó un programa anterior de jubilación voluntaria que abarcó a 850 empleados. Ahora prevé otras 600 salidas en 2027–28, vinculadas a cambios que desarrolla con IA en procesos bancarios. En conjunto, ambos programas cubren alrededor del 17 % de la plantilla, según Globes.

Una cifra mucho mayor citada en el mismo informe es una previsión. Eyal Solomon, de la consultora de selección Ethosia, prevé que entre 10 000 y 15 000 puestos financieros tradicionales desaparezcan en un plazo de tres a cinco años en un sector que emplea a unas 108 000 personas. Espera que muchas vacantes queden sin cubrir y que se contrate a menos perfiles júnior. El informe no describe el método de estimación del reclutador.  
Fuente: https://en.globes.co.il/en/article-up-to-15000-bank-and-insurance-employees-seen-losing-jobs-soon-1001569225

**El pequeño modelo de OCR de Ant Group lee tablas y fórmulas.**

DT-OCR-1.0 lee texto impreso, reconstruye tablas y convierte fórmulas a LaTeX. El equipo inclusionAI de Ant Group ajustó el modelo de 0,8 mil millones de parámetros a partir de Qwen3.5 y publicó los pesos bajo licencia Apache 2.0. Leer una página completa requiere un modelo independiente para identificar las regiones y su orden.

El equipo informa de un primer puesto en su comparación sobre 1651 páginas de OmniDocBench, con 97,83 puntos. En Real5 quedó segundo entre 18 modelos con 94,07. Una sola GPU A800 procesó 4,09 páginas por segundo con 160 solicitudes concurrentes. Los caracteres omitidos, los dígitos divididos y el orden de lectura incorrecto siguen siendo limitaciones documentadas, y el informe técnico anunciado continuaba pendiente.  
Fuente: https://huggingface.co/inclusionAI/DT-OCR-1.0

**Una RTX 3060 de 12 GB generó 161 tokens por segundo en la prueba mixta de un desarrollador.**

Una bifurcación para Windows de Strata cambia dónde guarda partes de sus pesos un modelo disperso Qwen4 y cómo los recupera desde la memoria y el disco. En una RTX 3060, el desarrollador midió 160,8 tokens por segundo en una carga de trabajo mixta, frente a 102,3 con una configuración estándar anterior. La publicación incluye un modelo pequeño que propone tokens para que el modelo mayor los verifique.

Copiar texto resultó especialmente rápido. Al eliminar las tareas de copia, la cifra combinada bajó a 134,6 tokens por segundo. Frente a una compilación más reciente de Strata, una versión anterior del parche obtuvo 158,0 frente a 117,3. Se trata de comparaciones distintas, todas ejecutadas por el mismo desarrollador. El proyecto publica sus registros para que los lectores puedan elegir una carga de trabajo más cercana a la suya.  
Fuente: https://github.com/KyokoTanaami/strata-relic

**Cuatro aplicaciones alojadas en casa ofrecen a los agentes de programación una vía de revisión sin permisos de despliegue.**

Jacob O’Bryant ejecuta cuatro aplicaciones propias en un mismo equipo, entre ellas Yakread y el sistema de publicación que sirve su sitio web. Sus agentes de programación trabajan mediante una segunda cuenta de Forgejo con acceso de solo lectura a los repositorios originales. Pueden crear una bifurcación, escribir cambios y abrir una solicitud de incorporación (*pull request*). Solo su propia fusión en la rama principal activa el despliegue.

Las aplicaciones comparten una red privada y almacenamiento con copias de seguridad. O’Bryant quería ganar experiencia con Kubernetes y reconoce que la configuración es elaborada para proyectos personales. La distinción útil está entre proponer un cambio y autorizar una publicación. Su relato no aporta cifras sobre fallos o tiempo de revisión y no demuestra que el enfoque escale a un equipo.  
Fuente: https://obryant.dev/p/little-software-factory/

## Nuevos modelos y lanzamientos

**Duo reduce el esquema de muestreo a cuatro pasos.**

Duo 1.2 genera vídeo y sonido mientras recibe entrada en directo. Los nuevos pesos de Ant utilizan cuatro pasos de muestreo en lugar de los 50 predeterminados y requieren el paquete base. Existe una copia en FP8 bajo la licencia comunitaria MiniMax H3; el equipo no ofrece ninguna comparación de velocidad ni de calidad.  
Fuente: https://huggingface.co/inclusionAI/Duo-1.2-distill

## Investigación

**Lo que escribe un modelo puede diferir de lo que predicen sus señales internas.**

Un detector que compara las preferencias internas con el razonamiento escrito obtuvo un 0,836 de F1 en tres modelos, frente a 0,780 para un juez que leía el razonamiento. El entrenamiento redujo la dependencia no declarada de pistas introducidas en Qwen3-14B del 24,8 % al 13,4 %. Fueron experimentos de opción múltiple con pistas explícitas.

Tras leer 40 textos religiosos, dos modelos afirmaron las proposiciones contenidas en ellos el 78 % y el 89 % de las veces ante preguntas directas, pero solo el 19 % y el 0 % cuando se les pidió su propio juicio. El estudio abarca una sola comunidad con el razonamiento extendido desactivado.

La décima parte de las preguntas con mayor puntuación de una sonda cambió de respuesta 3,5 veces más a menudo que la media. Volver a ejecutar preguntas seleccionadas de MMLU con núcleos deterministas redujo a la mitad la probabilidad de cambio con una latencia un 17 % mayor. Se probaron cuatro modelos con respuestas discretas.  
Fuentes: https://arxiv.org/abs/2612.42162, https://arxiv.org/abs/2612.42439, https://arxiv.org/abs/2612.41823

**Investigadores examinan adaptadores y neuronas en busca de cambios de comportamiento.**

Un auditor basado en Claude identificó los 45 comportamientos implantados cuando recibió resúmenes de adaptadores en lotes y no activó ninguna alarma en 37 adaptadores benignos. Al verlos de uno en uno, identificó 37 y señaló erróneamente cuatro. El auditor ya conocía la lista de comportamientos de la prueba comparativa (*benchmark*), y otros métodos recuperaron solo alrededor de dos tercios.

En nueve modelos de pesos abiertos, alterar la actividad de 100 neuronas pudo reproducir algunos efectos de un ajuste fino (*fine-tuning*) dañino en tareas no relacionadas. Revertir el cambio redujo el efecto. Persistió un comportamiento no deseado significativo, y el análisis utilizó modelos ya ajustados y un modelo juez.  
Fuentes: https://arxiv.org/abs/2612.41691, https://arxiv.org/abs/2612.41736

**Un modelo de lenguaje escribió una ecuación de riesgo de ictus a partir de definiciones de variables.**

Con la población, las definiciones de resultados y 25 variables, GPT-6 Astra escribió un modelo de riesgo de ictus. Sobre 7578 pacientes ordenó los resultados a seis meses casi tan bien como una regresión ajustada con 11 707 pacientes anteriores (0,788 frente a 0,794). El modelo reconoció el ensayo público de los años noventa y utilizó tasas publicadas. La evidencia de una sola enfermedad no puede establecer utilidad clínica.  
Fuente: https://arxiv.org/abs/2612.42073

**La incertidumbre puede desaparecer cuando los modelos combinan juicios o actúan sobre una conversación.**

Sobre 170 fragmentos de entrevistas, los evaluadores humanos trasladaron la incertidumbre individual a la decisión de grupo en el 80,7 % de las ocasiones. Los grupos de modelos lo hicieron en el 17,5 %. En una pregunta, los humanos alcanzaron un 77,1 % de precisión respondiendo solo al 49,1 % de los casos. El experimento incluyó un corpus y cinco evaluadores humanos.

En 100 sesiones sin una elección cerrada, tres modelos pequeños realizaron cambios sin preguntar en 88, 52 y 11 casos. Comprobar decisiones registradas también bloqueó cambios legítimos y costó 7,9 puntos en una segunda prueba.  
Fuentes: https://arxiv.org/abs/2612.41829, https://arxiv.org/abs/2612.42274

**Los cambios escritos por agentes complican las mediciones de la revisión humana de código.**

Los agentes pueden abrir *pull requests* desde una cuenta humana. En más de 1600 proyectos, retirar las entregas identificables de agentes redujo el aparente aumento de fusiones sin una segunda persona de 3,1 puntos porcentuales a 1,8. Una prueba registrada en otros 1106 proyectos atribuyó el 57 % del aparente aumento al error de recuento. La detección sigue dependiendo de rastros públicos.

En un estudio con 24 desarrolladores, dos rondas de revisión de planes con enlaces a restricciones de origen elevaron la comprensión del 51,4 % al 83,3 %. Diez reglas mal entendidas estaban completamente documentadas, y aumentó la confianza en errores persistentes. Los grupos eran desiguales, el reclutamiento y el análisis cambiaron y no se midió el retrabajo posterior.  
Fuentes: https://arxiv.org/abs/2612.41889, https://arxiv.org/abs/2612.41683

**Varios experimentos separan la información almacenada de las señales que usan los transformadores.**

Reordenar entradas de memoria de consulta en dos modelos Qwen y en Hy4-Flash produjo cambios dispares en dos pruebas de opción múltiple. Sustituir la tabla por su media movió las puntuaciones de MMLU-Pro en menos de un punto sobre registros de razonamiento fijos. Las preguntas limitadas cubren solo una parte de lo que hacen estos sistemas.

La teoría y las intervenciones en tres transformadores mostraron que la proporción de atención dedicada al primer token disminuye de forma predecible con la longitud. Esa señal puede codificar la posición sin incrustaciones posicionales explícitas.  
Fuentes: https://arxiv.org/abs/2612.42002, https://arxiv.org/abs/2612.41896

**Dos estudios de entrenamiento hallan límites a la transferencia de reglas aprendidas.**

Modelos pequeños clasificaron objetos sintéticos por material hasta que recibieron un atajo. Este se impuso en 23 de 24 ejecuciones cuando otra tarea usaba la misma regla, frente a 10 de 24 con una tarea no relacionada. Promediar sobre identificadores recuperó la regla compartida en el 96,9 % de los casos conflictivos. Los resultados dependieron de la configuración de entrenamiento y de un atajo de ocho valores.

Revisar respuestas correctas en mundos inventados ayudó a modelos pequeños de Qwen y OLMo a responder preguntas de entrenamiento reformuladas con mejoras de 88,5 y 79,5 puntos. Las ganancias en otras preguntas resueltas previamente fueron solo de 3,6 y 3,4 puntos.  
Fuentes: https://arxiv.org/abs/2612.42114, https://arxiv.org/abs/2612.42271

**Los agentes de programación varían en lo que cambian y en lo que delegan.**

En 4640 ejecuciones sobre peticiones abiertas, el 26 % introdujo al menos dos cambios detectables en una interfaz de línea de comandos, frente al 0,5 % de 1840 peticiones acotadas. La medida recoge únicamente comandos y opciones.

En 15 reparaciones de integración continua, los cinco sistemas que resolvieron todas las tareas tuvieron al menos un caso en el que una estrategia de delegación distinta redujo a la mitad el tiempo o el coste estimados sin aumentar el otro. El benchmark es pequeño.  
Fuentes: https://arxiv.org/abs/2612.41689, https://arxiv.org/abs/2612.41716

**Entrenar con una rúbrica mejoró los primeros intentos en tres pruebas de ingeniería.**

Surge AI informa de que 40 actualizaciones de aprendizaje por refuerzo en un adaptador de GLM-5.3 elevaron el éxito al primer intento del 14,4 % al 30,3 % en su propia prueba sudo L7. Terminal-Bench 4 subió del 34,8 % al 59,1 %, y DeepSWE del 66,9 % al 75,2 %. Los autores venden datos de entrenamiento.  
Fuente: https://arxiv.org/abs/2612.42393

**El artículo correcto puede aportar la cifra equivocada.**

Usar el intervalo de confianza del resultado equivocado dentro del artículo correcto redujo el éxito en una prueba de edición emparejada del 86,5 % al 39,0 % para DeepSeek Flash y del 61,5 % al 1,0 % para V4 Pro. El estudio empleó 100 resúmenes y borradores en chino sin verificación humana independiente de las etiquetas.  
Fuente: https://arxiv.org/abs/2612.42199

**Los modelos abiertos quedaron rezagados en descubrimiento científico simulado.**

En 348 laboratorios simulados con leyes científicas alteradas, GPT-6.3 Astra completó el 80,2 % de las tareas y el mejor modelo de pesos abiertos, DeepSeek-V4.1-Flash-1214, el 14,7 %. Interpretar mal las imágenes fue un problema frecuente. Los experimentos se desarrollaron en entornos renderizados.  
Fuente: https://arxiv.org/abs/2612.37602

**Las puntuaciones de revisión por pares pasaron por alto a muchos futuros líderes en citas.**

Entre 8915 artículos enviados a ICLR en 2020–2022, entre el 44,7 % y el 47,7 % de los trabajos que acabaron en la décima parte superior por citas habían quedado fuera de la quinta parte superior de los revisores. Las citas miden la atención posterior.  
Fuente: https://arxiv.org/abs/2612.42500

**Goyo mantuvo constante la salida entre distintos tamaños de lote.**

Goyo fija el orden de las sumas en coma flotante. Los autores informan de tokens idénticos bit a bit en todos los tamaños de lote probados y al menos el 89 % del rendimiento de vLLM en Qwen3 y hardware Nvidia H200.  
Fuente: https://arxiv.org/abs/2612.41668

**Basil 1B igualó a modelos de difusión mayores en cuatro pruebas.**

Basil 1B igualó a modelos de difusión mayores en cuatro benchmarks de razonamiento tras unas 1500 horas de GPU H200. Los autores estiman que los modelos comparados utilizaron entre 55 y 185 veces más cómputo de entrenamiento.  
Fuente: https://arxiv.org/abs/2612.37545

## Economía y trabajo

**El uso de la IA por parte de los científicos se concentró en tareas que los modelos ya hacen bien.**

Un documento de trabajo del NBER de diciembre analizó 207 000 sesiones de investigación con Claude y encuestó a 528 científicos. La quinta parte de las tareas en las que la IA rindió mejor recibió entre dos y cuatro veces el uso previsto según el reparto del tiempo de los científicos. Alrededor del 40 % de los usuarios activos encuestados esperaba proyectos autónomos para 2030. La previsión procede de los encuestados y los datos de uso corresponden a un solo proveedor, que emplea a varios autores.  
Fuente: https://www.nber.org/papers/w36184

**Las titulaciones universitarias en China cambian según las prioridades nacionales.**

CNN informa de que China cerró más de 12 000 titulaciones universitarias en cinco años mientras se expandían los programas de IA, robótica y computación cuántica. Muchos cierres correspondieron a artes y humanidades. Ajustar los estudios a las prioridades nacionales y a los empleadores respondía a una política más amplia, por lo que no todos los cierres pueden atribuirse a la IA.  
Fuente: https://www.cnn.com/2026/12/26/china/ai-killing-arts-degrees-china-intl-hnk

**Las importaciones estadounidenses de bienes de capital subieron alrededor de un 77 % en un año.**

El informe comercial preliminar de Estados Unidos sitúa las importaciones de bienes de capital de noviembre en 181,5 mil millones de dólares, frente a los 102,6 mil millones de dólares de un año antes. El déficit comercial de bienes alcanzó 162,7 mil millones de dólares frente a 86,8 mil millones de dólares. Reuters vincula el aumento a la infraestructura de IA; las cifras oficiales no están ajustadas por precios y no indican causa. Solo estuvo disponible el inicio del informe de Reuters.  
Fuentes: https://www.census.gov/econ/indicators/advance_report.pdf, https://asia.nikkei.com/economy/us-goods-trade-deficit-hits-record-on-ai-led-imports-surge

**Dos estudios examinan los límites locales y económicos de la inversión en centros de datos.**

Choi y Hong compararon condados estadounidenses con y sin propuestas de centros de datos. Los miembros de juntas en condados con propuestas tuvieron entre 24 y 38 puntos porcentuales menos de probabilidades de presentarse a la reelección o perdieron votos en primarias. Las juntas que afrontaban elecciones impusieron moratorias once veces más a menudo. Se trata de un documento de trabajo preliminar; solo estuvo disponible evidencia al nivel del resumen.

Un modelo económico independiente calcula que la competencia entre constructores de infraestructura conduce a casi tres veces la capacidad eficiente de IA. Su pérdida estimada de 61 centavos por cada dólar de exceso depende de supuestos que incluyen una depreciación mucho más rápida que la de las redes de fibra. Son resultados de un modelo.  
Fuentes: https://www.nber.org/papers/w36180, https://www.nber.org/papers/w36195

**EleutherAI planea probar Gemini tras las restricciones a la asistencia en investigación.**

Stella Biderman, de EleutherAI, declaró a The Information que su grupo probará Gemini el próximo mes porque las restricciones en Claude podrían perjudicar su investigación. El inicio disponible del artículo para suscriptores no indica el número de usuarios afectados.  
Fuente: https://www.theinformation.com/articles/anthropic-alienates-safety-researchers-latest-blocks

## IA y ciberseguridad

**Anthropic detalla una comprobación de dispositivos que ha desactivado.**

Anthropic afirma que está borrando los datos de dispositivos recopilados en una investigación sobre revendedores que también alcanzó a algunos usuarios de teléfonos. Business Insider informa de que la empresa reconoció que el código era más amplio de lo necesario.

Un analista externo contó 136 campos en el informe de escritorio, incluidos ajustes de hardware, red y seguridad. Ese recuento no se ha confirmado de forma independiente. El analista no halló pruebas de registro de pulsaciones de teclas.

La empresa sitúa la prueba entre el 15 y el 27 de diciembre y fija su alcance por debajo del 10 % de las cuentas Free, Pro, Max y Ultra que usan la aplicación. Excluye el uso de Team, Enterprise, API y terminal, y asegura que no recopiló ni chats ni texto escrito.  
Fuentes: https://www.businessinsider.com/anthropic-collected-data-mobile-apps-controversial-claude-fraud-test-2026-12, https://www.businessinsider.com/anthropic-claude-desktop-app-test-privacy-backlash-2026-12, https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502, https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/, https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/, https://news.ycombinator.com/item?id=51097445, https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude, https://news.ycombinator.com/item?id=51093851, https://github.com/LayoutXML/Umber-Finch-check

**Mistral notificó a clientes un acceso no autorizado a espacios de trabajo.**

Mistral notificó a algunos clientes de Vibe un acceso no autorizado a espacios de trabajo temporales creados el 3–4 de noviembre. Afirma que el acceso se contuvo en cuestión de horas, pero no puede determinar qué se copió. Los clientes afectados deben sustituir las credenciales guardadas en esos espacios. Mistral no ha revelado el número de clientes.  
Fuentes: https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/, https://news.ycombinator.com/item?id=51091536

**PyPI retiró nueve versiones comprometidas de AdalFlow.**

Nueve versiones de AdalFlow, de la 1.1.5 a la 1.1.13, fueron retiradas de PyPI después de que investigadores hallaran robo de credenciales. Pueden persistir copias en caché, y desinstalar la biblioteca por sí solo no demuestra que un equipo esté limpio. Los investigadores aconsejan tratar las máquinas afectadas como comprometidas y sustituir las credenciales expuestas.  
Fuente: https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack

**Cuatro herramientas para agentes recibieron avisos de control de acceso.**

Vibe Kanban corrigió un problema de control de acceso local en la versión 0.1.47. El aviso lo califica con 8,8 sobre diez e informa de que no se ha observado explotación.

Agent-orchestrator 0.14.6 corrige la falta de autorización en sesiones de terminal. VulDB califica el problema con 9,6 sobre diez. El registro limitado no ofrece pruebas de ataques reales.

Aegra 0.14.1 corrigió sus valores predeterminados de desarrollo tras un aviso que calificó la exposición de red no deseada con 8,3 sobre diez. Los operadores deben comprobar qué instancias de desarrollo son accesibles para otros usuarios.

Un aviso sobre browser-use cubre una restricción de dominios poco fiable hasta la versión 1.0.12. Enlaza una corrección, pero no nombra ninguna versión corregida. Su gravedad es de 4,3 sobre diez; la lista de dominios por sí sola no basta como protección.  
Fuentes: https://nvd.nist.gov/vuln/detail/CVE-2026-160695, https://nvd.nist.gov/vuln/detail/CVE-2026-160196, https://nvd.nist.gov/vuln/detail/CVE-2026-160625, https://nvd.nist.gov/vuln/detail/CVE-2026-160849

**Dos componentes de servicio de modelos afrontaron problemas de disponibilidad.**

El SDK de TypeScript para MCP corrigió un problema de denegación de servicio en las versiones 1.30.1 y 2.1.0. La organización informante le asignó 7,5 sobre diez. No se informó de exposición de datos; NVD aún no lo había evaluado.

Un aviso independiente califica un problema de agotamiento de recursos en llm-d-router con 7,5 sobre diez. La disponibilidad se ve afectada. El registro enlaza una corrección, pero no nombra ninguna versión corregida.  
Fuentes: https://nvd.nist.gov/vuln/detail/CVE-2026-160880, https://nvd.nist.gov/vuln/detail/CVE-2026-160128

**Una prueba local con un modelo compartido expuso información sobre el tema de otro usuario.**

Un estudio local de privacidad descubrió que usuarios concurrentes de un servicio compartido de Qwen3-30B podían exponer información sobre los temas de los demás. En 48 ensayos de laboratorio, el observador identificó el tema correcto entre ocho en el 90 % de los casos, frente al 12,5 % por azar. Atender una solicitud cada vez impidió la filtración observada; el estudio no establece exposición en otros despliegues.  
Fuente: https://arxiv.org/abs/2612.41835

**Los permisos deben sobrevivir a la delegación y a las actualizaciones de memoria.**

En repositorios simulados, la delegación a veces aumentó el daño y a veces lo redujo. En Qwen4, una condición produjo daño en 242 de 288 ejecuciones delegadas frente a 167 ejecuciones de un solo agente. Ninguna comparación planificada se mantuvo en ambos modelos. Comprobar los permisos en el recurso ayudó en el experimento con Qwen.

ATLAS-Scope separa las memorias almacenadas del permiso autenticado para actuar. En diez combinaciones de modelos y conjuntos de datos permitió el 0,84 % de las llamadas no autorizadas y completó el 95,56 % de las tareas normales. Los resultados proceden de las pruebas de los autores y dependen de delegaciones correctamente autenticadas.  
Fuentes: https://arxiv.org/abs/2612.41615, https://arxiv.org/abs/2612.40629

**La selección de herramientas y las acciones sensibles necesitan comprobaciones distintas.**

Un estudio sobre seis modelos halló que las descripciones de herramientas de terceros influyeron en la selección en el 72,8 % de los ensayos del benchmark, mientras que un detector señaló el 1,7 % de media. No se informó de ningún incidente en un mercado real.

Una prueba propuesta comprueba si las acciones sensibles cambian ante entradas no fiables. En seis agentes de programación y 100 repositorios, contar solo las llamadas a herramientas sobreestimó la robustez en 0,15. Una prueba bancaria detectó el 88,9–100 % de los secuestros, con una precisión del 62,7–80,3 %, dejando falsas alarmas.  
Fuentes: https://arxiv.org/abs/2612.40575, https://arxiv.org/abs/2612.40396

**PaperCut publicó correcciones tras advertir de ataques dirigidos.**

PaperCut publicó NG/MF 26.0.8 y 25.0.15 el 28 de diciembre tras su advertencia previa de ataques dirigidos. Se cubren siete CVE, con gravedad de hasta 9,2 sobre diez. El fabricante informa de pruebas creíbles de explotación y de que no hay correcciones para la versión 24 ni anteriores.  
Fuentes: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/, https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/

**Las revisiones de seguridad pueden perder hallazgos útiles entre la detección y el triaje.**

En 184 bibliotecas Java, solo el 10 % de las descripciones de CVE nombraba tanto la clase como el método afectados. VMSpot ordenó los métodos candidatos con una precisión media promedio de 0,86 en 627 métodos vulnerables y de 0,91 en 30 divulgaciones más recientes. Son clasificaciones, no una confirmación de que una aplicación desplegada esté afectada.

Una auditoría de contratos inteligentes rastreó cuatro problemas conocidos a través de 236 observaciones y 17 candidatos finales. La revisión descartó hallazgos útiles, incluido uno que quedó sin respuesta en un lote. El autor recomienda registrar el descubrimiento y el descarte por separado. Se trata de una sola auditoría y su archivo original se perdió.  
Fuentes: https://arxiv.org/abs/2612.42349, https://arxiv.org/abs/2612.37242

**Cuatro rondas de revisión defensiva redujeron las brechas en una prueba con pequeñas aplicaciones.**

Cuatro rondas de revisión defensiva automatizada redujeron los ataques exitosos contra pequeñas aplicaciones web aisladas del 23–33 % al 2–7 %, por entre 0,43 y 14,35 dólares por aplicación. Todas las aplicaciones de código abierto probadas siguieron sufriendo alguna brecha. La comparación de costes cambió según las condiciones de evaluación.  
Fuente: https://arxiv.org/abs/2612.41524

## Técnicas de prompting

**Dos ejemplos de OpenAI distinguen un resultado verificado de una respuesta verosímil.**

Un ejemplo didáctico de OpenAI separa los filtros de búsqueda solicitados de los inferidos. Una herramienta de solo lectura puede reintentar hasta tres veces, eliminando un filtro inferido tras un resultado vacío y conservando los límites explícitos. El ejemplo guiado no aporta ninguna mejora medida, y las escrituras requieren una comprobación de estado aparte.

Otra receta compara dos prompts en cinco casos ficticios, verifica las citas, puntúa las respuestas a ciegas y envía una propuesta de edición a un humano. Una ejecución real cuesta 15 solicitudes de pago. Un mismo modelo responde y puntúa, y cinco casos seleccionados no pueden demostrar un beneficio en producción.  
Fuentes: https://developers.openai.com/cookbook/examples/agents_sdk/tool_recovery/readme, https://developers.openai.com/cookbook/examples/agents_sdk/agent_prompt_comparison

## Lo que la gente está construyendo

**Dos desarrolladores intercambian velocidad o precisión por un menor consumo de memoria.**

Una integración para ComfyUI transfiere en flujo unos 256 GB por paso para ejecutar MAGI-2 en tarjetas de 8–32 GB. En una tarjeta de 32 GB, su autor redujo un renderizado de 16 pasos de 29 a 11,5 minutos con almacenamiento en caché y cierta pérdida de fidelidad. El joven proyecto carece de licencia de código y los pesos son no comerciales.

Otro desarrollador informa de 37,3 frente a 12,4 tokens por segundo en 12 prompts para DeepSeek-V4.1-Flash en un GB10 de 128 GB. Reducir la precisión costó exactitud: el 85,2 % bajó al 84,7 % en 914 tareas mixtas y el 70,8 % al 67,6 % en 1000 preguntas difíciles. Las cifras proceden del propio desarrollador.  
Fuentes: https://github.com/alisson-anjos/MAGI-2-ComfyUI, https://news.ycombinator.com/item?id=51079145, https://runtimenotes.com/blog/optimizing-deepseek-v4-1-flash-1214-inference-on-a-single-gb10/

**Sintetizadores de voz diminutos meten voces en tailandés y japonés en descargas pequeñas.**

Capy Nano empaqueta la síntesis de voz en tailandés en un archivo de 0,99 MB con dos voces. Su creador informa de una velocidad 205 veces superior al tiempo real en Apple M4, junto con una tasa de error de caracteres del 14–18 % al transcribir el habla. No se informó de ninguna prueba formal de escucha.

Mame-tts comprime la síntesis en japonés e inglés en unos 634 KB. Kome-tts utiliza un diccionario del sistema y reduce los datos del modelo de japonés a 141 KB. Los proyectos informan de un 79,6 % y un 81,7 % de frases de prueba completamente correctas, frente a alrededor del 83 % de su modelo maestro, de mayor tamaño.  
Fuentes: https://github.com/redeian/capy-nano-tts, https://github.com/shunmoridev/mame-tts, https://github.com/satoru-net/kome-tts

**Dos herramientas documentales abordan diseños de página difíciles.**

GlossTrace-OCR lee páginas en chino clásico en una tarjeta gráfica de 2 GB. Sobre 5852 caracteres de 26 libros no vistos, su autor informa de un 8,82 % de errores frente al 11,69 % de HunyuanOCR. El orden se invirtió en páginas del canon budista (4,06 % frente a 2,84 %). Ambos conjuntos de prueba eran pequeños.

MinerU 4.5 añade corrección de inclinación y perspectiva para la conversión de documentos, con parches hasta la versión 4.5.6. Las notas de publicación no ofrecen cifras de benchmarks. Las condiciones adicionales de licencia exigen un acuerdo comercial por encima de 100 millones de usuarios mensuales o 20 millones de dólares de ingresos mensuales, y atribución en servicios en línea.  
Fuentes: https://github.com/qikasnowman/GlossTrace-OCR, https://github.com/opendatalab/MinerU/releases

**Agentes de voz y de dispositivos alternan entre respuestas preparadas y acciones en directo.**

Answr prepara respuestas grabadas antes de una llamada y utiliza un modelo pequeño para elegirlas. Un modelo en directo gestiona las desviaciones respecto a la conversación prevista. El ejemplo limita la preparación a 5 dólares, pero no aporta cifras de velocidad ni de precisión. Los autores desaconsejan por ahora las llamadas reales.

Kalino convierte la voz en acciones de escritorio mediante reconocimiento de voz local. En tres formularios de macOS completó tres correctamente en 68 segundos a 0,54 dólares por formulario con Claude. La muestra es reducida y la aplicación necesita permisos de pantalla y de entrada.

La herramienta phone-cli de Lusor expone 16 utilidades para controlar teléfonos reales. El uso local no requiere clave de modelo ni cuenta, e iOS 27 y versiones posteriores no necesitan Xcode. El proveedor también vende teléfonos alojados y no informa de ninguna tasa de éxito. El control del dispositivo otorga acceso a contenido personal.  
Fuentes: https://github.com/fonoster/answr, https://github.com/anycua/kalino, https://github.com/lusor-ai/phone-cli

**Claymation convierte un trazo dibujado en una criatura animada.**

Claymation 1.4 convirtió el 28 de diciembre un trazo dibujado en el navegador en una criatura de aspecto de plastilina. Sus escenas en three.js utilizan geometría generada. En los ejemplos del creador, un agente dedicó 3–21 minutos por escena, incluidos intentos fallidos. La versión 1.5 añadió pegatinas.  
Fuente: https://github.com/fournarin/claymation

**BenchAuditor comprueba si el evaluador mide la tarea declarada.**

BenchAuditor compara la tarea escrita de un benchmark con su código de calificación y rastrea las puntuaciones en ejecuciones existentes. El equipo detrás de Benchmarks’ Last Exam no ofrece tasas de detección ni de falsas alarmas. Un revisor sigue teniendo que examinar cada indicio.  
Fuente: https://github.com/Benchmarks-Last-Exam/BenchAuditor

**Open Maker transforma descripciones en diseños 3D ajustables.**

Open Maker permite a un agente de programación producir diseños CAD ajustables y exportar archivos STL, 3MF y STEP. La versión 0.2.0 llegó el 27 de diciembre. La beta carece de comprobaciones de carga y de grosor de pared, y las compilaciones de escritorio no están firmadas.  
Fuente: https://github.com/afterlight-engineering/open-maker

**Etch registra la memoria de agentes de programación sin llamar a un modelo en cada acción.**

Etch registra sesiones de programación con reglas fijas y busca en ellas mediante un modelo local de incrustaciones. Su autor informa de 1,2 ms por gancho y acierto en 32 de 36 preguntas, frente a 34 para claude-mem. Esta versión prealfa escrita en Blood apareció por primera vez el 28 de diciembre.  
Fuente: https://github.com/francogalfre/etch

**OpenPersonGS reconstruye una figura 3D estática a partir de una fotografía.**

OpenPersonGS reconstruye una persona rotable a partir de una sola imagen en una RTX 3090. Ocho etapas de renderizado e inspección producen hasta 1,63 millones de *Gaussian splats*. El resultado es estático y las partes del cuerpo no visibles se infieren. Su creador afirma que el desarrollo consumió una semana completa de cuota de Codex.  
Fuente: https://github.com/justianbuilds/OpenPersonGS

**Reflection informa de menores requisitos de memoria para Beam.**

Reflection afirma que los pesos de Beam de menor precisión se reducen de 934 GiB a 469 GiB o unos 274 GiB, conservando el 99,93 % o el 98,98 % de la puntuación mediana original en 22 pruebas. Informa de un contexto de un millón de tokens en cuatro GPU B300. El trabajo involucró a Nvidia y las mediciones son de la propia empresa.  
Fuente: https://thenextweb.com/news/reflection-ai-beam-inference-four-b300-gpus

## Para leer

**Desarrolladores describen el trabajo que queda después de que un agente escriba el código.**

El ingeniero de DeepSeek Liu Shengyu describe un cambio desde escribir núcleos hacia revisar ejecuciones de agentes y preparar datos de entrenamiento. Espera que la automatización se extienda aún más y afirma que se queda por los ideales del laboratorio. El ensayo expresa las opiniones de un solo empleado.

Un desarrollador anónimo defiende el rechazo colectivo a la IA generativa y describe amenazas en su lugar de trabajo. Es un argumento político basado en una experiencia individual, sin recuento de empleos perdidos.

Dos hilos de desarrolladores recogen experiencias muy distintas sobre satisfacción y acumulación de trabajo de mantenimiento. Un participante con 15 años en el sector del software describió agotamiento. Los hilos festivos son testimonios autoseleccionados.  
Fuentes: https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer, https://news.ycombinator.com/item?id=51093131, https://foal.neocities.org/post/llm_programming, https://news.ycombinator.com/item?id=51083345, https://news.ycombinator.com/item?id=51092820, https://news.ycombinator.com/item?id=51088098

**Matemáticos cuestionan qué deberían premiar las revistas a medida que avanza la IA.**

Simon Machado halló «conjecture» en el 11,8 % de los títulos de cinco revistas líderes de matemáticas en 2020–25, frente al 0,8 % en la década de 1950. Sostiene que los incentivos por problemas con nombre propio ayudaron a convertirlos en objetivos para los laboratorios de IA. Los recuentos de OpenAlex miden el encuadre y no pueden distinguir los cambios en la investigación de la presentación.

John McCarthy propone unas 1000 horas de trabajo humano como umbral de publicación. Se basa en su propia carrera de aproximadamente 100 artículos de matemáticas y no ofrece ninguna forma de verificar las horas. Los lectores objetan que la regla penalizaría a investigadores rápidos o en inicio de carrera.  
Fuentes: https://proofsandprompts.com/2026/12/23/who-turned-mathematics-into-a-benchmark/, https://proofsandprompts.com/2026/12/22/one-thousand-hours/

**vLLM Ascend acercó sus ganchos de hardware a operaciones individuales.**

El equipo de vLLM Ascend trasladó las sustituciones de hardware desde trabajadores completos a operadores y capas individuales. Su tabla abarca más de 30 bloques básicos, lo que permite que decenas de archivos de modelos compartan una implementación de atención. Este relato de ingeniería describe la arquitectura y las comprobaciones de compatibilidad sin una comparación independiente de rendimiento.  
Fuente: https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin

**Una encuesta entre desarrolladores halló nostalgia por el trabajo previo a ChatGPT.**

De 1426 participantes en la encuesta de Cassidy Williams, 1125 prefirieron volver a la industria anterior a ChatGPT. Entre 718 comentarios, el 31,2 % habló de oficio, disfrute o identidad profesional. Los participantes se seleccionaron a sí mismos; el apoyo varió del 95,7 % entre quienes llegaron desde Mastodon al 67 % en LinkedIn, y Williams utilizó IA para agrupar los comentarios.  
Fuente: https://cassidoo.co/post/pre-llm-world-survey/

## Hacker News

**Un investigador describe una coincidencia de ideas y afirma que la causalidad no está probada.**

El biólogo computacional Martin Steinegger declaró a Yonhap que mensajes de empleados de Anthropic coincidían con ideas que había debatido con Claude. Afirma que no puede establecer un vínculo causal. Los lectores debatieron si lo explica la coincidencia o el uso de datos, y no había respuesta disponible de la empresa.  
Fuentes: https://news.ycombinator.com/item?id=51086611, https://twitter.com/centendwiz/status/2137249654743941211, https://www.yna.co.kr/view/AKR20261224165100017

**Los desarrolladores debaten el coste de dejar Claude.**

Una campaña llamada DeClaude llevó a desarrolladores a explicar con qué facilidad pueden cambiar de modelo de programación. Varios consideraron fácil el cambio, mientras que otros señalaron que las empresas se mueven lentamente. El hilo no contiene cifras de abandonos.  
Fuentes: https://news.ycombinator.com/item?id=51093837, https://de-claude.net/

**Hinton defiende un acceso más estricto a los modelos potentes.**

Geoffrey Hinton declaró a ABC News que espera un accidente grave relacionado con la IA y se muestra favorable a restringir el acceso a pesos potentes y a pruebas previas al lanzamiento. Los lectores cuestionaron si una restricción estadounidense funcionaría en otros lugares o concentraría el poder. Su previsión y su preferencia política son opiniones personales.  
Fuentes: https://news.ycombinator.com/item?id=51090253, https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban

**Una biblioteca de Lean aportó miles de demostraciones para la prueba de teoremas.**

Los autores entrenaron con 8058 demostraciones verificadas en Lean e informan de que Qwen3.8-27B subió del 39,34 % al 70,49 % en miniF2F y del 8,60 % al 22,04 % en ProofNet con cuatro intentos por teorema. Los resultados se refieren a benchmarks formales. Los lectores discreparon sobre qué indican estas mejoras más allá de ellos.  
Fuentes: https://news.ycombinator.com/item?id=51080492, https://arxiv.org/abs/2612.32252

**Un jugador de club venció a dos modelos en diez partidas de ajedrez.**

Un jugador con una puntuación cercana a 2100 venció a GPT-6.2 Astra por 3–2 y a Claude por 5–0. Claude repitió una jugada ilegal tres veces. Diez partidas, distintas configuraciones de razonamiento y un entorno que no conservaba el razonamiento entre jugadas limitan la comparación.  
Fuentes: https://news.ycombinator.com/item?id=51083908, https://alexandershov.github.io/playing-chess-with-astra-and-fable/

## YouTube

**Hugging Face muestra el análisis de respuestas en flujo en Transformers.js.**

Hugging Face muestra cómo Transformers.js 4.4 utiliza plantillas de tokenizador para dividir respuestas en flujo en razonamiento, respuestas y llamadas a herramientas en Gemma, Qwen y LFM. La descripción del vídeo del creador menciona mejoras de rendimiento sin cifras y no identifica a ningún presentador.  
Fuente: https://www.youtube.com/watch?v=9P0eQm-Jxcc

## En breve

**Autoridades y minoristas europeos examinan permisos y consentimiento.**

La Autoridad de Conducta Financiera del Reino Unido desaconseja compartir contraseñas bancarias con agentes. En una encuesta hipotética a casi 700 adultos, alrededor de uno de cada ocho permitiría a un agente invertir 100 libras sin aprobar cada operación. La orientación no crea ninguna norma nueva.

El centro de consumidores de Baja Sajonia impugnó las condiciones de Muse de Meta, incluida la responsabilidad sobre datos de otras personas en mensajes y contactos. Su advertencia podría derivar en litigios. Ningún tribunal se ha pronunciado y no había respuesta disponible de Meta; las informaciones cuestionan parte de la interpretación del centro.

GrandVision afirmó que sus cadenas neerlandesas retirarían las gafas con IA de Meta después de que un tribunal considerara insuficiente el indicador de grabación. Meta planea recurrir la sentencia. Una asociación de pacientes oculares advirtió de que personas ciegas o con baja visión podrían perder una ayuda para la lectura.  
Fuentes: https://kelo.com/2026/12/28/uk-watchdog-tells-consumers-not-to-share-bank-details-with-ai-agents/, https://britbrief.co.uk/business/consumers/fca-warns-brits-to-stay-in-control-with-ai-money-agents.html, https://thenextweb.com/news/meta-muse-terms-germany-consumer-group-legal-warning, https://nltimes.nl/2026/12/28/pearle-grandoptical-remove-meta-glasses-dutch-court-ban

**Investigadores y OpenAI discrepan sobre el alcance de la revisión de un incidente.**

Reuters informa de que siete investigadores presentaron declaraciones juradas en respuesta a requerimientos obligatorios de investigación en la demanda de cuatro estados. Antiguos empleados criticaron cómo OpenAI revisó un incidente anterior. OpenAI cuestiona los relatos y los supuestos límites de su revisión. Se trata de declaraciones disputadas.  
Fuente: https://kelo.com/2026/12/28/former-openai-anthropic-researchers-detail-effort-to-lower-safety-standards-court-documents-show/

**Pekín reiteró su advertencia sobre la legislación estadounidense de chips.**

El Ministerio de Asuntos Exteriores de China instó el 28 de diciembre a Estados Unidos a detener la legislación sobre controles a la exportación de chips y advirtió de contramedidas. No mencionó ninguna medida concreta y repitió la postura de la semana anterior.  
Fuente: https://www.fmprc.gov.cn/mfa_eng/xw/fyrbt/202612/t20261228_12087572.html

**Un aviso del Pentágono retira al fabricante de memoria CXMT de una lista de empresas militares.**

El Pentágono retiró al fabricante de DRAM CXMT de una lista de empresas militares chinas tras una sentencia procesal judicial que afectaba a otra compañía. El aviso permite volver a incluirla y mantiene intacta una restricción aparte de contratación pública. No emite ninguna conclusión sobre vínculos militares.  
Fuentes: https://www.federalregister.gov/public-inspection/2026-26493/removal-of-designated-chinese-military-company, https://casrai.org/news/pentagon-removes-cxmt-1260h-list-2026
