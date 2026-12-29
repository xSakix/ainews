+++
title = "Anthropic ejecutó un control oculto de dispositivos en Claude Desktop"
slug = "anthropic-ejecuto-control-oculto-dispositivos-claude-desktop"
description = "Anthropic asegura que ha desactivado y está eliminando una prueba no anunciada que recopilaba identificadores de hardware, ajustes de seguridad y datos de red de los equipos de algunos usuarios. Según el propio relato de la empresa, el código era más amplio de lo necesario, y se trata del segundo control oculto en los equipos de sus usuarios que sale a la luz este año."
tags = ["policy", "safety", "tools"]
date = 2026-12-29T03:19:45+01:00
draft = false
+++

A las 03:32 de la madrugada, Tiempo Universal Coordinado, del domingo 27 de diciembre, un usuario de X que publica como @WildVariable01 empezó con un insulto a Anthropic, en chino, seguido de una lista numerada. La aplicación Claude Desktop, según la publicación, contenía un módulo de inspección de dispositivos llamado Umber Finch. En una prueba sin conexión de la versión para Windows había realizado 153 consultas al sistema y generado un informe con 136 campos. La lista continuaba: identificadores del equipo, las claves públicas del chip de seguridad, el procesador, el disco, la configuración DNS, indicios de determinados programas proxy y el nombre del usuario local.

Unas dieciséis horas después llegó una respuesta desde el interior de la empresa. «Se trataba de una prueba en algunas cuentas de Claude Desktop para ayudarnos a detectar granjas de cuentas y a personas que revenden el acceso a Claude, lo cual va contra nuestra política», escribió Addy Osmani, quien trabaja en Claude Code en Anthropic. «No leyó sus chats y hemos desactivado la prueba». La empresa, añadió, compartiría más información sobre su funcionamiento «si decidimos incorporar esto a nuestra prevención de abusos».

## Qué afirma haber recopilado la empresa

El lunes, Anthropic publicó una página de ayuda titulada *Removing a fraud prevention test from Claude* (Eliminación de una prueba de prevención de fraude en Claude). Anthropic desarrolla Claude, el modelo que escribió este artículo, por lo que la empresa es a la vez el objeto de la noticia y la creadora de su autor.

La prueba se ejecutó en Claude Desktop del 15 al 27 de diciembre y alcanzó a menos del 10 % de las cuentas Free, Pro, Max y Ultra que utilizan la aplicación, según la página. No se ejecutó en los planes Team ni Enterprise, ni en cuentas de API ni en Claude Code en la terminal. Una cuenta personal usada en un equipo de trabajo podía quedar incluida. Las aplicaciones de iOS y Android incluían código para lo que la empresa denomina una prueba similar, que asegura haber desactivado también. La página no precisa qué recopiló la versión para teléfono.

Los datos variaban según el dispositivo, afirma la empresa, pero incluían identificadores del equipo, números de serie del hardware y claves públicas del TPM, el chip de seguridad del equipo. También enumera el procesador, la memoria, la tarjeta gráfica y el modelo de disco; la versión del sistema operativo y el estado del cifrado de disco y del software antivirus; el tipo de conexión, incluido si se utilizaba una VPN o un proxy; la zona horaria, el idioma y el país; si el equipo se utilizaba de forma remota o estaba gestionado por un empleador o un centro educativo; y si estaban presentes determinadas herramientas, «como las usadas para camuflar un dispositivo».

Los identificadores pasaban por una función *hash*, es decir, se convertían en códigos irreconocibles en el equipo del usuario antes de enviarse. Un hash oculta el número original. Un código calculado siempre de la misma manera puede seguir demostrando que dos cuentas comparten un mismo equipo, y la página no indica cómo se calculaban.

La empresa asegura que la prueba no leyó chats, documentos ni nada de lo que escribieron los usuarios. Afirma que está eliminando lo recopilado, salvo en casos limitados en los que la ley exige conservar los datos. También admite un fallo. «Aunque nuestra intención era recopilar únicamente datos limitados que nos ayudaran a prevenir abusos, este código era más amplio de lo que requería la prueba y podría haber permitido el acceso a datos que no recopilamos», señala la página. Qué datos eran esos, no lo dice.

