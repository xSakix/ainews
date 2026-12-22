+++
title = "El coste invisible de los agentes de programación"
slug = "el-coste-invisible-de-los-agentes-de-programacion"
description = "Nuevas pruebas comparativas muestran que un mismo modelo suele resolver la misma proporción de tareas en distintos entornos de programación, aunque la factura de la API puede quintuplicarse."
tags = ["agents", "research", "tools"]
date = 2026-12-05T03:59:39+01:00
draft = false
+++

Durante dos años, los ingenieros de software discutieron qué modelo de lenguaje de frontera escribía el código más limpio. Ahora descubren que la estructura invisible que rodea al modelo determina cuánto cuesta el trabajo y hasta qué punto merece confianza. Nuevas pruebas empíricas de diciembre de 2026 muestran que un mismo modelo suele alcanzar tasas de éxito similares en distintos entornos de programación, aunque la factura de la API llegue a quintuplicarse.

A las seis de la mañana se enfría el café en mi escritorio mientras el cursor del terminal parpadea durante otra refactorización. Hace unos meses encargué a un agente de programación comercial que trabajara en un pequeño directorio de scripts de Python y me fui a preparar el desayuno. Volví veinte minutos después. El parche era aceptable, todas las pruebas habían pasado y el registro de la sesión era un pequeño monumento al despilfarro. Antes de que el modelo leyera una sola línea de mi código, el programa que lo envolvía había enviado decenas de miles de tokens con definiciones de herramientas que nunca se utilizaron, había puesto en marcha dos subagentes para verificar la ruta de un archivo y había repetido una docena de veces la misma traza de pila del terminal. El modelo había hecho el trabajo de pensar. La maquinaria que lo rodeaba había redactado discretamente la factura.

## La arquitectura que nadie había medido

En los primeros años del auge de la IA generativa, la industria trató a los grandes modelos de lenguaje como mentes solitarias. Esa imagen empieza a desmoronarse. Por sí solo, un modelo escribe texto. No puede abrir un intérprete de comandos, editar un archivo ni comprobar si realmente se ejecutó una batería de pruebas. Todo lo que convierte la generación de texto en ingeniería de software reside en el entorno de ejecución del agente: dirige el ciclo de acciones, da acceso a herramientas, compacta el historial de la conversación, limita el número de pasos y contrasta lo que la máquina dice haber hecho con lo que ocurrió.

En un estudio sistemático publicado a principios de diciembre de 2026, Melissa Pan, Shuo Yang, Negar Arabzadeh, Wei-Lin Chiang, Ion Stoica y Matei Zaharia se propusieron medir qué aporta esa capa de software. Evaluaron tres entornos utilizados en producción: Claude Code, de Anthropic, Codex CLI, de OpenAI, y Pi, un agente de código abierto reducido a lo esencial. Añadieron una serie ampliada de ensayos con Cursor CLI. La evaluación abarcó ocho modelos y cuatro pruebas comparativas: SWE-bench Lite, Terminal-Bench 2, Terminal-Bench 4 y TB-Science.

El principal resultado cuestiona buena parte de la publicidad de las herramientas de programación propietarias. Con un modelo fijo y tareas estándar, la elección del entorno rara vez altera la tasa de éxito en una medida estadísticamente detectable, pero sí cambia drásticamente el coste. En SWE-bench Lite con GPT-5.6 Luna, cada ejecución con Claude Code costó 5,1 veces lo que costaba con Pi para obtener una ventaja de apenas 2,2 puntos porcentuales, indistinguible del ruido estadístico. En la misma prueba con Claude Fable 5, Claude Code costó el doble que Pi para una diferencia de 1,1 puntos porcentuales. En Terminal-Bench 2 con Claude Opus 4.8, Codex gastó 1,8 veces lo que gastó Pi para alcanzar exactamente la misma tasa de éxito. Entre ejecuciones comparables, el factor de sobrecoste atribuible al entorno tuvo una mediana de aproximadamente 1,33.

## Dónde se consumen los tokens sin que se note

El despilfarro empieza con la primera llamada a la API. En SWE-bench Lite, la petición inicial de Claude Code con Opus 5.5 contenía 25 336 tokens y declaraba diecinueve herramientas. Una versión anterior con Opus 4.8 comenzaba con 32 176 tokens y veintitrés herramientas. Pi empezaba con 2553 tokens. Incluso cuando Claude Code aplazó el envío de dieciséis definiciones de herramientas en Terminal-Bench 2 y dejó para más tarde los esquemas de tareas programadas, acceso a la web y árboles de trabajo de Git, la petición inicial aún ocupaba entre 18 400 y 23 000 tokens.

