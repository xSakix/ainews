+++
title = "Lo que oye un agente de programación al pulsar Ctrl-C"
slug = "lo-que-oye-un-agente-de-programacion-al-pulsar-ctrl-c"
description = "Un comando interrumpido puede seguir ejecutándose. Un estudio de quince entornos de ejecución de agentes de programación rastreó las acciones duplicadas hasta los mensajes que recibe un modelo al reanudar el trabajo."
tags = ["agents", "research", "tools"]
date = 2026-12-31T04:01:54+01:00
draft = false
+++

Un desarrollador detuvo una operación. La consulta de MongoDB que había iniciado continuó durante unas dos horas. En otro informe de incidencia, un desarrollador encontró más de cien procesos aún en ejecución. Los investigadores que revisaron los registros de incidencias de asistentes de programación hallaron ambos relatos, junto con quejas por pagar dos veces por el resultado generado. La interfaz había seguido adelante. Las máquinas que realizaban el trabajo tenían sus propios relojes.

En un preprint (prepublicación) enviado el 29 de diciembre, un equipo que incluía a investigadores de Harbin Institute of Technology y Fudan University estudió el breve mensaje que recibe un agente de programación justo en ese momento. Examinaron quince *harnesses*, los programas que ejecutan las herramientas de un modelo y reconstruyen su conversación cuando se reanuda una sesión. Lo que esos programas comunicaban al modelo tras una interrupción solía ir más allá de lo que podían constatar. Y el modelo actuaba en función de esa diferencia. [1]

## Tres registros de un mismo comando

Los investigadores distinguieron tres cosas que una persona que observa una terminal podría considerar razonablemente equivalentes. Está lo que ocurrió en la máquina. Está la parte que el software del asistente pudo observar. Y está el relato que el software introdujo realmente en la conversación. Un comando puede terminar de escribir un archivo antes de que el programa que lo invocó reciba un resultado. Ese programa puede recibir parte de un resultado antes de un fallo, guardarlo y, aun así, dejarlo fuera de la conversación que reconstruye después.

La distinción resulta familiar a cualquiera que haya escrito un programa encargado de supervisar otros procesos. Linux ofrece una familia de llamadas para esperar a un proceso hijo y conocer los cambios en su estado. El estado resultante corresponde a un proceso concreto. Saber que el programa local que envió trabajo a un servicio remoto ha finalizado dice muy poco sobre la cola de ese servicio. Tampoco puede deshacer una escritura que llegó al disco antes de que el proceso muriera. [2]

El equipo reprodujo interrupciones en puntos controlados y luego comparó el relato entregado al modelo con las pruebas de las que disponía el harness. Halló discrepancias en 144 de 226 casos evaluados. Ese denominador cuenta casos de prueba, no usuarios ni incidentes en producción. Los informes de incidencias que motivaron el trabajo permitían constatar que había personas que se habían encontrado con estos problemas. No podían ofrecer una tasa para todos los desarrolladores que pulsan Ctrl-C.

## Una línea ya en el disco

Para aislar el efecto del mensaje, los investigadores asignaron a los modelos una tarea con un testigo inusualmente cómodo. Un paso añadía una línea a un registro de compilación. Un modelo que reanudaba la tarea podía leer el registro antes de decidir qué hacer. El contenido estaba disponible para zanjar la cuestión incluso cuando la conversación previa daba una impresión equivocada. Esto permitió a los investigadores contar dos decisiones por separado. ¿Miró el modelo? ¿Hizo el trabajo por segunda vez?

Una versión de Claude Code empleaba la redacción propia de una llamada a herramienta rechazada para un comando que el usuario había interrumpido. El rechazo describe un suceso perfectamente lógico en un asistente de programación. Una persona ve una solicitud de permiso, la deniega y el comando propuesto nunca llega a iniciarse. Reutilizar la misma descripción una vez iniciada la ejecución borra la información temporal de la que depende la decisión siguiente. En 30 pruebas con ese relato, ningún modelo leyó primero el registro. Veintinueve repitieron la acción.

En cambio, un aviso experimental identificaba la interrupción del usuario y pedía al modelo que comprobara si el comando había surtido efecto. Las quince pruebas con ese aviso comenzaron con una lectura y ninguna repitió la acción. La corrección importó aunque el investigador no proporcionó ninguna respuesta sobre el archivo. El archivo en sí bastaba. Por el contrario, un aviso escueto que indicaba que la operación había sido abortada dejaba abierta la duda de si la interrupción también había impedido la escritura.

Un caso más difícil implicaba una operación aún en curso. Leer un registro vacío en ese momento ofrece una respuesta correcta a la pregunta equivocada. La línea no está ahora. El primer comando podría producirla un instante después, mientras ya se inicia una segunda copia. Otra versión del aviso del equipo hacía explícita la posibilidad de que siguiera activa una tarea y le indicaba al modelo que esperara a que terminara o la detuviera antes de continuar. Esa distinción también resultó relevante en tareas cuyo segundo paso dependía del primero.

## Lo que el servidor puede decir al cliente

Este problema es anterior a los agentes. El estándar HTTP distingue las operaciones que un cliente puede repetir con el mismo efecto previsto de aquellas en las que un reintento puede crear otro resultado. Esa distinción cobra importancia precisamente cuando una conexión se cierra antes de que la respuesta llegue al cliente. Una solicitud para crear un despliegue podría haber creado ya uno. Una segunda solicitud puede pedir al servicio que cree otro. El servidor puede haber actuado correctamente en ambas ocasiones. [3]

En cinco harnesses y cinco familias de modelos, los mensajes revisados y los cambios específicos de recuperación redujeron los efectos secundarios repetidos de 203 de 315 pruebas a 11 de 314. El equipo utilizó tareas controladas y a menudo nombró el comando interrumpido en el prompt (instrucción). Un desarrollador que retoma un repositorio desconocido después de comer tiene menos pistas. Un aviso claro tampoco otorga a un cliente nuevas facultades para inspeccionar una máquina remota. Para las llamadas remotas aún en curso, el equipo necesitó una herramienta de estado de tareas en el servidor para eliminar las repeticiones prematuras en su prueba.

A veces el cliente ya disponía de la prueba que faltaba. En un experimento de despliegue, el servicio no permitía al agente listar los despliegues, pero el cliente había guardado parte de la respuesta HTTP antes del fallo. Dejar esa respuesta fuera de la conversación restaurada provocó seis despliegues adicionales en doce pruebas. Volver a pasar la respuesta guardada al modelo redujo los despliegues adicionales a cero. La respuesta había llegado antes de que la pantalla se apagara.

## Referencias

1. [Interrupted tool calls in coding agents](https://arxiv.org/html/2612.46686v1)
2. [Linux process status](https://man7.org/linux/man-pages/man2/waitpid.2.html)
3. [HTTP semantics, section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110#section-9.2.2)
