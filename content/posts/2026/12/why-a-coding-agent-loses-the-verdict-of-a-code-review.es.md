+++
title = "Por qué un agente de programación pierde el veredicto de una revisión"
slug = "por-que-un-agente-pierde-el-veredicto-de-una-revision"
description = "Una prueba comparativa de memoria separa dos motivos por los que un agente de programación puede pasar por alto una respuesta. Uno aparece antes de que el modelo que ordena los resultados de búsqueda llegue a ver la evidencia."
tags = ["agents", "research", "tools"]
date = 2026-12-10T06:24:48+01:00
draft = false
+++

El mensaje 341 contiene el veredicto de una revisión de código. Una prueba pensada para verificar una actualización en *streaming* había creado una llamada cuyo resultado ya estaba completo. El revisor señaló las líneas de la prueba y registró la revisión analizada. Alguien que vuelva semanas después quizá recuerde la función: en la *pull request* 108, ya se podía hacer clic en las trazas de razonamiento. Ninguna de esas palabras identificativas aparece en el mensaje que explica el defecto.

David Corvoysier eligió ese intercambio para explicar un problema de memoria en los agentes de programación. Las palabras que identifican la tarea están separadas del hallazgo del revisor por dieciséis llamadas a herramientas y sus resultados. Un archivo puede conservar cada byte de la sesión y, aun así, dar la convincente impresión de que la respuesta se ha perdido. El desarrollador pregunta por una función. Las palabras que ayudarían a un motor de búsqueda a encontrar la respuesta describen un entorno de prueba (*test fixture*).

## Una pregunta que alguien podría hacer en realidad

Corvoysier construyó recall-eval en torno a esta distancia entre lo que recuerda una persona y lo que registró la máquina. Sus preguntas indagan sobre una decisión, una investigación o un veredicto. Es poco probable que un colaborador que busca una decisión pasada recuerde la frase exacta que la anunció. Quien recuerda esa frase puede que apenas necesite una herramienta de memoria.

Las preguntas nombran el asunto pero omiten la respuesta. Una serie de reglas limita cuánto texto puede compartir la pregunta con la evidencia. Un resultado correcto puede señalar al mensaje original o a un pasaje posterior que repita el hallazgo. Así, un mensaje de *commit* que reformule con precisión el veredicto puede recibir la misma puntuación que la revisión. Es una concesión útil a la forma en que avanza el trabajo de software. El registro más accesible de una decisión suele ser el que se escribe después de haberla tomado.

El conjunto de datos contiene 676 preguntas repartidas en seis bloques. Cuatro proceden de sesiones reales de programación. Dos grupos de control utilizan las mismas conversaciones sobre programación en inglés y chino, sin llamadas a herramientas. Mantener constantes las conversaciones entre ambos idiomas aporta a la comparación un punto de referencia útil. Una herramienta puede rendir bien en charlas sobre programación y, al mismo tiempo, tener dificultades con los registros que genera la propia actividad de programar.

## Dónde desaparece la respuesta

El sistema de referencia utiliza una división del trabajo habitual. Una búsqueda por palabras clave selecciona treinta mensajes. Un segundo modelo lee esa preselección, calcula hasta qué punto encaja cada mensaje con la pregunta y devuelve los ocho mejores. Un desarrollador que examine un resultado decepcionante podría probar, con toda lógica, un segundo modelo más capaz. Eso tiene probabilidades de ayudar cuando la respuesta quedó novena. La probabilidad es cero cuando la primera búsqueda dejó la respuesta fuera de los treinta.

Los grupos de control hacen visible esa distinción. En ShareGPT, el sistema de búsqueda y reordenación situó una respuesta entre las ocho primeras en el 96 % de las preguntas. En los bloques de sesiones de programación, entre el 19 % y el 33 % de las preguntas carecían de respuesta en la preselección inicial. Dos sistemas pueden arrojar la misma puntuación final decepcionante y requerir reparaciones por completo distintas. Mejorar el orden aborda un fallo. Cambiar qué cuenta como un pasaje buscable aborda otro.

La alternativa que probó Corvoysier, funes, indexa las sesiones de forma local y devuelve pasajes junto con su origen. Puede incluir turnos vecinos con cada coincidencia. Si el resultado de una herramienta emplea un vocabulario distinto al de la instrucción que lo originó, recuperar parte de ese intercambio compartido puede restablecer la conexión. En las comparaciones publicadas, incluir turnos cercanos sumó entre 15 y 30 puntos porcentuales en registros de programación y, como máximo, un punto en conversaciones ordinarias. Esa diferencia ofrece un argumento más sólido a favor de mantener unido el intercambio que la posición general de la herramienta en una clasificación.

## El precio de devolver más texto

Un resultado puede contener varios mensajes, lo que crea un segundo problema de medición. Si el único objetivo fuera incluir la respuesta en algún lugar, una herramienta podría devolver una sesión entera. Una puntuación perfecta de recuperación dejaría al siguiente agente con la tarea original de encontrar la frase útil. También consumiría el espacio que el agente necesita para leer los archivos actuales, seguir nuevas instrucciones y explicar su decisión.

Por ello, el evaluador informa del tamaño de la respuesta junto con el número de preguntas respondidas. En una ejecución pública, funes encontró la evidencia entre ocho resultados en 87 de cien preguntas, pero solo 38 búsquedas la situaron en primer lugar. La respuesta mediana contenía 15 656 caracteres. Para un desarrollador que decide cuánto historial entregar a un agente, esas tres cifras describen experiencias distintas. Encontrar la evidencia en algún punto de un paquete voluminoso resulta útil. Colocar primero el pasaje decisivo ahorra al lector otra búsqueda.

Corvoysier ajustó funes con estas preguntas. Sus puntuaciones de entre el 82 % y el 92 % en los bloques de programación son, por tanto, prueba de lo que el diseño puede recuperar en material conocido. Un equipo de ingeniería que considere usarlo en un repositorio privado aprendería algo distinto si apartara preguntas reales antes de ajustar la herramienta. Una compilación fallida, un diseño rechazado y una excepción que alguien aceptó hacer dejan huellas diferentes, incluso dentro del archivo de un mismo equipo.

De vuelta a la revisión de la pull request 108, un resultado de búsqueda que se limite a nombrar la función puede llevar al desarrollador a la zona correcta. La evidencia que en realidad necesita es más pequeña y más precisa: la prueba había proporcionado un resultado terminado a una llamada que debía estar en curso. Esa frase indica a la siguiente persona qué cambiar. Su distancia respecto al nombre de la función es algo que una prueba de memoria ya puede medir.

## Referencias

- Corvoysier, D. (2026). *Can Your Agent’s Memory Find the Answer?* https://huggingface.co/blog/recall-eval
- Corvoysier, D. (2026). *Funes recall evaluation results*. https://huggingface.co/datasets/dacorvo/funes-recall-eval
- Hugging Face (2026). *Funes*. https://github.com/huggingface/funes
- Hugging Face (2026). *Recall-eval*. https://huggingface.co/datasets/huggingface/recall-eval
