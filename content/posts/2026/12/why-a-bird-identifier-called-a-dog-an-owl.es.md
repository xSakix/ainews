+++
title = "Por qué un identificador de aves llamó búho a un perro"
slug = "por-que-un-identificador-de-aves-llamo-buho-a-un-perro"
description = "El modelo pequeño de WingDex superó por estrecho margen a su maestro en fotografías de aves. Doce imágenes de perros dejaron al descubierto otra decisión, y el desarrollador documentó qué errores estaba dispuesto a aceptar."
tags = ["research", "projects"]
date = 2026-12-20T03:57:43+01:00
draft = false
+++

Una fotografía más nítida debería haber ayudado. La primera toma estaba borrosa y WingDex había identificado al perro como una lechuza común americana con una puntuación visible del 82 %. En una toma más clara y frontal del mismo perro, la puntuación cayó al 34 %. La lechuza conservó el primer puesto. Seguía siendo el único animal que la aplicación mostraba al probador.

Las dos imágenes aparecen en un informe de error de septiembre sobre la aplicación de identificación de aves de John Lian. En diciembre, Lian publicó la historia de cómo construyó su clasificador en el dispositivo. Su modelo pequeño superó por estrecho margen a un maestro mucho mayor en su comparativa sobre la colección NABirds de Cornell. El informe de error registra un fallo que la prueba de Cornell no tenía motivo para detectar. Quienes reunieron esa colección ya habían tomado la primera decisión por el equipo: la fotografía contenía un ave.

## Qué plantea la prueba de aves

Cornell describe NABirds como una colección de unas 48 000 fotografías de campo anotadas. Una especie puede tener más de una categoría visual. Los machos, las hembras y los ejemplares juveniles de una misma especie pueden presentar diferencias suficientes como para justificar anotaciones separadas. Es una prueba difícil y útil. Un sistema que la supera ha aprendido a reconocer diferencias significativas entre animales que a un fotógrafo ocasional le costaría incluso distinguir.

Lian complicó la tarea de una manera concreta. Aunque su evaluación abarcaba 401 especies norteamericanas, dejó que ambos modelos eligieran entre 11 167 nombres de una lista mundial. Restringir el menú a las especies norteamericanas de la prueba habría dado a los modelos información de la que la aplicación carecería en su uso habitual. Con ese menú más amplio, WingCLIP-0.3 situó el ave correcta en primer lugar el 86,8 % de las veces. BioCLIP-2 obtuvo un 86,3 %. Ninguno de los dos resultados mide la API de pago original que Lian quería sustituir.

Alargar un menú es una forma de dificultar una pregunta. Permitir que se rechace el menú entero es otra. Aunque se añadan diez mil nombres de aves, las dos fotografías del perro siguen teniendo exactamente el mismo problema. Siempre habrá un ave en el primer puesto. Una clasificación indica a la aplicación qué etiqueta quedó más cerca. Por sí sola, no puede decirle a quien sostiene el teléfono si alguna de las etiquetas corresponde a la fotografía.

## Un modelo más pequeño para una tarea más acotada

El maestro, BioCLIP-2, representa muchos tipos de seres vivos. Lian necesitaba un alumno que funcionara en un teléfono e hiciera bien una parte de ese trabajo. La destilación de conocimiento ofrece a un modelo más pequeño ejemplos de lo que produce uno más grande. Trabajos anteriores sobre este método hallaron que una gran brecha de tamaño entre modelos puede dificultar la transferencia. Los investigadores probaron un modelo intermedio, un asistente lo bastante grande como para aprender del maestro y lo bastante pequeño como para que un alumno aún menor pudiera imitarlo.

WingDex también utilizó un alumno intermedio y le proporcionó algo más que las respuestas del maestro: fotografías de aves etiquetadas. El alumno final contaba con 38,7 millones de parámetros frente a los 304 millones del maestro. La comparación numérica suena a veredicto sobre qué modelo es mejor hasta que se recuerda qué desapareció del examen. Un naturalista que busque ayuda para identificar un pez o una planta no puede deducir mucho de la ventaja de medio punto de un especialista en aves.

Hay otra decisión que importa a cualquiera que intente interpretar la puntuación. Los fotógrafos suelen tomar varias capturas del mismo avistamiento. Si una pasa al entrenamiento y su vecina casi idéntica va a validación, un modelo puede parecer bueno reconociendo un animal nuevo cuando en realidad reconoce una imagen conocida. Lian mantuvo juntos los avistamientos completos al dividir sus imágenes de iNaturalist. Para la comparación final publicada utilizó las fotografías seleccionadas por separado por Cornell. Esas medidas protegen frente a una versión fácil de la pregunta sobre aves. Dejan abierta la pregunta sobre el perro.

## Doce fotografías fuera de la prueba

El probador ensayó doce fotos de perros en la versión beta de la aplicación. Esta rechazó cuatro e informó de aves en ocho. Las ocho respuestas erróneas fueron búhos, repartidos en cuatro especies. Algunas puntuaciones eran lo bastante bajas como para que la interfaz las mostrara en rojo. El aviso cambiaba el color de la respuesta sin modificar lo que la persona veía en la lista de resultados. El informe planteaba si convenía siquiera mostrar un único candidato débil. Doce fotos no bastan para estimar una tasa de error en las galerías de fotos de todo el mundo, pero concretan esa cuestión de producto.

Lian describe el entrenamiento de un pequeño clasificador adicional para reconocer entradas que no contienen un ave. Utiliza representaciones de imagen que la aplicación ya calcula. La decisión pendiente es dónde situar el umbral. Una regla más estricta podría ahorrar a más dueños de perros una identificación sorprendente y, al mismo tiempo, descartar un ave real fotografiada desde un mal ángulo. Esos errores tienen costes distintos para distintas personas. Quien revisa cientos de avistamientos quizá prefiera corregir algún perro ocasional antes que perder la única fotografía de una especie que vio ese día.

El desarrollador respondió al probador el 13 de septiembre. Había ajustado el filtro para dejar pasar alrededor de una quinta parte de las imágenes sin aves y rechazar menos de medio por ciento de las fotografías legítimas de aves. En ese momento no preveía modificarlo. Las cifras describen el punto de funcionamiento que buscaba, no una garantía sobre cada raza de perro. La incidencia está cerrada. Adjuntas a ella figuran las dos versiones del mismo animal: borrosa, 82 %; nítida, 34 %; una lechuza común americana en ambos casos.

## Fuentes

- https://github.com/jlian/wingdex/issues/387
- https://johnlian.net/posts/wingdex/
- https://dl.allaboutbirds.org/nabirds
- https://arxiv.org/abs/1902.03393
- https://github.com/inaturalist/inaturalist-open-data
