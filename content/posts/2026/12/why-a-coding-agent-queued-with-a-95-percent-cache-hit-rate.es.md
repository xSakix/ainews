+++
title = "Por qué un agente de código hizo cola con un 95 % de acierto en caché"
slug = "por-que-un-agente-de-codigo-hizo-cola-con-95-acierto-cache"
description = "En una reproducción de 128 sesiones, el enrutador de vLLM entregó el primer token 5,58 segundos antes. La mejora provino de decidir cuándo un agente que regresa podía usar un servidor ocupado."
tags = ["agents", "tools", "hardware"]
date = 2026-12-30T04:10:29+01:00
draft = false
+++

En el cuadragésimo turno de una sesión de programación, el servidor recibió 131 264 tokens. Ya había visto 129 408 de ellos en el turno anterior. Casi toda la conversación estaba allí: las instrucciones, el trabajo que había hecho el agente y los resultados que había recopilado. Solo había cambiado el final. Para la siguiente persona o proceso que espera una respuesta, eso suena a buena noticia. Depende de qué servidor tenga tiempo para responder.

El equipo de vLLM-Router rastreó el retraso reproduciendo el trabajo de agentes de programación. Un agente de programación realiza una serie de solicitudes a un modelo de lenguaje. Entre una y otra puede consultar un archivo o esperar a que terminen las pruebas. Cuando regresa, suele volver a enviar la conversación con el resultado de la herramienta añadido al final. Un servidor que conservó los cálculos intermedios de la lectura del texto anterior puede reutilizarlos. El enrutador tiene un motivo para dirigir de nuevo al agente que regresa hacia esa copia concreta del modelo.

Solicitud por solicitud, esa decisión es fácil de defender. Cuando varios agentes regresan al mismo servidor tras concluir sus pruebas, la decisión se ve distinta. Cada uno encuentra el cálculo que necesita. Aun así, cada uno se suma a la cola. Otro servidor puede tener capacidad libre, pero enviar el trabajo allí implica procesar de nuevo parte de la conversación anterior.

## Qué ocurre entre solicitudes

El equipo contabilizó 28 051 pausas entre turnos en una carga de trabajo de AgentX con contextos largos. Casi cuatro de cada cinco pausas no superaron los diez segundos. Poco más de una de cada ocho duró más de un minuto, pero esos intervalos largos representaron casi nueve décimas partes de todo el tiempo entre turnos. Mantener un espacio reservado para cada agente que desaparece daría cabida a la mayoría de los regresos rápidos. También dejaría capacidad sin usar durante las esperas más largas.

Mover cada solicitud que regresa a la cola más corta también tiene un coste. En una simulación, mantener una sesión en una sola réplica dejó el 3,1 % de su entrada fuera del prefijo coincidente de forma local. Rotarla entre cuatro réplicas elevó esa proporción al 11,2 %. Los cálculos seguían en el clúster. Simplemente estaban en una máquina distinta de la que iba a atender la solicitud.

El enrutador introduce una unidad de trabajo capaz de sobrevivir al final de una solicitud individual. Una aplicación marca las solicitudes relacionadas como pertenecientes a un mismo programa. El planificador puede admitir ese programa, reservar su lugar brevemente durante una llamada a una herramienta, pausarlo y volver a considerarlo más adelante para su admisión. La guía hace que esto sea opcional. Las solicitudes sin los metadatos correspondientes siguen la política de enrutamiento habitual.

Un programa nuevo puede esperar en una cola compartida antes de asignarse a una máquina concreta. Eso deja al enrutador libertad para cambiar su decisión conforme varía la carga. Después de que un programa activo llame a una herramienta, el planificador usa su historial para estimar cuánto tiempo conviene mantener una reserva. De forma predeterminada, el límite superior es de diez segundos. Si el historial es demasiado escaso, puede pausarlo de inmediato. Liberar el espacio lógico no ordena por sí mismo al motor que borre la conversación en caché. El motor gestiona esos bloques de memoria física por separado.

## Qué mejoró para el cliente

En la comparación que abrió el informe del equipo, 128 sesiones simultáneas compartieron 16 GPU Nvidia H20-3e. Tanto la lectura del *prompt* (instrucción) como la generación de la respuesta se realizaron conjuntamente en las réplicas de servicio. Con la versión 0.1.15 del enrutador, la solicitud media esperó 19,58 segundos en la cola del motor. Con la compilación experimental, el equipo estima 14,14 segundos entre las colas de la pasarela y del motor combinadas. Contar ambas importa porque un planificador puede desplazar la espera aguas arriba sin hacerla desaparecer.

El cliente aportó una medición que no dependía de dónde se trazara la cola. El tiempo medio hasta el primer token bajó de 21,23 segundos a 15,65. Los aciertos en la caché de prefijos se mantuvieron en torno al 95 % en ambas ejecuciones. Un panel que solo mostrara ese porcentaje habría pasado por alto el cambio más visible para la persona que espera a que aparezca el texto.

La espera hasta la respuesta completa contó otra parte de la historia. Su media pasó de 70,68 segundos a 69,47. El rendimiento de salida varió un 0,14 %. Estos resultados proceden de la propia reproducción del proyecto en hardware específico y software experimental, incluidos cambios en los procesos de trabajo. No ofrecen una conversión general entre aciertos de caché y segundos ahorrados. Para el agente en ese cuadragésimo turno, la caché respondió a una pregunta: ¿cuánto trabajo podía reutilizar el servidor? El primer token midió cuándo podía empezar realmente el servidor a entregar la respuesta.

## Referencias

- SemiAnalysis (2026). *AgentX Harness*. https://github.com/SemiAnalysisAI/agentx-harness/tree/agentx-v1.0.14
- vLLM Project (2026). *Program scheduling*. https://github.com/vllm-project/router/blob/main/docs/program_scheduling/program-scheduling.md
- vLLM-Router team (2026). *Agent-aware scheduling*. https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling
