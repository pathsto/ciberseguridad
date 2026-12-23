# Lo que falta y lo que sobra (9 min)

Hasta acá había una pregunta y se buscaba la conexión. Ahora, los dos casos incómodos: una conexión sin pregunta, y muchas preguntas raras sin conexión.

## Una conexión sin pregunta

Un flujo va hacia una dirección que ese equipo no pidió en todo el registro. Hay por lo menos cuatro explicaciones, y ninguna es rara:

| Qué pudo pasar | Qué se ve en los registros |
| --- | --- |
| **Caché del equipo.** Preguntó antes y guardó la respuesta mientras duraba el TTL | Quizás una consulta más vieja, fuera del período que estás mirando |
| **Dirección escrita.** El programa ya la trae y no necesita preguntar | Nada más |
| **DNS cifrado con otro servidor.** Le preguntó a uno de afuera | Un flujo hacia ese otro servidor |
| **Un registro incompleto.** El resolver no anotó o se perdió una parte | Huecos en el registro, para todos los equipos |

La caché tiene otra consecuencia: **contar consultas no es contar visitas**. Con un TTL de una hora, diez conexiones pueden salir de una sola pregunta.

El **DNS cifrado** protege la pregunta en el camino. Con DoT y DoQ, dos de sus formas, lo habitual es el puerto 853, y en los flujos se nota. Con DoH viaja por el puerto 443, el mismo que usa la web: por el puerto solo no se distingue. En los tres casos, si el servidor es ajeno, tu registro no tiene el nombre. El que recibe la pregunta sí lo tiene: cifrar el camino no se lo oculta a él.

> **Solo consulta:** los puertos de cada forma, en los §§4.2.1 y 4.2.2 de [SP 800-81r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-81r3.pdf), del NIST. Lo que sigue viendo el servidor, en el [§6.1.4 de RFC 9076](https://www.rfc-editor.org/rfc/rfc9076.html#section-6.1.4). En inglés. Paráfrasis.

## Muchas preguntas raras

Dos formas llaman la atención en un registro de consultas. Las dos tienen causas aburridas y causas serias:

| Forma | Una causa común | Una preocupante |
| --- | --- | --- |
| **Ráfaga de nombres que no existen**: muchos `NXDOMAIN` seguidos | Un resolver que bloquea nombres y contesta que no existen. O un programa que prueba con nombres al azar si la red le miente: Chromium tiene esa prueba, que pide tres, pero hoy viene apagada y solo corre si una política la activa | Un programa malicioso que inventa nombres hasta dar con el que su dueño registró. Se llama *domain generation algorithm* (DGA) |
| **Nombres largos y todos distintos** bajo un mismo dominio | Un antivirus que consulta por la huella (*hash*) de cada archivo, un código corto que sale de su contenido: la escribe dentro del nombre | Un programa que saca datos escribiéndolos, de a pedazos, dentro de los nombres |

La forma sola no separa las dos columnas. Sirve otro dato: qué programa preguntó, de quién es el dominio, si el resto de los equipos hace lo mismo, si en algún momento un nombre existió y hubo una conexión.

La última fila cambia algo más. Para contestar por un nombre nuevo, el resolver le pregunta al servidor de ese dominio. O sea que el nombre **ya salió** de la red, aunque el equipo nunca se conecte con nadie. Por eso «no hay flujos hacia afuera» no prueba que no salieron datos.

> **Solo consulta:** los nombres al azar, en el [código de Chromium](https://chromium.googlesource.com/chromium/src/+/main/chrome/browser/intranet_redirect_detector.cc), y que esa prueba viene apagada, en [otro archivo del mismo proyecto](https://chromium.googlesource.com/chromium/src/+/main/components/omnibox/browser/intranet_redirector_state.cc). La consulta por huellas, en el [servicio de Team Cymru](https://hash.cymru.com/docs_dns), que contesta `NXDOMAIN` si no conoce el archivo. Los nombres generados, en [T1568.002](https://attack.mitre.org/techniques/T1568/002/), de MITRE ATT&CK. Los datos dentro de consultas, en el §4.2.4 de SP 800-81r3. Todo en inglés. Paráfrasis.

## Un registro que habla de personas

Una lista de nombres consultados puede contar qué enfermedad preocupa a alguien o dónde busca trabajo. Se guarda para responder preguntas concretas, por un plazo decidido y con acceso limitado. Si para contestar alcanza con un equipo y diez minutos, no hace falta abrir el día de todos.

> **Solo consulta:** qué revela el nombre consultado, en el [§4.2 de RFC 9076](https://www.rfc-editor.org/rfc/rfc9076.html#section-4.2), en inglés. Paráfrasis.

## Para decidir sin ayuda

**Caso ficticio.** En la cerería, `10.9.1.44` hizo 200 consultas en una hora. Son nombres de 50 letras y números, todos distintos, bajo `respaldo.example`. No hay ningún flujo suyo hacia afuera. Alguien propone cerrar el caso: «No se conectó con nadie».

Antes del chequeo, escribí qué le contestarías y cuál es el primer dato que buscarías. La respuesta está al final de la solución de la práctica.

## Para llevarte

- Una consulta prueba que se preguntó. Para decir que hubo conexión hace falta un flujo posterior, del mismo equipo, hacia la dirección recibida.
- Una dirección es de quien la tenía **a esa hora**. Primero se pasa todo a UTC.
- Que falte una consulta tiene varias explicaciones: caché, dirección escrita, DNS cifrado o un registro incompleto.
- La forma de una serie dice dónde mirar, no qué la causó. Y un nombre consultado ya puede llevar datos afuera.
