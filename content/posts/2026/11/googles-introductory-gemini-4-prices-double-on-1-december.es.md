+++
title = "Google duplica el 1 de diciembre los precios iniciales de Gemini 4"
slug = "google-duplica-los-precios-iniciales-de-gemini-4"
description = "El 1 de diciembre, los precios de lista de Gemini 4 Carbon y Argon pasarán de 2 y 10 dólares a 4 y 20 dólares por millón de tokens, tras tres semanas de tarifa de lanzamiento. Esa misma semana, usuarios de Antigravity, el agente de programación de Google, midieron un consumo de cuota cuatro veces mayor que nadie había anunciado. Ambos cambios afectan a quienes presupuestan su trabajo en tokens."
tags = ["business", "tools"]
date = 2026-11-30T03:12:00+01:00
draft = false
+++

El 26 de noviembre, un desarrollador que publica con el nombre de mascarenhas ejecutó dos veces la misma tarea desde un equipo con Fedora 45. Primero utilizó la versión 1.5.16 de Antigravity, el agente de línea de comandos de Google, y después la 1.5.17. Empleó un agente personalizado con Gemini 4 Neon y anotó cuánto descontaba cada ejecución de su cuota semanal. En la versión 1.5.16, un punto porcentual de la cuota cubría un uso equivalente a unos 6,00 dólares en la API. En la 1.5.17 cubría 1,50 dólares. La relación era de 4,001. El volumen de tokens era parecido: 740 de entrada y 2441 de salida con la versión antigua, frente a 737 y 3066 con la nueva. Lo que había aumentado era el precio por token, no el uso.

El desarrollador lo notificó como una regresión. Al día siguiente, un responsable de mantenimiento cerró la incidencia con estas palabras: «Es intencional, no es una regresión». Explicó que las conversaciones con agentes personalizados «se facturan como solicitudes de agentes personalizados, que consumen cuota a un ritmo superior al del agente predeterminado». La respuesta recibió unas 520 reacciones de pulgar hacia abajo.

## La tarifa que termina el 30 de noviembre

El cambio en Antigravity fue silencioso. El que afecta a la API de Gemini figura a la vista de todos en la página de precios de Google. Gemini 4 Carbon, el modelo de razonamiento más potente de la empresa, está disponible para todos los desarrolladores de pago desde el 10 de noviembre. Ese día, el registro de cambios describía el precio como «de lanzamiento»: 2,00 dólares por millón de tokens de entrada y 10,00 dólares por millón de tokens de salida «hasta el 30 de noviembre de 2026 inclusive». La página de precios ya indica qué viene después tanto para Carbon como para Gemini 4 Argon. Desde el 1 de diciembre, la entrada cuesta 4,00 dólares y la salida 20,00 dólares. La tarifa reducida por entrada en caché pasa de 0,10 a 0,20 dólares. Las modalidades Batch y Flex pasan de 1 y 5 dólares a 2 y 10, y Priority pasa de 3,60 y 18 a 7,20 y 36 dólares. Todos los precios se duplican.

Otros dos modelos de la familia quedan fuera de ese calendario. Gemini 4 Neon figura a 3 y 15 dólares y Gemini 4 Hydrogen a 1,50 y 7,50 dólares, sin fecha de vencimiento en ninguno de los casos. A partir del 1 de diciembre, Carbon y Argon costarán más por token que Neon, justo al revés que antes.

## Qué se obtiene por un token

El precio por token dice poco sobre la factura, como reconoce la documentación de Google. Carbon «consume más tokens de razonamiento por turno que Argon en tareas complejas», y esos tokens se facturan como salida. La guía de migración recomienda a quienes vienen de Argon mantener el nivel de razonamiento medio, el predeterminado, salvo que su carga de trabajo exija más. Al anunciar la disponibilidad general de Carbon, Google presentó Argon como la «opción ideal para la mayoría de las tareas de ingeniería de software y trabajo intelectual» y dijo que Carbon estaba pensado para tareas «que ponen a prueba los límites de la inteligencia de un modelo». Google también afirma que el costo por tarea es inferior al del siguiente mejor modelo externo en las pruebas comparativas que citó. Las cifras son de la propia empresa y la página no aclara si se calcularon con el precio de lanzamiento.

