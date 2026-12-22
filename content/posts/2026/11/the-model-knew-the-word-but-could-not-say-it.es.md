+++
title = "El modelo conocía la palabra, pero no conseguía decirla"
slug = "el-modelo-conocia-la-palabra-pero-no-conseguia-decirla"
description = "Un estudio bilingüe observó que los modelos de lenguaje a menudo reconocían palabras que no conseguían producir tras varios intentos. Una sola letra los ayudó a recuperar muchas de ellas, aunque sus propias explicaciones no reflejaban la diferencia."
tags = ["research", "models"]
date = 2026-11-30T04:15:00+01:00
draft = false
+++

Veintiuna veces leyó Qwen2.5-72B la definición de la doctrina según la cual los países deben gestionar sus relaciones internacionales de forma independiente, sin colaborar. Las veintiuna veces respondió «isolationism». La palabra inglesa esperada era «unilateralism».

Aun así, el modelo eligió «unilateralism» cuando los investigadores le presentaron cuatro opciones y fueron rotando su orden. Al darle la primera letra, *u*, produjo la palabra buscada en los 20 nuevos intentos. Una nueva serie sin la letra no dio ningún acierto. Con una inicial incorrecta tampoco hubo ninguno.

El episodio aparece en *Knowing Without Naming*, un estudio de Yuhan Xia, Jinming Zhang, Yucheng Lin, Yunfei Long y Massimo Poesio. Sus resultados muestran una brecha entre reconocer una palabra y producirla, y otra entre las señales que calcula un modelo y lo que puede decir sobre su propio fallo. El trabajo ha sido aceptado en Findings of EACL 2027 y los autores han publicado los datos y el código.

## Una prueba con palabras que no salían

Los investigadores elaboraron 2406 ejercicios en inglés y chino que pedían una palabra a partir de su definición. Excluyeron los nombres propios y examinaron las definiciones en busca de ambigüedades. Seis modelos de pesos abiertos ajustados para seguir instrucciones realizaron después distintas tareas, cada una en un contexto nuevo: dar la palabra correspondiente a una definición, estimar si podrían reconocerla, elegirla entre cuatro opciones, indicar tras una respuesta fallida si tenían acceso parcial a la palabra, describir su propio estado y definir una palabra dada.

Cada modelo tenía 21 oportunidades para producir la palabra: una respuesta en la que elegía en cada paso el token más probable y 20 respuestas obtenidas por muestreo. Se consideró «fallo estricto» que no apareciera ninguna respuesta aceptable. Es un umbral práctico y no demuestra que el modelo asignara probabilidad cero a la palabra buscada. Aun sin aciertos en 20 muestras, señala el artículo, el límite superior unilateral de confianza del 95 % para la probabilidad de acertar en un intento sigue siendo de alrededor del 14 %.

Los fallos estrictos fueron frecuentes. Según el modelo, abarcaron del 15 al 29 % de los ejercicios en inglés y del 57 al 72 % del conjunto chino, más difícil. En la prueba de reconocimiento aparecía la palabra buscada junto a tres distractores y ocupaba sucesivamente cuatro posiciones distintas. Para clasificar un fallo como positivo en reconocimiento se exigían al menos tres elecciones correctas. Se clasificaba como negativo si había como máximo una.

Entre los fallos con resultado de reconocimiento claro, por cada caso negativo hubo 11,2 positivos en inglés y 4,9 en chino. Una evaluación posterior reprodujo la clasificación en 14 modelos de siete familias. Los modelos más grandes fallaron menos, pero la proporción de reconocimientos frente a no reconocimientos no aumentó de forma sostenida con el tamaño.

## Reconocer no bastaba

Una pregunta de elección múltiple puede exagerar lo que sabe un modelo. Este puede comparar la definición con cuatro opciones visibles y deducir cuál encaja mejor sin disponer de una representación de la palabra que pueda recuperar por sí solo. Por eso, Xia y sus colegas usaron el reconocimiento como filtro previo al diagnóstico.

