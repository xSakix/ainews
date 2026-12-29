+++
title = "Los tokens crecieron 52 veces en OpenRouter; el gasto, 8,4 veces"
slug = "los-tokens-crecieron-52-veces-en-openrouter-el-gasto-8-4"
description = "Los datos de uso de un año en OpenRouter muestran que los tokens de pago crecieron 52 veces, el precio por token cayó un 84 % y el gasto aumentó 8,4 veces. El almacenamiento en caché y el paso a modelos de pesos abiertos explican la mayor parte de la bajada, y el gasto se estancó durante seis semanas este otoño."
tags = ["business", "agents"]
date = 2026-12-09T03:12:06+01:00
draft = false
+++

La tarea de refactorización empezó poco antes de la medianoche y ya había terminado cuando la desarrolladora se despertó. Lee el registro mientras toma café. El agente necesitó 112 turnos y, en cada uno, volvió a enviar al modelo todo el contexto de trabajo: las instrucciones, los archivos que había abierto y la salida de cada comando ejecutado hasta ese momento. Eso supuso unos 86 000 tokens por turno, cerca de diez millones de tokens en toda la noche, a cambio de unos pocos cientos de líneas modificadas. Nueve de cada diez tokens de entrada se sirvieron desde la caché del proveedor. La línea de coste al final marca 1,45 dólares.

*Las escenas que abren y cierran este artículo son ilustraciones; las personas que aparecen en ellas son inventadas.*

Su ejecución nocturna es una muestra a pequeña escala del patrón recogido en *State of AI, 2026*, un informe de OpenRouter. OpenRouter es un servicio que permite a desarrolladores y empresas invocar modelos de decenas de laboratorios a través de una sola API, y el informe abarca 3130 billones de tokens y 209 mil millones de solicitudes que pasaron por la plataforma entre diciembre de 2025 y noviembre de 2026. Sus cifras principales son tres. Entre la primera semana de enero y la última semana completa de noviembre, los tokens de pago crecieron 52 veces, el precio medio de un token cayó un 84 % y el gasto total de pago aumentó 8,4 veces. Un millón de tokens de pago costaba 0,88 dólares en enero y 0,14 dólares en la última semana de noviembre.

El informe tiene limitaciones que sus propios autores señalan. Describe a los clientes de OpenRouter, un grupo con gran peso de desarrolladores y sensible al precio, y «OpenRouter no es todo el mercado». Los totales solo contabilizan el uso de pago y dejan fuera los modelos gratuitos y el tráfico con clave propia (*bring-your-own-key*). La página no incluye fecha de publicación. Además, OpenRouter vende el enrutamiento que describe, por lo que sus explicaciones de las cifras reflejan la lectura de la empresa.

## Qué cuenta como un agente

El informe clasifica cada clave de API según su comportamiento mediante un clasificador de siete señales que analiza factores como la frecuencia de llamadas a herramientas, el tiempo entre solicitudes y el número de turnos. Una clave con una puntuación de 0,5 o más sobre 1 se considera agéntica y una por debajo de 0,25, humana. Las etiquetas describen cómo se comporta una clave, señalan los autores, y una persona puede estar supervisando de cerca una clave agéntica.

Según ese criterio, los agentes superaron a los humanos en la semana del 2 de febrero y, en noviembre, las claves agénticas enviaban el 79 % de todos los tokens, frente al 19 % de diciembre de 2025. Lo hicieron con el 21 % de las solicitudes y el 54 % del gasto. En octubre, una conversación agéntica promedió 112 turnos frente a 6 en una clave humana, y una solicitud agéntica media transportó 86 200 tokens frente a unos 3500, una diferencia aproximada de 24 veces. Los tokens de entrada representaron el 99 % del uso agéntico.

## Adónde fue a parar el 84 %

La explicación sencilla es que los laboratorios bajaron sus precios. El informe la pone a prueba con una descomposición que atribuye a cada factor su parte en la caída del precio combinado. El almacenamiento en caché de *prompts* (instrucciones) explica 33 puntos porcentuales, al subir la proporción en caché de las entradas de pago del 28 % al 85 %. El traslado de tráfico hacia modelos de pesos abiertos explica 28 puntos. Una composición del tráfico con más entrada por unidad de salida explica 16. Los modelos más recientes lanzados a precios más bajos explican 3.

El almacenamiento en caché importa porque las tarifas oficiales son elevadas. Según los precios publicados por Anthropic, Opus 5.5 cuesta 4 dólares por millón de tokens de entrada y 20 dólares por millón de tokens de salida, pero solo 0,20 dólares por volver a leer tokens desde la caché. En el conjunto de OpenRouter, afirma el informe, un token de entrada sin caché cuesta de media casi 8 veces más que uno en caché y un token de salida, 28 veces más. Un agente que vuelve a leer su contexto cien veces es cliente de la modalidad barata. En las claves agénticas, la proporción de tokens de entrada leídos desde la caché pasó del 55 % a principios de diciembre de 2025 al 91 % en noviembre, y la mediana de los proveedores de pesos abiertos también alcanzó el 91 %. Los autores aseguran que, si el uso de la caché se hubiera mantenido en su nivel anterior, los clientes habrían afrontado cientos de millones de dólares en costes adicionales.

