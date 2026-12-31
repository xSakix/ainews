+++
title = "Una GPU verificó 1360 millones de estados de TLA+ en 3,65 segundos"
slug = "una-gpu-verifico-1360-millones-estados-tla-en-3-65-segundos"
description = "Praveen Perera compiló especificaciones TLA+ en máquinas de estados de tamaño fijo en Rust y las ejecutó en una GPU. Su verificador de código abierto Warpspec igualó los resultados de TLC y redujo una búsqueda de 4 horas y 40 minutos a 3,65 segundos."
tags = ["tools", "projects", "hardware"]
date = 2026-12-03T03:58:32+01:00
draft = false
+++

Praveen Perera buscaba una tarea ajena a la IA que justificara el espacio de una GPU de escritorio. La verificación de modelos con TLA+ parecía idónea. Un protocolo distribuido puede generar millones o miles de millones de estados alcanzables, y muchos de ellos pueden examinarse en paralelo.

Para poner a prueba esa idea creó Warpspec. En su comparación más grande, un modelo del protocolo de confirmación Paxos produjo 1 357 590 081 estados distintos. TLC, el verificador de modelos estándar de TLA+, terminó en 4 horas y 40 minutos con 24 trabajadores. Warpspec completó la misma búsqueda en 3,65 segundos en una RTX 5090.

## El verificador empieza antes de la GPU

TLA+ es un lenguaje matemático para describir programas y sistemas, en especial los concurrentes y distribuidos. Leslie Lamport lo creó para destapar errores fundamentales de diseño antes de que se conviertan en código costoso. Su principal verificador de modelos, TLC, explora los estados que una especificación puede alcanzar y se detiene cuando encuentra un invariante violado, un bloqueo mutuo (*deadlock*) o el final del grafo de estados.

Esa generalidad tiene un coste. TLC interpreta conjuntos, registros, funciones y secuencias arbitrarios. En el perfilado que hizo Perera del modelo de detección de terminación EWD998, el 76 % del tiempo de TLC se destinó a calcular estados sucesores y el 22 % a calcular resúmenes (*hashes*) y comprobar el conjunto de estados ya vistos. La cola en sí consumió menos del 1 %.

Warpspec saca parte del trabajo de ese bucle. Un compilador lee la especificación TLA+ y su configuración, resuelve constantes, infiere tipos fijos y genera una máquina de estados en Rust. Los conjuntos finitos pasan a ser conjuntos de bits (*bitsets*). Las cadenas y los valores de modelo se convierten en enumeraciones. Los registros y las funciones de clave fija se dividen en campos. Las secuencias acotadas se transforman en una longitud y un conjunto fijo de ranuras.

En PaxosCommit con dos gestores de recursos, los mensajes posibles caben en un conjunto de 144 bits. El estado completo ocupa tres palabras de 64 bits, es decir, 24 bytes. Los programas generados para CPU y GPU ya no asignan ni recorren árboles dinámicos de valores para cada estado: mueven vectores compactos de enteros.

Esa transformación explica buena parte del resultado. En una prueba monohilo de PaxosCommit con dos gestores de recursos, dos herramientas en Rust que mantenían representaciones dinámicas de valores tardaron unos 26 segundos. El código de CPU generado por Warpspec tardó aproximadamente medio segundo.

## Una máquina de estados se ejecuta en dos lugares

Warpspec envía la misma lógica de transición generada a sus controladores de CPU y GPU. La GPU explora el grafo nivel por nivel en anchura. Los hilos extraen estados de una frontera, generan sucesores e insertan huellas digitales en una tabla *hash* global mediante operaciones atómicas de 64 bits. Los estados nuevos forman la frontera siguiente.

Ese esquema encaja bien con una GPU porque el trabajo se repite sobre un gran conjunto de estados independientes. También impone límites estrictos. La tabla de estados visitados y la frontera más ancha deben caber en la memoria de la GPU. Warpspec no vuelca datos a disco. Si un nivel es más ancho que su búfer de frontera, la ejecución se detiene y pide uno mayor.

Perera informa de tres comparaciones en las que tanto TLC como Warpspec llegaron al final. EWD998 con cuatro nodos bajó de 401,5 segundos en TLC a 0,121 segundos en la GPU, una aceleración de 3318 veces. LamportMutex bajó de 1824 segundos a 0,473 segundos, es decir, 3856 veces más rápido. PaxosCommit produjo la mayor proporción, de 4600 veces.

La versión para CPU también cambió la escala del problema. Tardó 5,93 segundos en EWD998, 16,55 segundos en LamportMutex y 74,9 segundos en PaxosCommit con 24 hilos. Esos resultados separan dos ganancias: las representaciones de estado fijas vuelven mucho más rápidos a los núcleos convencionales, y la GPU añade otro gran salto en paralelo.

