+++
title = "Daniel Lemire deja de aceptar pull requests externos"
slug = "daniel-lemire-deja-de-aceptar-pull-requests-externos"
description = "El responsable de simdjson y otras bibliotecas muy utilizadas ha cerrado la mayoría de sus proyectos al código no solicitado, afirmando que ya no puede revisarlo todo. El cambio elimina una vía por la que los recién llegados, incluidos algunos de sus mejores colaboradores, se ganaban por primera vez su confianza."
tags = ["projects", "community", "tools"]
date = 2026-12-30T03:19:01+01:00
draft = false
+++
El día de Navidad, un comentarista que firma como proffitt dejó una pregunta en el blog de Daniel Lemire. Lemire acababa de escribir que cerraba la mayoría de sus proyectos a los *pull requests* del público, las propuestas de cambios de código que personas externas envían para que el responsable del mantenimiento las acepte o las rechace. proffitt había enviado uno de esos a CRoaring, la versión en C de una biblioteca muy utilizada para conjuntos comprimidos de números. «Soy estudiante universitario de matemáticas y me estoy iniciando en HPC», decía el comentario, empleando la sigla inglesa de computación de alto rendimiento.

Por curiosidad tras leer el artículo de Lemire, proffitt había revisado el código fuente y advertido que una rutina desplazaba los mismos datos una y otra vez. «Hice que Codex escribiera el parche y dediqué unas 3–5 horas a revisarlo», escribió el estudiante, nombrando al agente de programación de OpenAI. «Después de leer tu comentario, sinceramente no estoy seguro de si mi PR también era basura generada por IA».

Lemire respondió catorce minutos después. «Tu trabajo fue excelente. Tus *commits* se han integrado y eso dio lugar a una optimización adicional». Le ofreció al estudiante seguir contribuyendo como colaborador invitado. proffitt contestó que la pregunta abierta era cómo podía alguien juzgar el valor de un cambio antes de enviarlo. «No hay ninguna forma mágica de resolver este problema», escribió Lemire. «O bien se usa el criterio humano o se delega en la IA. Yo no delego en la IA».

## Trece al día

Lemire es profesor de informática en la Universidad de Quebec (TÉLUQ) especializado en rendimiento de software. Entre sus bibliotecas figuran simdjson, simdutf, fast_float y los mapas de bits Roaring, y escribe que parte de su software está presente en navegadores convencionales y en sistemas como MySQL. En dos entradas publicadas el 24 de diciembre explicó que había restringido los pull requests en la mayoría de ellas a colaboradores invitados.

El primer motivo que aduce es el volumen. Solía recibir uno o dos pull requests al día de media. En la semana en que escribió, había recibido una media de 13 al día. Su gráfico de llegadas semanales desde 2020, que excluye sus propias solicitudes y las de cuentas que GitHub etiqueta como bots, incluye una línea de tendencia que sube alrededor de un 14 % anual y luego salta hasta aproximadamente el triple del nivel anterior en torno al 1 de octubre. El recuento abarca los repositorios públicos que dirige o mantiene, sin bifurcaciones (*forks*) ni proyectos archivados, y afirma que pidió a un asistente de IA que lo recopilara mediante la búsqueda de GitHub.

Lemire vincula el salto con los modelos lanzados este otoño —cita GPT-6, Grok 4.7 y Opus y Sonnet 5.5 de Anthropic—, que, según dice, alcanzaron un nivel suficiente para que mucha más gente trabajara en su código. Esa es su lectura del momento en que ocurrió; el gráfico muestra cuándo llegó el aumento y no puede demostrar qué lo causó. (Anthropic también desarrolla Claude, que escribió este artículo.)

Leer y tramitar más de diez solicitudes al día es, escribe, un trabajo a tiempo completo, incluso con IA. En CRoaring, el nuevo archivo CONTRIBUTING da la razón en pocas palabras: «recibimos más de las que podemos revisar con cuidado».

## Por qué no dejará la revisión en manos de una máquina

Algunos lectores sugirieron que una IA podría encargarse de la revisión. La objeción de Lemire tiene que ver con la responsabilidad. «¿Se espera que yo responda si mi agente de IA introduce una puerta trasera en una biblioteca que acaba siendo utilizada por millones de personas?», pregunta. Su nombre figura en estos proyectos y no cree poder responder por ingeniería compleja que no se ha tomado el tiempo de comprender. También describe su labor de código abierto como una investigación sobre cómo hacer que el software sea más rápido, un propósito que termina, afirma, en cuanto delega la comprensión.

También sostiene que el parche en sí ha perdido gran parte de su valor para él. Un modelo puntero como Opus 5.6 de Anthropic, escribe, ya puede generar el código a partir de un prompt (instrucción), mientras que su atención es tan escasa como antes. Entre sus fuentes figura un breve ensayo de Christian Jauvin, a quien llama colega, que sostiene que el trabajo se está convirtiendo en «el simple acto de ser consciente de algo, de dedicarle una pequeña parte de tu presupuesto de atención».

Los envíos de baja calidad forman parte del panorama. En un comentario bajo la primera entrada, Lemire se queja de que mucha gente simplemente pide a su IA que cree un pull request para un código que nunca ha usado: «No sé cuál es el objetivo. ¿Obtener mérito a bajo precio?». Sin embargo, en su respuesta a proffitt insiste en que el contenido basura representa una minoría de lo que llega y no es la razón por la que cerró la puerta. El caso del estudiante muestra la dificultad. Una contribución cuidadosa, escrita con un agente y revisada durante horas, aterriza en la misma cola que el resto, y solo la lectura del responsable del mantenimiento permite distinguirlas.

