+++
title = "El modelo recordaba Rusia y respondió por la persona equivocada"
slug = "modelo-recordaba-rusia-y-respondio-por-la-persona-equivocada"
description = "Editar el país de una persona llevó a nueve de cada diez modelos de lenguaje a dar la nueva capital para otra cuyo país original no había cambiado. El estudio localizó el origen del error en un circuito de enrutamiento disperso: el segundo recuerdo permanecía intacto, pero el modelo leía del primero."
tags = ["research", "models"]
date = 2026-12-08T04:10:51+01:00
draft = false
+++

Un investigador de posgrado escribe dos nombres en una pizarra y traza una flecha desde cada uno hacia Rusia. El modelo responde Moscú para cualquiera de las dos personas. El investigador borra la flecha de Amanda, la dirige hacia Francia dentro de la red y deja intacta la línea de Ivy. Al preguntarle por Ivy, el modelo dice París.

*Las escenas que abren y cierran este artículo son ilustraciones; las personas que aparecen en ellas son inventadas.*

La edición afectó a Amanda. El país de Ivy seguía siendo Rusia dentro de la red. Sin embargo, nueve de cada diez modelos de pesos abiertos respondieron por la persona equivocada, según un *preprint* (prepublicación) de YuJie Huang, WenWu He y Zhuo-Xu Cui. Sus experimentos revelan un fallo que las pruebas habituales de precisión no detectan: cuando dos entidades comparten una misma respuesta, un modelo puede enrutar ambas preguntas a través de la misma fuente y parecer correcto hasta que uno de los hechos cambia.

## Las respuestas correctas ocultaban la fuente compartida

Los investigadores evaluaron diez modelos ajustados para seguir instrucciones de las familias Qwen3, Gemma3, Qwen2.5 y la familia híbrida Qwen3.5, con entre 4000 millones y 32 000 millones de parámetros. Sus *prompts* (instrucciones) más simples contenían dos personas con el mismo país, seguidos de una pregunta sobre la capital de una de ellas.

Antes de una edición, Moscú es correcto tanto para Amanda como para Ivy. Un evaluador ve la palabra correcta, pero no puede saber qué frase la proporcionó. El modelo puede conservar dos asociaciones independientes o tratar el valor repetido como una única fuente y dirigir a ambas personas hacia ella.

El equipo dejó al descubierto esa decisión oculta al reemplazar la representación interna del país únicamente para la primera persona. En un conjunto de prueba reservado, la intervención produjo 1153 efectos de arrastre entre personas. Nueve modelos devolvieron la nueva capital de la primera persona para la segunda, que no había cambiado. En el 99,1 % de esos fallos, la persona editada aparecía en primer lugar en el prompt.

El efecto del orden importaba. Sugería que el modelo hacía algo más que propagar un valor nuevo a través de activaciones cercanas. Algo en el paso hacia adelante original había marcado a la segunda persona como alguien que compartía la fuente de la primera.

## El recuerdo sobrevivió mientras la recuperación se desplazó

Los autores denominan este mecanismo *Shared-Source Pointer Retrieval* (recuperación por puntero a fuente compartida). Consta de dos etapas, separadas dentro de la red.

Las cabezas de atención tempranas comparan ambas afirmaciones mientras las dos todavía contienen el mismo país. Estas cabezas escriben una señal de fuente compartida sobre la segunda persona. Tras la edición, un conjunto distinto de cabezas de atención tardías lee esa señal cuando el modelo llega a la pregunta. Esas cabezas dirigen la consulta hacia el valor de la primera frase.

La etapa tardía es dispersa. Según el modelo, entre ocho y 20 cabezas de atención *softmax* concentraban la mayor parte del efecto. En conjunto, operaban en un subespacio posicional tridimensional que representaba las posiciones de las frases. Invertir la dirección de orientación hizo algo más que reparar la prueba: intercambió respuestas de países distintos en hasta el 99,5 % de los pares.

La prueba más sólida provino del recuerdo intacto. Una sonda capa por capa halló que la representación del país propio de Ivy seguía siendo Rusia hasta la capa final en el 97,8 % de los casos de arrastre. El modelo no había borrado el hecho. Había seleccionado la fuente equivocada al generar la respuesta.

Esa distinción separa el almacenamiento del uso. Un modelo puede contener la información necesaria y aun así fallar porque su ruta de recuperación apunta a otro lugar. Una prueba basada únicamente en la salida no puede identificar qué parte falló.

## Dos intervenciones dividieron el circuito

Los investigadores evaluaron por separado las etapas temprana y tardía. Bloquear las cabezas de puntero tempranas antes de la edición evitó 1111 de los 1153 casos de arrastre en el conjunto reservado, una tasa de recuperación del 96,4 %. Bloquear una ruta comparable únicamente en la etapa tardía reparó el 18,3 %.

