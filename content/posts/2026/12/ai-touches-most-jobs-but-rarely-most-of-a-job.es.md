+++
title = "La IA toca la mayoría de los empleos, rara vez la mayor parte de uno"
slug = "la-ia-toca-mayoria-de-empleos-rara-vez-mayor-parte-de-uno"
description = "El segundo estudio de uso de Google, basado en 60 millones de interacciones con Gemini en septiembre de 2026, concluye que 250 actividades laborales concentran casi tres cuartas partes del uso laboral de la IA. Esas actividades aparecen en alrededor del 78 % de las ocupaciones, pero suponen la mitad o más de un empleo en solo el 11 %. Los autores lo llaman complemento gradual; lo que los datos no pueden mostrar es si alguien es más productivo."
tags = ["business", "research"]
date = 2026-12-18T03:20:58+01:00
draft = false
+++

A las 18:10, un electricista está en una sala de máquinas con la puerta del cuadro eléctrico abierta. Una bomba de la tercera planta del edificio ha hecho saltar el disyuntor dos veces esa semana y el inquilino quiere un informe antes del fin de semana. Fotografía la placa de características, teclea el número de modelo en su teléfono y pregunta qué corriente debería consumir el motor a plena carga. Después pide la cláusula de la normativa local que regula el seccionador que tiene delante. Sobre el portón de la furgoneta dicta tres frases sobre lo que encontró y pide una nota de mantenimiento bien redactada. Todo el intercambio dura once minutos. En las otras siete horas de su jornada no intervino la IA en absoluto.

*Las escenas que abren y cierran este artículo son ilustraciones; las personas que aparecen en ellas son inventadas.*

El 15 de diciembre, el programa AI & Economy de Google publicó un *preprint* (prepublicación) que describe en cifras a personas como él. El trabajo, *Useful, Ubiquitous, Uneven* («Útil, ubicua, desigual»), es la segunda edición de ATLAS, un estudio que vincula la forma en que las personas usan los productos de IA de Google con las listas oficiales de empleos y actividades con las que trabajan los economistas. Su frase de síntesis es que la IA «toca la mayoría de los empleos, pero rara vez la mayor parte de un empleo». Los autores son investigadores de Google, entre ellos James Manyika, y el preprint no ha pasado por revisión por pares. Agradece a Diane Coyle, Michael Spence y David Autor haberlo revisado, aunque esa revisión no equivale a la de una revista científica.

## Qué se contabilizó

La muestra reúne 60 millones de interacciones anonimizadas de septiembre de 2026, cuatro veces los 15 millones de la primera edición, publicada en julio. Proceden de la aplicación de Gemini, de AI Mode en la búsqueda de Google y de la API de Gemini en 151 países. Primero se eliminan los datos personales. Un clasificador, Gemini 3.1 Flash Lite, resume cada conversación y la clasifica como laboral o no laboral. Después, la herramienta de agrupamiento de Google DeepMind asigna las conversaciones laborales a O*NET, el catálogo del Gobierno estadounidense de ocupaciones y sus tareas, y a los códigos de ocupación de la Organización Internacional del Trabajo. Ningún análisis abarca un segmento con menos de diez usuarios.

El trabajo representa la parte menor del panorama. Nueve de cada diez conversaciones tratan de otra cosa. El aprendizaje es la segunda categoría más grande, con el 16,9 % del total de conversaciones, por detrás del ocio y por delante del trabajo, que supone el 9,7 %.

## La estructura de un empleo

O*NET divide las ocupaciones en tareas propias de un solo empleo y también en 2083 actividades laborales detalladas que atraviesan distintos puestos, como «redactar material publicitario o promocional» o «analizar datos empresariales o financieros». A partir de esta segunda lista, los autores hallan que 250 actividades, el 12 % del total, concentran el 73,2 % del uso laboral de la IA. Esas 250 aparecen en 722 de 923 ocupaciones, es decir, el 78,2 %. Sin embargo, solo en el 10,8 % de las ocupaciones constituyen la mitad o más de las actividades del puesto. Las más habituales remiten al trabajo de oficina: redactar material promocional, modificar software, diseñar sitios web, elaborar modelos financieros, preparar contratos y documentos de cumplimiento normativo, traducir e introducir datos.

El estudio también halla que el uso se está extendiendo. Ya aparece algún uso de IA en 1858 de las 2083 actividades. Las ocupaciones con mayor uso por trabajador, entre ellas los desarrolladores de software, generaron alrededor del 69 % de las conversaciones laborales en la primera edición y cerca del 63 % en esta. Los autores interpretan esa evolución como «una difusión gradual en lugar de una transformación repentina y total». Las actividades en las que nadie recurre a la IA son las ligadas a pocas ocupaciones: una mediana de cuatro, frente a siete en las actividades que sí registran uso.

Las ocupaciones administrativas y profesionales generan en torno al 90 % del uso laboral. Las ocupaciones físicas y manuales generan algo menos del 10 %, y los oficios cualificados —electricistas, fontaneros, carpinteros y mecánicos— aportan el 5,9 %. Esos grupos concentran el 56,9 % de los empleos del mundo, por lo que su cuota de uso es inferior a una séptima parte de su cuota de empleo. El trabajo de servicios y ventas tiene aún menos peso: el 1,9 % del uso frente al 17,9 % del empleo. El informe señala que los oficios emplean la IA para diagnosticar averías, consultar especificaciones de piezas y normas de seguridad, y redactar informes de mantenimiento.

## Lo que los datos no pueden decir