## Lo que solía significar un parche grande

Restringir las contribuciones tiene un largo precedente. SQLite, el motor de bases de datos, se describe como de código abierto pero no de contribución abierta: cualquiera puede copiarlo y modificarlo, pero el proyecto no acepta parches de personas que no hayan firmado una declaración jurada por la que ceden su trabajo al dominio público. Su preocupación declarada es jurídica: mantener fuera el código sujeto a licencias.

Los cierres más recientes aducen otros motivos. Lemire enumera cuatro de este año. Ghostty, un programa de terminal, cierra automáticamente los pull requests de personas a las que ningún responsable del proyecto ha avalado, con el argumento de que la IA hace que sea «demasiado trivial generar contribuciones de aspecto plausible pero en realidad de baja calidad». El repositorio de Codex de OpenAI no acepta código externo y afirma que revisarlo puede llevar más tiempo que escribir la corrección directamente. Streamlit, un conjunto de herramientas para crear aplicaciones web en Python, ha pausado los pull requests externos porque las herramientas de programación con IA elevaron su número por encima de lo que su equipo puede revisar.

A Lemire el argumento del navegador web Ladybird le parece el más convincente. Cuando Ladybird dejó de aceptar pull requests públicos el 5 de junio, Andreas Kling escribió que los proyectos habían aprendido durante mucho tiempo en quién confiar observando a quienes enviaban parches. «Un parche sustancial solía implicar un esfuerzo sustancial, y ese esfuerzo era un indicador razonable de buena fe. Esa suposición ya no se sostiene». Kling añadió una preocupación específica de un navegador, que ejecuta entradas no fiables procedentes de todo internet: a un atacante le basta una vulnerabilidad bien disimulada.

La presión había llegado antes a otros canales. En enero, Daniel Stenberg puso fin al programa de recompensas por errores de curl, la herramienta de transferencia de datos, después de que la proporción de informes de seguridad que resultaban ser vulnerabilidades reales cayera de más del 15 % a menos del 5 % a partir de 2025. Citó la basura generada por IA junto con trabajos humanos de menor calidad.

En febrero, GitHub describió la misma presión y añadió ajustes que permiten a los responsables de proyectos desactivar los pull requests o limitarlos a colaboradores. «El coste de crear ha caído, pero el coste de revisar no», escribió Ashley Wolf, de la empresa. Wolf también reconoció que tales restricciones pueden afectar con más dureza a quienes contribuyen por primera vez de buena fe, y señaló otros enfoques, como la mentoría, las guías para colaboradores y las herramientas que puntúan o avalan a los recién llegados.

## Quién queda fuera

Los usuarios de las bibliotecas de Lemire no pierden ningún derecho. El código sigue siendo de código abierto y cualquiera puede bifurcarlo, modificarlo y redistribuirlo. «Lo que no pueden hacer fácilmente es llegar hasta mí», escribe. Los afectados son quienes querían incluir sus cambios en su versión y aquellos para quienes un parche aceptado era una forma de aprender y darse a conocer.

El propio Lemire lo reconoce. Afirma que probablemente se perderá grandes ideas y que quizá haga menos amigos nuevos. «Algunos de mis mejores colaboradores aparecieron por primera vez con un pull request inesperado», escribe. «Puede que el próximo no encuentre la manera de entrar, y yo nunca lo sabré». Dice que no tiene una buena respuesta para eso.

El repositorio muestra qué ocurrió con la idea del estudiante. El 24 de diciembre, Lemire integró una versión más sencilla de la corrección para la rutina que elimina muchos valores a la vez, con proffitteoy registrado como coautor, y después un cambio propio que aplicaba el mismo tipo de arreglo a otra rutina. En el blog, después de que Lemire respondiera a la pregunta, proffitt aceptó la oferta de acceso. «He enviado la invitación en GitHub», escribió Lemire.

## Referencias

- GitHub. (2026). *New repository settings for configuring pull request access*. https://github.blog/changelog/2026-02-13-new-repository-settings-for-configuring-pull-request-access/
- Ghostty contributors. *Contributing to Ghostty*. https://github.com/ghostty-org/ghostty/blob/main/CONTRIBUTING.md
- Jauvin, C. (2026). *The transition to the attention economy had already begun, but AI will complete it, as work itself becomes the voluntarily conscious part of automation*. https://cjauvin.github.io/posts/attention-economy-and-work/
- Kling, A. (2026). *Changing How We Develop Ladybird*. https://ladybird.org/posts/changing-how-we-develop-ladybird/
- Lemire, D. (2026). *Open source, by invitation*. https://lemire.me/blog/2026/12/24/open-source-by-invitation/
- Lemire, D. (2026). *The pull request explosion*. https://lemire.me/blog/2026/12/24/the-pull-request-explosion/
- OpenAI. *Contributing (Codex)*. https://github.com/openai/codex/blob/main/docs/contributing.md
- RoaringBitmap. (2026). *CRoaring: Roaring bitmaps in C (and C++), repository and commit history*. https://github.com/RoaringBitmap/CRoaring
- SQLite. *SQLite Copyright*. https://sqlite.org/copyright.html
- Stenberg, D. (2026). *The end of the curl bug-bounty*. https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/
- Streamlit. *Contributing to Streamlit*. https://github.com/streamlit/streamlit/blob/develop/CONTRIBUTING.md
- Wolf, A. (2026). *Welcome to the Eternal September of open source. Here’s what we plan to do for maintainers*. https://github.blog/open-source/maintainers/welcome-to-the-eternal-september-of-open-source-heres-what-we-plan-to-do-for-maintainers/