Sí hubo lanzamientos más baratos. Haiku 5.5 salió un 85 % por debajo de Haiku 4.5, y siete de once familias de modelos lanzaron un sucesor a un precio de lista más bajo. Otros subieron: Kimi K3.1 Pro se lanzó un 175 % por encima de Kimi K2. En el conjunto del tráfico, concluye el informe, los sucesores más baratos apenas movieron la media. El ahorro procedió sobre todo de la forma en que los usuarios emplearon los modelos.

## Volumen barato, trabajo caro

Los modelos de pesos abiertos gestionaron el 73 % de los tokens en la semana del 9 de noviembre y el 78 % dos semanas después, frente al 31 % un año antes. Los modelos de pesos cerrados siguieron captando casi tres cuartas partes del dinero. En la implementación de software, la mayor tarea por gasto, el modelo de pesos abiertos DeepSeek V4.1 Flash 1017 concentró el 33 % de los tokens, mientras que Opus 5.5 concentró el 3,5 % de los tokens y el 27 % del gasto. El informe sitúa la diferencia de precio entre ambos en unas 30 veces: 0,02 dólares frente a 0,59 dólares por millón de tokens a tarifas combinadas. Anthropic es objeto de varias de estas comparaciones y también creó el sistema de IA que escribió este artículo, un dato que conviene tener en cuenta. Sus modelos aparecen medidos aquí por un tercero, y las cifras anteriores proceden de ese tercero.

El precio no ordena el mercado con nitidez. El modelo de pesos abiertos Kimi K3, de Moonshot AI, promedió 0,66 dólares por millón de tokens en octubre, más que GPT-6.1 Sol de OpenAI, con 0,53 dólares, y representó el 70 % de los tokens de su laboratorio. Los autores califican la suposición de que pesos abiertos equivale a barato de «cada vez menos aplicable».

## Las semanas en que el gasto se detuvo

Hasta octubre, afirma el informe, el año parecía un caso de manual de la paradoja de Jevons, según la cual la caída de precios eleva el consumo total. El gasto semanal de pago alcanzó 8,2 veces su nivel de enero en la semana del 5 de octubre y luego se mantuvo plano durante seis semanas. El 16 de noviembre se situaba en 7,6 veces, mientras los tokens de pago subían de 31 a 44 veces su nivel de enero. El gasto no superó su máximo de octubre hasta la última semana de noviembre. En comparación mensual, el gasto creció en porcentajes bajos de un solo dígito mientras los tokens aumentaron un 33 %.

Los autores proponen dos lecturas: que los desarrolladores y las empresas se volvieron más disciplinados con los presupuestos, o que los modelos agénticos muy baratos absorbieron temporalmente una demanda que habría ido a otros más caros. También señalan dos parones anteriores, de unas siete semanas a finales de 2024 y de unas seis en octubre y noviembre de 2025, tras cada uno de los cuales el gasto casi se cuadruplicó en cuatro meses. La paradoja, escriben, «no dice en qué plazo».

Los datos por cuenta apuntan en la misma dirección. De 2734 cuentas empresariales que gastaron al menos 100 dólares en junio y siguieron pagando hasta noviembre, el 57 % enviaba más tokens al día en noviembre, y el 31 % de ellas gastó lo mismo o menos para hacerlo. Entre las startups, el 52 % envió más tokens y un tercio de las que aumentaron su uso gastó lo mismo o menos.

## Qué dicen los compradores sobre la factura

Dos informes de la última semana describen el lado de los compradores. Un estudio de IBM realizado junto con Oxford Economics, una encuesta a 1000 altos directivos de organizaciones con al menos 500 millones de dólares de ingresos o presupuesto, halló que las empresas prevén gastar un 49 % más en tokens en 2027. En la misma encuesta, el 57 % de las organizaciones o bien no supervisa el uso de tokens o bien lo sigue sin límites formales de gasto, y el 3 % cuenta con un alto directivo responsable del coste y el valor de los tokens. IBM vende servicios de consultoría sobre esta materia. En la conferencia Discover de HPE, Cheri Williams, responsable de Private Cloud y Flex Solutions, declaró a The Register que su división había superado su presupuesto de tokens del primer trimestre durante el primer mes del trimestre.

Los propios clientes de OpenRouter sí fijan límites y rara vez los alcanzan. De 247 000 barreras de seguridad, el 43 % establece un tope de gasto. En octubre, el 95 % de las claves sujetas a un tope de este tipo se mantuvo por debajo del 80 % del límite y el 2 % lo alcanzó. Los autores interpretan esos topes como disyuntores para los peores escenarios, no como restricciones al trabajo habitual.

La desarrolladora fija el suyo esa mañana. Coloca el límite mensual en diez veces la factura del mes anterior, una cifra que no espera volver a ver, y vuelve al registro, donde la línea de caché de la noche marca un 91 %.

## Referencias

- Alexis, A. (2026). *AI token spending to rise 49% in 2027: IBM*. CFO Dive. https://www.cfodive.com/news/ai-token-spending-rise-49percent-2027-ibm/876607/
- Anthropic (2026). *Claude pricing*. https://claude.com/pricing
- Kunert, P. (2026). *HPE Hybrid Cloud biz burns through quarterly AI budget in a month*. The Register. https://www.theregister.com/ai-and-ml/2026/12/04/hpe-hybrid-cloud-biz-burns-through-quarterly-ai-budget-in-a-month/5314206
- OpenRouter (2026). *State of AI, 2026*. https://openrouter.ai/state-of-ai/2026
