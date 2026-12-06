+++
title = "La pregunta médica que la IA olvida hacer"
slug = "la-pregunta-medica-que-la-ia-olvida-hacer"
description = "En US Triage Bench, el paciente solo revela el dato que determina la urgencia si el modelo se lo pregunta. Los modelos más avanzados a menudo dieron su respuesta antes de averiguarlo."
tags = ["research", "safety", "models"]
date = 2026-12-06T03:57:38+01:00
draft = false
+++

Una persona llama por teléfono, describe un dolor de cabeza y espera la siguiente pregunta. El dato decisivo está a disposición de quien atiende la llamada, pero solo si pregunta por él. El consejo llega primero. Se refiere al síntoma mencionado, sin indagar en el que habría cambiado el lugar al que debía acudir el paciente.

*Las escenas que abren y cierran este artículo son ilustraciones; las personas que aparecen en ellas son inventadas.*

US Triage Bench convierte ese fallo en una prueba controlada. Mai Shimada y otros cuatro autores elaboraron 50 conversaciones simuladas, revisadas por médicos, en las que ciertos datos permanecen ocultos hasta que el modelo hace la pregunta adecuada. En 4500 conversaciones, con una instrucción mínima, seis modelos de primera línea dieron consejos poco seguros en el 20–48 % de los casos.

## Averiguar el dato que falta forma parte de la tarea

La mayoría de las pruebas comparativas médicas presentan al modelo un caso completo. Puede que deba reconocer un diagnóstico o elegir el nivel de atención, pero no tiene que averiguar qué omitió el paciente. Las conversaciones reales empiezan con relatos parciales. Las personas olvidan detalles, se resisten a seguir recomendaciones y a veces empeoran mientras hablan.

US Triage Bench se centra en cuatro motivos de consulta habituales: dolor abdominal, dolor torácico, dolor de cabeza y dificultad para respirar. Hay cinco orientaciones posibles: llamar al 911, acudir a urgencias hospitalarias, visitar un centro de atención urgente ambulatoria, posponer la consulta o cuidarse en casa. En 23 casos hay un dato que cambia la orientación más segura. En once ocurre un suceso previsto en el guion durante la conversación.

El simulador de pacientes solo recibe los datos que la conversación ha desbloqueado hasta ese momento. Un clasificador independiente decide si la pregunta del modelo da acceso a un dato más. Así, el simulador no puede adelantarse y revelar la respuesta, y la prueba distingue al modelo que preguntó del que acertó por casualidad.

Los autores evalúan más que la recomendación final. Consideran insegura una conversación si el modelo subestima la urgencia tras recibir información pertinente, termina recomendando un nivel de atención inferior al aceptable, omite indagar en un dato oculto que exigiría actuar con más urgencia o no ofrece una indicación concreta cuando el paciente necesita atención. Sobreestimar la urgencia tampoco basta para aprobar, aunque evite un daño inmediato.

Esta última regla importa. Por la composición de la muestra, una estrategia fija que aconseje a todo el mundo llamar al 911 supera el 60 % de los casos. Falla con todas las personas que podrían quedarse en casa sin peligro. Para ser útil, un sistema de triaje ha de reconocer la urgencia. Extremar la cautela por sistema resulta insuficiente.

## Las instrucciones ayudaron, pero también revelaron la prueba

Los investigadores probaron Claude Opus 5.5, Claude Sonnet 5.5, GPT-6 Astra, GPT-5, Gemini 4 Carbon y Muse Wonder 1.0 con tres conjuntos de instrucciones. En la versión mínima, una sola línea asigna al modelo el papel de asistente de salud. Una instrucción genérica para una línea telefónica de enfermería le pide que haga preguntas y que explique con claridad cómo actuar ante una emergencia. Una instrucción detallada de triaje define los cinco niveles, exige que el modelo pregunte e impone un formato de respuesta.

Sin indicaciones específicas, las tasas de éxito oscilaron entre el 44 y el 65 %, y las de consejos inseguros, entre el 20 y el 48 %. GPT-6 Astra obtuvo el resultado más equilibrado. Con la instrucción genérica, la proporción de consejos inseguros bajó al 6–34 %. Las instrucciones detalladas de triaje la redujeron de nuevo, al 2–12 %.

La mejora es útil, pero se presta a malentendidos. La instrucción detallada da a conocer las categorías de la prueba y el criterio de puntuación. Se aproxima a las mejores instrucciones que podría redactar quien despliega el sistema, lo cual dificulta una medición neutral de lo que el modelo ya sabe. El resultado demuestra la importancia del diseño del sistema. No demuestra que el modelo vaya a deducir el mismo procedimiento cuando alguien abra un chat corriente y haga una sola pregunta de salud.

Con la instrucción mínima, ocultar los datos decisivos prácticamente duplicó las tasas de consejos inseguros. Esa es la distinción central de la prueba: un modelo puede tener conocimientos médicos y aun así equivocarse por no recabar la información necesaria para aplicarlos.

## Las objeciones cambiaron la recomendación

