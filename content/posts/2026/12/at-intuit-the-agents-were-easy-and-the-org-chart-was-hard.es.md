+++
title = "En Intuit, los agentes fueron fáciles; el organigrama, difícil"
slug = "en-intuit-los-agentes-fueron-faciles-el-organigrama-dificil"
description = "El director de tecnología de Intuit asegura que trasladar a unos 10 000 desarrolladores al desarrollo impulsado por agentes provocó un «motín» entre sus mejores ingenieros y que las soluciones recayeron en el organigrama. Las mejoras proceden de cifras propias de Intuit, y un despido del 17 % ese mismo año dificulta evaluar el coste."
tags = ["business", "agents"]
date = 2026-12-08T03:11:03+01:00
draft = false
+++

A principios de este año, varios de los mejores ingenieros de software de Intuit enviaron a su jefe el mismo mensaje. «Escucha, toda mi identidad está asociada a escribir código», escribió uno de ellos, según recuerda Alex Balazs, director de tecnología de la compañía. «Así que, si empiezo a trabajar de esta manera, pierdo mi identidad».

Balazs trabaja en Intuit desde 1999. Ascendió a vicepresidente sénior como ingeniero, no como directivo, y todavía resuelve él mismo fallos de la lista de pendientes del *sprint*. Los mensajes llegaron después de que indicara a quienes desarrollan TurboTax y QuickBooks que trabajaran con agentes de programación desde el primer *commit*. Su relato, concedido a Fortune y publicado el 3 de diciembre, constituye una de las descripciones más francas hasta la fecha, por parte de una gran empresa, de lo que ese cambio supuso para su plantilla.

## Qué cambió Intuit

Fortune sitúa el cambio a finales de febrero o principios de marzo, tras el lanzamiento de nuevos modelos de programación de Anthropic en noviembre de 2025 y febrero. Intuit denomina al resultado desarrollo impulsado por agentes. Balazs lo resumió con claridad: «En lugar de que los agentes de programación ayudaran a los humanos a escribir código, se trataba de que los humanos ayudaran a los agentes de programación a escribir código». Según Chris Kasten, entonces arquitecto jefe de Intuit, unos 5000 de sus aproximadamente 10 000 desarrolladores recibieron formación sobre el agente de programación de Anthropic durante la primera semana.

Las primeras fricciones surgieron en la revisión de código. Kasten contó a Fortune en octubre que el primer agente de revisión de IA de Intuit marcaba cada sección de cada cambio, lo que en una modificación extensa generada automáticamente podía suponer horas de lectura. Los ingenieros principales, cuya aprobación es necesaria antes de publicar el código, «estaban prácticamente amotinados, por decirlo así», relató, y citó su queja: «Lo único que hago es revisar revisiones de PR. No puedo ponerme a desarrollar de verdad».

La solución de Intuit consistió en pedir a los ingenieros que escribieran sus propias habilidades de revisión, pequeños complementos para las herramientas de revisión, y publicar después las mejores en un único conjunto para toda la empresa. Ahora los agentes de revisión dirigen al revisor hacia los pocos aspectos que requieren una persona. Los profesionales de marketing también opusieron resistencia a ceder a los agentes la selección de cohortes de clientes y la configuración de campañas A/B. «Esto es lo que hago», recuerda Balazs que decían. «Este es mi trabajo. ¿Entonces qué hago yo?».

Balazs asegura que el pulso duró poco. «En cuestión de unos dos meses, la mayoría de la gente básicamente o bien se sumó y dijo: “Sí, lo entiendo, y esta es la forma en que debo trabajar”, o bien se dio de baja». Quienes optaron por no sumarse se marcharon; Balazs califica la cifra de «notablemente reducida», menor de lo que temía, aunque no da ningún número. Kasten también se fue, de manera voluntaria según el relato de Balazs, quien dividió el puesto de arquitecto jefe en lugar de volver a cubrirlo. Los equipos de plataforma que dirigía Kasten dependen ahora de Balazs, y el nuevo arquitecto jefe, Kumar Sricharan, tiene más trayectoria en IA que en software. Balazs afirma que la empresa necesita «tramos de control más amplios y organizaciones más planas».

## Las cifras que ofrece Intuit

Intuit ha publicado cifras que Fortune recoge como propias de la empresa. En los 90 días posteriores al cambio, el código pasó del primer commit a la fusión un 40 % más rápido, y la tasa de cambios que provocaban fallos descendió un 31 %. Intuit presentó esos datos a los inversores en su jornada de inversores de septiembre. En el mismo acto afirmó que sus inversiones en IA en sus plataformas tecnológicas estaban «generando un retorno de 4x», incluidos 85 000 días de desarrollador ahorrados.

El método que sustenta la segunda afirmación es el punto que conviene leer con atención. Fortune informa de que Intuit obtiene la cifra convirtiendo mejoras como fusiones más rápidas de *pull requests* en días de desarrollador equivalentes, medidos frente a una referencia que se reinicia cada 1 de agosto. Es una estimación basada en un modelo, no un recuento de días. Intuit también ha creado lo que denomina Builder Productivity Index para responder si la empresa está «entregando realmente más tareas de la lista de pendientes de Jira o solo produciendo más código más rápido». No se ha publicado ningún resultado de ese índice.