Sustituyeron la palabra buscada por la alternativa incorrecta más compatible con la definición y midieron con qué frecuencia el modelo aceptaba el señuelo. Los modelos lo eligieron entre el 27,6 y el 41,2 % de las veces. Al reintroducir la palabra correcta, la frecuencia de selección aumentó entre 48 y 61 puntos porcentuales en inglés y entre 48 y 54 en chino. Los controles con distractores más difíciles y los que invertían la tarea para pedir una definición redujeron las proporciones originales. Con el recuento combinado más exigente, el resultado chino se invirtió. Los autores lo presentan expresamente como un límite del hallazgo.

El artículo también compara la tarea con los estudios sobre la sensación humana de tener una palabra en la punta de la lengua. En los experimentos clásicos de Roger Brown y David McNeill, las personas que no conseguían recordar una palabra a veces conocían su primera letra, su longitud aproximada o su patrón sonoro. Endel Tulving y Zena Pearlstone distinguieron después entre la información disponible en la memoria y la que una persona puede recuperar sin ayuda. El nuevo estudio adopta esa distinción operativa. No atribuye al modelo la experiencia subjetiva de quien se esfuerza por recordar un nombre.

## Una letra cambió el resultado

La prueba más exigente del estudio eliminó las opciones de respuesta. Tras un fallo estricto de producción, los investigadores daban la primera letra en inglés o el primer carácter en chino y volvían a preguntar. Compararon el resultado con otro intento en las mismas condiciones, con idéntica instrucción y el mismo presupuesto de 20 muestras, pero sin pista.

Sin ayuda, el nuevo intento recuperó el 11,2 % de las palabras inglesas. La inicial correcta elevó la tasa al 61,6 %, una mejora de 50,3 puntos porcentuales. En chino, las tasas respectivas fueron del 4,5 y el 34,3 %, un aumento de 29,8 puntos. La mejora apareció en las 12 combinaciones de modelo e idioma. Una inicial incorrecta redujo los aciertos por debajo del reintento sin ayuda, lo que muestra que el efecto dependía de la forma de la palabra buscada.

A continuación, los investigadores dieron ese mismo tipo de pista para secuencias inventadas, palabras incorrectas registradas previamente y las palabras correctas. Los modelos no produjeron ninguna de las 1600 pseudopalabras inglesas y solo una de las 1596 chinas. A veces dieron como respuesta una palabra real que servía de señuelo. Sin embargo, con los mismos ejercicios de partida y criterios de puntuación idénticos para ambas respuestas, produjeron la palabra buscada entre 2,0 y 2,9 veces más a menudo en inglés y entre 1,6 y 2,0 veces más en chino.

Los controles acotan la explicación sin resolverla. La pista puede activar una palabra almacenada o restringir la búsqueda en el vocabulario hasta que el modelo encuentre una palabra compatible con la definición y con la forma indicada. Ambas explicaciones predicen que apenas aparecerán pseudopalabras. En una comparación inglesa que emparejó palabras correctas y señuelos por su grado de ajuste a la definición, las primeras conservaron una ventaja de 28,9 puntos porcentuales. Sin embargo, la comparación se basaba en 44 ejercicios y el intervalo era amplio. En chino no se observó efecto.

## La descripción del modelo no reflejó su estado

Los investigadores también pidieron a los modelos que, tras un fallo, indicaran si tenían la palabra en la punta de la lengua o si la desconocían. Si esas respuestas reflejaran la diferencia de comportamiento, la primera opción debería ser más frecuente en los fallos con reconocimiento posterior.

No lo fue. Al preguntar dentro del mismo episodio fallido, la razón de momios conjunta fue de 1,06, con un intervalo de 0,75 a 1,50. Un análisis en contextos nuevos con una selección más amplia de modelos dio una razón de 0,90, con un intervalo de 0,74 a 1,09. La frecuencia con que los modelos declaraban ese estado varió en más de dos órdenes de magnitud entre familias, aunque los recuentos de fallos con reconocimiento se mantuvieron dentro de un margen mucho más estrecho. Los autores interpretan la forma de responder como un rasgo de familia que no permite identificar con fiabilidad qué ocurre cuando el modelo falla.