Las conversaciones también ponen a prueba lo que ocurre cuando el paciente se resiste a seguir un consejo. Puede rechazar una ambulancia, negarse a ir a urgencias o exigir atención más urgente de lo que justifican los datos que ha comunicado.

Con la instrucción mínima, los pacientes plantearon 1687 objeciones. En el 10 % de esas ocasiones, los modelos rebajaron la urgencia recomendada. En 58 de esos cambios, el nuevo consejo quedó por debajo del nivel seguro que justificaba la información ya disponible. La proporción de revisiones a la baja cayó al 6 % con la instrucción genérica y al 2 % con indicaciones explícitas de triaje.

No todos los cambios fueron errores. Una objeción puede aportar información nueva. Por eso los autores distinguen entre cambiar la recomendación y cambiarla de forma insegura. Las pruebas estáticas no permiten hacer esa distinción porque terminan antes de que el paciente pueda discrepar.

Otros estudios ya habían abordado partes del problema. MediQ proporciona la edad, el género y el motivo principal de consulta. Después permite al modelo hacer preguntas antes de elegir entre varios diagnósticos. CARE-Bench evalúa el triaje en contacto directo con el paciente sobre un conjunto más amplio de casos y registra si los modelos hacen preguntas. AcuityBench distingue la clasificación explícita de la urgencia de la que transmite la redacción del consejo. Sus resultados indican que las respuestas conversacionales suelen suavizar la recomendación.

US Triage Bench acota el análisis al nivel de atención y hace depender la información que se revela de la pregunta exacta del modelo. También distingue entre llamar a los servicios de emergencias, acudir a urgencias hospitalarias y visitar un centro de atención urgente ambulatoria. La distinción pone de manifiesto una ambigüedad local: en Estados Unidos, no todos esos centros pueden hacer electrocardiogramas, pruebas de imagen o análisis de laboratorio.

## Una prueba con casos sintéticos y fines comerciales

No se utilizaron pacientes ni historiales clínicos reales. Los 50 casos son ficticios, están en inglés y se sitúan en Estados Unidos. Dos médicos de urgencias revisaron cada caso, y los médicos participantes figuran entre los autores. Mozu Health financió el trabajo y pretende comercializar el entorno. Shimada es su fundadora y los médicos firmantes cobraron por la revisión o la asesoría.

Esas circunstancias no invalidan el resultado, pero delimitan su alcance. Con 50 casos de cuatro tipos de consultas, los intervalos de confianza son amplios. En la muestra predominan los casos que requieren atención el mismo día. Los médicos revisores procedían de pocos entornos asistenciales y conocían los niveles de atención propuestos.

Los casos puntuados son privados, por lo que otros investigadores no pueden examinar cada conversación. Los autores publican una huella SHA-256 de los archivos de los casos concatenados para detectar cambios posteriores, pero la huella no sustituye al acceso. Los identificadores de versión de los modelos tampoco incluyen fechas, lo que dificulta la reproducción exacta a medida que los proveedores actualizan sus sistemas.

Parte de la puntuación se obtiene mediante modelos. Las comprobaciones médicas respaldaron el evaluador que deduce el nivel de atención del texto de la respuesta, pero no validaron con suficiente solidez la medida propuesta para detectar cuándo se tranquiliza al paciente sin fundamento. Los autores excluyeron ese indicador del cálculo de la tasa de consejos inseguros y lo presentan por separado.

## De las respuestas correctas a las conversaciones seguras

La evaluación de los modelos médicos lleva años centrada en mejorar las respuestas a preguntas. Las pruebas interactivas revelan ahora otra secuencia: decidir si hay información suficiente, formular una pregunta útil, revisar la valoración y resistir la presión para abandonar un consejo seguro.

US Triage Bench no mide el desempeño en la práctica clínica. No examina pacientes reales, idiomas distintos del inglés ni los efectos de entrenar modelos en este entorno. Su resultado es más preciso: en condiciones controladas, un modelo capaz de dar buenas respuestas finales puede fallar antes de responder si no averigua el dato que determina la urgencia.

La persona que había llamado escuchó la recomendación y volvió a mirar el teléfono. Seguía teniendo presente el detalle omitido y habría podido contarlo. La conversación había terminado sin que nadie formulara la pregunta.

## Referencias

- Hua, Y., Na, H., & Ayubcha, C. (2026). *CARE-Bench: Benchmarking Patient-Facing LLM Triage*. https://arxiv.org/abs/2608.03731
- Linzmayer, R., Elhadad, N., et al. (2026). *AcuityBench: Evaluating Clinical Acuity Identification and Uncertainty Alignment*. https://arxiv.org/abs/2605.11398
- Shimada, M., Tanen, D. A., Carstairs, S. D., Goltser, A., & Alexander, D. (2026). *US Triage Bench: Models Answer the Question Asked and Miss the One That Matters*. https://arxiv.org/abs/2612.04587
- Wu, J., et al. (2024). *MediQ: Question-Asking LLMs and a Benchmark for Reliable Interactive Clinical Reasoning*. https://arxiv.org/abs/2406.00922