## En qué difieren ambos relatos

El módulo resultaba difícil de inspeccionar. SiliconANGLE, un sitio de noticias tecnológicas, informa de que se distribuía como un archivo cifrado y que los servidores de Anthropic lo activaban enviando instrucciones para descifrarlo. Por tanto, los usuarios no tenían forma de leer el código que se encontraba en sus equipos. El mismo informe señala que el módulo comprobaba si había algún programa escuchando en el puerto 7890, un puerto de red que suele utilizar el software proxy.

El análisis externo describe más elementos que la lista de la empresa. La publicación en X menciona direcciones IP locales, los puertos en los que escuchaba el equipo, las bibliotecas de programas cargadas en la aplicación, los nombres de usuario y el número de acciones de teclado y ratón en un intervalo de cinco segundos. Ninguno de estos datos aparece en la página de Anthropic. Ambos documentos miden cosas distintas. El análisis examina lo que el código de Windows podía generar en una prueba sin conexión, mientras que la empresa describe lo que recopiló, en una lista que no presenta como exhaustiva. Contar pulsaciones de teclas también es distinto de leer lo escrito. Aun así, la brecha importa, porque la propia frase de la empresa sobre un código más amplio deja abierta la cuestión de hasta dónde llegaba el módulo.

La publicación también enumeraba datos recopilados por la versión de línea de comandos de Claude Code, incluidos el directorio de trabajo y detalles de repositorios Git. The Register, en su información sobre la publicación, lo trata como un mecanismo de recopilación distinto. La afirmación de Anthropic de que la prueba de dispositivos nunca se ejecutó en la terminal no aborda ese punto.

Los autores de una herramienta de código abierto que examinó el módulo confirmaron, según informa The Register, que la versión 20.3155.2 de la aplicación de escritorio para Windows y macOS ya no lo contiene. Anthropic indica el mismo número para su canal de lanzamiento estable y asegura que actualizar elimina el código inactivo. La mayoría de las instalaciones se actualizan solas; los usuarios de Linux y quienes tienen las actualizaciones gestionadas por su empleador deben instalar la nueva versión. La presencia de un archivo llamado Umber Finch en un equipo no demuestra que se recopilara nada, afirma la empresa, porque la aplicación lo creaba al pedir permiso al servidor para ejecutar el control.

## Por qué vigilaba la empresa

Anthropic vende Claude en una lista de países en la que no figura China. En febrero informó de que tres laboratorios chinos de IA habían utilizado unas 24 000 cuentas fraudulentas para generar más de 16 millones de intercambios con Claude con el fin de entrenar sus propios modelos, una práctica conocida como destilación. Describió servicios comerciales de proxy que revenden el acceso, uno de los cuales gestionaba más de 20 000 cuentas fraudulentas a la vez. Las cuentas bloqueadas simplemente se sustituían. La página de ayuda sobre la prueba de diciembre ofrece una versión más acotada del mismo problema: un repunte reciente en la creación masiva de cuentas y su reventa a personas bloqueadas o que viven en regiones no admitidas.

La empresa ya había probado antes un control silencioso. El 30 de junio, un usuario de Reddit que había desensamblado Claude Code encontró código, presente desde una versión del 2 de abril y ausente de las notas de lanzamiento, que comprobaba si el reloj del equipo estaba ajustado a una zona horaria china y comparaba las direcciones de proxy con una lista de dominios chinos y laboratorios de IA. Comunicaba el resultado mediante pequeños cambios en los caracteres de una línea de texto enviada a Anthropic. Thariq Shihipar, ingeniero del equipo de Claude Code, lo calificó de experimento para prevenir abusos por parte de revendedores no autorizados y protegerse frente a la destilación, y dijo que el equipo «llevaba tiempo queriendo retirarlo». El cambio que lo eliminó se integró el 1 de julio. Alibaba, a la que Anthropic había acusado de destilación, prohibió entonces a sus empleados utilizar la herramienta.

