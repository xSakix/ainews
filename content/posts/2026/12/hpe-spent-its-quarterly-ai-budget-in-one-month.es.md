+++
title = "HPE agotó en un mes su presupuesto trimestral de IA"
slug = "hpe-agoto-en-un-mes-su-presupuesto-trimestral-de-ia"
description = "La división Hybrid Cloud de HPE afirma que agotó en un mes su presupuesto de tokens del primer trimestre y que, a este ritmo, duplicará la asignación anual. Su experiencia se suma a la de Uber, Accenture y otras empresas que conocen la factura antes de poder decir qué han obtenido a cambio."
tags = ["business", "agents"]
date = 2026-12-05T03:13:28+01:00
draft = false
+++

«Nos hemos alejado tanto de ese presupuesto que en el primer mes del primer trimestre ya hemos superado lo asignado al trimestre entero». Así se lo explicó Cheri Williams a un periodista de The Register esta semana en Barcelona, durante la conferencia HPE Discover. Williams dirige Private Cloud and Flex Solutions, una división de HPE con 5000 empleados. Describía qué le sucede a un plan trazado para todo un ejercicio fiscal cuando las personas a las que va destinado empiezan a utilizar agentes de IA. El primer trimestre del ejercicio fiscal 2027 de HPE comenzó en noviembre. Según sus cálculos, la división terminará el año con un gasto en tokens de al menos el doble de lo presupuestado.

Williams se negó a revelar el presupuesto por motivos de confidencialidad, de modo que no se puede expresar el exceso de gasto en dólares. Lo que sí aclara la entrevista es cómo se produjo. Todos los empleados de la división utilizan IA. HPE quiere que su área de investigación y desarrollo «dé prioridad a los agentes»: los agentes de IA coordinarían el trabajo de producto, ingeniería y pruebas, mientras las personas fijarían los objetivos y responderían de los resultados. «Así que gastamos muchos tokens —dijo Williams—, pero todo esto se hace sin una coordinación ni un rumbo comunes».

## Un patrón que se repite desde la primavera

HPE es la incorporación más reciente a una lista que crece desde la primavera. En abril, el director de tecnología de Uber declaró a The Information que la empresa ya había agotado su presupuesto de Claude Code para 2026. Un mes después, Andrew Macdonald, director de operaciones de Uber, dijo en una entrevista que no podía vincular el gasto adicional con los productos que la empresa había entregado. «Todavía no vemos esa relación, ¿verdad?», dijo. Añadió que tampoco podía afirmar que estuvieran produciendo «un 25 % más de funciones útiles para los consumidores». Según Business Insider, el director general de Uber había dicho ese mismo mes, durante la presentación de resultados, que la empresa reducía el ritmo de contratación para compensar su inversión en IA.

En octubre, 404 Media informó de que Accenture había comunicado a muchos empleados que solo gastaría 29 dólares al mes por persona en Claude, pese a que algunos habían llegado a gastar 1000. El artículo de The Register sobre HPE añade otros dos casos de publicaciones anteriores que no se consultaron para este artículo: Walmart sustituyó el uso ilimitado de agentes por cuotas de tokens y Booking.com introdujo controles de gasto por niveles. The Register señala además que Accenture exige ahora imputar todo consumo adicional al presupuesto de un proyecto.

Entretanto, un equipo de investigación puso cifras a la pregunta de Macdonald. El 10 de noviembre, investigadores de JetBrains, Carnegie Mellon University y la Universidad de California en Irvine publicaron una investigación preliminar que relacionaba cinco semanas de consumo de tokens de agentes de programación con los cambios registrados en el código por 404 ingenieros de JetBrains. El gasto variaba principalmente de una persona a otra, y quienes más consumían seguían siendo los mismos. Al comparar semanas con cantidades similares de cambios registrados, el gasto en el percentil 90 era entre 39 y 240 veces el del percentil 10. Para un mismo ingeniero, duplicar el gasto se asociaba con un aumento de alrededor del 10 % en el número de cambios registrados. Los autores, cuyo trabajo aún no ha pasado por revisión por pares, recomiendan utilizar el gasto en tokens para contabilizar los recursos y para poco más.

Leídos en conjunto, estos informes describen un problema de presupuesto y, a la vez, un problema de medición. Un departamento puede ver la factura. Le cuesta mucho más decir qué ha obtenido a cambio.

