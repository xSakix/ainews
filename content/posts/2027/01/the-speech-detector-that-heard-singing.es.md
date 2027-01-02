+++
title = "El detector de voz que oyó cantar"
slug = "el-detector-de-voz-que-oyo-cantar"
description = "Un detector de 18 KiB superó a un modelo neuronal en una prueba de habla y perdió en grabaciones reales. Una voz limpia confundida con canto mostró a sus autores exactamente qué cambiar."
tags = ["research", "projects"]
date = 2027-01-02T04:05:09+01:00
draft = false
+++

Una grabación de voz limpia le dio más problemas al detector que una versión con ruido del mismo material. En la muestra limpia, el programa marcó habla solo el 15,3 % del tiempo. Su explicación alternativa más fuerte fue el canto. Los investigadores podían ver los números que habían llevado hasta allí, así que probaron un experimento que resultaría difícil con un servicio de voz cerrado. Conservaron el ejemplo limpio e intercambiaron determinadas mediciones con las de la versión con ruido.

Jiasheng Zhuang, Yuan-Hang Zhang y Xinghan Chen describen el experimento en un *preprint* (prepublicación) de diciembre sobre code-vad, un detector de actividad vocal en flujo continuo. Su función es una de las menos visibles en una interfaz de voz. Antes de que un reconocedor pueda convertir una frase en palabras, algo debe decidir qué partes del flujo entrante podrían contener a alguien hablando. Code-vad toma esa decisión en tramas de diez milisegundos mediante una biblioteca en C que ocupa 17,9 KiB tras eliminar los símbolos de depuración. Un sistema puede ejecutarlo sin cargar un entorno de ejecución de redes neuronales.

## Diez milisegundos cada vez

La compuerta puede fallar de dos maneras. Si se abre ante el ruido de fondo, la siguiente parte del sistema tiene que procesar un sonido que nadie pretendía que fuera una instrucción. Si se cierra mientras alguien habla, es posible que el reconocedor nunca reciba la sílaba que falta. Un equipo puede reducir un error simplemente tolerando más del otro. Eso hace que una cifra aislada de precisión sea difícil de interpretar. Importa dónde fijó el equipo el umbral y qué sonidos se estaban reproduciendo cuando midió el resultado.

Un simple umbral de volumen lo pasaría especialmente mal con un susurro y un ventilador ruidoso. En su lugar, los autores describen un sonido mediante patrones que cambian a distintas velocidades. Miden aspectos del tono, la estructura armónica y el movimiento en la señal, y luego combinan esas mediciones antes de compararlas con clases acústicas. Las clases ofrecen al programa más de una única imagen de cómo debería sonar el habla. El habla en voz baja, el habla con reverberación y un diálogo pueden llegar a la misma decisión final por rutas distintas.

Hay trece clases en la etapa ajustada: seis para el habla y siete para otros sonidos. Estas últimas incluyen canto, risa, música y zumbido. Es una decisión sobre lo que la aplicación quiere escuchar. Tanto quien canta como quien habla utiliza la voz humana. Un sistema que espera el inicio de un turno de palabra tiene motivos para tratarlos de forma distinta. En la grabación limpia con la que comenzó el experimento, fue precisamente en esta distinción en la que falló el clasificador.

La implementación es lo bastante pequeña como para invitar a un atajo engañoso al describirla. Aquí sí hay aprendizaje. El programa incluye 857 parámetros ajustados, aunque su procesamiento de señal sea código C legible y no haya ninguna red neuronal que ejecutar. La distinción útil desde el punto de vista de la ingeniería es qué debe distribuirse junto con la aplicación. En la comparación de tamaño del artículo, la biblioteca sin símbolos de depuración ocupa menos de una centésima parte de lo que ocupan por sí solos los pesos de Silero v5. Comparar instalaciones completas arroja una proporción distinta, porque un entorno de ejecución neuronal puede compartirse con otras partes de una aplicación.

## La clasificación cambia según la grabación

Los autores compararon su detector con Silero v5 y TEN VAD, dos sistemas disponibles para la misma tarea. En su partición de desarrollo fijaron la comparación en una tasa común de omisiones del 5 %. En ese punto, code-vad registró una tasa de falsas alarmas del 7,8 %, Silero alrededor del 8,9 % y TEN alrededor del 25 %. Un desarrollador al que le importe la cantidad de audio no deseado que pasa a las etapas siguientes puede entender esa medición sin conocer el funcionamiento interno de ninguno de los tres programas. Responde a una pregunta concreta en un punto de operación concreto.

La partición de desarrollo también había ayudado a los autores a ajustar el sistema. Quedaba pendiente una evaluación reservada y sellada. En grabaciones del mundo real, otra métrica —el área bajo la curva de característica operativa del receptor— situó a Silero por delante, con 0,902 frente a 0,850 de code-vad. Esta medida observa todo el rango de umbrales. Pregunta con qué fiabilidad una puntuación puede situar un ejemplo de habla por encima de uno que no lo es. Un umbral bien elegido sobre datos conocidos y una buena separación en una colección distinta de sonidos son dos logros diferentes.

Un susurro ofreció otra forma de ver el coste de mejorar una cifra llamativa. En un experimento, los investigadores asignaron a las trece clases el mismo peso previo en lugar de usar sus proporciones de entrenamiento. La sensibilidad ante los susurros subió de 0,336 a 0,819. Al mismo tiempo, el detector confundió con más frecuencia la risa con el habla y se abrió más a menudo durante las pausas de un susurro. Cambiar a la vez los trece pesos iniciales no permite identificar cuál de ellos fue el responsable. Sí muestra cómo una mejora aparentemente positiva puede hacerse audible en otro lugar.

## Dos indicios juntos

Para la voz limpia problemática, el equipo pudo hacer algo más selectivo. Dividió las mediciones en grupos y las sustituyó grupo a grupo. Tomar prestadas solo las mediciones de movimiento de la versión más ruidosa elevó al 58 % la proporción marcada como habla. Tomar prestadas únicamente las mediciones de tono y armónicos, en realidad, la hizo bajar al 10,7 %. Quien buscara una única característica defectuosa podría haberse detenido ahí y descartado el tono como un lugar prometedor donde investigar.

Luego sustituyeron a la vez las mediciones de movimiento y las relacionadas con el tono. La proporción marcada como habla alcanzó el 100 % en ese ejemplo. La intervención no convirtió la grabación con ruido en un micrófono mejor ni al pequeño detector en el ganador sobre audio del mundo real. Localizó la interacción que había importado en un error reproducible. En la grabación original, el voto más fuerte del programa había ido para el canto. Con los dos grupos intercambiados, el voto más fuerte fue para el habla con reverberación.

## Referencias

- Silero Team. *Silero VAD*. https://github.com/snakers4/silero-vad
- TEN Framework. *TEN VAD*. https://github.com/TEN-framework/ten-vad
- Zhuang, J., Zhang, Y.-H., & Chen, X. (2026). *code-vad: Explainable Pure-Code Streaming Voice Activity Detection in 18 KiB of C99*. https://arxiv.org/abs/2612.49265
- Zhuang, J., et al. (2026). *code-vad*. https://github.com/cnbeining/code-vad
