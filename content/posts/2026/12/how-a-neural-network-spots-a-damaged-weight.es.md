+++
title = "Cómo una red neuronal detecta un peso dañado"
slug = "como-una-red-neuronal-detecta-un-peso-danado"
description = "Astrónomos de Berkeley entrenaron redes pequeñas para reconstruir números dañados a partir de sus vecinos. En fallos simulados, casi duplicaron el intervalo antes de tener que refrescar la memoria."
tags = ["research", "hardware"]
date = 2026-12-26T04:04:05+01:00
draft = false
+++

Una partícula atraviesa un chip de memoria. Un bit almacenado cambia y, la próxima vez que una red neuronal lee esa dirección, obtiene un número distinto. El programa puede terminar el cálculo y devolver una predicción de aspecto completamente normal. En una nave espacial que toma una nueva medición, nadie ha proporcionado la respuesta correcta con la que contrastarla.

Esa secuencia es el fallo que Peter Ma y Joshua Bloom, del departamento de astronomía de Berkeley, describen en su relato de diciembre sobre el entrenamiento de redes para su uso en el espacio. Los ingenieros llevan mucho tiempo protegiendo la memoria contra la radiación. Los dos astrónomos se preguntaron qué indicios podrían quedar dentro del propio modelo dañado. ¿Podrían los demás números de una fila de pesos indicar a un procesador de qué valor desconfiar y ayudarle después a calcular un sustituto útil?

La pregunta ha cobrado mayor urgencia a medida que las empresas diseñan equipos informáticos para órbita. Ma y Bloom señalan el anuncio de NVIDIA sobre una plataforma de computación espacial con SpaceX. Su propio artículo de octubre puso a prueba sistemas mucho más pequeños. Su resultado más revelador es un intervalo de tiempo. Bajo los fallos simulados por los autores, ¿cuánto tiempo podía una red cuantizada seguir generando predicciones dentro de un margen de error especificado antes de que su memoria necesitara atención?

## Un patrón aprendido antes del lanzamiento

Un controlador de memoria y una red entrenada saben cosas distintas sobre los mismos números. Un controlador dotado de un código habitual de corrección de errores puede corregir un bit alterado en una palabra protegida y detectar dos. Pero una partícula puede perturbar un grupo de celdas. Apilar pastillas de memoria una sobre otra, como ocurre en la memoria de gran ancho de banda, ofrece a una partícula una trayectoria a través de más de una capa. El hardware comercial de los satélites pequeños puede carecer por completo de corrección de errores.

El método de Berkeley empieza antes, mientras todavía se aprenden los números. El entrenamiento recompensa a la red por realizar su tarea y penaliza los pesos y las activaciones intermedias que se alejan demasiado de un subespacio matemático elegido. Esto dota a las entradas vecinas de un vector de relaciones que seguirán disponibles tras el despliegue. El procesador puede reproducir la base que define el subespacio sin almacenar otra copia intacta de la red.

Una analogía sencilla es una columna de lecturas que normalmente sigue una curva suave. Si una lectura da un salto mientras el resto sigue describiendo la curva, las lecturas circundantes contienen información sobre el valor perdido. Los investigadores imponen una relación durante el entrenamiento precisamente para que el procesador tenga alguna base sobre la que hacer esa inferencia. Una red entrenada libremente podría utilizar una coordenada inusual por un motivo perfectamente válido; modificarla solo porque parece extraña introduciría un nuevo error.

## Por qué la reparación requiere dos pasadas

En la primera pasada, el procesador proyecta el vector en el subespacio esperado y compara la reconstrucción con lo que ha leído. Una discrepancia grande concentrada en unas pocas entradas es motivo para una inspección más detallada. Una distribución habitual de pequeñas diferencias es motivo para dejar la fila tal como está. La comparación puede realizarse mientras se efectúa una predicción y no requiere observar posteriormente cuál debería haber sido la respuesta.

Resultaría tentador utilizar esa primera reconstrucción como la fila reparada. Sin embargo, la reconstrucción se calculó a partir de todo lo que había en la fila, incluida la entrada dañada. La proyección mezcla las coordenadas. Así, un único número erróneo puede trasladar parte de su error a varios números correctos. La primera pasada ha cumplido la útil tarea de identificar un sospechoso sin proporcionar todavía un sustituto fiable.

En la segunda pasada, las entradas marcadas aportan menos o nada a la estimación. Las coordenadas supervivientes suministran la información para la reconstrucción y el procesador sustituye únicamente los valores sospechosos. La diferencia importa aunque ambas operaciones se describan como una proyección sobre el mismo subespacio. En un caso, una lectura errónea ayuda a decidir su propio reemplazo; en el otro, la estimación procede de los datos que sobrevivieron al fallo.

## Qué significa el doble de tiempo

Ma y Bloom evaluaron seis pruebas comparativas (*benchmarks*) de regresión. Su tolerancia se expresó como el aumento de la raíz del error cuadrático medio, una medida de cuánto se desvían las predicciones numéricas de sus objetivos. Con un aumento permitido del 5 %, el intervalo mediano entre refrescos de memoria creció hasta 2,04 veces el intervalo sin protección. La cifra correspondiente para el código convencional que probaron fue de 1,62. Cuando la tolerancia se amplió al 50 %, ambas cifras fueron de 1,96 y 1,07. Estas proporciones describen una simulación en condiciones determinadas; no pueden indicar a un operador cuántas horas puede funcionar un satélite concreto.

Una comparación aparte mantuvo fijo el punto de control (*checkpoint*) entrenado y activó y desactivó la reparación. Eso separa dos posibles explicaciones para las mejores predicciones: la red podría simplemente haber aprendido a tolerar los fallos, o el propio acto de reconstruir los valores podría aportar algo adicional. Activar la reparación redujo la medida integrada de exceso de error de los autores en aproximadamente otro 23 %. Importa qué número se cite aquí: ese porcentaje describe el exceso de error acumulado, mientras que la proporción principal mide el tiempo transcurrido hasta alcanzar un umbral elegido.

Un ingeniero de vuelo seguiría teniendo que decidir con qué frecuencia refrescar la memoria y si conviene volver a escribir un valor reconstruido después de usarlo. Las pruebas no zanjan ninguna de las dos cuestiones y dejan abierta la duda de cómo escala el método a redes más grandes. Lo que cambió en el experimento de Berkeley fue el instante inmediatamente posterior a la lectura de memoria: antes de que un número dañado pasara a formar parte de la siguiente predicción, el resto de su fila tuvo voz.

## Referencias

- Ma, P., & Bloom, J. S. (2026). *Hardening Neural Networks for Space*. https://bair.berkeley.edu/blog/2026/12/22/hardening-intelligence/
- Ma, P. X., & Bloom, J. S. (2026). *A Radiation-Hardened, Fault-Aware Quantized Neural Network That Self-Heals*. https://arxiv.org/abs/2610.27621
- NVIDIA (2026). *NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX*. https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex
