+++
title = "La tabla vacía que detectó el modelo de IBM"
slug = "la-tabla-vacia-que-detecto-el-modelo-de-ibm"
description = "IBM entrenó un modelo pequeño para redactar comprobaciones de una petición antes de intentar responderla. Una fila ausente muestra lo que este enfoque puede corregir, mientras que dos formas de calificar la misma tabla muestran dónde termina su autoridad."
tags = ["research", "tools", "models"]
date = 2026-12-15T04:05:00+01:00
draft = false
+++

La Luna puede verse a la luz del día. En un ejemplo publicado por IBM Research el 14 de diciembre, la petición consistía en explicar por qué mediante una tabla. Una columna debía nombrar cada motivo y otra explicarlo. Cada celda podía contener como máximo 20 palabras. La primera respuesta incluía un encabezado. Debajo no había nada.

Una conversación ordinaria podría haber terminado ahí, dejando que quien hizo la pregunta señalara la omisión. En la demostración de IBM, un breve programa en Python ya había fijado las condiciones para aceptar una respuesta. Una comprobación detectó que había muy pocas líneas para formar una tabla. Otra buscó una explicación sobre la Luna y no encontró ninguna. El sistema lo intentó de nuevo. La siguiente respuesta contenía tres filas de motivos y explicaciones.

## ¿Quién escribe la prueba?

Los investigadores habían entrenado un generador sobre un modelo de lenguaje Granite. Su tarea consistía en leer una petición y escribir un programa para cumplirla. El programa podía realizar parte del trabajo en Python y asignar otra parte a un modelo. También podía asociar una comprobación a una llamada concreta. IBM utilizó Mellea, una biblioteca de código abierto para combinar lógica de programación convencional con llamadas a modelos. Un desarrollador que inspeccione el ejemplo de la Luna puede ver qué condiciones deben cumplirse antes de que el programa acepte el resultado.

La diferencia entre dos de esas condiciones resulta fácil de pasar por alto al leer una tabla terminada. Contar palabras es una operación que Python puede ejecutar. La comprobación puede identificar una celda que supere su límite y dar al siguiente intento un motivo concreto para acortarla. Decidir si una frase breve explica en realidad la visibilidad diurna es una tarea distinta. En el ejemplo, el programa asigna ese juicio a un modelo. Ambas comprobaciones devuelven un veredicto. Solo uno de ellos puede resolverse contando.

Antes de cualquiera de los dos veredictos hay una decisión previa. Alguien tiene que reconocer qué exige la petición. Aquí, esa responsabilidad recae en el generador. Si recuerda los dos nombres de columna pero olvida el límite de palabras, una respuesta puede superar todas las pruebas que ejecuta el programa y, sin embargo, incumplir la petición. Una persona que revise la traza puede comparar las comprobaciones con la redacción original. Un resultado en verde por sí solo no guarda rastro de un requisito que nunca llegó a convertirse en prueba.

## Enseñar a un modelo a escribir un programa

Shanmukha Guttula y sus colegas describieron el método en un *preprint* (prepublicación) del 4 de diciembre. El equipo entrenó adaptadores mientras mantenía fijos los pesos subyacentes de Granite. En la fase inicial, un modelo más grande generó ejemplos que emparejaban instrucciones con programas. El equipo conservó los programas que se ejecutaban y superaban los controles de calidad. Utilizó unos 34 000 pares para el generador de tres mil millones de parámetros y 24 000 para el de ocho mil millones. En una fase posterior muestreó y ejecutó varios programas propuestos para cada instrucción.

Un programador suele saber de antemano a qué función pertenece una prueba. Aquí el generador también decide cuántas llamadas al modelo necesita la tarea, dónde colocar la comprobación y qué llamada repetir si un resultado falla. Volver a ejecutar el programa completo descartaría trabajo que ya había superado la verificación. Regenerar el propio programa daría incluso al sistema una nueva oportunidad para cambiar las condiciones de éxito. Mantener el programa fijo permite a un observador distinguir una respuesta reparada de una prueba más fácil.

Los autores probaron alternativas más sencillas. Pedir al modelo base que escribiera programas sin ese entrenamiento, aplicarle un ajuste fino (*fine-tuning*) solo con respuestas y pedirle que criticara y revisara sus propias respuestas no reprodujo sus mejoras en el seguimiento de instrucciones. Un agente independiente que dividía una petición en tareas y comprobaba el resultado combinado obtuvo una puntuación inferior a la respuesta directa en el tamaño menor y aproximadamente igualó esa marca en el tamaño mayor. Dividir el trabajo en pasos resultó insuficiente en esas comparaciones.

## Qué aportó un nuevo intento

La comparación útil para un reintento es qué más podría haber hecho el sistema con ese cómputo adicional. En un experimento, IBM mantuvo fijos los programas generados y los ejecutó con y sin reparación local. En siete pruebas comparativas (*benchmarks*) de seguimiento de instrucciones, el modelo más pequeño ganó 2,0 puntos respecto a la respuesta directa incluso antes de la reparación. La reparación añadió luego 2,3 puntos. En el modelo más grande las ganancias correspondientes fueron de 1,9 y 1,7 puntos.

Los investigadores también muestrearon varias respuestas completas y seleccionaron la mejor. En su comparación, la reparación local utilizó unos 188 tokens generados adicionales por tarea en el tamaño menor, frente a unos 495 en la selección de la mejor entre varias. Esta última ganó ligeramente más en seguimiento de instrucciones. Estos recuentos de tokens incluyen la validación basada en el modelo. Son promedios sobre diez benchmarks y miden el texto generado, por lo que no permiten determinar cuánto tiempo esperaría un usuario. Los ajustes de muestreo también diferían entre métodos.

En diez benchmarks de la evaluación principal, el modelo más pequeño con programas generados promedió 47,2 puntos, cerca de los 48,4 del modelo más grande cuando respondía directamente. El modelo más grande también mejoró cuando se le aplicó el mismo método. Las peticiones con condiciones contables se prestaban especialmente bien a la reparación. Existe una diferencia concreta entre decirle a un modelo que una respuesta parece floja e identificar la celda exacta que incumplió un límite establecido.

## Dos evaluadores leen las mismas respuestas

En el benchmark de tablas TreB, la coincidencia exacta y la calificación basada en un modelo se movieron en direcciones opuestas. En el modelo de ocho mil millones de parámetros, la puntuación de coincidencia exacta subió de 0,1 a 19,0. La puntuación del modelo evaluador cayó de 60,8 a 58,4. El modelo más pequeño mostró la misma discrepancia de dirección. Una evaluación que informara solo de la coincidencia exacta la habría pasado por alto. Informar solo de la puntuación del evaluador habría ocultado un cambio en la frecuencia con la que la salida coincidía con la respuesta esperada.

La demostración alojada por IBM permite al lector inspeccionar el programa generado y la traza de reintentos. Otra ejecución puede producir comprobaciones distintas, y agotar el margen de reintentos puede dejar igualmente una respuesta insatisfactoria. En el ejemplo registrado de la Luna, el primer fallo es uno que cualquier lector puede comprobar sin saber nada de astronomía. Hay dos nombres de columna y ninguna fila. En el segundo intento hay por fin algo debajo de los encabezados que el lector puede juzgar.

## Referencias

- Guttula, S., et al. (2026). *Programmatic Inference: Compiling Language-Model Requests into Self-Verifying Programs*. https://arxiv.org/abs/2612.08326
- IBM Research (2026). *Programmatic Inference: Compiling Requests into Self-Verifying Programs*. https://huggingface.co/blog/ibm-research/programmatic-inference
- Mellea contributors. *Mellea: a library for writing generative programs*. https://github.com/generative-computing/mellea
