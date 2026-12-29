+++
title = "Qué significan 161 tokens por segundo en una tarjeta de 12 GB"
slug = "que-significan-161-tokens-por-segundo-en-tarjeta-de-12-gb"
description = "Un desarrollador publicó seis configuraciones de un modelo local de Qwen en una RTX 3060. La comparación cambia cuando se mantiene el mismo modelo borrador o se excluyen las tareas de copia."
tags = ["hardware", "models", "projects"]
date = 2026-12-29T04:08:12+01:00
draft = false
+++

El equipo del registro de pruebas comparativas (*benchmark*) de KyokoTanaami cuenta con una RTX 3060 de 12 GB, 24 GB de memoria convencional y una unidad de estado sólido SATA. Tras un calentamiento de ocho tokens, recibió dieciséis solicitudes. Cuatro pedían al modelo que copiara texto. En esas cuatro solicitudes el equipo generó más de 388 tokens por segundo. Si se excluyen de la ejecución, la velocidad queda justo por debajo de 135.

Ambas cifras pertenecen a la misma ejecución del mismo modelo. Si se vuelven a juntar todas las solicitudes, el resultado es de 160,83. Ese es el número que encabeza el repositorio strata-relic, una adaptación para Windows del motor de inferencia Strata. El autor publicó la mezcla de solicitudes y las ejecuciones comparativas. Entre ambas responden a una pregunta que una sola cifra de tokens por segundo no puede aclarar: ¿qué tendría que ejecutar alguien en realidad para ver esa velocidad?

El modelo es Qwen4-35B-A3B. Su arquitectura dispersa activa un subconjunto de sus redes de expertos para cada token, pero el equipo sigue necesitando un lugar donde guardar las partes que podría usar a continuación. En este equipo, esas partes compiten por el espacio entre la memoria gráfica, la memoria del sistema y el disco. El parche cambia qué expertos permanecen cerca de la GPU, cómo lee el programa las filas de una tabla de consulta desde el SSD y cuándo inicia la lectura siguiente. El tiempo de espera por una fila importa incluso si el cálculo posterior es rápido.

## Por qué copiar cambia el resultado

El motor puede usar un pequeño modelo borrador para proponer varios tokens que luego verifica el modelo mayor. Cuando la propuesta es buena, un solo paso de verificación puede aceptar múltiples tokens. Copiar ofrece al motor una oportunidad especialmente favorable. Un fragmento de texto que coincide con un pasaje anterior proporciona una continuación candidata. El servidor comprueba la coincidencia y puede ampliar una totalmente aceptada hasta una ventana de 64 tokens. Tras una coincidencia fallida, retrocede.

Las notas del parche registran lo ocurrido dentro de las cuatro solicitudes de copia. Sus pasos de verificación tardaron una media de unos 56 milisegundos. Puede parecer lento para quien observa cómo aparece el texto, hasta que se ve cuánto texto devolvió cada paso. Las notas informan de una media de más de veinte tokens por paso en copias extensas. Quien espera una respuesta original no puede dar por hecho que la frase siguiente contendrá un fragmento largo que el equipo ya haya visto.

La prueba también incluyó prompts (instrucciones) de código, prosa e investigación bajo cuatro perfiles de muestreo. La tasa agregada publicada divide el total de tokens generados entre el tiempo total de decodificación. No incluye el tiempo que un usuario podría pasar cargando el modelo o esperando a que se procese el prompt. La compilación parcheada produjo 7168 tokens contabilizados. Una comparación con la versión original se detuvo cinco tokens antes cuando el modelo cerró de forma natural una respuesta en prosa. Esa pequeña discrepancia resulta visible en la tabla porque el desarrollador dejó los recuentos de tokens junto a las velocidades.

## Tres comparaciones sobre un mismo escritorio

La mejora destacada del 57,2 % compara el motor parcheado con la versión original de Strata 0.2.37 en su configuración de borrador predeterminada. Esa ejecución original alcanzó 102,34 tokens por segundo. Utilizó el modelo borrador RadixArk, mientras que la ejecución parcheada usó Dari. A quien decide si instalar el paquete completo puede interesarle exactamente esa comparación. Quien intenta aislar el efecto de los cambios en el motor tiene otra variable que tener en cuenta.

KyokoTanaami también ejecutó el motor original con Dari. Las dos ejecuciones con Dari emplearon el mismo ajuste de confianza y varios ajustes de memoria idénticos. El motor sin modificar alcanzó entonces 114,59 tokens por segundo. Frente a esa base de referencia, la ventaja del motor parcheado fue del 40,4 %. Una diferencia se mantuvo de forma deliberada: las compilaciones personalizadas conservaron en la memoria convencional algunos datos de consulta de uso frecuente. Esa ubicación forma parte del cambio que obtiene el usuario con el parche.

A continuación, el desarrollador desactivó la generación de borradores y comprobó que ninguna de las ejecuciones simples propuso ni aceptó tokens de borrador. En la comparación de código, prosa e investigación, el motor original obtuvo 77,10 tokens por segundo y el personalizado 87,52, una mejora del 13,5 %. Sigue habiendo una ganancia incluso cuando el pequeño modelo que propone tokens no hace ningún trabajo. La prueba no reparte de forma nítida el resto de la diferencia entre cada cambio individual, porque la ubicación en memoria, la verificación y la elección del modelo proponente interactúan entre sí.

Hay un matiz adicional para quien compare capturas de pantalla. La entrada pública del benchmark y algunas de las pruebas de contexto largo usaron una compilación de desarrollo anterior que obtuvo 157,96 tokens por segundo en la carga agregada. El parche posterior alcanzó 160,83. El repositorio identifica qué compilación produjo cada resultado. Una fila de una no permite dar por sentado que la otra lograra la misma precisión ni la misma velocidad con una longitud de contexto distinta.

Para el propietario de otra 3060, el resultado más informativo quizá esté unas columnas a la derecha del titular. En este equipo concreto, un usuario que pida código, prosa y texto de investigación vería una comparación de 106,59 frente a 127,45 tokens por segundo con Dari. Un usuario que copie un pasaje largo tiene otra columna. Ahora ambos pueden señalar de qué solicitudes procede su cifra.

## Referencias

- KyokoTanaami (2026). *Five configurations on the same 32K workload*. https://github.com/KyokoTanaami/strata-relic/blob/main/benchmarks/stock_vs_custom/SUMMARY.md
- KyokoTanaami (2026). *Patch notes*. https://github.com/KyokoTanaami/strata-relic/blob/main/patches/PATCH_NOTES.md
- KyokoTanaami (2026). *strata-relic*. https://github.com/KyokoTanaami/strata-relic