A continuación, orientaron la consulta final mediante cuatro vectores fijos en el espacio tridimensional de posiciones de frases. Esa intervención reparó hasta el 100 % de los fallos sintéticos. Los mismos vectores podían redirigir deliberadamente una respuesta hacia la otra frase, lo que aportó evidencia causal de que el subespacio controlaba la selección de la fuente en lugar de limitarse a correlacionar con ella.

El diseño experimental mantuvo separado el descubrimiento del circuito de su evaluación. Un grupo de calibración fijó el formato y la capa en la que se escribían los hechos. Un grupo de desarrollo seleccionó las cabezas y ajustó el espacio posicional. Los investigadores congelaron esas elecciones antes de evaluar un conjunto equilibrado de 400 pares con 800 nombres que no aparecían en los grupos anteriores.

Las dos etapas también se comportaron de forma distinta con diferentes métodos de edición. Los métodos de edición de pesos como ROME, MEMIT y AlphaEdit conservaron la geometría de dos frases, por lo que la orientación tardía siguió siendo eficaz. Una edición en contexto con tres ejemplos insertó una tercera frase y desplazó las posiciones; los vectores tardíos fijos repararon entonces solo el 7,2 % de los fallos, mientras que la intervención temprana, independiente de la posición, pasó a ser la más eficaz.

## El error se repitió en distintos métodos de edición

ROME demostró que una asociación factual en un *transformer* podía modificarse mediante una actualización de rango uno en un módulo de propagación hacia adelante de una capa intermedia. MEMIT amplió ese enfoque a miles de asociaciones. Posteriormente, AlphaEdit restringió las actualizaciones a un espacio nulo concebido para preservar el conocimiento no relacionado.

El nuevo estudio no muestra que esos métodos simplemente destruyeran el hecho vecino. Muestra un fallo distinto: la representación del vecino puede sobrevivir mientras el contexto enruta la recuperación a través de la entidad editada. El circuito congelado se transfirió entre ROME, MEMIT, AlphaEdit, la adición contrastiva de activaciones, la edición de conocimiento en contexto y las actualizaciones sencillas en lenguaje natural.

Los autores también evaluaron personas reales extraídas de ediciones de ciudadanía de CounterFact. Las parejas del mismo país presentadas de forma aislada rara vez mostraron efecto de arrastre. Cuando ambas personas se mencionaban juntas sin repetir el nombre de su país, el efecto de arrastre subió a entre el 31,5 % y el 34,5 %, más del doble de la tasa registrada en pares de países distintos. La orientación tardía redujo esos fallos entre un 37,1 % y un 52,7 % en 1755 ediciones sin provocar pérdidas en la fuente.

El alcance sigue siendo acotado. El artículo estudia prompts de país a capital, pares de ciudadanía y modelos de hasta 32 000 millones de parámetros. Sus vectores fijos de orientación dependen de una geometría de frases cortas y deben reindexarse cuando esa geometría cambia. El diálogo con múltiples relaciones, los modelos más grandes y la generación abierta siguen sin probarse.

## Una respuesta errónea puede coexistir con el hecho correcto

La edición de conocimiento suele juzgarse por su eficacia, generalización y especificidad. La respuesta editada debe cambiar, el cambio debe resistir la paráfrasis y las respuestas no relacionadas deben permanecer fijas. La recuperación desde una fuente compartida plantea otra pregunta: cuando dos hechos coinciden, ¿lleva el modelo la cuenta de qué entidad posee cada uno?

La respuesta del artículo resulta incómoda porque el comportamiento original parece perfecto. Antes de la intervención, todas las rutas conducen a Moscú. El error solo se hace visible cuando las dos fuentes dejan de coincidir.

De vuelta ante la pizarra, el investigador traza una pequeña cruz sobre el puntero compartido. La flecha editada de Amanda sigue terminando en Francia. La línea de Ivy sigue terminando en Rusia. Ahora el modelo responde París para una y Moscú para la otra.

## Referencias

- Fang, J., Jiang, H., Wang, K., et al. (2024). *AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models*. https://arxiv.org/abs/2410.02355
- Huang, Y., He, W., & Cui, Z. (2026). *Right Fact, Wrong Person: Tracing Shared-Source Retrieval Across Model Scales and Architectures*. https://arxiv.org/abs/2612.01038
- Meng, K., Andonian, A., Belinkov, Y., & Bau, D. (2022). *Locating and Editing Factual Associations in GPT*. https://arxiv.org/abs/2202.05262
- Meng, K., Sen Sharma, A., Andonian, A., et al. (2023). *Mass-Editing Memory in a Transformer*. https://arxiv.org/abs/2210.07229
