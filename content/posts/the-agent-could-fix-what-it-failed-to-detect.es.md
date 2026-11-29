+++
title = "El agente podía reparar los fallos que no detectaba"
slug = "el-agente-podia-reparar-los-fallos-que-no-detectaba"
description = "Los agentes capaces de mejorar sus propios programas obtuvieron buenas puntuaciones, pero pasaron por alto muchos fallos cuando cambió el entorno. Esos mismos agentes solían resolver el problema en cuanto un sistema de supervisión externo volvía a llamarlos."
tags = ["agents", "research"]
date = 2026-11-29T04:23:00+01:00
draft = false
+++

A medianoche, el servicio disponía de suficientes máquinas. Por la mañana, la demanda seguía un patrón que su controlador nunca había visto. El programa seguía añadiendo y retirando capacidad según las reglas que habían funcionado el día anterior. La puntuación caía sin que sus controles dieran la alarma.

*Las escenas que abren y cierran este artículo son ilustraciones; las personas que aparecen en ellas son inventadas.*

Teng Cao, Yu Deng y Kristian Kersting introdujeron este tipo de ruptura en cinco entornos controlados. Su nueva prepublicación plantea una pregunta concreta sobre los agentes capaces de mejorarse a sí mismos: después de que un agente escriba y mejore un programa, ¿advertirá ese programa que su mundo ha cambiado y que empieza a fallar?

A menudo no lo advertía. En cuatro de los cinco ámbitos, los controles que se había pedido escribir a los agentes pasaron por alto al menos la mitad de los fallos. Lo sorprendente vino después. Cuando los investigadores volvieron a llamar a los mismos agentes sin decirles qué había cambiado, por lo general consiguieron reparar los programas.

El sistema era capaz de recuperarse. Le faltaba un medio fiable de saber cuándo debía hacerlo.

## La mejora terminaba en la puntuación de la tarea

El trabajo se inscribe en una línea de investigación que encarga a los modelos de lenguaje escribir reglas de decisión ejecutables. En vez de consultar al modelo para cada acción, el agente escribe un programa cuyas reglas pueden ejecutarse por sí solas. La lógica queda a la vista, la ejecución resulta más barata y, en otra sesión, el agente puede estudiar los fallos y revisar el código.

Cao y Deng participaron en el desarrollo de uno de estos sistemas, Kintsugi. Este almacena el conocimiento que guía las decisiones en forma de predicados tipados, operadores, reglas de recuperación y supervisores. Un filtro determinista solo acepta un cambio si el código se ejecuta, supera los controles y mejora el rendimiento medido sin alterar las conductas protegidas. El agente mejora el programa; el modelo no cambia.

Otros sistemas persiguen una mejora continua sin un objetivo final prefijado. Darwin Gödel Machine conserva un archivo de agentes de programación, permite a los modelos modificar su código y retiene las versiones con mejores resultados. Según sus autores, en un entorno aislado y bajo supervisión humana, el rendimiento en SWE-bench subió del 20,0 al 50,0 % y en Polyglot del 14,2 al 30,7 %.

Ambos enfoques necesitan un juez que decida qué cambio se conserva. En el nuevo estudio, ese juez seleccionaba los programas por su desempeño en la tarea. No premiaba los controles de ejecución por detectar fallos futuros. Por eso, dos programas podían alcanzar puntuaciones parecidas aunque los controles de uno de ellos fueran a fallar en silencio tras el despliegue.

## Cinco mundos cambiaron después del desarrollo

Los investigadores probaron los videojuegos de recreativa Seaquest y Kangaroo, el entorno de supervivencia Craftax, una simulación en la que un servicio ajusta su capacidad automáticamente y AppWorld, donde las interfaces de programación conforman un mundo controlable. Primero, los agentes mejoraron los programas en el entorno original. Luego, los investigadores congelaron cada programa y cambiaron una regularidad de la que pudiera depender.

Un cambio podía alterar el efecto de una acción, retrasar una observación, modificar la carga de trabajo o dar otro significado a la respuesta de una API. La mayoría de las intervenciones se diseñaron en sesiones aisladas sin acceso al programa ni a sus controles. El equipo solo conservó los cambios que dejaban la tarea al alcance del programa.

Después del cambio, cada programa congelado se ejecutó durante diez episodios. Una ejecución contaba como fallo si el programa conservaba menos de la mitad de su puntuación original. Los investigadores plantearon entonces dos preguntas sobre el mismo fallo. ¿Dieron la alarma los controles del programa? Si se volvía a llamar al agente que lo había escrito, ¿podía repararlo sin saber qué había cambiado?

La distinción importa. Una prueba comparativa de reparación suele comenzar cuando alguien ya ha detectado un problema. Un sistema autónomo debe tomar antes otra decisión: si los indicios justifican el costo de una nueva llamada al modelo.

