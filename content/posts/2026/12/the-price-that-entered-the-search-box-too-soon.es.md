+++
title = "El precio que entró demasiado pronto en la barra de búsqueda"
slug = "el-precio-que-entro-demasiado-pronto-en-la-barra-de-busqueda"
description = "Dan Shapiro examinó 13 248 búsquedas después de que ChatGPT citara la tarifa de un terapeuta en Seattle, y comprobó que la mayoría de las investigaciones completadas incluían un precio conjeturado en alguna consulta. Revisar las citas habría pasado por alto cómo seleccionó el asistente sus pruebas."
tags = ["agents", "research"]
date = 2026-12-13T04:00:06+01:00
draft = false
+++

Dan Shapiro y su esposa estaban hablando sobre lo que cobran los terapeutas en Seattle. Ella es terapeuta. Él le preguntó a ChatGPT cuál era la tarifa por hora en el percentil 95, el punto por encima del cual quedaría el cinco por ciento más caro. El asistente propuso 250 dólares. Cuando Shapiro le pidió explicaciones, defendió su método. Entonces le preguntó qué había escrito en la barra de búsqueda.

Las consultas contenían precios candidatos. Antes de reunir una muestra a partir de la cual pudiera estimar un percentil, el asistente le había dado al buscador cifras que localizar. En un experimento publicado el 8 de diciembre, Shapiro registró 1075 intentos completados por 11 modelos para responder la misma pregunta. En 579 intentos, al menos una consulta incluyó un precio conjeturado. El material disponible para el cálculo final ya había pasado por un filtro que favorecía esa conjetura.

## Qué puede demostrar una ficha

La página de un terapeuta puede mostrar una tarifa, la dirección de una consulta y suficiente información para comprobar que esa persona ejerce en el área de Seattle. Un lector puede abrir la cita y verificar los tres datos. Si la página apareció porque la búsqueda especificaba esa tarifa, el lector sigue sabiendo muy poco sobre lo habitual que es ese precio. La búsqueda ha seleccionado precisamente la característica que el lector quiere medir.

El problema sobrevive a una aritmética cuidadosa. Si se ordenan los precios recopilados y se elige la posición adecuada en la muestra ordenada, el cálculo puede ser exacto para esas páginas. ¿Qué otros precios tuvieron una oportunidad justa de entrar en la muestra? Ni el cálculo ni una lista de enlaces que funcionan conservan los términos que determinaron qué páginas vio el asistente.

Shapiro eligió una pregunta que exigía recopilar datos. Una tabla publicada con la geografía, la población y la medida adecuadas habría podido resolverla directamente. Las fichas individuales exigían otra decisión antes de que empezara la aritmética. ¿Qué profesionales cuentan y cómo debería encontrarlos una búsqueda sin hacer que un precio resulte más fácil de hallar que otro?

## El denominador cambia con la pregunta

Shapiro utilizó herramientas de programación que dejaban visibles las búsquedas. Cuatro modelos de OpenAI se ejecutaron en Codex, cuatro modelos de Anthropic en Claude Code y tres modelos de Google en Antigravity. Repitió las pruebas con los distintos niveles de razonamiento disponibles y volvió a ejecutar en sesiones nuevas los intentos que agotaron el tiempo de espera. El conjunto de datos contiene los intentos completados. Sus comprobaciones aparte en las aplicaciones de consumo fueron informales. Este artículo fue elaborado por un modelo de OpenAI, uno de los proveedores representados en el experimento.

En el nivel más bajo, 88 de 275 intentos completados contenían un precio conjeturado. En el nivel más alto, 197 de 250. Tomadas por separado, esas cifras sugieren que un modelo al que se le da más tiempo toma una peor decisión cada vez que inicia una búsqueda. Las consultas individuales cuentan otra historia. En cada uno de esos dos niveles, alrededor del 15 % de las búsquedas contenía una conjetura.

