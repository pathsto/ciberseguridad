# Preguntar afuera también cuenta algo (7 min)

Para comparar con tu tabla:

- **20:40, `omar`.** Vale M1 por el equipo y la hora, y no lo explica: es otra cuenta y otra acción.
- **21:00:00, `nilda`.** Ninguna. «Hasta» no entra, así que a esa hora el cambio ya había terminado. Pueden ser los últimos archivos del mismo trabajo: se pregunta, no se supone.
- **22:10, `caja`.** L2: señalada, pero compartida.

## Quién se entera

Hasta acá, todos los papeles estaban adentro. A veces no alcanzan, y hay sitios que contestan sobre una dirección, un nombre o un archivo. Son útiles. Pero una pregunta también lleva información: quien la recibe puede saber quién pregunta y qué le interesa.

- **Un analizador público de archivos puede compartir lo que recibe.** VirusTotal, un servicio muy usado, dice en su página que los informes se comparten con su comunidad pública, y que el contenido de los archivos enviados puede llegar a sus clientes pagos.
- **Una consulta de nombres también habla.** Un documento de la IETF, que publica los estándares de internet, lo muestra así: que un nombre sea público no hace público quién lo consultó.
- **Muchos datos sueltos, juntos, dibujan a la organización.** Una guía del NIST avisa que, mirando un conjunto de indicadores de red, se puede inferir quiénes son los usuarios y qué herramientas de seguridad se usan.

## Tres preguntas antes de consultar

1. **¿Se puede contestar acá adentro?** Una lista que ya bajaste se consulta en tu copia, y nadie se entera de qué buscaste.
2. **¿Qué dice el pedido de nosotros?** Nombres de personas, de equipos o de la organización, archivos propios, las alertas mismas.
3. **¿Quién lo recibe?** Si puede ser quien está detrás de la dirección, no se pregunta: abrir su página le avisa que la estás mirando, y desde dónde.

La regla de esta clase: **no se hace si el pedido lleva datos de la organización o de su gente, o si le llega a quien podría estar detrás del problema.**

El caso intermedio es consultar una sola dirección pública en un servicio ajeno. Dice poco, pero dice que la viste. No hay una respuesta única: conviene decidirlo antes, por escrito, y no con cada alerta y apuro.

Sacar los nombres ayuda y no siempre alcanza. «Una biblioteca que viaja en un ómnibus» no nombra a nadie, y cualquiera del barrio sabe cuál es.

## Un ejemplo

En el taller de bicicletas llegó un correo con un archivo, `presupuesto-nilda.pdf`. Alguien propone subirlo a un analizador público.

- Adentro no se puede saber si es dañino, así que la primera pregunta no lo frena.
- La segunda sí: el nombre del archivo tiene el de una persona, y adentro puede haber datos de clientes.
- Entonces no se sube. Se lo deja sin abrir, se busca si ya llegó a otros, y se le pregunta a quien figura como remitente **por un medio que ya se conocía**, no contestando ese correo.

## Para decidir sin ayuda

Caso ficticio. En un coro, una alerta dice que la computadora de la secretaría se conectó con `203.0.113.77`. Alguien escribe: «No está en nuestra lista, así que es segura. Igual entré desde la secretaría para ver qué había, y no había nada raro. Le puse importancia baja, porque ese equipo no figura en el inventario».

Escribí qué está mal en cada oración y qué habrías hecho.

## Para llevarte

- Cada dato que se agrega lleva su fuente y su fecha, y es el que valía a la hora del evento.
- Lo que falta se escribe «sin dato». No es lo mismo que «poco importante».
- Un indicador vence y puede ser compartido. Un cambio previsto explica solo su equipo, su hora, su cuenta y su acción.
- Entraron doce alertas y salen doce. Eso no prueba que los datos sean los correctos.
- Preguntar afuera también cuenta algo. Primero se busca adentro.

> **Fuente:** qué comparte VirusTotal, de [How it works](https://docs.virustotal.com/docs/how-it-works), sin licencia abierta, consultada el 23 de diciembre de 2026; que una consulta de nombres muestra quién pregunta y qué, del §4.1 del [RFC 9076](https://www.rfc-editor.org/rfc/rfc9076.html#section-4.1). Los dos solo se enlazan. Qué se puede inferir de un conjunto de indicadores de red, de la tabla 3-2 de la [SP 800-150](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-150.pdf) del NIST, dominio público en Estados Unidos. Cambios: resumen en español. Las tres preguntas, la regla, el taller y el coro son propios de esta clase.