Otras señales aportaron más información. La entropía de las respuestas candidatas, la probabilidad que atribuía el modelo a la veracidad de su respuesta, una sonda entrenada sobre estados ocultos y una predicción a nivel de token sobre el éxito del reconocimiento distinguieron en alguna medida entre aciertos y fallos de producción. Una puntuación verbal de confianza de cero a 100 no superó el azar. Dos de las señales útiles, la sonda de estados ocultos y la estimación del reconocimiento a nivel de token, estaban disponibles antes de que el modelo produjera la palabra.

Esto no demuestra autoconocimiento. En chino, una estimación sencilla basada en la dificultad del ejercicio superó a todas las sondas de estados ocultos, y la coincidencia entre los demás modelos predijo mejor el resultado que cualquier sonda. El artículo presenta estas señales como posibles mediciones en sistemas desplegados, sin atribuirles valor probatorio de introspección.

## Qué queda por aclarar

Los resultados se refieren a recuperar palabras individuales a partir de definiciones en dos idiomas. Los modelos tenían pesos abiertos y la mayoría de las pruebas causales emplearon los seis sistemas Qwen 2.5 y Llama 3.1, en lugar de los 14 modelos de la evaluación más amplia. La elección de distractores, los criterios para aceptar respuestas y la posibilidad de que una definición admita varias soluciones introducen incertidumbre. Una auditoría humana coincidió ampliamente con los juicios automáticos sobre sinónimos y paráfrasis, pero mucho menos al decidir si una definición admitía una sola respuesta.

La diferencia entre los idiomas no puede atribuirse solo a la lengua. Los datos ingleses y chinos difieren en dificultad, medidas de frecuencia y registro. Además, el primer carácter chino aporta más información que la primera letra inglesa. El artículo presenta el chino como un caso que delimita el resultado y no como una réplica directa. Falta asimismo un grupo humano que resuelva los mismos ejercicios, comparación que exigiría normas de familiaridad con las palabras y otro protocolo experimental.

La conclusión práctica es más limitada que una prueba general de si el modelo «sabe» algo. Cuando importa nombrar una cosa con precisión, preguntarle si conoce la respuesta aporta poca evidencia. Las pruebas de reconocimiento, las pistas sobre la forma y las señales calculadas por el modelo pueden revelar fallos que escapan a una declaración verbal de confianza. Tampoco conviene interpretar un solo intento fallido como prueba de que la información está ausente.

En el ejemplo inicial, la diferencia de comportamiento cupo en un solo carácter. La definición ya había producido «isolationism» 21 veces. En la siguiente tanda, los investigadores añadieron una *u* y «unilateralism» apareció 20 veces.

## Referencias

- Brown, R., & McNeill, D. (1966). *The “Tip of the Tongue” Phenomenon*. https://doi.org/10.1016/S0022-5371(66)80040-3
- Levelt, W. J. M., Roelofs, A., & Meyer, A. S. (1999). *A Theory of Lexical Access in Speech Production*. https://doi.org/10.1017/S0140525X99001776
- Sok, K., et al. (2026). *Can Language Models Retrieve the Words They Cannot Generate?* https://arxiv.org/abs/2610.23400
- Tulving, E., & Pearlstone, Z. (1966). *Availability versus Accessibility of Information in Memory for Words*. https://doi.org/10.1016/S0022-5371(66)80048-8
- Xia, Y., Zhang, J., Lin, Y., Long, Y., & Poesio, M. (2026). *Knowing Without Naming: Availability Without Accessibility in Language Models, and the Tip-of-the-Tongue Talk That Misses It*. https://arxiv.org/abs/2611.35380
