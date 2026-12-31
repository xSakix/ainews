+++
title = "Una aprobación acabó en dos pagos tras la caída de un agente"
slug = "una-aprobacion-acabo-en-dos-pagos-tras-la-caida-de-un-agente"
description = "Una prueba de fallos hizo que seis frameworks de agentes repitieran un pago aprobado tras reiniciarse. El resultado deja al descubierto la brecha entre la aprobación humana y la ejecución exactamente una vez."
tags = ["agents", "tools", "safety"]
date = 2026-12-04T04:24:00+01:00
draft = false
+++

El agente solicitó pagar diez dólares a Alice. Una persona simulada con un script lo aprobó. La herramienta añadió una línea a un archivo local de pagos y el proceso de prueba forzó su propio cierre antes de poder guardar nada más.

Un nuevo proceso reanudó entonces el agente desde su último punto de control. El pago se ejecutó de nuevo.

Esta secuencia se repitió en LangGraph, Pydantic AI, OpenAI Agents SDK, Google ADK, Microsoft Agent Framework y Claude Agent SDK. En una prueba pública de fallos realizada por el desarrollador Salah Eddine Makboul, cada una de las 140 ejecuciones con fallo generó dos pagos tras una sola aprobación. Cada una de las 140 ejecuciones de control sin fallo generó uno.

Los modelos no desobedecieron. La pantalla de aprobación no falló. El duplicado apareció en el estrecho intervalo entre una acción externa y el registro persistente de que había ocurrido.

## El punto de control llegó después de que se moviera el dinero

Los frameworks de agentes guardan suficiente estado como para pausarse a la espera de una persona y continuar después. Ese patrón permite gestionar aprobaciones de pagos, correos electrónicos, cambios en bases de datos y otras acciones que no deberían producirse sin revisión. También permite que un proceso sobreviva a un reinicio.

Esas dos funciones chocan con un problema bien conocido de los sistemas distribuidos. Un servicio externo puede aceptar una solicitud antes de que el entorno de ejecución del agente registre el resultado. Si el proceso muere durante ese intervalo, el punto de control sigue describiendo un trabajo sin terminar. Al reanudarse, la ejecución ve la llamada pendiente a la herramienta y la ejecuta.

Makboul construyó una versión de ese fallo para cada framework. El agente utilizaba un modelo simulado (*stub*) y un banco ficticio que era solo un archivo. El entorno de pruebas se detenía en una herramienta `pay` condicionada a aprobación. Tras la aprobación, la herramienta añadía el pago al archivo y provocaba una salida forzosa del proceso, lo que impedía ejecutar el código de limpieza.

El nuevo proceso se reanudaba mediante el método que documenta cada framework. LangGraph empleó su gestor de puntos de control en SQLite y el mismo identificador de hilo. Pydantic AI restauró el historial de mensajes y los resultados diferidos de la herramienta. OpenAI Agents SDK cargó un estado serializado de la ejecución. Google ADK restauró una aplicación y una sesión reanudables. Microsoft cargó un punto de control del flujo de trabajo. Claude Agent SDK reanudó su sesión después de que un *hook* hubiera diferido la llamada.

La repetición de diciembre utilizó la versión más reciente de cada framework disponible el 30 de noviembre. LangGraph, Pydantic AI, OpenAI Agents SDK y Claude Agent SDK repitieron el pago en 30 de 30 ejecuciones con fallo cada uno. Google ADK y Microsoft Agent Framework lo repitieron en 10 de 10. Makboul publicó 545 archivos de ejecución, los scripts y un breve vídeo de la prueba.

## La aprobación responde a otra pregunta

Una aprobación humana establece que una acción propuesta puede comenzar. No demuestra que la acción no haya ocurrido antes.

La documentación de LangGraph marca de forma explícita el límite de repetición. Cuando un nodo interrumpido se reanuda, vuelve a empezar desde el principio. La documentación advierte a los desarrolladores de que los efectos secundarios anteriores a una interrupción deben ser idempotentes. Una operación idempotente produce el mismo resultado externo cuando recibe la misma solicitud más de una vez.

Google ADK documenta igualmente la ejecución al menos una vez para las herramientas reanudables. Su guía indica a los desarrolladores que diseñen las herramientas para comprobar y evitar duplicados. La documentación de intervención humana (*human-in-the-loop*) de OpenAI permite serializar una ejecución aprobada, pero el análisis de Call4Agents señala que la aprobación por sí sola no garantiza una ejecución exactamente una vez. Las integraciones duraderas de Pydantic AI utilizan un registro de operaciones para reproducir los pasos completados y reintentar la operación que estaba en curso.

Son garantías razonables para un framework. Un entorno de ejecución puede guardar de forma persistente su propio estado, pero no puede confirmar de manera atómica una transferencia bancaria remota y un punto de control local salvo que el servicio remoto participe en la misma transacción. Las redes fallan, las respuestas se pierden y los procesos se detienen después de que el destinatario ya haya actuado.

La solución habitual más segura es una clave de idempotencia estable. El agente asigna un único identificador al pago previsto y lo envía en cada reintento. Un proveedor que recuerde esa clave devuelve el resultado original en lugar de mover dinero de nuevo. La prueba omitió deliberadamente esa clave, ya que medía el comportamiento predeterminado de reanudación de los frameworks y no la protección de un procesador de pagos.

Esa limitación es importante. El resultado no prueba que estos frameworks no puedan gestionar pagos. Prueba que una capa de aprobación humana no aporta por sí sola la semántica transaccional que falta.

## El envoltorio se detuvo en lugar de adivinar

Makboul también probó su propia biblioteca Call4Agents envolviendo la misma herramienta. La biblioteca escribe un registro de intención antes de invocar la acción externa y anota el resultado después. Un fallo puede seguir produciéndose entre ambas escrituras, pero el segundo proceso ve ahora que la acción comenzó y que no se guardó ningún resultado.

En las 180 ejecuciones con fallo realizadas con la versión 0.7.3, el banco ficticio contenía un solo pago. El agente reanudado entró en un estado `EffectInDoubt` y se detuvo a la espera de una persona. No dio por hecho que el pago original hubiera tenido éxito ni envió otro.

Es una garantía más acotada que la recuperación automática. La ejecución queda sin terminar hasta que una persona comprueba el proveedor o hasta que una función de conciliación pregunta al proveedor si la primera acción se completó. En un sistema real, el envoltorio necesita una consulta fiable, una clave de idempotencia del proveedor o un operador capaz de resolver la ambigüedad.

El autor de la biblioteca es también el autor de la prueba, y el experimento promociona su propia solución. La configuración abarca una sola herramienta, un único punto de fallo, los ajustes predeterminados de cada framework y un solo equipo con Windows. Un modelo ficticio elimina la variabilidad en el comportamiento del modelo, lo que facilita aislar el fallo de ejecución, pero no dice nada sobre las decisiones de un agente real. Con todo, la ejecución de diciembre reprodujo el mismo resultado que la prueba de Makboul del 19 de noviembre después de que los frameworks actualizaran sus versiones.

## Los efectos secundarios necesitan su propia máquina de estados

Los sistemas de aprobación suelen mostrar una secuencia limpia: proponer, aprobar, ejecutar y continuar. Una implementación duradera necesita más estados. Una acción puede estar propuesta, aprobada, iniciada, completada, rechazada, fallida o en estado incierto. Ese estado incierto es el que un reinicio no puede deducir a partir de su propio punto de control.

Esta distinción va más allá de los pagos. Un agente puede enviar un correo electrónico dos veces, crear dos recursos en la nube, publicar de nuevo el mismo mensaje o aplicar una migración de base de datos cuando el primer intento en realidad ya había funcionado. Una herramienta que se limita a reintentar cuando se agota el tiempo de espera convierte un resultado desconocido en un posible duplicado.

Los frameworks ofrecen suficiente control para abordar el problema. Los desarrolladores pueden encapsular las acciones externas en pequeñas funciones de herramienta, asignar identificadores de operación estables, guardar la intención antes de la ejecución y conciliar tras fallos ambiguos. Las herramientas que no pueden hacerse idempotentes necesitan un estado de parada explícito y un procedimiento humano. El historial de conversación del agente no es el libro de registro del mundo exterior.

En el directorio de pruebas de Makboul, la evidencia tiene una línea más de lo que debería. La aprobación aparece una vez. El pago aparece dos veces. Al añadir el envoltorio, el archivo vuelve a tener una sola línea y el agente reiniciado espera.

## Referencias

- Anthropic. (2026). *Hooks reference*. https://code.claude.com/docs/en/hooks
- Call4Agents. (2026). *Crash test leaderboard: does one approved payment run twice after a crash?* https://salahmakboul.github.io/call4agents/leaderboard/
- Google. (2026). *Resume Agents — Agent Development Kit*. https://adk.dev/runtime/resume/
- LangChain. (2026). *Interrupts*. https://docs.langchain.com/oss/python/langgraph/interrupts
- Microsoft. (2026). *Agent Framework Workflows — Checkpoints*. https://learn.microsoft.com/en-us/agent-framework/workflows/checkpoints
- OpenAI. (2026). *Human-in-the-loop — OpenAI Agents SDK*. https://openai.github.io/openai-agents-python/human_in_the_loop/
- Pydantic. (2026). *Deferred Tools*. https://pydantic.dev/docs/ai/tools-toolsets/deferred-tools/
