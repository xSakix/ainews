+++
title = "La prueba que DiffCI omitió y el fallo que pasó por alto"
slug = "la-prueba-que-diffci-omitio-y-el-fallo-que-paso-por-alto"
description = "DiffCI pasó por alto un fallo porque una prueba leyó un archivo sin importarlo. Tres estudios públicos muestran cómo la elección de qué contar cambia los argumentos a favor de ejecutar menos pruebas."
tags = ["agents", "tools", "projects"]
date = 2026-12-11T04:09:48+01:00
draft = false
+++

El 26 de noviembre, un cambio en DentalPresence alteró la forma en que la página de una clínica dental leía su perfil. Existía una prueba precisamente para ese tipo de cambio. Abría el archivo fuente de la página, lo leía como texto y comprobaba la presencia de un patrón. Cuando DiffCI elaboró la lista de pruebas que debía ejecutar, dejó esa fuera.

La batería completa detectó el fallo. Dos *commits* más tarde, la corrección ya estaba aplicada. Entretanto, otra compilación falló por el mismo motivo. Quien cuente compilaciones fallidas verá dos resultados en rojo. Quien intente entender qué pasó por alto el selector de pruebas encontrará un solo error nuevo y un relato bastante preciso de cómo ocurrió.

Aditya Kale, principal responsable del mantenimiento de DiffCI, publicó ese relato junto con un registro continuo del rendimiento de la herramienta. A cualquier desarrollador que esté valorando acelerar la ejecución de sus pruebas le ofrece algo inusualmente útil que buscar en su código base: en algún lugar de las pruebas puede haber un archivo que dependa de otro sin llegar a importarlo nunca.

## Una relación que el grafo no podía ver

Una importación deja un rastro visible. Una página llama a una función de un módulo, otro módulo importa esa página y una prueba importa el segundo módulo. Un programa puede seguir esas conexiones hacia atrás a partir de una función modificada y reunir una lista de pruebas que podrían ejercitar el cambio. La misma idea funciona entre paquetes cuando la configuración de compilación describe cómo encajan entre sí.

Una prueba que trata el código fuente como un documento mantiene una relación distinta con el programa. Puede buscar una expresión concreta sin ejecutar ni una sola línea del archivo. La dependencia resulta evidente para un lector que ve la ruta en la prueba. Para una herramienta que sigue importaciones, el rastro termina antes de llegar a esa evidencia.

Kale propuso rastrear las rutas literales que leen las pruebas. Eso daría al selector una conexión concreta que seguir en casos como el de la página de la clínica. También explica por qué la herramienta suele recomendar ejecutarlo todo cuando un cambio afecta a la configuración. Una pequeña modificación en el manifiesto de un paquete puede repercutir en gran parte de un proyecto, y es posible que el grafo no ofrezca una forma fiable de trazar una frontera a su alrededor.

## ¿Qué cambios rompieron algo en realidad?

La cifra más tentadora del registro del proyecto es un solo fallo omitido en 142 decisiones comprobadas de dejar pruebas fuera. Solo tres de esos 142 cambios produjeron una ejecución fallida. Las numerosas compilaciones exitosas demuestran que el selector tenía a menudo margen para ahorrar tiempo, pero ofrecen poca evidencia sobre su capacidad para reconocer la prueba concreta que va a fallar.

Incluso la ejecución completa tenía límites. Un conjunto de pruebas de rutas de DentalPresence utilizaba un entorno separado y quedó fuera de la comparación. Un fallo omitido en ese grupo nunca habría podido entrar en el recuento. El registro distingue esa laguna de una comprobación exitosa, un detalle importante para los equipos cuyas pruebas de integración se ejecutan en una tarea distinta de sus pruebas unitarias.

En otro estudio, Kale partió de compilaciones fallidas de dos repositorios desarrollados con agentes de programación. Reprodujo cada cambio en un contenedor separado. Cuando una fase fallaba, volvía a ejecutarla sobre la versión anterior al cambio. Si la versión previa superaba la prueba, el nuevo cambio había introducido el fallo. Si también fallaba, un desarrollador que revisara el historial tendría que buscar más atrás.

Aproximadamente siete de cada diez commits fallidos heredaban un problema previo. Entre los 38 que introdujeron un fallo, las comprobaciones locales habrían detectado 32 antes de subir los cambios. Los seis casos restantes describen un riesgo distinto al de la única prueba omitida en el registro anterior. Esta repetición examinaba con qué frecuencia el proceso completo advertiría a tiempo a un desarrollador a través de varios tipos de comprobaciones.

El equipo también introdujo deliberadamente 393 pequeños errores, incluidos cambios en comparaciones y condiciones de contorno. La batería completa detectó 186. Las pruebas seleccionadas capturaron 185 de ellos. Un lector que se fije solo en las dos últimas cifras podría pasar fácilmente por alto la brecha mayor: más de la mitad de los fallos artificiales sobrevivieron incluso cuando se ejecutaron todas las pruebas. Añadir una prueba más a la selección no puede detectar un error que ninguna prueba es capaz de reconocer.

## Adónde se van los minutos

Para comparar tiempos, Kale utilizó seis fusiones históricas del repositorio público de Cal.com. Los investigadores ejecutaron las pruebas en su propio entorno y Cal.com no participó en el ensayo. Una regla fijada de antemano eligió cinco de las seis fusiones, lo que limitó la posibilidad de escoger ejemplos especialmente favorables después de ver los tiempos.

El selector eligió entre uno y cinco archivos de unos 250. Tras tener en cuenta el análisis, la fase de pruebas se redujo entre un 86 % y un 91,6 %. Un desarrollador que esperara a que terminara toda la tarea habría notado una diferencia menor. Ambas vías seguían teniendo que instalar dependencias y preparar el entorno. Una vez incorporados esos pasos al cálculo, el ahorro bajó al 44,2 %.

Esa distinción importa cuando un agente de programación repite una comprobación varias veces en la misma máquina, porque es posible que ya tenga las dependencias instaladas. En cambio, un nodo nuevo en un servicio de integración continua puede tener que descargarlas en cada ejecución. La misma selección puede ahorrar una gran parte de una espera y una parte modesta de otra, aunque las pruebas en sí tarden exactamente lo mismo.

El 28 de noviembre, los dos repositorios del registro de Kale empezaron a dejar que DiffCI eligiera qué pruebas ejecutarían sus compilaciones habituales. Cada noche siguen ejecutando la batería completa y registran los fallos que las ejecuciones más cortas pasaron por alto. El 26 de noviembre, hizo falta esa segunda mirada al código para revelar el vínculo entre la página de una clínica y una prueba que la abría como un texto.

## Referencias

- DiffCI (2026). *DiffCI Core*. https://github.com/DiffCI/core
- Kale, A. (2026). *Change-aware test selection on cal.com*. https://diffci.com/case-studies/calcom
- Kale, A. (2026). *Two months of DiffCI on its own repositories*. https://diffci.com/case-studies/dogfood-record
- Kale, A. (2026). *Would DiffCI have caught agent-introduced CI breakage before the push?* https://diffci.com/case-studies/agent-breakage-replay