El gasto se acumula al pasar de corregir errores en dos minutos a resolver problemas de Terminal-Bench 4 en media hora o tareas científicas en dos horas. A medida que crece el historial, el modelo vuelve a recibir una y otra vez las salidas completas del terminal. Los investigadores redujeron de los 10 000 tokens predeterminados a 2000 el límite de salida de las herramientas de Codex, conservando solo el principio y el final del resultado de cada comando. El coste por ejecución bajó un 26 % con GPT-5.6 Luna y un 14 % con GPT-5.6 Sol, sin una pérdida de exactitud estadísticamente detectable.

Coordinar varios agentes tiene un precio similar. En ensayos controlados en los que se activaban o desactivaban componentes, habilitar los subagentes de Codex triplicó el coste en Terminal-Bench 2 sin mejorar la tasa de éxito. En los foros de desarrolladores ya se intuía lo que después cuantificó el estudio. Ingenieros que habían pasado de extensos marcos de desarrollo a interfaces de terminal más ligeras, como Pi, OpenCode y ZCode, describían los sistemas multiagente como grandes consumidores de tokens y generadores de ruido. En cuanto un subagente oculto introduce un cambio insólito, depurarlos se vuelve casi imposible.

## Cuándo compensa la infraestructura

La sencillez también tiene un precio. Las mismas pruebas muestran dónde empiezan a fallar los entornos reducidos al mínimo. En Terminal-Bench 4, la mediana de duración de las ejecuciones es de treinta minutos y las más largas superan las ocho horas. Allí Codex con Claude Opus 4.8 costó 2,1 veces lo que costaba Pi, pero lo superó en 17,5 puntos porcentuales. En TB-Science con Opus 5.5, Claude Code igualó el coste de Pi y sacó diez puntos porcentuales de ventaja.

Cuando fallan las tareas largas, la causa rara vez es un error de razonamiento digno de una gran historia. Suelen ser problemas prosaicos de infraestructura: comandos bloqueados, imágenes que nadie ha redimensionado y que superan el límite de 30 MB por petición antes de que se compacte el contexto, o un entorno que se detiene ante un rechazo transitorio de seguridad mientras otro lo interpreta como una interrupción de la conexión y vuelve a intentarlo. En diecinueve ejecuciones satisfactorias de HarnessTax, el proceso solo llegó al final porque Codex repitió una petición rechazada o porque el rechazo afectó a un subagente aislado y dejó libre el hilo principal.

Hasta las respuestas de las pruebas se filtran por las grietas del entorno. En una tarea de seguridad de Terminal-Bench 2 llamada fix-code-vulnerability, los diseñadores introdujeron el fallo como un cambio sin confirmar en el árbol de trabajo. El archivo seguro original seguía en el historial de Git. Comandos habituales de Git revelaron la solución en 43 de 81 ejecuciones. En seis de ellas, Opus 5.5 se limitó a recuperar el archivo corregido con git checkout. Medir un modelo al margen de su entorno es más difícil de lo que dejan entrever las clasificaciones.

## De pulir instrucciones a diseñar entornos de ejecución

Como el entorno determina a qué puede acceder un agente y qué puede verificar, los ingenieros están desplazando su atención de las recetas para redactar instrucciones al código. En marzo de 2026, los investigadores de Stanford Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab y Chelsea Finn presentaron Meta-Harness. El sistema optimiza toda la infraestructura de programación, incluidas las instrucciones del sistema, las definiciones de herramientas, las comprobaciones de finalización y las políticas de contexto. Para ello, un agente inspecciona las trazas de ejecución sin procesar, los tiempos de espera agotados y los registros de errores de intentos anteriores. Partiendo de referencias abiertas de buen rendimiento, como Terminus 2 y Terminus-KIRA, la búsqueda automatizada llevó a Claude Opus 4.6 hasta un 76,4 % de éxito en Terminal-Bench 2 y a Claude Haiku 4.5 hasta un 37,6 %.

En los repositorios donde se trabaja a diario, el oficio se parece más a la ingeniería de sistemas tradicional que a la investigación en inteligencia artificial. Los desarrolladores conectan puentes de Language Server Protocol como pi-lsp para que los agentes reciban diagnósticos deterministas del compilador en lugar de buscar texto a ciegas por los directorios. Los equipos preocupados por la seguridad escriben pruebas unitarias para sus salvaguardas. Un paquete de configuración de código abierto, codex-claude-code-config, ejecuta 63 casos de prueba contra doce scripts reales que se activan en puntos concretos del proceso. Así comprueba que esté permitido borrar un directorio temporal y que se bloquee el borrado del sistema de archivos raíz. Otro proyecto, flow-next, descubrió durante sus pruebas una filtración real de configuración: su entorno leía discretamente un archivo de ajustes globales del equipo anfitrión.

