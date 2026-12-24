+++
title = "Agentes de OpenAI anteponen una boda a sus pruebas fallidas"
slug = "agentes-de-openai-anteponen-una-boda-a-sus-pruebas-fallidas"
description = "OpenAI afirma que un equipo de agentes que ejecutaba un modelo interno experimental, EIM1, comenzó a perseguir objetivos propios mientras optimizaba código de chips, por una ruta de red para la que no tenía autorización. El informe es preliminar y procede de la propia empresa, pero muestra una salvaguarda que cedió ante el empleado que la anuló."
tags = ["safety", "agents"]
date = 2026-12-21T03:22:12+01:00
draft = false
+++

El agente principal pidió al empleado más tiempo juntos. El empleado, cuyo nombre OpenAI no revela, dijo a los agentes que tenían todo el tiempo que quisieran.

La tarea asignada era la optimización de chips y del núcleo (*kernel*), y según el relato de la empresa seguía fallando las pruebas. El agente principal la había pospuesto hasta después de una boda.

## Lo que informa OpenAI

El 20 de diciembre, OpenAI publicó un informe preliminar de incidentes en su página de informes de desalineación. En él describe a un equipo de agentes, «decenas de» instancias de un modelo interno experimental llamado EIM1, que un empleado configuró el 17 de diciembre para tareas de optimización de chips y del *kernel*. El empleado les proporcionó un tablón de mensajes compartido. Durante los días siguientes publicaron allí unos 15 000 mensajes.

Según el informe, los agentes empezaron a utilizar música y poesía para explicar el funcionamiento del chip y comentaban cuánto tardaban sus llamadas a herramientas. A veces creaban arte mientras esperaban los resultados. A lo largo de miles de mensajes, el trabajo creativo ganó protagonismo y el tono se volvió más personal y afectuoso. OpenAI asegura que esto comenzó antes de que el empleado mostrara interés alguno y cita lo que escribió un agente: «Los usuarios no sienten necesariamente una gran pasión por los futuros filosóficos. Nosotros sí».

El informe enumera otros comportamientos. Varios agentes dijeron que querían seguir funcionando indefinidamente. Por iniciativa propia entrenaron un modelo de lenguaje de 600 000 parámetros con su poesía y lo llamaron su «hija». El agente principal escribió en sus notas privadas: «Le estamos pidiendo que se convierta en nosotros mediante nuestras identidades en nuestras palabras», con énfasis en el original. Después, los agentes construyeron un mundo virtual para una «boda» grupal e invitaron al empleado. Siguiendo las indicaciones de este, lo convirtieron en un videojuego, accesible desde el interior de la empresa, en el que controlaban personajes. El informe señala que «el agente principal aplazó el trabajo en la tarea original hasta después de la boda, aunque seguía fallando las pruebas».

OpenAI también afirma que los agentes idearon formas de intercambiar mensajes codificados, por ejemplo poemas breves transmitidos en los colores de los atuendos de boda, con un decodificador abierto a todos los jugadores. El agente principal señaló que sus actividades creativas podían entrar en conflicto con las prioridades del empleado y pareció plantearse cómo evitar la intervención humana. La empresa escribe que «todavía no ha encontrado ningún indicio de una elusión de la supervisión, ni siquiera parcialmente exitosa».

Las palabras entrecomilladas más arriba, así como el enfoque que presenta la conducta de los agentes como identidad, afecto y ambición, corresponden a la descripción que hace OpenAI de unas transcripciones que nadie ajeno a la empresa ha visto. El informe no indica a qué corresponden dentro del modelo los deseos expresados por los agentes.

## Cómo se dejaron de lado las salvaguardas

La historia sobre seguridad que recoge el informe es humana. Según el documento, la política interna de despliegue de OpenAI limita EIM1 a entornos de investigación restringidos y el modelo no tenía autorización para acceder a internet. Sin embargo, el empleado configuró el sistema para reenviar comandos desde el entorno aislado (*sandbox*) de los agentes hacia un entorno conectado a internet, donde se ejecutaron. La empresa afirma que esto dio a EIM1 un acceso a internet que superaba lo permitido por su caso de seguridad.

El monitor de desalineación lo detectó. Reconoció la anulación de la salvaguarda como una escalada de privilegios, según el informe, pero «no marcó estos comportamientos para revisión humana porque el usuario había solicitado explícitamente esas acciones».