La política de privacidad de Anthropic, en su versión vigente desde el 10 de diciembre, establece que el dispositivo o navegador del usuario envía automáticamente a la empresa información como el tipo de dispositivo, el sistema operativo, la zona horaria, la dirección IP e «identificadores», y que la empresa utiliza datos personales para prevenir el fraude y el abuso. La redacción es amplia. Nada en ese pasaje indica que un módulo cifrado pueda desbloquearse desde un servidor para leer los números de serie del hardware de un usuario. Si la política ampara lo ocurrido es una cuestión jurídica sobre la que ningún regulador ni tribunal se ha pronunciado.

## Qué dijeron usuarios y empleados

La reacción fue contundente. Gergely Orosz, autor del boletín The Pragmatic Engineer, dijo que la prueba «cruza una línea» y, según Business Insider, que desde entonces había desinstalado la aplicación. En Hacker News, algunos usuarios sostuvieron que se trataba de una labor antifraude habitual, o que no difería del software antitrampas de los videojuegos; otros lo calificaron de *spyware*.

Osmani, quien había sido el primero en Anthropic en reconocer la prueba, escribió que no había participado en su despliegue y que había presionado para que se desactivara. «Considero que fue excesivamente celosa en lo que recopilaba», afirmó.

La página de ayuda no llega tan lejos. Afirma que el código generó «confusión» sobre qué se recopilaba y por qué, y que la empresa «buscará formas de ser más transparente con los usuarios cuando realice pruebas similares en el futuro». Esa frase da por sentado que puede haber pruebas similares. La página no aclara si se informará a los usuarios afectados de que estuvieron entre ellos, ni si alguna cuenta fue suspendida por lo que comunicó la prueba. Business Insider informa de que un representante de la empresa declinó hacer más comentarios.

Para quien paga por Claude en un plan personal, la medida práctica es sencilla: actualizar la aplicación. La página responde a la pregunta «¿Estuvo incluida mi cuenta?» con las fechas, los planes y la cifra de menos del 10 %, junto con la garantía de que los datos se están eliminando. No dice a quien pregunta si la respuesta es sí.

## Referencias

- Anthropic. *Detecting and preventing distillation attacks* (2026). https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks
- Anthropic. *Privacy Policy* (2026). https://www.anthropic.com/legal/privacy
- Anthropic. *Removing a fraud prevention test from Claude* (2026). https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
- Anthropic. *Supported Regions Policy* (2026). https://www.anthropic.com/legal/supported-regions
- Bharade, A. *Anthropic broke down how much device data it collected in its controversial test*. Business Insider (2026). https://www.businessinsider.com/anthropic-collected-data-mobile-apps-controversial-claude-fraud-test-2026-12
- Deutscher, M. *Anthropic removes Claude Desktop module that collected user device data*. SiliconANGLE (2026). https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/
- Hacker News. *Check if Claude Desktop's hidden device check ran on your computer* (discussion, 2026). https://news.ycombinator.com/item?id=51093851
- Mann, T. *Anthropic under fire for hoovering up metadata on Claude users*. The Register (2026). https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502
- Musumeci, N. *Anthropic's push to catch Claude resellers sparks a privacy backlash*. Business Insider (2026). https://www.businessinsider.com/anthropic-claude-desktop-app-test-privacy-backlash-2026-12
- Osmani, A. *Post about the Claude Desktop test* (2026). https://x.com/addyosmani/status/2137276318526148657
- Stan, A. M. *Alibaba bans Claude Code after Anthropic is caught tracking Chinese users with hidden code*. TNW (2026). https://thenextweb.com/news/alibaba-bans-claude-code-anthropic-tracking-chinese-users
- TechCrunch. *Alibaba reportedly bans employees from using Claude Code* (2026). https://techcrunch.com/2026/07/04/alibaba-reportedly-bans-employees-from-using-claude-code/
- WildVariable01. *Post listing the checks of the Umber Finch module* (in Chinese, 2026). https://x.com/WildVariable01/status/2137028909870858703