## La velocidad tenía que coincidir con la referencia

Un verificador rápido que se salta estados no sirve de nada. Por eso Perera utilizó los recuentos de TLC como prueba. En todas las comparaciones que ambas herramientas completaron, Warpspec igualó el número de estados distintos, el de estados generados y la profundidad de búsqueda.

Después ejecutó el compilador sobre la colección pública tlaplus/Examples. Warpspec compiló 152 de 191 configuraciones de búsqueda exhaustiva y rechazó las otras 39. En la CPU, 134 igualaron los recuentos exactos y la profundidad de TLC. Catorce llegaron al mismo invariante violado o propiedad de acción. Una se detuvo con un desbordamiento explícito de codificación en lugar de dejar que el valor diera la vuelta en silencio. Tres carecían de referencia en CPU y ninguna devolvió un recuento ni un veredicto erróneos.

Las 16 trazas de contraejemplo coincidieron con TLC. Perera también realizó una comprobación cruzada de 104 ejemplos y del conjunto de pruebas comparativas (*benchmarks*) en una Nvidia L40S, una segunda arquitectura de GPU. El proyecto guarda los recuentos completos y las notas de verificación en su repositorio.

El rechazo importa en este contexto. El compilador exige que cada variable reciba un tipo fijo a partir de un invariante o de sus valores iniciales. Las construcciones no admitidas fallan durante la generación. Las tablas *hash* llenas y los enteros fuera de rango detienen la ejecución. La herramienta no finge que cualquier especificación TLA+ quepa en su modelo de máquina más restringido.

## La seguridad es el objetivo más limpio para la GPU

El modo de GPU comprueba actualmente propiedades de seguridad: condiciones que establecen que un estado incorrecto no debe producirse nunca. No comprueba propiedades de vivacidad, equidad ni acción en la GPU. Estas se ejecutan en la CPU y mantienen el grafo de estados en la RAM. Algunas fórmulas temporales, combinaciones de simetría y comprobaciones basadas en vistas se rechazan.

Warpspec también depende de la enumeración explícita. Su mayor fortaleza aparece cuando la especificación tiene un espacio de estados finito que puede empaquetarse de forma compacta y almacenarse en memoria. Un modelo con un espacio de estados enorme o no acotado sigue necesitando abstracción, reducción por simetría, demostración u otro método de verificación. Acelerar el cálculo no elimina el crecimiento combinatorio que creó el problema.

El programa se encuentra en una fase alfa temprana. Su línea de comandos, el código generado y el subconjunto de TLA+ admitido siguen cambiando. El uso en GPU requiere una tarjeta Nvidia, un controlador CUDA reciente y una cadena de herramientas CUDA de Rust aparte. La primera ejecución compila los núcleos (*kernels*) a PTX y puede tardar minutos, aunque las ejecuciones posteriores reutilizan las compilaciones almacenadas en caché.

Estas limitaciones dejan una frontera útil. Los desarrolladores pueden usar TLC para el lenguaje y los flujos de trabajo que ya cubre, y probar Warpspec cuando una búsqueda de seguridad sea lo bastante grande, regular y acotada para la GPU. El repositorio, con licencia Apache, incluye una herramienta de línea de comandos, un paquete npm y una habilidad (*skill*) para agentes de programación.

## Una tarjeta de escritorio cruza otro umbral

El benchmark más revelador no es solo la proporción de 4600 veces. Warpspec verificó dos modelos que Perera ni siquiera ejecutó en TLC ni en el verificador de CPU. Uno contenía 594 616 815 estados y terminó en 3,93 segundos. El otro contenía 2 127 805 446 y terminó en 3,91 segundos.

Ese segundo grafo tenía más estados de los que muchos equipos pueden mantener como objetos ordinarios. En la GPU se convirtió en una tabla de huellas digitales compactas y registros de anchura fija. La tarjeta terminó antes de que una persona pudiera acabar de leer la cifra.

## Referencias

- Lamport, L. (2025). *My TLA+ Home Page*. https://lamport.azurewebsites.net/tla/tla.html
- Perera, P. (2026). *TLA+ Model Checking 4,600× Faster on a GPU: PaxosCommit in 3.65 Seconds*. https://praveenperera.com/blog/tla-model-checking-4600x-faster-on-a-gpu/
- Perera, P. (2026). *Warpspec: Early Alpha GPU and Multi-Core CPU Explicit-State Model Checker for TLA+*. https://github.com/praveenperera/warpspec
