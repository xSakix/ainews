+++
title = "Por qué siete GPU esperaron a la octava"
slug = "por-que-siete-gpu-esperaron-a-la-octava"
description = "Los ingenieros que ejecutaban vLLM en hardware de AMD estuvieron a punto de reescribir el código que intercambia datos entre GPU. Contar los bytes los llevó a buscar el retraso en otro sitio."
tags = ["hardware", "tools"]
date = 2026-12-22T04:09:17+01:00
draft = false
+++

En las primeras trazas de un servidor con ocho GPU, los ingenieros tenían motivos de sobra para rodear el mismo bloque en la pantalla. La operación que combinaba los resultados de los ocho dispositivos ocupaba aproximadamente la mitad de un paso dedicado a procesar texto entrante. Uno de los participantes pasaba en esa operación cerca del doble de tiempo que otro. El equipo estuvo a punto de reescribirla cuando alguien hizo el experimento más barato. Calcularon cuántos datos tenía que mover en realidad el hardware.

La operación, llamada *all-reduce*, es un punto de encuentro en un cálculo distribuido. Cada dispositivo ha calculado una parte de un resultado y todos necesitan el valor combinado antes de poder continuar. Un perfilador puede registrar cuándo entra y sale cada dispositivo de esa parte del programa. Por tanto, puede decir la verdad sobre el tiempo transcurrido incluso cuando la explicación más obvia de ese tiempo es errónea. El primer dispositivo que termina su propio trabajo podría pasar más tiempo en la operación precisamente porque fue rápido.

## ¿Qué podían transportar los enlaces?

Para un lote de 4096 tokens de entrada, el equipo estimó unos 39 megabytes de tráfico para un intercambio en dos pasadas. Eso daba un margen generoso a la hipótesis de la comunicación. La estimación utilizaba una representación más amplia que la cuantizada que aparecía en la traza. En una prueba limpia en el mismo sistema, el intercambio mantuvo entre 150 y 240 gigabytes por segundo. Si se toma la cifra más baja y se dividen 39 megabytes entre ella, el tiempo dedicado a mover los bytes ronda un cuarto de milisegundo.

Lo que los ingenieros tenían que explicar era una diferencia de 7,81 milisegundos en los tiempos de llegada. Iniciar una operación colectiva también lleva tiempo, y una estimación obtenida en una ejecución limpia no puede precisar al microsegundo la duración de una ejecución con carga. Sin embargo, la discrepancia era unas treinta veces mayor incluso con la velocidad de transferencia más baja. Reescribir el código de transferencia podría recortar una fracción de la cifra menor, pero no ofrecía ninguna explicación para la mayor. La siguiente medición tenía que incluir qué ocurría antes de que los dispositivos llegaran al intercambio.

El equipo lanzó el mismo comando de servicio dos veces. El tiempo de cómputo de las GPU por iteración coincidió dentro de un margen del 0,7 %. Aun así, el servidor atendió 53,3 peticiones por segundo en una ejecución y solo 42,9 en la otra. En la ejecución más lenta, los ocho dispositivos quedaban a veces inactivos entre 130 y 160 milisegundos. Un enlace lento entre dos GPU ocupadas habría sido un tipo de problema de ingeniería. Ocho GPU inactivas mientras la CPU se encargaba de asignarles las siguientes tareas exigían una prueba distinta.

## Cuando la CPU tiene que lanzar cada paso

Algunas formas de entrada seguían una secuencia de operaciones ya capturada en un grafo HIP. Eso permite al entorno de ejecución enviar la secuencia en bloque. Otras formas quedaban fuera del grafo. Para esas, la CPU tenía que enviar una serie más larga de operaciones individuales. El trabajo que competía por recursos en el equipo anfitrión podía interrumpir esa serie. El retraso afloraba entonces bajo el nombre de la siguiente operación que exigía la presencia de todos los participantes.

En un equipo anfitrión libre de esa carga de trabajo competidora, la mayor brecha de este tipo fue de 2,7 milisegundos. Los ingenieros también cambiaron los *kernels* de GPU utilizados para algunas operaciones. La diferencia de llegada en la iteración de ejemplo cayó de 7,81 milisegundos a 0,017. Ampliar la captura del grafo redujo aún más la variación restante, aunque apenas cambió el tiempo acumulado en el participante más lento en esa medición. Cada comparación respondía a una pregunta distinta. Sumar los ahorros contaría parte del mismo tiempo dos veces.

Solo entonces tuvieron los ingenieros una traza lo bastante estable como para ver en qué empleaba el tiempo la propia GPU. El trabajo costoso consistía en multiplicar matrices para los expertos de gpt-oss-120b. Procesar una entrada larga agrupa muchos tokens a la vez. Generar el siguiente token puede dejar menos filas de trabajo disponibles simultáneamente. Una disposición que resulta rentable en una multiplicación grande puede imponer suficiente relleno en una más pequeña como para volverla más lenta.

## El precio de usar ocho dispositivos

Los cambios de implementación son visibles en dos lugares. La biblioteca AITER de AMD incorporó configuraciones ajustadas para las operaciones con matrices. En vLLM, la elección de la disposición para los valores de escala depende ahora de entre cuántos dispositivos se divida el modelo. En 23 de las 28 configuraciones probadas con cuatro u ocho dispositivos ganó la disposición más sencilla con paso fijo (*strided*). La disposición más elaborada seguía teniendo utilidad cuando el cálculo se dividía de forma menos fina. Mantener la decisión en un único lugar también garantizó que el cargador de pesos y el código que consume esos pesos coincidieran.

Una referencia publicada cubría 32 configuraciones para este modelo y este hardware. Frente a esas ejecuciones equivalentes, el conjunto completo de cambios aumentó el rendimiento en una media geométrica del 63 % en una carga de trabajo con longitudes iguales de entrada y salida, y en un 48 % con una entrada mucho más larga. La comparación muestra qué ocurrió con las peticiones a lo largo de todo el sistema. No puede asignar una parte de la mejora a un cambio concreto, y mucho menos prometerla para un modelo distinto.

Una última comparación resultaba especialmente relevante para quien tuviera que pagar la máquina. Con 256 peticiones simultáneas y la entrada más larga, una instancia de ocho GPU gestionó 1,28 veces más tráfico que una instancia de cuatro GPU. Para lograrlo necesitó el doble de GPU. Al dividir por el número de tarjetas instaladas, cada GPU de la instancia más grande ofreció el 64 % del rendimiento de una de la instancia más pequeña. Las ocho tarjetas que en la primera traza parecían atascadas juntas también podían atender a los clientes como dos grupos de cuatro.

## Referencias

- AMD Team (2026). *When the Trace Blamed All-Reduce*. https://vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce
- ROCm contributors (2026). *Tuned configuration and dispatch for MoE matrix multiplication*. https://github.com/ROCm/aiter/pull/3428
- vLLM contributors (2026). *Hybrid CDNA4 swizzle gate for A8W4 MoE*. https://github.com/vllm-project/vllm/pull/44804
