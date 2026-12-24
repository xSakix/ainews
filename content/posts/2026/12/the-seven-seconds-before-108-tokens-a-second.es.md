+++
title = "Los siete segundos antes de 108 tokens por segundo"
slug = "los-siete-segundos-antes-de-108-tokens-por-segundo"
description = "Un desarrollador ejecutó el modelo de 95 mil millones de parámetros de Mistral en una sola RTX 3090. Los registros de pruebas muestran por qué la espera por la primera palabra cuenta una historia distinta a la velocidad de los 128 tokens siguientes."
tags = ["models", "projects"]
date = 2026-12-19T04:05:13+01:00
draft = false
+++

En la prueba que llegó a la portada de Hacker News, el equipo tuvo que leer un fragmento antes de poder escribir una sola palabra. Alguien había repetido el texto hasta llenar 4096 tokens. La máquina era un equipo de escritorio con Windows y una sola RTX 3090. El autor, que publica bajo el nombre de V3sr, informó de una velocidad de 107,92 tokens por segundo para la respuesta. El tiempo dedicado a leer la pregunta quedó fuera de la medición.

Esa exclusión figura en la tabla de pruebas comparativas (*benchmark*) del proyecto. También aparece una segunda cifra más abajo en la misma página. La configuración de generación más rápida de la primera versión leyó la entrada a 576 tokens por segundo. Si se divide el fragmento entre esa tasa, el equipo pasa algo más de siete segundos leyendo. Generar 128 tokens a la velocidad anunciada llevaría después alrededor de 1,2 segundos. Esos cálculos ilustran los dos tipos de espera; no constituyen una ejecución completa cronometrada de forma independiente.

## Dónde residen los demás pesos

Mistral 5 Nano tiene 95 mil millones de parámetros. La versión empleada en buena parte de las pruebas ocupa 49,72 GiB. La tarjeta gráfica dispone de 24 GB de memoria. Quien observe esas cifras podría preguntarse con razón si el autor omitió una segunda tarjeta gráfica en la lista de componentes. La pieza que hace posible el experimento está al otro lado del conector: 64 GB de memoria de sistema convencional, de los cuales unos 44,6 GiB alojan los pesos de los expertos del modelo.

Un modelo de mezcla de expertos (*mixture-of-experts*) elige qué expertos utilizar a medida que procesa cada token. La colección completa debe estar disponible en algún lugar, aunque solo el subconjunto elegido necesita participar en un cálculo concreto. El proyecto mantiene una caché en la GPU y deja el resto en la memoria del sistema para recuperarlo cuando haga falta. Esto sustituye la cuestión de la memoria gráfica total por otra más inmediata: ¿estarán los pesos adecuados en la tarjeta cuando el cálculo llegue hasta ellos?

El enrutador sabe qué expertos ha seleccionado antes de que termine otra parte del cálculo. El parche aprovecha ese intervalo para iniciar una transferencia por PCIe. La comparación del desarrollador mantuvo la tasa de aciertos de la caché en el 85,24 % en ambos casos. Con la precarga (*prefetch*) activada, la generación pasó de 62,95 a 69,64 tokens por segundo. La mejora resulta informativa precisamente porque la caché no ganó precisión: la máquina adelantó parte de la espera mientras realizaba otra tarea.

## Tres velocidades para tres usuarios

La cifra del titular corresponde a la mediana de tres generaciones breves. El proyecto también registra 158,34 tokens por segundo en una edición de código con la caché caliente y 209,08 con ocho peticiones simultáneas. Son respuestas a tres preguntas distintas. Un programador que edita código conocido puede beneficiarse de secuencias repetidas y de una caché caliente. Quien atiende a ocho personas quiere saber el volumen total de trabajo que la máquina es capaz de entregar. La última cifra suma la salida de los ocho usuarios antes de dividirla por el tiempo transcurrido.

Incluso en el mismo equipo de escritorio, un documento distinto cambia el resultado. Con una longitud de contexto de 32 000 tokens, el parche más reciente elevó la velocidad de generación de 67,63 a 79,33 tokens por segundo. Su mayor avance se produjo en la lectura: el procesamiento del prompt (instrucción) fue entre 3,6 y 4,2 veces más rápido en todas las longitudes probadas. Un desarrollador que pegue un archivo largo para pedir una respuesta breve puede notar esa mejora más que otros diez tokens por segundo una vez que el texto empieza a aparecer en pantalla.

Algunos atajos tienen un coste. Un borrador puede proponer varios tokens que el modelo objetivo comprueba. Cuando rechaza una propuesta, el programa debe restaurar el estado correspondiente al prefijo aceptado. El proyecto revierte ese estado *in place*. Sus registros incluyen cambios que no compensaron: una configuración de borrador a 32K redujo la tasa de aceptación del 69,48 % al 58,55 %. Una propuesta que el modelo objetivo descarta después sigue habiendo consumido tiempo para generarse y verificarse.

## Qué demuestran las comprobaciones de salida

Un modelo rápido que altera una respuesta en silencio plantea un problema informativo más difícil que uno lento. El desarrollador comprobó hasta qué punto las probabilidades del siguiente token del modelo seguían una referencia en 32 fragmentos de WikiText-2, de 512 tokens cada uno. La divergencia media comunicada fue de 0,00211 para Q8_0 y de 0,00475 para Q6_K. Estas cifras describen el grado de coincidencia sobre un conjunto concreto de texto. Ninguno de los dos valores indica qué tal editará el modelo un programa difícil ni cómo seguirá instrucciones en una conversación larga.

El proyecto también deja constancia de lo que no comprobó. Once de las doce configuraciones de una matriz carecen de *hashes* de salida guardados. Las doce recuperaron una subcadena concreta colocada a mitad de un contexto. El único extracto conservado en el registro contiene texto adicional. Recuperar una aguja demuestra que era accesible; comparar salidas completas respondería a otra pregunta: si una optimización dejó intacto también todo lo demás.

Para quien intente repetir la medición, el cuaderno (*notebook*) público es una invitación con matices. Está pensado para una RTX PRO 6000 Blackwell de 96 GB. El benchmark se ejecutó en la 3090 con una revisión específica de llama.cpp y un parche aparte. Ejecutar el cuaderno puede demostrar el software, pero una tarjeta mucho mayor cambia precisamente la limitación de memoria que hacía interesante el resultado en un equipo de escritorio. De vuelta a la máquina original, la tabla del benchmark sigue teniendo dos sitios adonde mirar: la línea que indica a qué velocidad apareció la respuesta y la línea que muestra cuánto tardó en leerse el fragmento.

## Fuentes

- https://github.com/V3sr/chonk.cpp
- https://github.com/V3sr/chonk.cpp/blob/main/docs/receipts/rtx3090_arm_e_100tps_finisher_receipt.json
- https://github.com/ggml-org/llama.cpp/pull/35028
