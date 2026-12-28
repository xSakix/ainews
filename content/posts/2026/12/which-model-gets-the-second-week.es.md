+++
title = "¿Qué modelo se gana la segunda semana?"
slug = "que-modelo-se-gana-la-segunda-semana"
description = "Jeremy Cai siguió qué modelos nuevos conservaron su trabajo de programación tras el lanzamiento. Sus registros también muestran qué ocurrió con los cambios terminados cuando su producción generada con IA se duplicó."
tags = ["tools", "models", "essays"]
date = 2026-12-28T04:06:13+01:00
draft = false
+++

El 12 de noviembre, un modelo generó el 87 % de la producción de IA en los registros de Jeremy Cai. Un día después, su cuota era del 9 %. Opus 5.5 recuperaría algo de terreno en los días siguientes, pero nunca volvería a asumir la mayor parte de su trabajo. En un gráfico semanal, el relevo parece bastante gradual.

Cai disponía de suficientes registros de sus herramientas de programación para reconstruir ese relevo día a día. Podía ver qué modelo había generado cada fragmento del texto que registraban sus herramientas, y también consultar qué cambios llegaron a integrarse en sus proyectos. Ambos registros cuentan historias distintas sobre un desarrollador al que le gusta probar el último lanzamiento.

Partió de 18 modelos principales lanzados entre finales de abril y finales de noviembre. Casi cualquier fabricante podía contar con su atención: probó 17 de los 18 en un plazo de tres días. Un desarrollador que dedica a un recién llegado la mayor parte del trabajo de una jornada puede haber encontrado una herramienta mejor, pero también puede estar pasando el día descubriendo qué es capaz de hacer. A partir de las primeras sesiones, incluso quien hace el trabajo puede tener dificultades para distinguir entre ambas explicaciones.

## Volver

La diferencia se hizo visible en la segunda semana. Cuatro modelos realizaron al menos la mitad del trabajo de Cai durante su segunda semana, medido según su cuota de tokens de salida. Los cuatro seguían superando la mitad en la cuarta semana, mientras que ninguno de los demás lo logró. Un umbral más bajo apenas amplió ese grupo: solo cinco modelos seguían haciendo al menos una quinta parte de su trabajo en su cuarta semana.

Para Cai, existía una diferencia sencilla entre ambas decisiones. Probar algo nuevo era casi automático; volver significaba elegirlo de nuevo frente a una herramienta que ya funcionaba. En el conjunto de los 18 modelos, la correlación entre las cuotas de la primera y la cuarta semana fue de 0,45. Usar la segunda semana en su lugar la elevó a 0,90. Cai encontró el patrón tras examinar los datos. Una muestra pequeña de un único usuario entusiasta no ofrece ninguna garantía de que vaya a predecir su próxima elección, y mucho menos la de otro desarrollador.

Algunos cambios de preferencia desaparecen por completo si la unidad de análisis es el proveedor. Neon realizó el 18 % de su trabajo en su segunda semana y el 42 % en la cuarta. Para ello tuvo que desplazar a Hydrogen, que había aparecido seis días antes. Ambos procedían de Google. Para un desarrollador, aquello fue un cambio de herramienta; para quien cuenta clientes por empresa, la misma persona seguía volviendo.

Un estudio mucho mayor ilustra la diferencia entre volver alguna vez y confiar a un modelo la mayor parte del trabajo. Malika Aubakirova y sus colegas analizaron más de 100 billones de tokens de uso a través de OpenRouter. Algunos grupos iniciales de usuarios de Gemini 2.5 Pro y Claude 4 Sonnet resultaron inusualmente fieles: aproximadamente cuatro de cada diez seguían utilizando esos modelos cinco meses después. Una persona que regresaba una sola vez podía contar para la retención aunque enviara casi todas sus tareas a otro lado. La métrica de Cai registraría la pérdida de ese trabajo.

## Qué cambió con el modelo

En ocho de las diez semanas en las que cambió el modelo principal de Cai, también cambió su aplicación principal de programación. Utilizó Hydrogen y Neon casi por completo a través de Antigravity, mientras que la mayor parte de su producción con Opus 5.5 llegó mediante Claude Code. La aplicación determina qué agentes, ajustes predeterminados y límites encuentra el desarrollador. Los registros muestran qué combinación eligió, pero no pueden indicar qué parte de su preferencia correspondía al modelo subyacente.

La encuesta para desarrolladores de Stack Overflow de 2026 ofrece un motivo para tomarse en serio esa distinción. Los asistentes y agentes de programación fueron el uso más citado de la IA, por delante de los *chatbots* de propósito general. Para un desarrollador que pasa horas en una aplicación de programación, cambiar afecta al entorno en el que se asigna y se revisa cada tarea. Cai describe ese coste como tener que aprender de nuevo dónde tiende un modelo a tomar atajos y cuánta explicación necesita una tarea.

Una comparación le permitió seguir un cambio más allá del momento en que el modelo terminaba de escribir. Contó las cinco semanas anteriores a su paso a Gemini 4 y las cinco posteriores. El número de tokens de salida aumentó un 102 %. El recuento de *commits* cayó un 12 %. El número de *pull requests* (solicitudes de incorporación de cambios) que integró pasó de 567 a 569.

Esos totales no demuestran que los modelos fueran igual de productivos. Dos cambios integrados pueden representar cantidades de trabajo muy distintas: en una semana Cai integró 413 solicitudes y en otra integró dos. El propio trabajo puede haberse vuelto más difícil, y las herramientas pueden contar los tokens de manera diferente. Lo que le sorprendió fue haber percibido el aumento de actividad sin notar lo poco que se había movido el recuento de cambios aceptados.

Sus primeros registros también presentan lagunas. Mayo y junio juntos aportaron menos actividad registrada que su día más intenso de noviembre. Faltan algunas sesiones anteriores de Claude Code y en la nube. Excluir a GPT-5.5, cuya cuota podría estar sobrestimada por ese motivo, debilita ligeramente la correlación. Aun así, la segunda semana sigue reflejando la cuarta mucho más de cerca que la primera.

Al final de su recuento, Cai tenía entre manos otro nuevo modelo prometedor. Opus 5.6 ya había generado el 70 % de su producción en sus cinco primeros días. Unas semanas antes, DeepSeek V4.1 Flash había generado el 61 % en su primera semana, y en la tercera semana había dejado de usarlo. Los registros de Opus aún no habían llegado a la parte de la historia que distinguía ambos casos.

## Referencias

- Aubakirova, M., Atallah, A., Clark, C., Summerville, J., & Midha, A. (2026). *State of AI: An Empirical 100 Trillion Token Study with OpenRouter*. https://arxiv.org/abs/2601.10088
- Cai, J. (2026). *New Model Decay*. https://jeremycai.com/writing/new-model-decay
- Stack Overflow (2026). *Developer Survey: AI*. https://survey.stackoverflow.co/2026/ai