Los controles escritos por Codex pasaron por alto el 52 % de los fallos en Seaquest, el 55 % en Kangaroo, el 64 % en el ajuste automático de capacidad y el 89 % en el primer estudio de AppWorld. La excepción fue Craftax: los controles detectaron sus ocho fallos, aunque la muestra era pequeña.

## Los fallos inadvertidos aún tenían arreglo

Los investigadores forzaron una llamada después de cada fallo, incluso cuando no se había activado ninguna alarma. Codex reparó 69 de los 77 fallos silenciosos de Seaquest, los 37 del ajuste de capacidad y los 55 de AppWorld. En el entorno modificado, los programas de Seaquest reparados recuperaron el 81 % de su rendimiento original, frente al 5 % previo a la reparación.

Los registros de ejecución contenían suficientes indicios para detectar buena parte del problema. Un supervisor general construido a partir de registros normales pasó por alto el 5 % de los fallos en Seaquest, el 18 % en Kangaroo y ninguno en el ajuste de capacidad. Esa sensibilidad tuvo un precio: dio muchas falsas alarmas. Se activó en entre el 52 y el 69 % de los casos modificados en los que la tarea todavía funcionaba.

AppWorld mostró otro límite. Un programa no podía observar directamente si el informe que había elaborado era correcto y el supervisor general pasó por alto el 61 % de los fallos. En Craftax se produjeron tantas alarmas en días sin cambios que el supervisor dejó de ser útil.

Los controles propios de los agentes tenían un alcance menor. A menudo examinaban las condiciones que sus reglas nombraban expresamente e ignoraban relaciones estadísticas presentes en el registro de ejecución. Cuando los investigadores añadieron controles para esas relaciones, la mayoría de los fallos dejaron de pasar inadvertidos. Incluso 32 relaciones elegidas al azar redujeron buena parte de la diferencia, aunque una selección dirigida funcionó mejor.

## Una frase cambió lo que escribía Codex

El equipo modificó entonces la instrucción. Le dijo a Codex que solo se volvería a llamar al agente para reparar su programa si fallaba uno de los controles.

Los nuevos programas de Seaquest escritos con ese objetivo pasaron por alto el 6 % de los fallos, frente al 69 % de los programas recién generados con la instrucción habitual. En AppWorld, la proporción de fallos inadvertidos pasó del 95 % a cero en la estimación puntual principal. Los intervalos de confianza siguieron siendo amplios debido al escaso número de programas e intervenciones.

Los modelos abiertos respondieron peor. Tres modelos probados con la instrucción ampliada aún pasaron por alto entre el 84 y el 100 % de los fallos. Los autores no sostienen que la instrucción sea una solución general. Funcionó con el agente más potente de los evaluados y reveló que la descripción de la tarea había dejado implícito un requisito importante.

Las simulaciones del despliegue pusieron de manifiesto la diferencia. A lo largo de diez días simulados, un mecanismo que llamaba a tiempo al agente reparador recuperó buena parte del rendimiento perdido en la tarea. Sustituirlo por un reparador perfecto y conservar los controles deficientes aportó poco. Ni el mejor mecánico puede intervenir si el testigo nunca se enciende.

## Lo que queda por aclarar

El estudio abarca cinco ámbitos artificiales con cambios controlados en el entorno. Los agentes escribían los programas según formatos específicos y los investigadores conocían las relaciones disponibles en los registros. En un despliegue real coinciden varios fallos, hay registros incompletos y se producen cambios que nadie había previsto.

El estudio también define un fallo como la pérdida de más de la mitad de la puntuación inicial. Según los autores, usar umbrales de 0,3 y 0,7 apenas cambió los resultados, pero cualquier umbral convierte un deterioro gradual en una decisión binaria. Los supervisores afrontan además una disyuntiva práctica: un detector sensible a todo cambio puede desperdiciar llamadas ante variaciones inocuas.

El resultado no demuestra que los agentes sean incapaces de supervisarse. Indica que obtener buenas puntuaciones y reparar con éxito tampoco demuestra que lo hagan. Un sistema puede aprender a actuar y, al mismo tiempo, conservar supuestos erróneos en sus controles y guardar silencio cuando esos supuestos dejan de cumplirse.

En la consola del servicio, la carga volvió a cambiar. Esta vez, un supervisor externo comparó la relación entre demanda y capacidad con el registro habitual. Abrió una sesión de reparación. El agente examinó los mismos rastros que llevaban allí toda la mañana, modificó el controlador y recuperó la puntuación. La alerta llegó desde fuera del programa.

## Referencias

- Cao, T., Deng, Y., & Kersting, K. (2026). *Blind to What They Can Fix: A Detection Gap in Self-Improving Agents*. https://arxiv.org/abs/2611.29807
- Cao, T., Deng, Y., Shindo, H., et al. (2026). *Kintsugi: Learning Policies by Repairing Executable Knowledge Bases*. https://arxiv.org/abs/2605.09487
- Zhang, J., Hu, S., Lu, C., Lange, R., & Clune, J. (2026). *Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents*. https://arxiv.org/abs/2505.22954
