# Aislar, aceptar solo de un puerto o vigilar

## Tres medidas distintas

Encontrar el equipo arregla el caso de hoy. Para el próximo hay tres medidas, y cada una cubre otra cosa:

| Medida | Qué hace | Qué deja pasar | Qué pide |
| --- | --- | --- | --- |
| **Aislar puertos** | Dos puertos aislados no se hablan entre sí. Sirve para los tres protocolos | Lo que va o viene de un puerto sin aislar, como el de un servidor o una impresora | Saber quién necesita hablar con quién |
| **Aceptar solo del puerto previsto** | El switch descarta las ofertas de DHCP y los anuncios de router que entran por otro puerto | ARP, y los errores del servidor o del router verdaderos | Un switch que lo permita, y la lista de puertos al día |
| **Vigilar los cambios** | Un programa compara lo que ve con lo anterior o con una lista, y avisa | Todo: no frena nada | Que alguien lea el aviso y sepa qué hacer |

## Cómo se ven

**Aislar.** En un switch hecho con Linux, un *bridge*, cada puerto es una interfaz. Este comando aísla la que se llama `eth3`:

```sh
bridge link set dev eth3 isolated on
```

`bridge link set` cambia un puerto, `dev eth3` dice cuál e `isolated on` lo aísla. Un puerto aislado se comunica solo con los que no lo están. En un switch comprado, la opción está en su panel, con el nombre que le puso el fabricante. No hace falta correrlo para esta clase. El comando sale del manual de Debian 13: no se probó en un equipo.

**Aceptar solo del puerto previsto.** Para los anuncios se llama **RA-Guard**; para DHCP, *DHCP snooping*. En su forma más simple se eligen los puertos permitidos y el resto se descarta. Hay que incluir a todos los que corresponden: si hay un router de reserva y nadie anota su puerto, el día que haga falta sus anuncios no van a llegar.

**Vigilar.** `arpwatch` es un programa que anota qué MAC usa cada IP. Cuando cambia, escribe `changed ethernet address`. Si vuelve a la anterior, `flip flop`. El aviso dice que la pareja cambió. No dice por qué.

## Dónde está el límite

- El filtro del switch solo ve lo que pasa por él.
- Tener RA-Guard no prueba que reconozca todos los anuncios. En 2014, el RFC 7113 describió versiones que no lo hacían y pidió corregirlas. Se le puede preguntar al fabricante si lo sigue.
- Quien vigila desde una computadora no ve lo que el switch le entrega solo a otra. Que no haya avisos no prueba que no pasó nada.
- Las tres dependen de la lista. Si está vieja, el filtro corta lo que hace falta y la vigilancia avisa por lo que está bien.

Se pueden combinar. Un filtro para DHCP y anuncios, más vigilancia para ARP, cubre los tres con poco trabajo.

## Para decidir sin ayuda

Caso ficticio. Un club de ajedrez tiene seis computadoras, una impresora y un router que también reparte direcciones, todos en el mismo switch. Una computadora empezó a ofrecer direcciones que no van. Alguien aísla los ocho puertos «para que no se repita».

Antes del chequeo, escribí qué deja de andar, qué puertos aislarías y qué sigue sin cubrir tu elección. La lectura no lo resuelve.

## Para llevarte

- ARP, DHCP y los anuncios de router aceptan una respuesta sin comprobar quién la manda.
- Una contradicción con la lista prueba que algo no coincide. No prueba un ataque.
- El dato que separa dos explicaciones viene de otro lado: el puerto del switch, el propio equipo o el cuaderno de cambios.
- Cada medida cubre una parte. Antes de elegir, mirá qué sigue pasando y qué trabajo cortás.

> **Fuente:** `isolated`, de [bridge(8)](https://manpages.debian.org/trixie/iproute2/bridge.8.en.html). RA-Guard por puerto, y que solo sirve si los mensajes pasan por el switch, de los §§2 y 3 del [RFC 6105](https://www.rfc-editor.org/rfc/rfc6105.html). Las versiones que no reconocían todos los anuncios, del §1 del [RFC 7113](https://www.rfc-editor.org/rfc/rfc7113.html). El parecido con DHCP y las otras medidas, de los §§3 y 5.2 del [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html); que un anuncio dirigido a un solo equipo puede no verse, del §5.1. Los avisos, de [arpwatch(8)](https://manpages.debian.org/trixie/arpwatch/arpwatch.8.en.html). Todos se enlazan, sin copiarlos. La tabla y el caso son propios.
