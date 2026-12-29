+++
title = "El mismo problema causal se convirtió en relato y los modelos fallaron"
slug = "problema-causal-se-convirtio-en-relato-y-modelos-fallaron"
description = "Tres modelos resolvieron reglas contrafactuales explícitas con una precisión del 97,38 %, pero cayeron al 32,46 % cuando los mismos mecanismos y pruebas se convirtieron en relatos. La brecha se mantuvo tras un control de longitud y una revisión humana."
tags = ["research", "models"]
date = 2026-12-07T04:07:33+01:00
draft = false
+++

Un revisor en Guangzhou recorre en pantalla un relato sobre un simulador de mareas. Un estruendo ha resonado en una sala de exposiciones; una embarcación se mece en su amarre; cuatro tiras de registro muestran rojo, verde, verde, verde. En el margen, el revisor dispone de tres etiquetas para elegir: sí, no o desconocido.

*Las escenas que abren y cierran este artículo son ilustraciones; las personas que aparecen en ellas son inventadas.*

Las reglas que conectan los cables, los sensores y las luces de calibración del simulador están todas en el registro del incidente. No falta nada. Sin embargo, el revisor debe extraer esas reglas de los hechos de un relato, mantener separadas las condiciones observadas del cambio hipotético y decidir si todos los estados compatibles con las pruebas conducen al mismo resultado.

Esa es la prueba en la que se basa CausalNarrative, un *preprint* (prepublicación) de Bowen Deng, Jingyu Yang y Daifeng Li, de la Universidad Sun Yat-sen. Tres modelos de lenguaje obtuvieron una precisión media del 97,38 % cuando los problemas causales se redactaron como reglas explícitas. Su precisión cayó al 32,46 % cuando los mismos problemas se expresaron como relatos naturales, cerca del 33,33 % esperado al responder al azar.

## La respuesta surge de todos los mundos compatibles

El razonamiento contrafactual plantea qué habría ocurrido ante una intervención que no tuvo lugar. El problema difiere de predecir el resultado más probable. Una conclusión solo es definitiva cuando las pruebas y el mecanismo causal descartan cualquier alternativa que produciría una respuesta distinta.

Los investigadores construyeron su prueba comparativa (*benchmark*) a partir de modelos causales estructurales finitos. Cada modelo contenía diez condiciones binarias ocultas, un modo de funcionamiento, estados intermedios y un resultado objetivo. Reglas lógicas basadas en AND, OR, XOR y NOT los conectaban. Como diez condiciones binarias generan solo 1024 estados ocultos posibles, los autores pudieron enumerar cada estado en lugar de pedir a otro modelo que proporcionara la respuesta.

En cada problema, el sistema identifica primero todos los estados ocultos que coinciden con el modo de funcionamiento observado, el resultado y los registros de diagnóstico. Después modifica únicamente el modo de funcionamiento y vuelve a calcular las consecuencias. La respuesta correcta es «sí» si todos los estados compatibles producen el resultado objetivo, «no» si ninguno lo produce y «desconocido» si el conjunto contiene ambos casos.

«Desconocido» tiene, por tanto, un significado preciso. No significa que el modelo que responde sienta incertidumbre. Significa que las pruebas dejan al menos dos mundos compatibles con resultados contrafactuales distintos. En algunos problemas del benchmark, no más del 6,25 % de los estados compatibles respaldan el resultado minoritario. Un modelo que elige la mayoría verosímil en lugar de comprobar si existe el contraejemplo poco frecuente ofrece una respuesta definitiva donde la lógica no permite ninguna.

Pruebas comparativas anteriores ya habían establecido exámenes formales de razonamiento causal. CLadder generó preguntas en los niveles de asociación, intervención y contrafactual, y utilizó un motor de razonamiento para obtener las etiquetas. CounterBench se centró en preguntas contrafactuales e informó de que un método de búsqueda guiada podía elevar el rendimiento de varios modelos por encima del *prompting* habitual. CausalNarrative acota aún más la cuestión: ¿qué ocurre cuando la estructura formal permanece intacta, pero el lector debe extraerla de un relato?

## Mil problemas se convirtieron en cuatro mil textos

Los autores crearon 1000 problemas de origen con un conjunto casi equilibrado de etiquetas de «sí», «no» y «desconocido». El núcleo contiene tríos que comparten el mecanismo causal y el resultado observado, pero varían las pruebas de diagnóstico lo suficiente como para producir cada una de las tres respuestas. Otras variantes eliminan un registro necesario, duplican un registro o suprimen el resultado factual. Esos cambios ponen a prueba si un modelo advierte cuándo las pruebas resultan insuficientes y si ignora la información redundante.

Cada problema de origen dio lugar a un texto con reglas explícitas y tres relatos, lo que suma 4000 textos principales de evaluación. Kimi, DeepSeek y GLM generaron cada uno una historia de aproximadamente 900 palabras a partir del mismo mecanismo, las mismas observaciones y los mismos registros de diagnóstico. La pregunta y la respuesta de referencia permanecieron vinculadas al problema formal de origen.

La generación en lenguaje natural conlleva un riesgo: un relato puede alterar las pruebas de forma accidental. Por ello, dos anotadores revisaron 600 relatos y un tercero resolvió los desacuerdos. Determinaron que 553, es decir, el 92,17 %, conservaban la respuesta original. El acuerdo entre los dos primeros revisores fue del 93,17 %, aunque su índice kappa de Cohen de 0,570 mostró que los casos restantes no eran triviales de clasificar.

