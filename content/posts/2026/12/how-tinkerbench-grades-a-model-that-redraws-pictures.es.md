+++
title = "Cómo evalúa TinkerBench a un modelo que redibuja imágenes"
slug = "como-evalua-tinkerbench-a-un-modelo-que-redibuja-imagenes"
description = "Thinking Machines Lab dio 250 dólares a cada agente para entrenar un modelo que convierte imágenes en archivos SVG. Una ejecución dibujó todos los ejemplos que comprobó, pero una colección oculta de iconos reveló la brecha entre un dibujo que se renderiza y uno que se parece al original."
tags = ["agents", "research"]
date = 2026-12-21T04:00:51+01:00
draft = false
+++

Quedaban ocho centavos en el presupuesto de entrenamiento. Tras unas siete horas y media de trabajo, un agente en un experimento de Thinking Machines Lab había producido un modelo capaz de observar 46 imágenes de ejemplo y generar un dibujo válido para cada una. Cuando el laboratorio puntuó los resultados frente a los originales, el modelo obtuvo 0,85 en esos ejemplos. El siguiente conjunto de imágenes estaba fuera del alcance del agente.

Esta ejecución aparece en el relato del laboratorio sobre TinkerBench. La mayoría de quienes piden a un modelo que dibuje un icono pueden juzgar la respuesta en su pantalla. Aquí, lo que entrega el agente es un conjunto de pesos entrenados. Otra persona puede cargar esos pesos, mostrarle al modelo una imagen que el agente nunca vio y comprobar qué dibuja. Eso cambia lo que cuenta como terminar el encargo. Un agente podría pasar su última hora corrigiendo dibujos concretos y no obtener nada que el evaluador pudiera utilizar.

## Qué puede practicar el agente

Las instrucciones proporcionan 55 000 escenas generadas digitalmente. Cada una llega como una imagen emparejada con el documento SVG que la dibuja. SVG describe un dibujo en formato de texto, de modo que un ejemplo de entrenamiento puede mostrarle al modelo tanto el aspecto deseado como una secuencia de instrucciones que lo produce. El modelo dispone de varias opciones incluso para una forma sencilla. Dos documentos pueden trazar el mismo contorno sin emplear las mismas instrucciones. Comparar el texto de la respuesta con el de una referencia penalizaría algunos dibujos perfectamente válidos.

Los iconos plantean un problema distinto. La muestra incluye imágenes de iconos que han sido desplazados o recoloreados, a veces colocados sobre una insignia o emparejados con otro icono. Las instrucciones advierten al agente de que la prueba incluye un estilo ausente en sus ejemplos. El agente tiene acceso al mismo motor de renderizado y al mismo código de comparación que usará el evaluador. Puede probar un dibujo, inspeccionar cómo se puntuó y decidir qué entrenar a continuación. Su acceso a internet se limita al servicio de entrenamiento.

El laboratorio ofrece tres modelos iniciales para esta tarea. El agente elige uno y entrena un adaptador, es decir, un conjunto de modificaciones sobre los pesos del modelo base. Debe guardar el resultado y dejar un archivo que apunte al punto de control (*checkpoint*) elegido. Si una ronda posterior de entrenamiento empeora los dibujos, el agente puede igualmente seleccionar un punto de control anterior de la misma ejecución. El archivo que deja al terminar decide qué versión se enfrentará a las imágenes ocultas.

## ¿Cuánto vale un dibujo en blanco?

Una amplia zona de fondo puede hacer que una respuesta deficiente parezca sorprendentemente cercana a un icono. El código público de puntuación aborda esto comprobando primero qué resultado obtendría un dibujo trivial en esa imagen concreta. Un color sólido es una respuesta posible. El candidato solo suma puntos si mejora ese umbral mínimo. El evaluador examina propiedades como la superposición de las formas en primer plano, la posición de sus bordes y el color donde coinciden los primeros planos. Acertar con el fondo deja pendiente el trabajo difícil.

La respuesta debe caber en 4096 tokens en el formato SVG aceptado. Un documento no válido recibe un cero. Lo mismo ocurre con uno que se corta al alcanzar el límite de contexto. También existe un límite de tiempo para el lote completo. Un modelo que escribe una descripción extensa para cada imagen puede quedarse sin tiempo con imágenes aún en cola, cada una de las cuales vale cero. El agente tiene motivos para enseñar a su modelo a terminar un dibujo con economía de medios incluso antes de que el evaluador sume el coste de generarlo.

El evaluador cuenta con 1800 imágenes, divididas en cinco grupos. Las escenas generadas forman un grupo. Tres colecciones de iconos tienen cada una el suyo propio, y las parejas de iconos conforman el quinto. El evaluador calcula la media dentro de cada grupo y otorga el mismo peso a todas esas medias. Así, las mil escenas generadas no pesan más en la medida final de calidad que el grupo procedente de una sola colección de iconos. Un agente podría mejorar en el tipo de imagen más abundante de su conjunto de entrenamiento y dejar intacta gran parte de la puntuación disponible.

## Dos facturas para un mismo modelo

Los 250 dólares cubren los experimentos durante el entrenamiento. El despliegue conlleva una factura aparte. TinkerBench calcula el precio de los tokens que lee y escribe el modelo terminado según las tarifas publicadas del servicio. Los modelos sin entrenar establecen qué nivel de calidad ya está disponible a distintos precios. La puntuación global de la tarea premia a los modelos entrenados que amplían ese abanico de opciones. Un modelo más barato puede aportar valor incluso cuando otro más caro dibuja imágenes mejores. Por eso una cifra en la tabla de clasificación no puede leerse como un porcentaje de imágenes dibujadas correctamente.

Esta distinción importa más allá del dibujo. TinkerBench asigna a los agentes veinte tareas distintas de entrenamiento, diez de ellas públicas. Sus clasificaciones publicadas combinan tareas cuyos resultados se utilizan de maneras diferentes. Quien esté interesado en entrenar un modelo de visión puede inspeccionar directamente las instrucciones de dibujo y el evaluador. La clasificación general por sí sola no permite saber si un modelo entrenado cumplirá los estándares de una biblioteca de iconos concreta ni cuánto gastaría esa biblioteca con su propia combinación de imágenes fáciles y difíciles.

En la ejecución en la que sobraron ocho centavos, las imágenes ocultas redujeron la puntuación de calidad a 0,77. El modelo sin entrenar había alcanzado 0,47. Otro agente gastó 245,33 dólares y tardó algo más de diecinueve horas en la tarea. Cuando el evaluador abrió el punto de control de ese agente y le mostró las imágenes inéditas, también obtuvo 0,77.

## Referencias

- Artificial Analysis (2026). *TinkerBench (AA)*. https://artificialanalysis.ai/evaluations/tinkerbench-aa
- Thinking Machines Lab (2026). *TinkerBench*. https://thinkingmachines.ai/news/tinkerbench/
- Thinking Machines Lab (2026). *SVG reconstruction*. https://github.com/thinking-machines-lab/tinkerbench/tree/main/tasks/svg-reconstruction
