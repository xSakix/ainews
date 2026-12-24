+++
title = "¿Se movió el punto o se movió la cámara?"
slug = "se-movio-el-punto-o-se-movio-la-camara"
description = "Investigadores de Meta y Oxford publicaron CoWTracker2, un sistema que sigue puntos a lo largo de un vídeo y estima si se movieron en la escena física. Su prueba más reveladora utiliza los puntos que decide descartar."
tags = ["models", "research"]
date = 2026-12-24T04:10:35+01:00
draft = false
+++

El ejemplo que acompaña a CoWTracker2 abre un clip llamado dog.mp4. Un desarrollador puede marcar puntos sobre el animal y su entorno, y luego trazar sus recorridos a lo largo del vídeo. El proyecto incluye una segunda forma de mostrar esas mismas trayectorias. Un punto cambia de color según si el modelo considera que su posición en el mundo ha variado desde el fotograma en el que el usuario lo seleccionó. Dos marcas que se desplazan juntas por la pantalla no tienen por qué recibir el mismo color.

La distinción resulta familiar para cualquiera que haya intentado grabar a un sujeto en movimiento. Al girar la cámara para seguir a un animal, el fondo se desliza por la imagen. Si se mantiene al animal centrado, una marca en su cuerpo puede apenas moverse en pantalla mientras el animal avanza por el terreno. Medir el cambio en las coordenadas de píxeles basta para dibujar un recorrido, pero deja abierta la pregunta que en realidad puede importar a un operador de cámara o a un programa de reconstrucción: ¿qué parte de la escena permaneció quieta?

## Empezar por el punto necesario

En febrero, Zihang Lai y sus colegas publicaron CoWTracker, un sistema para estimar trayectorias densas mediante la deformación de características de imagen entre fotogramas. El seguimiento denso encaja bien cuando un programa necesita un campo de correspondencias sobre la imagen. Quien estudia una esquina, una articulación o una marca concreta puede tener una lista mucho más reducida. También puede reparar en esa marca por primera vez a mitad de un clip. Una cuadrícula elegida en el fotograma inicial no tiene por qué incluir la ubicación que busca.

Para el artículo de diciembre, Lai, Tom Monnier y Andrea Vedaldi permiten que el usuario especifique tanto el fotograma como las coordenadas horizontales y verticales. El rastreador puede trabajar hacia atrás, rumbo al inicio, y hacia delante, rumbo al final. Sus posiciones pueden caer entre píxeles, lo que supone un grado de precisión en la forma de representar el resultado. Que esa posición coincida con el rasgo que la persona tenía en mente es una cuestión empírica, y los autores la ponen a prueba frente a trayectorias etiquetadas.

Seguir un solo punto plantea su propio problema. Una pequeña zona en un lado de un objeto puede parecerse a otra en el lado opuesto. El rastreador muestrea características en el lugar donde estima que se encuentra el punto en ese momento y las compara con las de la ubicación original, revisando su estimación a lo largo de varias iteraciones. Si la estimación se ha desviado hacia otra zona similar, los indicios de esa zona por sí solos pueden ofrecerle pocos motivos para regresar.

Los autores dotan al rastreador de vecinos. Junto con los puntos solicitados, sigue una cuadrícula de puntos de apoyo que aportan contexto local. Su disposición cambiante proporciona al modelo indicios de los que carecería una marca aislada. Quien selecciona un objetivo sigue obteniendo una trayectoria para el punto exacto que pidió, sin tener que examinar todo un campo de trayectorias para buscar el sustituto más cercano. En el ejemplo del perro, una máscara opcional hace que la cuadrícula de muestreo sea más fina sobre el animal y más gruesa sobre el fondo.

## Cuatro cosas que puede indicar un punto

La posición es solo uno de los resultados. El software también estima la visibilidad, la confianza y el movimiento físico respecto al fotograma de referencia. La visibilidad importa cuando un objeto en primer plano pasa por delante de una marca: el sistema puede seguir devolviendo una coordenada para ese instante, pero la visualización no tiene por qué dibujarla como una observación. El movimiento tiene su propia probabilidad. En el predictor publicado, un valor de al menos 0,5 activa el indicador de movimiento. La puntuación subyacente queda disponible para cualquier aplicación que necesite saber cuán ajustada fue la decisión.

La tabla pública de pruebas comparativas (*benchmarks*) responde a varias preguntas distintas. En cuatro pruebas de seguimiento bidimensional, CoWTracker2 obtiene una media de 73,3 en Average Jaccard, frente a los 71,3 de CoWTracker. Esas cifras se refieren a localizar y seguir puntos a través de imágenes. Un lector que busque la probabilidad de que un indicador de movimiento sea correcto no puede tomar ese 73,3 como tal probabilidad. El indicador tampoco aporta la profundidad de un punto: señala un cambio de estado sin indicar a cuántos centímetros de distancia se encuentra.

Para evaluar el seguimiento tridimensional, los investigadores aportaron la profundidad desde un modelo de reconstrucción independiente. En los primeros 48 fotogramas de su evaluación en TAPVid-3D, sustituir una fuente de profundidad por otra cambió el APD3D medio de 37,7 a 40,6 manteniendo intacto el rastreador. Un laboratorio que intente reproducir ese resultado debe especificar ambas piezas. Ejecutar por sí solo el punto de control (*checkpoint*) de seguimiento publicado, de 3,9 GB, devuelve posiciones en píxeles e información de movimiento. Su ficha de modelo estima unos 20 GB de memoria de GPU para procesar cien fotogramas.

Otro experimento da la vuelta a la pregunta. A partir de las trayectorias en la imagen, ¿puede un programa estimar dónde estaba la cámara? Un punto estacionario ofrece una restricción: su posición cambiante en pantalla tiene que encajar con las posiciones de cámara que propone el programa. Un punto situado sobre un animal en movimiento puede infringir esa restricción incluso cuando sus coordenadas en la imagen son completamente precisas. En el experimento de pose de cámara de los autores, el solucionador ignora los puntos marcados como en movimiento. En cinco conjuntos de datos dinámicos, el sistema resultante obtuvo una media de 86,8 en la métrica AUC a tres grados comunicada por los autores. En ese experimento, una de las cosas más útiles que el rastreador podía hacer con un punto bien seguido era indicar al siguiente programa que lo descartara.

## Referencias

- Lai, Z., Insafutdinov, E., Sucar, E., & Vedaldi, A. (2026). *CoWTracker: Tracking by Warping instead of Correlation*. https://arxiv.org/abs/2602.04877
- Lai, Z., Monnier, T., & Vedaldi, A. (2026). *CoWTracker2: Motion-Aware Sparse Point Tracking by Warping*. https://arxiv.org/abs/2612.37752
- Meta (2026). *CoWTracker2 implementation and evaluation*. https://github.com/facebookresearch/cowtracker2
- Meta (2026). *CoWTracker2 model card*. https://huggingface.co/facebook/cowtracker2
