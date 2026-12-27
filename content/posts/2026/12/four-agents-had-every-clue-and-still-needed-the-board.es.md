+++
title = "Cuatro agentes tenían todas las pistas y un tablero compartido ayudó"
slug = "cuatro-agentes-tenian-todas-las-pistas-tablero-compartido"
description = "Cuatro copias de un mismo modelo resolvieron 29 de 60 preguntas con un tablero compartido, frente a 18 cuando votaron de forma independiente. Ocultar el tablero mostró lo que ganaron los agentes al ver qué datos elegían sus compañeros."
tags = ["agents", "research"]
date = 2026-12-12T04:10:43+01:00
draft = false
+++

Cuatro agentes tenían que elegir un lugar de evacuación. Cada uno disponía de pruebas que analizar. Uno de ellos transmitió un dato sobre las pistas de aterrizaje: ya se habían despejado. Los cuatro eligieron la respuesta correcta en esa ejecución. Es un ejemplo fácil de entender: quien decide dónde aterrizar querría escuchar a quien tenía la información sobre las pistas.

Un resultado más difícil de explicar aparece más adelante en un informe del 11 de diciembre elaborado por Ben Burtenshaw y Kashif Rasul. En otro experimento, los investigadores entregaron a los cuatro agentes todas las pistas desde el principio. No quedaba nada que un agente pudiera contar a otro y que los demás no hubieran visto antes. Sin embargo, permitirles publicar pistas en un tablero compartido elevó el número de preguntas que el equipo respondió correctamente de 18 a 29 sobre 60.

## Qué entra en el tablero

Los investigadores utilizaron una versión de cuatro bits de Qwen3-4B, lo bastante pequeña como para ejecutarse en un equipo portátil. Cada agente correspondía a una conversación distinta con el mismo modelo. No había especialistas con distinto entrenamiento, ningún revisor privilegiado que conociera la respuesta ni documentos nuevos que llegaran a mitad de la tarea. El programa que ejecutaba el experimento guardaba la clave de respuestas y barajaba las opciones de la misma manera para todos los equipos que abordaban una misma pregunta.

HiddenBench se diseñó en torno a un problema conocido por cualquiera que haya asistido a una reunión: las pruebas que todos conocen pueden apuntar hacia un error verosímil, mientras que las menos difundidas pueden señalar en otra dirección. En una versión del experimento, cada agente disponía del material común y de pistas asignadas a su puesto. En la otra, todos partían con toda la información. Esta segunda configuración permite preguntarse qué aporta un mensaje más allá de entregar información a quien carece de ella.

Los investigadores dieron a cada integrante un máximo de cuatro tokens generados para señalar una pista o pasar turno. El programa copiaba la redacción original en el tablero, eliminaba las entradas duplicadas y rechazaba las referencias a pistas que el emisor no podía ver. Un agente podía llamar la atención sobre un dato, pero no adornar el texto, añadir un argumento largo ni usar el tablero para anunciar una respuesta segura.

El resto del cupo se destinaba al razonamiento privado y al voto final. Este detalle importa porque cuatro copias de un modelo pueden consumir fácilmente cuatro veces los recursos de una sola ejecución. En las sesenta preguntas reservadas para la evaluación, el límite total de generación para cada configuración era de 64 o 128 tokens. Los equipos de cuatro agentes se repartían ese total, mientras que el agente en solitario disponía de todo el cupo para sí mismo.

## El equipo que podía enviar pero no leer

La comparación más limpia recurrió a una segunda versión del tablero. El programa mantuvo exactamente las mismas decisiones sobre qué pistas enviar, descontó a los agentes el coste de tomar esas decisiones y dejó que cada uno conservara su propio intento de aportación. Después, ocultó el tablero ya compuesto antes de pedir las respuestas finales. Los agentes ya habían pagado el coste de la reunión; lo que perdieron fue la posibilidad de ver qué habían subrayado los demás.

Cuando todas las pistas estaban disponibles desde el principio, ese cambio redujo los aciertos del equipo de 29 a 17. Cuatro votantes independientes obtuvieron 18. Con el cupo mayor, un único agente que disponía de todas las pistas y de todos los tokens logró 24. Con ambos cupos, el tablero visible alcanzó 29. Esto ofrece una imagen bastante precisa del beneficio en este experimento: señalar un dato para que un compañero vuelva a leerlo podía cambiar el voto final.

Hay otra forma de contabilizar los intentos independientes. En lugar de aceptar la respuesta de la mayoría, un evaluador con acceso a la clave puede dar el punto al grupo siempre que al menos uno de sus integrantes acierte. Esa regla generosa elevó la puntuación del grupo independiente con pruebas compartidas a 21. Aun así, el equipo con tablero resolvió ocho preguntas más. Un procedimiento que se limitara a seleccionar la respuesta correcta entre esos cuatro intentos previos no habría podido llegar a 29.

El caso más intuitivo, en el que las pruebas se repartían entre los puestos, también arrojó un resultado menos limpio de lo que sugiere el ejemplo de la evacuación. Con el límite mayor, el tablero recuperó quince preguntas que los votantes habían fallado, pero también perdió cinco que los votantes sí habían resuelto. La diferencia neta es de diez aciertos adicionales. Para un equipo que diseña un proceso de revisión, conviene dejar constancia de esas cinco pérdidas: un mensaje que redirige la atención puede hacerlo hacia la pista equivocada.

## Qué podría medir un equipo de ingeniería

Los autores publicaron los *scripts* y los resultados registrados, incluidas las pistas seleccionadas y los votos finales. En su M3 Max de 64 GB, el ejercicio completo llevó unos cuarenta minutos tras la descarga del modelo. Un desarrollador puede inspeccionar primero una pregunta dos veces, con pruebas compartidas y divididas, y comparar la votación ordinaria con las respuestas producidas tras la entrega de los mensajes. El registro permite ver exactamente qué pudieron leer los agentes cuando sus respuestas divergieron.

Los controles abordan el coste de generar palabras, pero no resuelven el coste de la espera. Los agentes independientes pueden trabajar en paralelo, mientras que un equipo que consulta un tablero necesita terminar de elegir los mensajes antes de que nadie pueda leerlos. Un servicio con un plazo de respuesta también tendría que contabilizar esa pausa y el tiempo necesario para seleccionar el resultado final. Los presupuestos de tokens equivalentes responden a una pregunta más acotada y más reproducible.

El experimento empleó un solo modelo, un único conjunto de tareas de opción múltiple y un tablero que solo aceptaba referencias a datos ya presentes en el problema. Un equipo de software que deje a sus agentes intercambiar propuestas, resultados de pruebas y objeciones en formato libre estaría ensayando una intervención distinta. En este caso, se reservaron cinco preguntas para el desarrollo. Las sesenta restantes bastaron para revelar algo más preciso que una victoria general del trabajo en equipo: en algunos problemas, la pieza que faltaba era una segunda lectura de pruebas que habían estado ahí desde el principio.

## Referencias

- Burtenshaw, B. (2026). *Training swarms: scripts and recorded results*. https://huggingface.co/buckets/burtenshaw/training-swarms
- Burtenshaw, B., & Rasul, K. (2026). *When does it help to let a swarm talk?* https://huggingface.co/blog/training-swarms-part-2
- *HiddenBench: Assessing Collective Reasoning in Multi-Agent LLMs via Hidden Profile Tasks* (2025). https://arxiv.org/abs/2505.11556
