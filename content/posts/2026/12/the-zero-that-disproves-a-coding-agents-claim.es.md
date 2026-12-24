+++
title = "El cero que refuta la afirmación de un agente de programación"
slug = "cero-que-refuta-la-afirmacion-de-un-agente-de-programacion"
description = "Una herramienta llamada formal pide a un agente de programación que especifique con exactitud qué debe hacer su programa. Dos pequeños ejemplos muestran cómo un revisor puede distinguir una afirmación falsa de un intento fallido de demostrar una verdadera."
tags = ["agents", "tools", "projects"]
date = 2026-12-17T04:13:35+01:00
draft = false
+++

La respuesta en el ejemplo del proyecto es cero. A un agente de programación se le ha dado una función que duplica un número natural y la afirmación de que el resultado es siempre impar. La herramienta devuelve la entrada que invalida la afirmación. Al duplicar cero, la respuesta es cero. Si se divide entre dos, el resto sigue siendo cero, cuando la propiedad propuesta exige uno.

Un desarrollador puede zanjar este desacuerdo sin leer ni una línea del razonamiento del agente. La entrada, el cálculo y el resultado esperado caben en una pantalla. Un segundo ejemplo del mismo proyecto parece muy similar al principio. La herramienta vuelve a informar de un problema con una demostración. Esta vez, cambiar la afirmación sería un error.

## Cuando la afirmación sobrevive a la demostración fallida

El proyecto de código abierto se llama formal. Permite a un agente de programación describir una función y su comportamiento deseado en Lean, un lenguaje en el que un equipo puede comprobar demostraciones matemáticas. El segundo ejemplo trata sobre un anillo, en el que un índice que sobrepasa el final vuelve al principio. En un anillo de tamaño positivo, el índice ajustado debe situarse siempre entre cero y el tamaño del anillo, excluido el límite superior. Una implementación que devolviera el propio tamaño podría apuntar una posición más allá de la última entrada.

La primera demostración pide a la automatización aritmética de Lean que establezca todo el rango de una sola vez. La respuesta registrada por el proyecto muestra un fallo en la cuarta línea. Hay una diferencia crucial respecto al ejemplo de la duplicación. El procedimiento aritmético describe restricciones bajo las cuales podría ser posible un resto negativo. No ha producido un índice real y un tamaño de anillo positivo que den ese resto.

La siguiente demostración mantiene la afirmación exactamente tal como está escrita. Utiliza dos resultados de la biblioteca de Lean sobre esta operación de resto en concreto. Uno establece que el resultado es al menos cero cuando el divisor es positivo. El otro establece que es menor que el divisor. En conjunto, son precisamente los dos límites que necesita el programa. El resultado registrado ahora indica la propiedad del rango como verificada.

## Quién aporta la evidencia

Formal en sí no requiere ningún modelo de lenguaje ni clave de API. El agente que trabaja en el software elige una propiedad y escribe una versión matemática de la función. Formal puede entonces buscar valores que contradigan la propiedad, probar procedimientos de demostración o buscar en una biblioteca resultados que puedan ayudar. Una entrada concreta que falle puede ahorrarle al agente un intento largo e infructuoso de demostrar un enunciado falso.

La búsqueda de un contraejemplo utiliza Plausible, un *framework* de pruebas basadas en propiedades para Lean. Su propia documentación ofrece un ejemplo sencillo. Se afirma que dos *arrays* de la misma longitud son iguales. Plausible devuelve dos arrays con una entrada cada uno. Uno contiene cero y el otro contiene uno. Sus longitudes coinciden, sus contenidos difieren y el fallo resiste la inspección con independencia de cómo se generaron los ejemplos. Si una búsqueda no encuentra ningún par así, hace falta más trabajo para demostrar una afirmación universal.

Cuando un agente aporta una demostración válida, formal pone ante el revisor otro tipo de evidencia. Lean comprueba la demostración. Un segundo proceso de Lean lee la especificación por separado y comprueba las declaraciones, sin ejecutar el código del autor de la demostración. Formal envía después el resultado exportado a través de con-ron, un núcleo de verificación escrito de forma independiente en Rust. Repetir la comprobación únicamente en otro proceso de Lean seguiría dejando ambas verificaciones dependientes de la misma implementación del núcleo.

## Lo que la demostración deja en manos del revisor

El verificador puede hacer todo ese trabajo con rigor incluso cuando la especificación omite algo importante. Basta con observar la condición de tamaño positivo en el ejemplo del anillo. Hace aplicables ambos resultados de la biblioteca. También excluye de la afirmación a un anillo vacío. Si una llamada puede pasar un tamaño de cero, el revisor aún necesita saber qué hace en ese caso el programa real.

La traducción a matemáticas puede alterar un caso límite. Lean asigna valores a la división y al resto por cero, y la resta de números naturales se detiene en cero. Un lenguaje de origen puede, en cambio, lanzar una excepción o producir un resultado negativo. Formal advierte sobre algunas de estas diferencias, incluido un divisor cero sin protección. También puede modificar a propósito una función matemática y buscar de nuevo una entrada que falle. Si la propiedad sigue cumpliéndose para una versión con un comportamiento distinto, es posible que el autor haya especificado demasiado poco.

Los dos ejemplos originales dejan una evidencia distinta en pantalla. En el del anillo, el revisor puede leer el supuesto de que el tamaño es positivo y los dos resultados que establecen los límites. En el de la duplicación, el revisor puede señalar el único valor que zanja la cuestión. Ningún esfuerzo en una nueva demostración hará que el doble de cero sea impar.

## Referencias

- Lean community. *Plausible: a property testing framework for Lean 4*. https://github.com/leanprover-community/plausible
- Lean Language Reference. *Elaboration and Compilation*. https://lean-lang.org/doc/reference/latest/Elaboration-and-Compilation/
- Yamafaktory. *formal: Lean 4 specs for any code*. https://github.com/yamafaktory/formal
