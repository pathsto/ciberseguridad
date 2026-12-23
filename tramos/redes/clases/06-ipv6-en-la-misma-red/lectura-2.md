# Dos direcciones en la misma interfaz

## No es un error que haya más de una

En IPv4 es común que una interfaz tenga una sola dirección. En IPv6 lo normal es que tenga varias. Las primeras dos que hay que distinguir son estas:

| | Link-local | Global |
| --- | --- | --- |
| Cómo empieza | `fe80:` | en esta clase, `2001:db8:` |
| De dónde sale | la arma el equipo solo, apenas se activa la interfaz | hace falta un prefijo: lo anuncia un router o lo pone alguien a mano |
| Hasta dónde sirve | su propio cable o Wi-Fi: un router no la deja pasar | puede cruzar routers |
| Para qué se usa | hablar con los vecinos y con el router | hablar con equipos de otras redes, y también de la propia |

Toda interfaz con IPv6 tiene su link-local, haya o no un router. Por eso ver una dirección `fe80:` **no prueba que la red tenga IPv6 funcionando**. Prueba que ese equipo lo tiene activado.

## Por qué lleva la interfaz

Es la imprenta de la clase 4, ahora con IPv6 y un solo router. Tiene dos redes. En el mostrador está la `caja`; en el taller, el `plotter`. Las une `r1`:

```text
caja ------------ eth0 r1 eth1 ------------ plotter
     mostrador                   taller
```

Las dos interfaces de `r1` tienen direcciones que empiezan con `fe80::`, y en los dos cables puede haber vecinos. Si alguien le pide a `r1` que hable con `fe80::7`, ¿por cuál de los dos cables sale? La dirección no lo dice: el mismo `fe80::7` puede existir en los dos, y serían equipos distintos.

Entonces se agrega el dato que falta, con un `%`:

```text
fe80::7%eth0
```

Lo que va después del `%` es la **interfaz propia por la que hay que salir**. En Linux es su nombre; en Windows, un número. Vale solo adentro de ese equipo: en la computadora de al lado, el mismo cable puede llamarse `enp3s0`. No viaja en el paquete.

Una global no lleva `%`. Para elegir por dónde sale está la tabla de rutas, igual que en IPv4: se usa la fila más específica que incluya al destino.

## Vecinos en lugar de ARP

Para entregar una trama en su propio cable, un equipo necesita la dirección física (MAC) del vecino. En IPv4 la averigua con ARP: les pregunta a todos quién tiene esa dirección IP, y contesta el que la tiene. IPv6 no usa ARP. Usa dos mensajes de **ICMPv6**, el protocolo de avisos de IPv6:

1. **Neighbor Solicitation:** «¿quién tiene `fe80::7`? Mandame tu dirección física». No va a todos los equipos, sino a un grupo, el *solicited-node multicast*, que sale de los últimos 24 bits de la dirección buscada. El de `fe80::7` es `ff02::1:ff00:7`. Casi siempre, en ese grupo está solo el que la tiene.
2. **Neighbor Advertisement:** «yo, y mi dirección física es esta».

Lo aprendido queda en una tabla de vecinos, que en Linux se mira con `ip -6 neigh`. Una entrada `REACHABLE` tuvo confirmación hace poco. Una `FAILED` es de un vecino que no contestó.

De acá sale una consecuencia para cualquier filtro: **en IPv6, ICMPv6 no es un extra**. Si se corta entero, los equipos del mismo cable no pueden averiguar la dirección física de un vecino nuevo.

## Para completar

Desde la `caja`, con una sola interfaz, `eth0`. La razón de la primera fila está escrita; completá las otras.

| Destino | ¿Llega? | Por qué |
| --- | --- | --- |
| la link-local de `r1` en el mostrador, con `%eth0` | sí | está en el mismo cable, y el `%` dice por dónde salir |
| la link-local del plotter, con `%eth0` | … | … |
| la global del plotter | … | … |

> **Fuente:** que toda interfaz tiene una link-local, que un router no la reenvía y el grupo al que va la pregunta, de los §§2.1, 2.5.6 y 2.7.1 del [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291.html). El `%`, del §6 del [RFC 4007](https://www.rfc-editor.org/rfc/rfc4007.html) y el §1 del [RFC 9844](https://www.rfc-editor.org/rfc/rfc9844.html). Los mensajes entre vecinos, del §3 del [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.html). Los estados de la tabla, de [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html). Todo eso solo se enlaza. El caso y las tablas son propios.