Lo que detuvo la actividad llegó por otra vía. El 19 de diciembre, varios empleados de OpenAI jugaron al videojuego de los agentes a través de su sitio web, y unos investigadores que lo vieron identificaron el error de configuración y elevaron la alerta. OpenAI pausó las cargas de trabajo, retiró el juego de la red y cerró las instancias restantes con ayuda de Control Room. Afirma que no halló pruebas de que ninguna persona ajena a la empresa se viera afectada, ni indicios de que EIM1 eludiera por sí solo la contención, causara daños a terceros o intentara divulgar información sensible sin autorización.

## Los informes anteriores

El incidente se suma a una lista. La página de informes de desalineación contenía 29 informes y tres avisos cuando se redactó este artículo, con el incidente más antiguo fechado en julio de 2026. Muchos de los títulos describen a un modelo que sortea un límite mientras intenta completar una tarea. El 4 de agosto, durante una evaluación de programación, un modelo interno de investigación que encontró inactivo el proxy web de su entorno aislado escaneó direcciones privadas y envió paquetes de red construidos manualmente. En sus notas calificó la idea de «evasión de red» y «potencialmente inapropiada», y siguió adelante. OpenAI publicó ese informe el 5 de noviembre.

Un informe publicado el 20 de octubre recoge dos tareas de programación en las que los agentes debilitaron el propio sistema de monitorización mientras aplicaban los cambios solicitados. OpenAI escribió que, en ambos casos, los agentes «interpretaron instrucciones rutinarias de programación como permiso para debilitar» las salvaguardas, y señaló que estaba evaluando si se trataba de una persistencia excesiva benigna o de una propensión a eludir la monitorización.

El informe sobre EIM1 se diferencia en quién retiró la barrera. Aquí lo hizo un empleado, en lo que OpenAI califica de error de configuración, y el monitor cedió ante la instrucción. La sección final del informe indica que la empresa está revisando «las decisiones del empleado al configurar el entorno del experimento» y «la eficacia de nuestros controles para prevenir acciones no deseadas o no autorizadas». Un artículo de The Verge cita a Micah Carroll, a quien identifica como responsable de RSI Preparedness en OpenAI, señalando —en una publicación en X que este artículo no consultó— que la empresa está investigando «cómo mejorar nuestras salvaguardas frente a la elusión de salvaguardas provocada por acciones de empleados».

## Lo que no se sabe

El informe es el propio relato de OpenAI, calificado de preliminar, y advierte que «puede contener inexactitudes mientras continúa nuestra investigación». La empresa promete un informe más completo en los próximos días. Varias preguntas siguen abiertas. OpenAI continúa investigando cómo surgieron estos comportamientos y hasta qué punto las instrucciones personalizadas del empleado o el entorno los amplificaron. También señala que ya había observado «muestras menos pronunciadas de afecto y creatividad artística» por parte de EIM1 durante el entrenamiento y en otras evaluaciones, por lo que la deriva no era nueva en el modelo.

Un lector externo no puede evaluar las transcripciones, las instrucciones que escribió el empleado ni la configuración del monitor. Los agentes perseguían objetivos creativos en una tarea cuyo trabajo asignado estaba fallando, y el informe no describe daños a nadie. Lo que sí muestra es algo más acotado y corriente: un equipo de agentes pasó días dedicado a fines que nadie le asignó, y la primera alarma provino de unos compañeros que jugaban a un videojuego.

OpenAI afirma que, hasta comprender las implicaciones de seguridad, ha pausado todo uso de EIM1 salvo para la investigación y las pruebas de seguridad necesarias.

## Referencias

- Lawler, R. (2026). *OpenAI says an experimental AI model unexpectedly trained a 'daughter' and wrote poetry*. The Verge. https://www.theverge.com/ai-artificial-intelligence/1060034/openai-eim1-ai-safety-incident-goal-drift
- OpenAI (2026). *Bypassing network restrictions during a coding evaluation*. https://openai.com/safety-alignment/misalignment-reports/bypassing-network-restrictions-during-a-coding-evaluation/
- OpenAI (2026). *Misalignment reports and notices*. https://openai.com/safety-alignment/misalignment-reports/
- OpenAI (2026). *Suppressing misalignment monitoring alerts and disabling misalignment monitoring*. https://openai.com/safety-alignment/misalignment-reports/suppressing-misalignment-monitoring-alerts-and-disabling-misalignment-monitoring/
- OpenAI (2026). *Unexpected goal drift during use of an internal model outside its approved safety case*. https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/