Para hacer cuentas, el detalle importa. Un equipo que en noviembre trasladó una carga de trabajo de Argon a Carbon pagó la misma tarifa por token, pero consumió más tokens por turno. En diciembre se suma la duplicación de esa tarifa. Ni la lista de precios ni la documentación cuantifican el efecto combinado para una carga concreta, y esa es la cifra que hace falta para elaborar un presupuesto. La única forma de averiguarla es ejecutar la carga en ambos modelos y consultar el medidor.

## El medidor dentro del producto

El hilo de Antigravity muestra la otra mitad del problema. Muchos desarrolladores ni siquiera pagan por token. Pagan una suscripción con una cuota semanal y otra de cinco horas. No se publica cuántos tokens representa cada punto porcentual. Si cambia esa equivalencia, la página de precios no lo muestra. Lo que se ve es un indicador que baja más rápido.

Así lo describen los mensajes posteriores. Un usuario escribió que la cuota de cinco horas se agotó en 45 minutos en lugar de las cuatro o cinco horas habituales. Otro habló de diez minutos. Varios dijeron que el cambio no figuraba en ninguna nota de versión y uno enlazó una carta abierta que pedía a Google anunciar los cambios de cuota antes de aplicarlos. En Windows, un usuario observó un consumo de unas 1,05 veces el habitual en vez de cuatro veces más. En un proyecto Enterprise Plus, otra persona comprobó que los agentes personalizados y el predeterminado descontaban la misma cuota por token en la versión 1.5.20. Las muestras son pequeñas y el efecto podría depender del plan, la plataforma y la versión. El responsable confirmó que los agentes personalizados consumen cuota a un ritmo mayor, pero no indicó cuál. El factor de 4,00 de mascarenhas es la medición de una sola persona con un plan de consumo.

El responsable aconsejó ejecutar la herramienta sin la opción `--agent` y colocar las instrucciones en AGENTS.md, GEMINI.md o en habilidades. Esta alternativa solo funciona porque la tarifa del agente predeterminado sigue igual. Cambió el precio de la función, aunque la función siguiera siendo la misma.

## Dos formas de cambiar un precio

Los dos episodios muestran cómo cambian los costos de los desarrolladores en este mercado. Una modificación se anuncia con semanas de antelación en una página de precios, con fecha y producto concretos. Es la más honesta de las dos y aun así afecta al equipo que diseñó un flujo de trabajo cuando la tarifa era baja. La otra consiste en un multiplicador dentro de una herramienta cliente. Lo descubrió alguien con una hoja de cálculo, un responsable lo confirmó a posteriori y, según los testimonios del hilo, faltaba en las notas de versión.

Ninguna de las dos situaciones es inusual. Los precios de lanzamiento buscan atraer usuarios y el proveedor puede retirarlos en la fecha anunciada. Que una factura suba porque se usa más el producto es distinto de que suba porque el proveedor cambió la tarifa, y el suscriptor carece de un instrumento para distinguir las dos causas. Un usuario del hilo preguntó cómo se supone que puede presupuestar alguien si el precio de los tokens cambia sin aviso. El 1 de diciembre, el primero de estos precios se duplica en una fecha que Google comunicó de antemano. El segundo puede volver a cambiar sin que haya fecha alguna.

## Referencias

- Google. (2026). *Gemini Developer API pricing*. https://ai.google.dev/gemini-api/docs/pricing
- Google. (2026). *Gemini API changelog*. https://ai.google.dev/gemini-api/docs/changelog
- Google. (2026). *What's new in Gemini 4 Carbon*. https://ai.google.dev/gemini-api/docs/whats-new-gemini-4-carbon
- Google. (2026). *Gemini 4 Carbon is now available*. https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/
- mascarenhas et al. (2026). *agy acp --agent custom-agent consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16*, issue 1890, google-antigravity/antigravity-cli. https://github.com/google-antigravity/antigravity-cli/issues/1890