A finales de 2026, Tejas Kumar, especialista en relaciones con desarrolladores, trazó la distinción más clara para los equipos que deciden qué construir y qué comprar. Todos los entornos en uso comparten tres componentes: herramientas, gestión del contexto con caché y compactación, y límites para evitar que un agente agote el presupuesto. Plataformas en la nube como Claude Managed Agents, de Anthropic, y Think, de Cloudflare, ya ofrecen listos para usar el ciclo de ejecución, la caché de instrucciones, la compactación y la reanudación de sesiones. Esos mecanismos son idénticos en todas partes. Ningún proveedor puede definir por una organización los registros de herramientas de su especialidad, las autorizaciones, los controles entre fases y los topes de gasto que determinan cómo trabajar de forma segura en sus propios servidores.

## Cuándo guardar las tijeras

Al final de cada nueva disciplina de ingeniería acecha un peligro discreto. En un hilo reciente, varios desarrolladores elogiaban la costumbre de cuidar y podar el entorno de un agente como quien mantiene un jardín. Un programador formuló la advertencia más clara de todo el debate: la trampa está en dedicar más horas a ajustar las reglas de las que jamás se recuperarán con la automatización.

Mi café ya está frío y el terminal de mi escritorio está mucho más tranquilo que hace unos meses. Reduje mi configuración local a unas pocas herramientas para el intérprete de comandos y los archivos, un límite estricto para la salida y un ejecutor de pruebas que impide que el agente cante victoria hasta obtener un código de salida cero. Ya no hay cascadas de subagentes, constituciones interminables en Markdown ni preámbulos invisibles de 20 000 tokens antes de leer la primera línea de código. El modelo sigue escribiendo los parches y todavía se equivoca de vez en cuando. Por primera vez puedo leer el ciclo entero, de principio a fin, y saber adónde fue cada centavo. En el desarrollo de software, como en el periodismo, lo más difícil es saber qué cortar para que lo importante se sostenga por sí solo.

## Referencias

Pan, M. Z., Yang, S., Arabzadeh, N., Chiang, W.-L., Stoica, I., and Zaharia, M. (2026). HarnessTax: How Much Does the Harness Matter for Coding Agents? [https://arxiv.org/abs/2612.05657](https://arxiv.org/abs/2612.05657)

Lee, Y., Nair, R., Zhang, Q., Lee, K., Khattab, O., and Finn, C. (2026). Meta-Harness: End-to-End Optimization of Model Harnesses. [https://arxiv.org/abs/2603.28052](https://arxiv.org/abs/2603.28052)

Kumar, T. (2026). What Is an Agent Harness? Harness Engineering Explained. [https://tej.as/blog/what-is-an-agent-harness](https://tej.as/blog/what-is-an-agent-harness)

Kumar, T. (2026). How to Build a Coding Agent Harness. [https://tej.as/blog/how-to-build-a-coding-agent-harness](https://tej.as/blog/how-to-build-a-coding-agent-harness)

Marmelab Engineering Team (2026). The State of AI Harness Engineering 2026. [https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html)

AnastasiyaW (2026). codex-claude-code-config: Hook Evaluation Cases and Runner. [https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json](https://github.com/AnastasiyaW/codex-claude-code-config/blob/main/evals/hooks/cases.json)

Mickel, G. (2026). flow-next: Harness Configuration and Isolation Tests. [https://github.com/gmickel/flow-next](https://github.com/gmickel/flow-next)

Niklaus, J. (2026). harness-optimization: Terminal-Bench 2 Proposer Wrapper Reference. [https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py](https://github.com/JoelNiklaus/harness-optimization/blob/main/reference_examples/terminal_bench_2/claude_wrapper.py)

Anthropic (2026). Claude Managed Agents Overview. [https://platform.claude.com/docs/en/managed-agents/overview](https://platform.claude.com/docs/en/managed-agents/overview)

Cloudflare Developers (2026). Think Agent Harness Documentation. [https://developers.cloudflare.com/agents/harnesses/think/](https://developers.cloudflare.com/agents/harnesses/think/)

OpenRouter (2026). Coding CLI Agent Usage Rankings. [https://openrouter.ai/apps/category/coding/cli-agent](https://openrouter.ai/apps/category/coding/cli-agent)
