# Qué protege TLS y qué queda a la vista

## La tablet del muelle

Caso ficticio. En un club de remo, una tablet en el muelle muestra qué bote está libre. Se lo pide a `https://reservas.remo.test`. Comparte la red wifi con todos los que esperan su turno.

Tres recordatorios, porque la clase se apoya en ellos:

- **DNS** traduce un nombre a una dirección IP.
- **TCP** abre una conexión entre dos programas y entrega los bytes en orden.
- **HTTP** es la forma del pedido y de la respuesta. En `http://`, esos mensajes viajan por la conexión TCP tal como se escriben: quien pueda copiar los paquetes los lee.

**TLS** (*Transport Layer Security*) se pone en el medio, entre TCP y HTTP. Con `https://` pasa esto, en orden: se abre la conexión TCP, los dos programas hacen el **handshake** de TLS y recién entonces viaja el pedido HTTP. TLS da tres cosas:

- **Nadie en el camino lee** el contenido.
- **Nadie en el camino lo cambia** sin que se note.
- **El cliente sabe con quién habla**, si comprueba el certificado del servidor.

Las dos primeras dependen de la tercera. Cifrar para la persona equivocada no sirve de nada.

## Lo que igual se ve

TLS va adentro de TCP, y TCP adentro de IP. Las cabeceras de afuera no se cifran: sin ellas, los routers no sabrían a dónde mandar el paquete.

| Quien copia los paquetes en el wifi | ¿Lo ve? |
| --- | --- |
| Las dos direcciones IP y los puertos | Sí |
| Cuándo se habla y cuántos bytes van en cada sentido | Sí |
| El nombre pedido, `reservas.remo.test` | Sí, salvo que se use ECH |
| La ruta, `/reservas`, y las cabeceras de HTTP | No |
| La respuesta | No |

¿Por qué se ve el nombre? Un mismo servidor puede atender varios sitios, cada uno con su certificado. El cliente dice cuál quiere en su primer mensaje, en un campo llamado **SNI** (*Server Name Indication*). Ahí todavía no hay claves para cifrar.

**ECH** (*Encrypted Client Hello*) es una extensión reciente que cifra también ese nombre. Tienen que usarla los dos lados. No esconde la dirección de destino, y el nombre puede verse por otro lado, como una consulta DNS sin cifrar.

Los tamaños también cuentan algo. Si un sitio tiene pocas páginas y cada una pesa distinto, el tamaño puede alcanzar para adivinar cuál se abrió.

## El handshake de TLS 1.3

Estos registros son reales: los anotó un programa puesto entre un cliente y un servidor propios, sin descifrar nada. Un **registro** es la unidad en la que TLS manda sus bytes.

```text
cliente  -> servidor    512 bytes  handshake, a la vista: ClientHello
servidor -> cliente     122 bytes  handshake, a la vista: ServerHello
servidor -> cliente       1 bytes  ChangeCipherSpec
servidor -> cliente      23 bytes  datos cifrados
servidor -> cliente     495 bytes  datos cifrados
servidor -> cliente      96 bytes  datos cifrados
servidor -> cliente      69 bytes  datos cifrados
```

1. **ClientHello**: el cliente ofrece versiones y algoritmos, manda su parte para acordar una clave y dice el nombre que busca.
2. **ServerHello**: el servidor elige y manda su parte. Con las dos partes, cada lado calcula las mismas claves. Quien solo mira no puede calcularlas.
3. **Desde ahí, todo lo del handshake va cifrado**, incluido el certificado. `ChangeCipherSpec` no lleva información: queda para que algunos equipos del camino, que esperan ver TLS 1.2, no corten la conexión.

Hasta la versión 1.2, el certificado viajaba a la vista. En la práctica vas a comparar las dos.

## Qué une un certificado

Un **certificado** es un documento firmado que une cuatro cosas:

- uno o más **nombres**: para quién vale;
- una **clave pública**;
- dos **fechas**: desde cuándo y hasta cuándo;
- la **firma** de una **autoridad** (*certificate authority*, CA), que responde por esa unión.

La clave pública tiene una pareja, la **clave privada**, que el servidor guarda y no manda nunca. Lo que se firma con la privada se comprueba con la pública.

El certificado se le muestra a cualquiera que se conecte, así que cualquiera puede copiarlo. Por eso no alcanza con mostrarlo: en el mensaje siguiente, `CertificateVerify`, el servidor **firma el handshake con su clave privada**. Quien copió el certificado no puede hacer esa firma.

Un certificado no dice que el sitio sea honesto ni que sus datos sean ciertos. Dice que esa clave es la de ese nombre.

> **Fuente:** el orden del handshake, qué mensajes van cifrados y para qué sirve cada uno, del §2 del [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html); `CertificateVerify`, de su §4.5.2; `ChangeCipherSpec`, de su apéndice E.4, y lo que cuentan los tamaños, del F.3. El SNI, del §3 del [RFC 6066](https://www.rfc-editor.org/rfc/rfc6066.html). Que el nombre queda a la vista, y qué cambia con ECH y qué no, del §1 del [RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html). Qué une un certificado, de los §§4.1.2.5 y 6 del [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html). Todos solo se enlazan. El caso es propio; los registros son una salida del laboratorio de esta clase, recortada.
