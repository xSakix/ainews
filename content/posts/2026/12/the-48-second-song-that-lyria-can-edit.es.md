+++
title = "La canción de 48 segundos que Lyria puede editar"
slug = "la-cancion-de-48-segundos-que-lyria-puede-editar"
description = "Lyria 4, de Google, permite a un músico modificar una parte de una grabación después de escucharla. El plan del modelo para una canción corta muestra cómo identifica qué conservar."
tags = ["models", "tools"]
date = 2026-12-16T04:28:09+01:00
draft = false
+++

El plan de *Cool Right Down* establece 92 pulsaciones por minuto. En los 48 segundos que Google asignó a la pista caben una estrofa, un preestribillo y un estribillo. Cada parte tiene un lugar en el reloj, letra para cantar y un conjunto de indicaciones musicales. Google publicó el plan junto con el lanzamiento de Lyria 4 el 15 de diciembre. Un músico puede leer el arreglo antes de escuchar una nota.

Esa secuencia importa sobre todo en la segunda toma. A un oyente podría gustarle la melodía y querer un instrumento distinto de fondo. Volver a describir toda la canción dejaría al modelo la tarea de adivinar qué partes de su primera interpretación merecía la pena conservar. Dar a la instrucción un lugar en un arreglo existente hace posible una petición más acotada.

## Dos formas de señalar un cambio

Google describe dos tipos de edición. Uno selecciona el tiempo. Un músico puede elegir el pasaje que contiene una letra insatisfactoria y pedir palabras nuevas en ese tramo. El otro selecciona una capa instrumental, comúnmente llamada *stem*, que puede extenderse a lo largo de varias secciones. El músico puede pedir un acompañamiento distinto mientras conserva la línea vocal y luego exportar el resultado desde Flow Music a una estación de trabajo de audio digital.

En una grabación existente, Google afirma que Lyria identifica primero secciones, instrumentos, transiciones, letra y tempo. En una composición nueva, traza esos detalles antes de generar el sonido. La ficha del modelo describe el sistema de audio subyacente como un modelo de difusión que opera sobre representaciones comprimidas del sonido a lo largo del tiempo. El plan ofrece al músico una forma de referirse a la estrofa o a la batería sin tener que describir esas representaciones.

## Lo que escuchó el oyente

En marzo, Lyria 3 Pro ya podía generar una pista de hasta tres minutos de duración. Lyria 4 acepta peticiones de entre unos 45 segundos y cinco minutos, con un valor predeterminado de hasta tres minutos. Ese límite mayor importa para un arreglo completo. En el ejemplo de 48 segundos, el cambio más relevante es poder volver sobre unos pocos segundos en su interior.

Google comparó el nuevo modelo con Lyria 3.5 en pruebas de escucha. Sus evaluadores prefirieron el resultado nuevo en conjunto y lo puntuaron más alto en claridad y en lo bien que encajaban las partes entre sí. También oyeron menos errores de pronunciación. Esas valoraciones se refieren a la música resultante. No indican a un productor con qué frecuencia una edición solicitada conservará con exactitud una interpretación concreta.

## Adónde va la grabación

En el lanzamiento, la interfaz elegida determina qué puede aportar el músico. Flow Music ofrece ediciones por secciones y por stems. Los desarrolladores pueden enviar grabaciones instrumentales a través de la API de Gemini, mientras que la subida de voces allí está prevista para más adelante. Los suscriptores elegibles de Ultra pueden generar música en la aplicación de Gemini, pero su versión preliminar inicial deja fuera la edición. La ficha del modelo también describe restricciones regionales para subir voces humanas.

Google afirma que incrusta una marca de agua SynthID tanto en el audio generado como en el editado. Un cantante que conserve la melodía y pida únicamente un arreglo de acompañamiento distinto puede acabar, por tanto, con una pista marcada. La marca identifica la intervención del sistema de Google. Escuchar el estribillo final de *Cool Right Down* es un ejercicio distinto. Para ver qué decisiones musicales precedieron a la grabación, el oyente puede volver a aquel pequeño diagrama, buscar el estribillo en el reloj y leer las indicaciones escritas para él.

## Referencias

- Google (2026). *Lyria 3 Pro: Create longer tracks in more Google products*. https://blog.google/innovation-and-ai/technology/ai/lyria-3-pro/
- Google DeepMind (2026). *Lyria 4 model card*. https://deepmind.google/models/model-cards/lyria-4/
- The Lyria Team (2026). *Lyria 4: Evolving music generation into co-production*. https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/