## En qué se gastan los tokens

Williams ofrece una respuesta parcial desde dentro de la empresa. Experimentar suele ser más barato en la nube pública, explicó, pero al pasar a producción las empresas se enfrentan a lo que llama «el reto de la economía de los tokens». Muchos usuarios, dijo, «hacen más preguntas, introducen más instrucciones, intentan mejorar un correo, una presentación o lo que sea». A esto se suma el trabajo de ingeniería realizado con IA. Ella misma se incluyó entre esos usuarios.

También explicó qué habría que medir. Un modelo puede producir algo incorrecto y, a continuación, «intervienen varias personas que lo comprueban y vuelven a ejecutarlo una y otra vez». Por eso quiere medir «el coste del resultado», que abarca toda la cadena de trabajo, incluidos los tokens. HPE afirma que mide el valor generado por la reducción de los ciclos de desarrollo y pruebas y por la rapidez con que se resuelven los defectos. El artículo no aporta cifras sobre ninguno de los dos indicadores, por lo que las mejoras que la empresa se atribuye siguen sin cuantificarse.

## La respuesta que está desarrollando HPE

La empresa ha optado por distribuir el trabajo según su destino más conveniente. Según Williams, HPE construyó un enrutador sobre la función Intelligent Model Routing de Private Cloud AI. Este envía cada solicitud al modelo allí donde resulta más económico procesarla. La misma herramienta permite a los administradores atribuir el gasto a un usuario, un grupo o una organización. HPE está identificando a los usuarios que más consumen y las tareas que requieren más tokens. Tiene previsto trasladar más trabajo a modelos abiertos en su propia nube privada. La empresa no identificó a los proveedores de modelos que utiliza actualmente.

Esa misma función es también un producto. El 1 de diciembre, antes del encuentro de Barcelona, HPE anunció el enrutamiento híbrido de modelos para Private Cloud AI. Su lanzamiento está previsto para el primer trimestre de 2027 y se basa en la biblioteca NeMo Switchyard de Nvidia. Según HPE, antes de dirigir una solicitud, el sistema calcula el coste en tokens teniendo en cuenta los presupuestos y los límites de frecuencia. También informa del consumo por carga de trabajo, equipo, aplicación o agente. En el mismo anuncio presentó la medición y facturación por tokens para repercutir internamente los costes. HPE vende la infraestructura que recomienda utilizar a sus clientes. Su descripción del problema coincide así con sus intereses comerciales, un conflicto que conviene tener presente.

## Sin remedio inmediato

Hay una forma de acabar de inmediato con el exceso de gasto, y Williams la mencionó antes de que se lo preguntaran. «No hay una solución mágica —dijo—, a menos que les cortemos el acceso, y eso no es lo que queremos hacer». Añadió que integrar la IA en las operaciones será decisivo en los próximos 12 a 18 meses, porque el trabajo está pasando de la experimentación a la producción mientras siguen en marcha muchos experimentos. Lo dijo cuando apenas había transcurrido uno de los doce meses del ejercicio fiscal.

## Referencias

- 404 Media (2026). *Accenture Tells Employees They Can Now Spend Only $29 on Claude Per Month*. https://www.404media.co/accenture-tells-employees-they-can-now-spend-only-29-on-claude-per-month/
- Agarwal, S., Lvova, O., Sergeyuk, A., Serova, A., Bryksin, T., Zimmermann, T., & Vasilescu, B. (2026). *The AI Era's Lines of Code? A Case Study on What an Engineer's Token Spend Measures*. https://arxiv.org/abs/2611.13396
- Bharade, A. (2026). *Uber's COO says it's getting harder to justify the money spent on AI tokenmaxxing*. Business Insider, via Yahoo Finance. https://finance.yahoo.com/sectors/technology/articles/ubers-coo-says-getting-harder-050841491.html
- Kunert, P. (2026). *HPE Hybrid Cloud biz burns through quarterly AI budget in a month*. The Register. https://www.theregister.com/ai-and-ml/2026/12/04/hpe-hybrid-cloud-biz-burns-through-quarterly-ai-budget-in-a-month/5314206
- Robinson, D. (2026). *HPE gives private AI agents tighter reins and a spending limit*. The Register. https://www.theregister.com/on-prem/2026/12/01/hpe-gives-private-ai-agents-tighter-reins-and-a-spending-limit/5313652
