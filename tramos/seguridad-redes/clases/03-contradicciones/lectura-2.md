# Dos explicaciones y el dato que las separa

## Una segunda oferta

Caso ficticio. En un taller que repara órganos de iglesia, el servidor DHCP es `192.168.52.2`, con la MAC `:02`. La computadora `afinado` se enciende y pide una dirección. Su captura muestra:

| N.º | De | Mensaje |
| --- | --- | --- |
| 1 | `afinado` | DISCOVER: ¿alguien reparte direcciones? |
| 2 | `:02` | OFFER del servidor `192.168.52.2`: te ofrezco la `192.168.52.31` |
| 3 | `:9e` | OFFER del servidor `192.168.0.1`: te ofrezco la `192.168.0.14` |
| 4 | `afinado` | REQUEST, para todos: pido la `192.168.52.31` al servidor `192.168.52.2` |

El paquete 3 contradice la lista: hay una segunda oferta, de un servidor que nadie anotó. Que haya dos ofertas no alcanza para decirlo. Un mismo servidor puede ofrecerle a varios equipos, y una red puede tener dos servidores previstos. Se comparan la MAC, el servidor y los datos que entrega.

**Completá una razón.** «Con esta captura no puedo asegurar que las demás computadoras hayan pedido bien, porque…»

## De dónde puede salir

El RFC 6104 trata de los anuncios de router que no corresponden, y junta las causas en tres grupos. Sirven también para una oferta de DHCP:

- **Quien administra se equivocó:** cargó mal un router o unió dos redes que iban separadas.
- **Quien usa la red se equivocó:** enchufó un router hogareño, o dejó encendida la función de compartir internet de su notebook. Esa función puede mandar a la vez anuncios de IPv6 y ofertas de DHCP.
- **Alguien lo hizo a propósito.**

Los autores cuentan que los casos accidentales eran muy comunes y que de los otros casi no había informes. Eso era en 2011, y dice dónde conviene mirar primero. No dice cuál de los tres es el tuyo.

## Qué dato separa

Un dato sirve si se espera **distinto** según la explicación:

| Dato | Qué separa |
| --- | --- |
| Lo que dice el paquete: IP, MAC, servidor | Poco. Lo escribe quien lo manda, y se puede copiar |
| El **puerto del switch** por el que entró | Mucho. Lo anota el switch, no quien manda, y lleva a un cable |
| Qué hay enchufado ahí y cómo está configurado | Si fue un router hogareño, una máquina vieja u otra cosa |
| El cuaderno de cambios | Si alguien lo había previsto |
| Si la MAC de la lista **sigue hablando** después del cambio | Si la reemplazaron o si hay dos a la vez |

La última fila se ve en la captura. Si a las 10:00 la `.5` está en `:5c`, a las 10:01 en `:05` y a las 10:02 otra vez en `:5c`, un reemplazo de placa ya no alcanza: la placa vieja sigue en la red. Un equipo que nota que otro usa su dirección puede volver a anunciarla para defenderla.

## Hasta dónde se puede escribir

Seguir el cable suele decir **qué** equipo es. **Por qué** está ahí es otra pregunta, y a veces queda sin respuesta. Por eso conviene escribir «un equipo del puerto 8 ofrece direcciones», y no «un atacante», hasta tener algo que lo muestre.

Mientras tanto se puede actuar. Si un equipo que no está en la lista reparte datos que no van, desconectar ese puerto lo frena, haya sido un error o no. Antes, anotá el puerto y la hora, y guardá la captura: después ya no va a contestar. Y no termina ahí. Quien ya tomó esos datos los puede conservar un tiempo, así que hay que revisar también a los demás.

> **Fuente:** las causas, la función de compartir internet, que puede traer también un servidor DHCP, y la frecuencia, de los §§2 y 5.2 del [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html), de T. Chown y S. Venaas; que un dato malo queda después de recibirlo, del §5.5. Que el cliente elige entre las ofertas que recibe y le avisa a todos, del §3.1 del [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html). La defensa de una dirección, del §2.4 del [RFC 5227](https://www.rfc-editor.org/rfc/rfc5227.html). Todos se enlazan, sin copiarlos. El caso, la tabla de datos y los consejos son propios.
