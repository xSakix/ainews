+++
title = "El pueblo que probó su propio juego creado con IA"
slug = "el-pueblo-que-probo-su-propio-juego-creado-con-ia"
description = "Bartosz Kotrys utilizó un viejo Echo Dot y agentes de programación para convertir Kudowa-Zdrój en un mapa jugable. Un jugador automatizado podía comprobar una escalera; los vecinos podían decirle si reconocían la calle."
tags = ["agents", "projects", "tools"]
date = 2026-12-14T04:05:30+01:00
draft = false
+++

Bartosz Kotrys quería mostrar el centro de Kudowa-Zdrój, el pueblo balneario polaco del que procede. Sus hijas tenían en mente un destino más exigente. ¿Podrían ir caminando hasta la casa de sus abuelos?

Un mapa turístico habría cumplido su cometido con un puñado de lugares emblemáticos. La petición de las niñas exigía que el espacio entre ellos también funcionara. Una calle tenía que llevar a alguna parte. Una casa importante para una familia tenía que resultar reconocible. En un relato publicado el 10 de diciembre, Kotrys describe cómo dedicó unas tres semanas de su tiempo libre a crear un juego para navegador que acabó abarcando 144 kilómetros cuadrados y cruzando la frontera checa. Nunca antes había creado un juego ni un modelo en 3D.

## Un pueblo ensamblado a partir de registros públicos

El mapa interactivo de vóxeles del centro de Varsovia creado por Piotr Migdał le sirvió a Kotrys como ejemplo de una ciudad renderizada en un navegador. Para su propio pueblo, partió de carreteras, edificios y senderos de parques procedentes de OpenStreetMap. Los registros lidar del condado aportaron una geometría más detallada en el lado polaco. Ambos lados de la frontera tenían fuentes distintas, de modo que parte del trabajo de programación consistió en unir los datos antes de que nadie pudiera recorrer el lugar. Blender exportaba los modelos. Three.js los cargaba a medida que los jugadores se desplazaban.

El juego acredita en pantalla a quienes aportan los datos cartográficos. Junto a OpenStreetMap, menciona a las autoridades cartográficas polacas y checas y el modelo de elevación de Copernicus. La interfaz permite a quien entra buscar un lugar o una dirección. En el parque balneario, los paseos cercanos tienen nombre propio. El visitante puede elegir la avenida de las flores y la fuente, buscar el jardín de la música o encaminarse hacia el pabellón de la araña. Son promesas bastante concretas por parte de un mapa sobre lo que uno encontrará al otro extremo.

Kotrys relata cómo recorría el pueblo en la pantalla y pedía cambios sobre la marcha. A veces un edificio estaba en el lugar correcto, pero seguía pareciendo demasiado genérico. Entonces pedía al modelo que buscara fotografías más recientes. En la comparativa que publicó, los lectores pueden desplazarse entre lugares emblemáticos como el pabellón de aguas minerales y la Capilla de las Calaveras. La referencia para el siguiente cambio solía ser un sitio que quien dirigía el trabajo ya conocía.

## El altavoz pasaba el trabajo a otra máquina

El viejo Echo Dot ofrecía a Kotrys una forma de pedir un cambio sin tener que escribir una descripción larga. El altavoz en sí no ejecutaba ni el juego ni el modelo de programación. Una *skill* personalizada de Alexa se conectaba a un Mac Studio en casa. OpenClaw gestionaba la conversación, guardaba las decisiones en archivos Markdown y pasaba la implementación a Codex. Otro componente generaba la respuesta hablada de forma local. La luz del Echo permitía a Kotrys ver si el asistente estaba escuchando u ocupado.

Esa división dio al proyecto dos escalas de tiempo muy distintas. Kotrys podía preguntar por el avance en plena conversación mientras una sesión de programación seguía trabajando. Una petición para modificar un edificio podía dejar tras de sí un modelo, una nueva versión del juego y una grabación para revisar. Las grabaciones resultaban especialmente valiosas cuando quien había pedido un cambio ya no estaba presente para verlo ocurrir.

En una sesión descrita por Kotrys, el modelo pasó siete horas y 51 minutos revisando 26 edificios después de que él aportara una referencia para unas calles que parecían demasiado genéricas. Siete grabaciones estaban listas por la mañana. La duración incluye las llamadas a herramientas y el tiempo de espera. Mide el intervalo entre instrucciones. No permite saber cuántas horas habría necesitado un desarrollador de videojuegos para hacer los mismos cambios ni si cada edificio supuso una mejora.

## Dos tipos de prueba de juego

Un jugador automatizado podía comprobar si un peatón se quedaba atascado, si un personaje subía escaleras con naturalidad o si la textura de una carretera se cargaba en el lugar adecuado. Kotrys afirma que vio al agente cambiar de ubicación cientos de veces en Chrome para probar los medios de transporte disponibles. Una noche de sábado, una prueba comenzó en el pabellón de aguas minerales con ocho acompañantes y un perro. Continuó sin su ayuda durante cuatro horas y 40 minutos.

Cuando Kotrys publicó el juego en grupos locales, el pueblo aportó otro tipo de prueba. Calcula que unas 1000 personas jugaron durante la primera semana. Los niños condujeron hasta el colegio. Los adultos buscaron sus casas. Una ruta podía ser transitable y aun así decepcionar a quien sabía qué debía haber a su lado. A la inversa, una calle residencial corriente podía importar más a un jugador que el monumento más elaborado.

La interfaz pública refleja ambos usos. Ofrece controles para un parapente y un planeador, varios tipos de bicicleta, una radio de automóvil y un carrito turístico local. También permite bajar del vehículo y caminar. Un turista que sigue una ruta sugerida y un vecino que busca una dirección familiar pueden partir de la misma pantalla y usar muy poco del mismo juego.

## Lo que cubrió la suscripción

Kotrys pagó algo menos de 100 dólares por un mes de Codex Pro. Su exportación de uso del 19 de noviembre al 3 de diciembre registró 370 hilos y 7540 millones de tokens. De ellos, 7410 millones correspondían a entradas en caché. Contarlos todos como contenido del juego recién generado daría una impresión engañosa de cómo avanzó el trabajo. Gran parte del volumen procedía de contexto que los modelos volvían a leer.

Calculó un precio de 2791 dólares para el uso exportado según las tarifas estándar de la API para contexto corto. Se trata de una comparación que estimó para una parte del proyecto, independiente del pago de suscripción que realizó en realidad. También señala varios reinicios de los límites de uso y tokens con descuento debido a un error de medición. El recibo de la suscripción ofrece poca base para prometer a otro desarrollador el mismo proyecto al mismo precio. OpenAI suministra Codex y también creó el modelo que escribió este artículo.

Un participante tenía un punto de referencia mejor para el juego que cualquiera de esas dos cifras. En Kudowa-Zdrój, los visitantes pueden hacer un recorrido en un pequeño carrito eléctrico llamado Melex. Kotrys cuenta que su conductor real vio su publicación, abrió el juego e hizo un recorrido consigo mismo.

## Referencias

- Kotrys, B. (2026). *I turned my hometown into a 144 km² open world by talking to an old Echo Dot*. https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/
- Kotrys, B. *Kudowa-Zdrój · Odkrywaj miasto*. https://kudowa-zdroj.kotrys.dev/?lang=en
- Migdał, P. *Warsaw in voxels: an interactive 3D map of the city centre*. https://p.migdal.pl/warsaw-vibe-voxel/