Lo que más cambió fue la frecuencia con la que buscaba el asistente. En el nivel más bajo promedió 3,4 consultas por intento. En el más alto, 26,1. Una investigación más larga ofrecía muchas más ocasiones para que una cifra conjeturada entrara en el material. Los registros determinan con qué frecuencia ocurrió eso. No determinan qué consulta individual definió el precio final de un modelo, ni si el mismo patrón se mantiene en preguntas que requieren un tipo de evidencia completamente distinto.

## ¿Cuánto cobraban los terapeutas en Seattle?

De las ejecuciones completadas, 197 rechazaron estimar la tarifa. Otras 17 ofrecieron respuestas que no podían reducirse a una única cifra comparable. Las 861 estimaciones restantes promediaron 274 dólares. Ese promedio describe las respuestas de los asistentes. No muestra cómo se distribuyen las tarifas en Seattle, y eliminar las ejecuciones que se negaron a responder no puede resolver la pregunta de fondo sobre el mercado.

Shapiro comparó las respuestas con dos fuentes. Afirma haber encontrado 299 dólares en el percentil 90 en la herramienta de costos para consumidores de FAIR Health, un percentil inferior al que había pedido. En los datos de Medicare, señala 447 dólares en el percentil 95. FAIR Health pide a los usuarios que seleccionen una ubicación. El conjunto de datos de Medicare organiza los registros por proveedor y servicio. Ninguna de las dos cifras constituye un censo de las tarifas por hora de todos los terapeutas de Seattle. Shapiro apunta que esas fuentes dejan fuera a los profesionales que solo aceptan pagos en efectivo. Las comparaciones ofrecen un motivo para cuestionar los 250 dólares, al tiempo que dejan margen para el desacuerdo sobre la respuesta exacta.

Una persona que utilice el resultado para fijar una tarifa podría preferir razonablemente no tener ninguna estimación antes que recibir una cifra precisa derivada de una muestra distorsionada. En este experimento, una negativa también conservaba información sobre la dificultad de la tarea. Combinar esas negativas con las respuestas numéricas como si fueran intentos fallidos de hallar un valor conocido ocultaría una diferencia real en el comportamiento de los modelos.

## Una segunda prueba cambió las instrucciones

Shapiro realizó una prueba posterior más pequeña con otros dos mercados. Preguntó por profesores particulares caros para el examen SAT en los alrededores de Boston y por fotografía de bodas de jornada completa en Austin. Para cada pregunta ejecutó tres modelos cinco veces, con y sin la indicación de leer un borrador que explicaba el error de muestreo. En la condición de control, 42 de 131 consultas contenían un precio conjeturado. Entre las 190 consultas generadas después de que los modelos recibieran el borrador, no encontró ninguna.

Esa comparación mide un cambio en la redacción de las consultas en dos tareas. No demuestra que las estimaciones resultantes sobre las tarifas de clases particulares o de fotografía fueran correctas. Una búsqueda que no contenga ninguna cantidad en dólares puede seguir pasando por alto a los proveedores que no publican precios, o contar al mismo proveedor más de una vez. Leer el borrador eliminó una fuente observable de sesgo en esta pequeña prueba.

El registro que dio origen a la investigación fue mucho más breve. Una terapeuta cuestionó una tarifa por hora. El asistente podía mostrar páginas en las que aparecía ese precio. Cuando Shapiro vio por fin la pregunta que le había planteado al buscador, una versión de la respuesta ya estaba allí.

## Referencias

- Dan Shapiro (2026). Search Smuggling: How Your AI Rigs Its Research to Prove Its Point. https://www.danshapiro.com/blog/2026/12/search-smuggling/
- FAIR Health. Estimate Costs: Medical. https://www.fairhealthconsumer.org/medical
- Centers for Medicare & Medicaid Services. Medicare Physician & Other Practitioners – by Provider and Service. https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider-and-service