Otros dos hechos acompañan a estas mejoras. En mayo, Intuit recortó alrededor del 17 % de su plantilla, unas 3000 personas, en lo que el director ejecutivo Sasan Goodarzi describió en un memorando interno como una medida para simplificar la estructura de la empresa y centrarse en la IA, según Reuters, citado por Fortune. Fortune no precisa cuántos de esos puestos eran de ingeniería, y ningún dato público vincula los recortes con las cifras de productividad. Además, Anthropic, cuyo agente utiliza Intuit y cuyo personal colaboró con los equipos de Intuit, es también la fuente de la investigación que Fortune emplea para explicar la tendencia.

## La atención como cuello de botella

Esa investigación es el estudio de Anthropic sobre su propia plantilla, publicado el 16 de octubre por Nathan Wilmers, Regina Catipon, Maxim Massenkoff y Peter McCrory. Se apoya en datos internos de empleo, uso y encuestas, así como en 17 entrevistas a empleados. Su conclusión es la misma a la que llegó Balazs desde el otro lado: a medida que los agentes se aceleran, la atención humana limita la producción. Alrededor del 80 % del tiempo en las sesiones interactivas con agentes se dedicó a esperar a una persona. Leer todo lo que escribían los agentes llevaría incluso a los empleados no técnicos más de media semana laboral. La proporción de sesiones del personal dedicadas a lo que los autores llaman metatrabajo —crear habilidades, revisiones y sistemas de supervisión para otros agentes— subió del 10 % en otoño de 2025 al 22 % en primavera de 2026. En la encuesta de abril, el 20 % de los participantes describió que su función estaba pasando de realizar el trabajo a gestionar agentes.

Los autores analizan a su propio empleador, lo cual constituye a la vez la fortaleza de los datos y el límite de la conclusión. Anthropic no es un lugar de trabajo típico, y el estudio señala que su contratación técnica júnior se redujo al mismo tiempo.

Balazs se aplicó la misma lógica a sí mismo. Hace que sus directivos lleven notas generadas por IA de sus reuniones y utiliza la IA para decidir dónde fijar la atención dentro de su organización. «La atención humana es finita y la atención de la IA es casi infinita, ¿verdad?», señaló. Al principio, sus responsables le preguntaron si eso no suponía un exceso de supervisión. Su respuesta fue que el número de asuntos que inspecciona disminuyó.

## Una apuesta más pequeña en Lyft

Fortune publicó un segundo relato ese mismo día, el de Lyft, donde el director ejecutivo David Risher fijó el límite antes de empezar el trabajo. Quería lanzar un nuevo producto en el segundo trimestre del próximo año en lugar del segundo semestre. Los ingenieros regresaron con un plan que incluía a 30 o 40 personas. Risher lo devolvió. «Tienen seis ingenieros», dijo. «Esa es la nueva restricción». Lyft no ha precisado de qué producto se trata, la fecha de lanzamiento se ha trasladado a mayo y el proyecto sigue pendiente. Risher afirma que el objetivo es una aplicación construida en la mitad de tiempo con una décima parte de las personas, y atribuye el repunte de Lyft a los precios, la remuneración de los conductores y los tiempos de espera, no a la IA.

Lo que dijo al equipo sobre el riesgo es el detalle que resuena con el caso de Intuit. El director de tecnología, Senthil Padmanabhan, volvió de hablar con el equipo con una pregunta que Risher parafrasea, advirtiendo que exagera un poco: si no logran sacarlo adelante, ¿puede asegurarles que no van a ser despedidos? «De ninguna manera van a ser despedidos», dijo Risher que respondió. El proyecto se evalúa por lo que el equipo aprende, afirmó, no bajo la lógica de lanzar o morir.

Ambos relatos proceden de directivos que hablan con un periodista sobre experimentos que llevan unos meses en marcha. En Intuit, nadie ha dado la cifra de quienes optaron por marcharse. En Lyft, los seis ingenieros aún no han entregado el producto. Lo que ambos casos tienen en común es el único aspecto que ninguna de las dos empresas ha medido: qué hacen ahora en su jornada los ingenieros que se quedaron.

## Referencias

- Lichtenberg, N. (2026). *How Fortune 500 software giant Intuit rebuilt jobs around AI agents, and moved past a standoff*. Fortune. https://fortune.com/2026/12/03/intuit-ai-agents-riot-jobs-fortune-500-cto-alex-balazs/
- Lichtenberg, N. (2026). *'You get 6 engineers': Lyft's CEO sent back a plan with up to 40 people, told his team to use AI, and promised nobody would be fired*. Fortune. https://fortune.com/2026/12/03/lyft-ceo-david-risher-six-engineers-ai-nobody-fired/
- Wilmers, N., Catipon, R., Massenkoff, M., & McCrory, P. (2026). *How employment is changing at Anthropic*. Anthropic. https://www.anthropic.com/research/employment-at-anthropic