El artículo no afirma que todos los relatos generados fueran equivalentes a su texto de reglas. Treinta y cinco relatos revisados resultaron inválidos y 12, inciertos. En su lugar, presenta los resultados tanto para el conjunto completo como para el subconjunto confirmado por revisores humanos. En esos 553 relatos válidos, la precisión media siguió siendo de solo el 33,56 %.

## La longitud no explicó el desplome

Kimi K3, DeepSeek V4.1 Flash y GLM-5.3 actuaron como evaluadores. Cada combinación de evaluador y generador de relatos se ejecutó tres veces con un nivel de razonamiento alto. El experimento principal produjo 36 000 evaluaciones. Un experimento de control añadió otras 9000.

Las reglas explícitas tenían una media de unas 674 palabras, frente a unas 1095 en los relatos. Un modelo podría simplemente perder datos relevantes dentro de una entrada más extensa. Trabajos previos respaldan esa preocupación. *Lost in the Middle* halló que los modelos suelen aprovechar peor la información cuando queda situada entre el principio y el final de un contexto largo. Más tarde, LongPiBench separó la posición absoluta de la distancia entre varios datos relevantes y comprobó que la separación seguía siendo un problema incluso cuando los modelos gestionaban mejor la posición absoluta.

CausalNarrative abordó la longitud de forma directa. Los autores ampliaron cada texto de reglas de manera determinista hasta una media de unas 1089 palabras, casi la misma que la de los relatos, sin ocultar su estructura. La precisión en estas reglas extendidas se mantuvo en el 97,01 %. La brecha entre las reglas largas y los relatos fue de 64,56 puntos porcentuales.

El resultado aísla el papel de la representación mejor de lo que lo haría una comparación entre conjuntos de datos sin relación entre sí. El mecanismo, las pruebas, la consulta y la etiqueta correcta se mantienen constantes. El relato añade una tarea aparte antes de que comience la inferencia causal: localizar las premisas, conectar afirmaciones repartidas en distintas frases y distinguir un hecho observado antes de la intervención de una condición que permanece fija después.

## El benchmark no puede determinar dónde falló cada modelo

Los autores proponen varias vías de fallo. Un modelo puede pasar por alto un registro de diagnóstico, lo que amplía el conjunto de estados compatibles y puede convertir una respuesta definitiva en «desconocido». Puede tratar una condición oculta verosímil como un hecho observado, excluir el contraejemplo poco frecuente y responder «sí» o «no» sin justificación. También puede arrastrar un resultado factual tras el cambio hipotético de modo en lugar de recalcular los estados posteriores.

Las puntuaciones agregadas no distinguen entre esos errores. Para ello hace falta analizar las predicciones dentro de los tríos y entre las distintas variantes de pruebas. El estudio utiliza además un único esqueleto de dependencias, mecanismos booleanos y relatos sobre el funcionamiento de equipos. Evalúa tres familias de modelos cuyos nombres y versiones corresponden a finales de 2026, pero no pone a prueba todos los sistemas de frontera ni otro idioma.

La revisión humana marca otro límite. Se muestrearon 600 de los 3000 relatos y se confirmó la conservación de la respuesta en más de nueve de cada diez. Siguen existiendo relatos inválidos, y un índice kappa moderado indica que decidir si la prosa conserva una respuesta formal puede requerir criterio propio. El resultado casi aleatorio en el subconjunto confirmado impide atribuir toda la brecha a esos relatos defectuosos, pero tampoco convierte el benchmark en una conversación humana natural.

La advertencia de mayor alcance atañe al significado de una puntuación en un benchmark. Un modelo puede ejecutar una operación contrafactual cuando las premisas llegan en forma de lista y fallar cuando esas premisas están repartidas entre acontecimientos. Una alta precisión con mecanismos explícitos mide la segunda mitad de la tarea. Muchos usos reales empiezan por la primera: transformar informes, testimonios, registros o historiales en la estructura de la que depende el razonamiento.

El revisor marca el relato como válido y pasa a la fila siguiente. En el archivo contiguo, el mismo mecanismo ocupa una breve lista de reglas que tres modelos resuelven casi siempre. En esta página sigue recorriendo una sala de exposiciones, disperso entre el estruendo, la embarcación y cuatro tiras de colores.

## Referencias

- Chen, Y., Singh, V. K., Ma, J., et al. (2026). *CounterBench: Evaluating and Improving Counterfactual Reasoning in Large Language Models*. https://arxiv.org/abs/2502.11008
- Deng, B., Yang, J., & Li, D. (2026). *CausalNarrative: Benchmarking Counterfactual Reasoning in Large Language Models with Corresponding Rules and Narratives*. https://arxiv.org/abs/2612.07472
- Jin, Z., Chen, Y., Leeb, F., et al. (2023). *CLadder: Assessing Causal Reasoning in Language Models*. https://arxiv.org/abs/2312.04350
- Liu, N. F., Lin, K., Hewitt, J., et al. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. https://doi.org/10.1162/tacl_a_00638
- Tian, R., Li, Y., Fu, Y., et al. (2025). *Distance between Relevant Information Pieces Causes Bias in Long-Context LLMs*. https://aclanthology.org/2025.findings-acl.28/