Los autores enumeran sus propias limitaciones desde el principio. Los registros muestran qué preguntaron los usuarios, no si la respuesta sirvió, y la telemetría por sí sola «no puede captar directamente la intención del usuario ni los resultados en productividad». La muestra deja fuera las cuentas empresariales de Workspace, Vertex AI, el uso de pago de la API, AI Overviews, NotebookLM y el uso agéntico, de modo que el uso corporativo puede quedar infrarrepresentado. La clasificación mediante un modelo introduce errores, y ese margen de error crece en el nivel más fino de detalle. Las comparaciones con la primera edición son sensibles al mayor tamaño de la muestra y a un cambio en el punto de conexión del modelo, motivo por el cual el estudio compara únicamente agregados amplios. En una nota al pie, los autores añaden que, según su mejor aproximación, ni la proporción de tareas de un empleo que cubre la IA ni la cantidad de trabajo que realiza de principio a fin han aumentado de forma sustancial desde el primer estudio.

Esa salvedad importa para interpretar el titular. Amplio y superficial describe un recuento de conversaciones en los productos de una sola empresa. No indica qué parte del valor de un empleo concentran esas conversaciones. Una sola consulta bien dirigida puede pesar más que cien consultas ociosas, y el estudio no tiene manera de distinguirlas.

Los resultados sí encajan con trabajos anteriores. Investigadores de Microsoft, a partir de 200 000 conversaciones de Bing Copilot, informaron en 2025 de que «la mayoría de las ocupaciones incluyen componentes de trabajo con información» y de que la aplicabilidad de la IA se extendía por todos los sectores. La primera edición de Google, elaborada con datos de abril de 2026, encontró la misma amplitud y la misma superficialidad. Que los registros de dos empresas apunten en la misma dirección resulta más convincente que los de una sola, aunque en ambos casos se trata de registros de los productos de sus propios propietarios.

## El mismo año, otra medición

Las encuestas a trabajadores no describen una franja estrecha. Una encuesta de Perceptyx a 1378 adultos empleados en Norteamérica, Europa y Australia, realizada en octubre y publicada el 8 de diciembre, halló que, entre los empleados con la experiencia más positiva con la IA, al 68 % le preocupa que usarla haga que otros valoren menos su trabajo. Entre los demás usuarios de IA la cifra fue del 42 %. Menos de cuatro de cada diez usuarios de IA afirmaron que su organización explica con claridad cómo afectará la IA a su puesto. Entre los directivos, el 62 % aseguró que su organización ha explicado qué implica la IA para los distintos roles, pero solo alrededor de una cuarta parte de los trabajadores sin personal a cargo estuvo de acuerdo. Se trata de una encuesta de un proveedor, recogida aquí de segunda mano a través de HR Dive, que no publica el tamaño de sus subgrupos.

Ambas fuentes miden cosas distintas, y la distancia entre ellas es la clave. Si la IA cubre una pequeña parte de la mayoría de los empleos, la inquietud puede ir muy por delante de lo que hace el software. También puede reflejar que basta una pequeña parte para cambiar quién se lleva el mérito del trabajo.

## Alcance, no profundidad

El dato más llamativo del estudio trata de geografía, no de empleos. Más del 90 % de las diferencias entre países proceden de cuántas personas usan la IA cada semana per cápita, no de cuánto la usa cada usuario. El quinto superior de los países tiene 26 veces más usuarios semanales por habitante que el quinto inferior, mientras que quienes sí la utilizan difieren en volumen de conversaciones en solo 1,3 veces. Limitar la comparación a las personas con acceso a internet reduce la brecha de 26 veces a 7 veces. En el quinto inferior de los países, el 28 % de los residentes tiene conexión y los datos móviles básicos cuestan el 7 % de los ingresos mensuales. Los adultos de 18 a 34 años usan la IA al doble de la tasa per cápita que los de 45 a 64 años.

Los autores concluyen afirmando que los datos respaldan «un complemento gradual de tareas en lugar de un desplazamiento repentino». Señalan también que solo la evidencia longitudinal y experimental puede mostrar si el tiempo ahorrado se traduce en productividad, o cómo la dependencia de la IA transforma las competencias, las carreras profesionales y los salarios.

El electricista de la sala de máquinas no ve nada de esto. Cierra el cuadro, copia la nota en el registro del edificio y conduce a casa. Mañana cableará un subcuadro a mano. El estudio contabiliza sus once minutos como uso laboral de la IA, y los contabiliza correctamente. No tiene ninguna columna para las otras siete horas.

## Referencias

- Abi-Rafeh, R., Aimard, G., Chen, Y., Codreanu, M., Iscenko, Z., Levine, J., et al. (2026). *Useful, Ubiquitous, Uneven: Findings from Google's AI & Economy ATLAS 2.0*. https://arxiv.org/abs/2612.24667
- Iscenko, Z., Strand, S., Chen, Y., Aimard, G., Codreanu, M., Sampathkumar, V., et al. (2026). *Google's AI & Economy ATLAS v1.0: Mapping Gemini Usage in the Economy*. https://arxiv.org/abs/2608.00038
- Kalser, L. (2026). *Employees worry leaders will give AI the credit for their work, survey finds*. HR Dive, 17 December 2026. https://www.hrdive.com/news/employees-worry-leaders-will-give-ai-the-credit-for-their-work-survey-find/886215/
- Tomlinson, K., Jaffe, S., Wang, W., Counts, S., & Suri, S. (2025). *Working with AI: Measuring the Applicability of Generative AI to Occupations*. https://arxiv.org/abs/2507.07935
