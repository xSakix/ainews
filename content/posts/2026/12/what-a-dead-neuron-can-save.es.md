+++
title = "Lo que puede ahorrar una neurona muerta"
slug = "lo-que-puede-ahorrar-una-neurona-muerta"
description = "Aktor Lab contó las neuronas inactivas en un checkpoint de modelo de 240,53 GiB. Cuánto espacio puede recuperar un usuario depende de una pregunta incómoda: ¿debe cada experto tener la misma anchura?"
tags = ["hardware", "tools"]
date = 2026-12-23T04:07:18+01:00
draft = false
+++

La capa 16 destacó en la auditoría. En esa parte de la versión preliminar NemoChonk-Flash de Mistral, Aktor Lab midió que el 75,46 % de las neuronas de los expertos estaban exactamente inactivas. En el conjunto de las 36 capas que examinó, la cifra fue del 17,48 %. Quien deba decidir si el modelo cabrá en un equipo tiene ahora dos porcentajes muy distintos y sigue careciendo del dato que importa: cuántos bytes puede omitir el software en ese equipo.

Lasse y Niklas Lenz publicaron la auditoría junto con weight-xray, una herramienta en Python capaz de inspeccionar un modelo público sin guardar antes cientos de gigabytes en disco. Un *checkpoint* es el conjunto de pesos numéricos que carga un programa para ejecutar un modelo entrenado. Los más grandes se reparten en varios archivos. La cabecera indica al escáner dónde empieza un tensor, qué forma tiene y qué tipo de números contiene. Si el servidor acepta solicitudes de rangos de bytes, el escáner puede pedir solo esa parte del archivo.

## ¿Qué ceros cuentan?

Un solo cero en una columna no suele ahorrar nada. Basta pensar en una columna de pesos que lleva la salida de una neurona intermedia al cálculo siguiente. Si todas las entradas de la columna son cero, cualquier valor posible de esa neurona aporta lo mismo en las etapas posteriores: cero. Eliminar esa contribución puede preservar el cálculo. Si sobrevive una sola entrada, el mismo argumento deja de funcionar. Un archivo puede contener una gran cantidad de ceros repartidos por sus columnas sin ofrecer una sola columna completa que pueda eliminarse de este modo.

Incluso la palabra cero encierra una trampa. Algunos formatos distinguen el cero positivo del cero negativo en los bits almacenados. Ambos aportan cero al multiplicarse por una activación finita ordinaria. Un escáner que solo busque un patrón de bits todo a cero pasará por alto los negativos. En los formatos que admiten ambos signos, weight-xray tiene en cuenta esa codificación antes de decidir si una columna está vacía. También etiqueta las estimaciones obtenidas a partir de muestras. Una muestra puede hacer asequible una auditoría, pero no convierte en una observación la parte que nunca se leyó.

Los autores ofrecen un caso de control que concreta la distinción. Su auditoría de un checkpoint de DeepSeek contabilizó un 11,66 % de valores cero ordinarios de cuatro bits y cero neuronas muertas entre las 368 640 examinadas. En la versión preliminar más pequeña, NemoChonk-Nano, en cambio, la muestra rápida sugería alrededor de un 3,39 % de neuronas muertas. El recuento exhaustivo en 28 capas quedó en el 1,90 %. Un desarrollador que multiplicara el tamaño del archivo por el primer porcentaje ya partiría de una estimación errónea, incluso antes de considerar la estructura interna del archivo.

## El experto más ancho fija el tamaño

Basta imaginar dos expertos que parten de ocho columnas cada uno. Uno puede prescindir de cuatro columnas y el otro solo de una. Empaquetar cada uno por separado dejaría cuatro columnas en el primero y siete en el segundo, once en total. Un cargador que espere la misma anchura para ambos necesita espacio para siete columnas dos veces. Puede recuperar dos columnas de dieciséis, aunque el recuento de columnas eliminables de forma individual fuera de cinco. Esa aritmética explica por qué la cifra del informe del escáner puede ser correcta y, sin embargo, sobrestimar lo que una instalación existente puede ahorrar.

Las implementaciones reales también redondean las anchuras al alza hasta un múltiplo que sus *kernels* puedan manejar con eficiencia. Para la versión preliminar Flash, los autores calculan un ahorro de 35,10 GiB si cada experto puede reducirse de forma independiente y las anchuras no necesitan redondeo. Exigir múltiplos de 128 reduce la estimación a 34,27 GiB. Mantener esa alineación y exigir una anchura uniforme deja 17,63 GiB. Para quien utilice un motor de inferencia estándar, la última cifra es la que más se acerca a la opción disponible. Las tres son cálculos de disposición en memoria para el mismo checkpoint.

La alternativa consiste en guardar un registro de dónde empieza cada experto y cuál es su anchura. Weight-xray puede escribir ese registro junto con los pesos compactados. Leerlo requiere un motor que entienda esa disposición. Que el archivo ocupe menos en disco no hace por sí solo que una instalación estándar lo acepte. Su tamaño tampoco determina cuánta memoria consumirá una conversación larga. Los datos que un modelo en ejecución retiene sobre los tokens anteriores ocupan memoria además de los pesos.

## Qué superó el archivo más pequeño

El proyecto incluye otra prueba reveladora sobre un modelo de NVIDIA de ocho mil millones de parámetros. Esta vez los autores admitieron pesos muy próximos a cero. Eso cambia la afirmación. Una contribución que se anula exactamente puede eliminarse razonando sobre el cálculo. Una contribución minúscula sigue siendo una contribución, y su importancia depende de las entradas. El verificador del proyecto compara bloques muestreados con entradas sintéticas. No somete el modelo completo a una prueba comparativa (*benchmark*) lingüística de extremo a extremo.

En la prueba registrada, permitir distintas anchuras por capa ahorró alrededor de 0,145 GiB. Mantener la misma anchura en todo el modelo no ahorró nada, porque algunas capas posteriores necesitaban todas sus columnas originales. Las comparaciones de bloques superaron las comprobaciones numéricas del proyecto. La estimación final de hardware en el informe resulta fácil de pasar por alto: antes de la poda, la tarjeta sugerida para el contexto especificado de 128K tenía 24 GB de memoria. Después de la poda seguía teniendo 24 GB.

## Referencias

- Aktor Lab (2026). *Weight-xray audit and pruning results*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/README.md
- Aktor Lab (2026). *Checkpoint pruner*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/weight_xray/pruner.py
- Aktor Lab (2026). *Pruner and structural verification tests*. https://github.com/aktor-lab/weight-xray/blob/b3d2389f03a96f0a86bd881f1e05a2cf4bd0ebf8/tests/test_pruner_v040.py
