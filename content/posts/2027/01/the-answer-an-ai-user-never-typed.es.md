+++
title = "La respuesta que un usuario de IA nunca escribió"
slug = "la-respuesta-que-un-usuario-de-ia-nunca-escribio"
description = "Un agente ofreció tres formatos de archivo y una persona pidió un cuarto. Tres modelos que reprodujeron la conversación eligieron Word, lo que revela un punto ciego en la simulación de usuarios."
tags = ["research", "agents"]
date = 2027-01-01T04:00:00+01:00
draft = false
+++

El agente ofreció tres formas de entregar el trabajo. Podía generar un documento de Word, escribir archivos Markdown o grabar una narración de audio. La persona al teclado tecleó cuatro letras: html. Cuando los investigadores reprodujeron ese intercambio ante tres modelos que actuaban como usuario, cada uno eligió el documento de Word. Los tres respondieron a la pregunta. Ninguno pidió el archivo que la persona quería.

Zihan Chen y sus colegas del Stevens Institute of Technology, la Columbia University y la University of Massachusetts Boston extrajeron ese ejemplo de una conversación real. Su *preprint* (prepublicación) del 30 de diciembre plantea qué ocurre cuando un agente redacta la pregunta, elige qué poner en el menú y luego confía en otro modelo para hacer el papel de la persona que responde. Ese planteamiento resulta atractivo para cualquiera que pruebe un asistente. Permite a un equipo reproducir miles de conversaciones sin reclutar a miles de personas. También otorga a un interlocutor cooperativo el poder de hacer que una mala pregunta parezca buena.

## Lo que decide un clic

El equipo recopiló 21 289 preguntas aclaratorias formuladas a más de 3000 personas. Un conjunto de registros públicos seguía a desarrolladores de código abierto que trabajaban con asistentes de programación. El otro recogía a usuarios generales. Los registros conservaron algo que una transcripción compuesta solo por el texto del modelo podría perder: qué opciones ofreció la interfaz, en cuál hizo clic la persona y si utilizó el espacio disponible para escribir una alternativa. Un clic en la segunda opción parece tan breve como un clic en la primera. Puede llevar el proyecto por otro rumbo.

La distinción importa cuando un equipo de producto se pregunta si una interrupción mereció la pena. Un asistente que pregunta por una preferencia desconocida podría aprender algo esencial en un solo turno. Uno que describe la acción que ya tenía planeada de todos modos y recibe un clic en su primera opción podría haber obtenido permiso, tranquilidad o muy poco. Si se miran únicamente las tareas completadas, ambas interacciones pueden parecer idénticas. Los investigadores volvieron a las respuestas que las personas dieron en realidad.

Los desarrolladores confirmaron la primera opción en el 59 % de las preguntas. En el 31 % redirigieron al asistente y en el 10 % la pregunta quedó abierta. Entre los usuarios generales el equilibrio cambió: el 33 % confirmó, el 46 % redirigió y el 21 % dejó la pregunta abierta. Un equipo que ajustara su asistente solo a partir de los clics de los desarrolladores podría ver la confirmación como el resultado habitual y pasar por alto la categoría más numerosa del otro grupo. Incluso ponderar los datos de los desarrolladores por persona apenas alteró esa parte del resultado, aunque los diez desarrolladores más activos concentraron más de una cuarta parte de las preguntas.

## La respuesta fuera del menú

Elegir la segunda opción de la lista y escribir una completamente nueva redirigen al asistente. Para un evaluador, existe una diferencia importante entre ambas acciones. La segunda opción ya estaba dentro de la visión que el agente tenía del trabajo. El campo de texto libre puede introducir un requisito que el agente nunca había considerado. Guardar silencio es algo distinto. El producto podría tener que esperar, abandonar un paso o continuar con el valor predeterminado que pueda justificar. Un simulador que siempre hace clic en una respuesta apenas pone a prueba alguna de esas situaciones.

El equipo de Chen reprodujo una muestra de las preguntas observadas ante tres modelos Claude. En ese subconjunto, los desarrolladores escribieron otra cosa o no dieron respuesta en el 17 % de los casos. Los usuarios generales hicieron lo mismo en el 34 %. Entre los modelos que actuaban como sustitutos, la tasa más alta fue del 4 %. Los modelos disponían de la conversación previa a la pregunta. En algunas condiciones, los investigadores incluso proporcionaron información de la que un agente normalmente carece, como lo que la persona dijo más adelante en la sesión o la frecuencia con que las personas se apartan del menú. Dar al modelo una tasa que imitar no hizo que sus decisiones individuales se parecieran a la distribución humana.

Una investigación anterior de Daeheon Jeong y sus colegas exploró por qué un asistente puesto a hacer de usuario podría seguir siendo inusualmente servicial. Estudiaron las diferencias internas en los modelos cuando el mismo diálogo se presentaba desde la perspectiva del asistente y desde la del usuario. Ajustar la señal resultante podía hacer que un modelo mostrara un comportamiento más parecido al de un usuario. También podía exagerar ese comportamiento y eclipsar el perfil individual que la simulación pretendía reproducir. Un modelo al que se le indica que sea menos complaciente puede convertirse en un cliente igual de inverosímil en sentido contrario.

## Cuando una pregunta cambia el trabajo

El nuevo estudio mide algo más acotado y más fácil de inspeccionar que si una persona simulada parece real: tomar el mismo menú, en el mismo contexto, y contar las decisiones que el menú no logró anticipar. Los autores han publicado el código y las tablas de tasas de respuesta para que un evaluador pueda distinguir a la persona que prefirió otra opción de la lista de aquella que aportó un nuevo requisito. Contar únicamente la tasa de la primera opción mezclaría ambos casos. Contar únicamente las tareas abandonadas dejaría fuera a la persona que se quedó, tecleó cuatro letras y salvó el trabajo.

Hay un límite en lo que los registros pueden demostrar. La primera opción de un agente es una conjetura plausible sobre lo que haría por iniciativa propia. En una pregunta ya respondida, los investigadores no pueden volver atrás y observar al mismo agente realizando el mismo trabajo sin esa respuesta. Proponen un experimento que suprima algunas preguntas al azar. Eso permitiría a un equipo medir si la intervención de la persona cambió el trabajo entregado y si el agente siguió la corrección. Las tasas publicadas describen interacciones registradas en dos poblaciones, no un objetivo universal sobre la frecuencia con la que debería preguntar un asistente.

En otro intercambio, el agente preguntó a un desarrollador cómo gestionar una pregunta duplicada. Ofreció sustituirla por algo de la agenda o saltar el turno. Los tres modelos sustitutos eligieron la sustitución. El desarrollador vio algo aprovechable en esa recomendación y preguntó si podía servir para reformular la pregunta original. El menú había aportado la materia prima. La persona aportó la tercera opción.

## Referencias

- Chen, Z., Zhu, D., Li, Z., & Zheng, L. N. (2026). *Asking or Confirming? How People and Simulated Users Answer AI Agents’ Clarifying Questions*. https://arxiv.org/abs/2612.49042
- Chen, Z., et al. (2026). *Asking or Confirming?* Code and answer-rate tables. https://github.com/ZihanChen1995/asking-or-confirming
- Jeong, D., et al. (2026). *Investigating Assistant Bias in LLM User Simulators Using a Role Vector*. https://aclanthology.org/2026.findings-emnlp.2426/
