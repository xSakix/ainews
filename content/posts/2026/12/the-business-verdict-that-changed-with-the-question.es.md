+++
title = "El veredicto empresarial que cambió con la pregunta"
slug = "el-veredicto-empresarial-que-cambio-con-la-pregunta"
description = "Dos investigadores pidieron a veinte modelos que evaluaran los mismos casos empresariales formulados con distintas palabras. Incluso una recomendación que resistía cien consultas repetidas podía cambiar de sentido."
tags = ["research", "business"]
date = 2026-12-27T04:03:37+01:00
draft = false
+++

Una suscripción cuesta 49 euros. Alguien tiene que decidir si subirla a 55 euros. Esos dos precios se mantuvieron fijos mientras unos investigadores sometían la decisión a modelos de lenguaje una y otra vez. El equipo podía variar la forma de plantear la pregunta o enviar exactamente las mismas palabras y ver qué devolvía el sistema. Un directivo que pide una segunda opinión a un *chatbot* pulsando el botón de reintentar hace solo lo segundo.

Michele Grazioli y Giovanni Cugliari, de Vedrai, convirtieron esta distinción en el objeto de un experimento prerregistrado. Eligieron ocho decisiones del tipo que una empresa podría plantear a un asesor. Una trataba sobre contratar a un segundo director de ventas por 85 000 euros. Otra preguntaba si tenía sentido subcontratar una pieza a 16,50 euros cuando la alternativa costaba 18 euros por unidad. Una tercera ofrecía al modelo un año de cifras de ventas y preguntaba por el trimestre siguiente. Cada caso exigía un juicio que podía inclinarse razonablemente hacia un lado u otro. Así, los investigadores podían contar las recomendaciones sin pretender saber cuáles serían en realidad las ventas del trimestre siguiente.

## Cien respuestas para una misma pregunta

Conviene examinar qué permiten establecer cien consultas. Si un modelo respalda la subida de precios en casi todas ellas, el equipo habrá aprendido algo útil sobre la reproducibilidad de ese intercambio: podrá estimar con qué frecuencia un compañero que ejecute exactamente la misma petición obtendrá un veredicto favorable. Sin embargo, un compañero que redacte una nueva petición cuenta con otro margen de libertad. Puede mencionar primero el precio actual, describir antes el aumento propuesto o cerrar con una invitación distinta a decidir. Toda la contabilidad puede permanecer intacta.

Cinco sistemas ajenos al panel de pruebas redactaron distintas versiones de las peticiones. Cada uno escribió dos veces, por separado, en inglés y en italiano. Un programa comprobó que las cifras coincidieran con las originales, y un modelo juez evaluó si cada reescritura seguía presentando la misma información y formulando la misma pregunta. Las versiones que no cumplían el requisito podían generarse de nuevo antes del registro. No fue un trámite menor: de las 160 versiones utilizadas para los juicios empresariales, 41 necesitaron otro intento.

A continuación, veinte modelos respondieron a cada versión cien veces. La petición llegaba como único mensaje del usuario, de modo que la respuesta no podía explicarse por algo que el modelo hubiera dicho antes en una conversación. Entre ocho escenarios y dos idiomas, el diseño generó 320 000 consultas. Los autores contabilizaron los veredictos favorables por separado para cada combinación de modelo, escenario e idioma. En la pregunta sobre la contratación, favorable significaba contratar; en una previsión, podía significar esperar un aumento de las ventas. Ninguna de las dos etiquetas certificaba una respuesta correcta.

## La variación que un reintento no detecta

Incluso si las palabras no tuvieran ninguna influencia, elegir las versiones más y menos favorables tras observar diez conjuntos de respuestas produciría una brecha: en una carrera con ruido estadístico, alguien tiene que quedar primero y alguien último. Los autores calcularon que el ruido de muestreo por sí solo daría una brecha mediana de trece puntos porcentuales. La mediana observada fue de treinta y nueve. En el 61 % de las combinaciones de modelo, escenario e idioma, la variación entre formulaciones superó lo que podía explicar el ruido estimado.

La comparación más reveladora partió de respuestas que parecían especialmente fiables. Los autores seleccionaron los casos en los que al menos el 90 % de cien consultas coincidían en el veredicto para una formulación determinada y analizaron después qué ocurría en el resto del mismo conjunto de paráfrasis. En el 8 % de los casos, otra versión invirtió la mayoría. El original estable seguía siendo igual de reproducible que antes, pero su aparente fiabilidad había respondido a una pregunta más estrecha de lo que quizá pretendía quien lo consultaba.

Cambiar de proveedor tampoco eliminaba necesariamente el efecto. En un análisis exploratorio, los investigadores seleccionaron la formulación que había producido las decisiones más favorables en un modelo y la probaron con los otros diecinueve. En promedio, elevó su tasa de respuestas favorables en ocho puntos porcentuales, con un intervalo estimado de cinco a once puntos. No hacía falta que dos sistemas tuvieran gustos idénticos en prosa para que una formulación especialmente eficaz en uno ejerciera cierta influencia sobre los demás.

## Lo que el experimento deja abierto

El idioma ofrecía otra oportunidad para sacar una conclusión errónea. Un equipo que compare un prompt (instrucción) en inglés con otro en italiano podría atribuir la diferencia a la lengua. Sin embargo, cada prompt es también una manera concreta de plantear la pregunta en ese idioma. Cuando los investigadores simularon estudios que elegían una sola formulación por idioma, el 70 % halló supuestos efectos lingüísticos en la mayoría de los modelos en al menos dos escenarios. Al utilizar todas las formulaciones, solo un escenario cumplía esa descripción. El experimento más amplio no encontró ninguna ventaja sistemática para un idioma concreto.

Existen buenas razones para evitar convertir ese 61 % en una previsión para la próxima reunión del consejo de administración. Los investigadores eligieron preguntas abiertas tras realizar pruebas piloto para detectar sensibilidad a la redacción. Otros modelos evaluaron si las paráfrasis eran equivalentes y etiquetaron las respuestas; ninguna persona certificó que las versiones transmitieran exactamente el mismo significado. Un cambio de énfasis también puede resultar informativo para un asesor humano. El experimento mide la sensibilidad a los tipos de variación que el equipo permitió, pero no demuestra que toda diferencia fuera irracional ni que la recomendación más prudente fuera mejor.

Para la decisión sobre la suscripción, esto deja una distinción concreta. Un montón de recomendaciones idénticas puede indicar a quien fija el precio qué tiende a decir un asesor cuando se le interpela con esas palabras exactas. Para comprobar cuánto peso tienen las propias palabras, el precio puede seguir en 49 euros, la propuesta en 55 euros, y otra persona puede redactar la pregunta.

## Referencias

- Grazioli, M., & Cugliari, G. (2026). *Ask It Differently, Get a Different Verdict*. https://arxiv.org/abs/2612.40778
- Grazioli, M., & Cugliari, G. (2026). *BizVerdicts-320k*. https://doi.org/10.5281/zenodo.25518565
- Grazioli, M., & Cugliari, G. (2026). *Preregistration*. https://osf.io/n42gb/
