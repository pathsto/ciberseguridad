# Solución: tres capturas del taller de barriletes

Las salidas son reales. Las dio el laboratorio el 23 de diciembre de 2026, con Python 3.14.3 en macOS. Las capturas las armó un programa: el resultado muestra cómo leerlas, no cómo se portó una red.

## 1. Las causas y las medidas

- **§2.2:** repartir direcciones por DHCP para IPv4. El texto habla de un servidor DHCPv4 que no corresponde.
- **§2.3:** que había pocos informes de casos a propósito, si había alguno, y que los accidentales eran muy comunes. Es de febrero de 2011.
- **§3.2:** en las que no tienen switches que se puedan administrar.
- **§3.6:** porque identificarse no evita un error de configuración. Alguien entra con su usuario y enciende igual la función de compartir internet.
- **§3.7:** la dirección permitida puede quedar vieja. El equipo rechaza al router nuevo, y ya no hay cómo avisarle por la red.
- **§3.8:** qué anuncios están bien: de qué origen, con qué prefijo o las dos cosas.

## 2. Una dirección que cambia de MAC

Los paquetes que deciden:

```text
 2  09:00:00.001  00:00:5e:00:53:10 > 00:00:5e:00:53:20
    ARP respuesta: 192.168.70.10 está en 00:00:5e:00:53:10
 5  09:00:41.200  00:00:5e:00:53:30 > ff:ff:ff:ff:ff:ff
    ARP pregunta: ¿quién tiene 192.168.70.1? Pregunta 192.168.70.30, que está en 00:00:5e:00:53:30
 7  09:05:06.000  00:00:5e:00:53:31 > ff:ff:ff:ff:ff:ff
    ARP aviso para todos: 192.168.70.30 está en 00:00:5e:00:53:31
 8  09:08:32.400  00:00:5e:00:53:77 > ff:ff:ff:ff:ff:ff
    ARP aviso para todos: 192.168.70.10 está en 00:00:5e:00:53:77
 9  09:08:33.000  00:00:5e:00:53:20 > 00:00:5e:00:53:77
    192.168.70.20 > 192.168.70.10  ping, pedido
10  09:08:34.100  00:00:5e:00:53:10 > ff:ff:ff:ff:ff:ff
    ARP aviso para todos: 192.168.70.10 está en 00:00:5e:00:53:10
13  09:09:00.700  00:00:5e:00:53:77 > ff:ff:ff:ff:ff:ff
    ARP pregunta: ¿quién tiene 192.168.70.1? Pregunta 192.168.70.10, que está en 00:00:5e:00:53:77
14  09:09:01.000  00:00:5e:00:53:20 > 00:00:5e:00:53:77
    192.168.70.20 > 192.168.70.10  ping, pedido
```

**La tabla completa** tiene siete filas: 1, 2, 5, 7, 8, 10 y 13. Coinciden 1, 2, 5, 7 y 10. No coinciden **8 y 13**.

**Las dos direcciones.** La `.30` pasa de `:30` a `:31`, y la lista lo tenía previsto: placa nueva el 3 de marzo. La `.10` pasa de `:10` a `:77`, y nadie lo anotó. Que el cambio del `plotter` coincida con lo previsto no prueba quién lo hizo; solo dice que no hay contradicción.

**El paquete 6** pregunta si alguien usa la `.30` desde `0.0.0.0`. Quien pregunta todavía no tiene dirección y no dice que sea suya.

**Qué está probado:**

- `:77` dijo dos veces que tiene la `.10` (8 y 13), una como aviso y otra adentro de una pregunta.
- `mesa` le mandó a `:77` dos pings que eran para la `.10` (9 y 14). En la captura no aparece respuesta a esos dos.
- `:10` siguió hablando después del primer aviso (10 y 12).

**Dos explicaciones:** otro equipo tiene la misma dirección por error, o alguien la usa a propósito. Un simple reemplazo de placa no alcanza, por el paquete 10: la placa de la lista sigue en la red. Si escribiste que `planos` podría tener una segunda placa que nadie anotó, también vale; la lista dice que tiene una sola, y la lista puede estar mal.

**El dato que las separa:** por qué puerto del switch entró `:77`, qué equipo hay ahí, cómo tiene puesta la dirección y quién lo encendió. Otro ARP no sirve.

## 3. Una oferta y un anuncio de más

**Lo esperado:** servidor `192.168.70.2`, router `192.168.70.1`, DNS `192.168.70.2`, y que lo mande `:02`.

```text
 3  09:00:00.019  00:00:5e:00:53:88 > 00:00:5e:00:53:20
    192.168.8.1 > 192.168.8.23  DHCP OFFER xid 51a0c7e2, para 00:00:5e:00:53:20, dirección 192.168.8.23, servidor 192.168.8.1, router 192.168.8.1, dns 192.168.8.1
 8  09:01:35.021  00:00:5e:00:53:88 > ff:ff:ff:ff:ff:ff
    192.168.8.1 > 255.255.255.255  DHCP OFFER xid 0b3f9d14, para 00:00:5e:00:53:11, dirección 192.168.8.24, servidor 192.168.8.1, router 192.168.8.1, dns 192.168.8.1
12  09:03:00.030  00:00:5e:00:53:21 > ff:ff:ff:ff:ff:ff
    0.0.0.0 > 255.255.255.255  DHCP REQUEST xid 7c22e8a9, pide 192.168.8.25, al servidor 192.168.8.1
```

**Contradicen la lista el 3 y el 8.** El 2 y el 7 son del servidor previsto, para dos equipos distintos.

**Quién eligió a quién:**

- `mesa` eligió a `reparto` (4), y se ve el ACK (5).
- `costura` también (9 y 10).
- `catalogo` eligió a `192.168.8.1` (12). No se ve el ACK.

**La oferta que no se ve.** `catalogo` pide una dirección que alguien le tuvo que ofrecer. Esa respuesta fue solo para él, y el switch no se la entregó a `mesa`. Tampoco se sabe si recibió el ACK: puede estar trabajando con esos datos o no. Hay que mirarlo ahí.

- **Está probado:** que `:88` ofreció direcciones a dos equipos (3 y 8) y que `catalogo` eligió a ese servidor (12).
- **Dos explicaciones:** un router hogareño, o una notebook que comparte internet, conectado por error; o un equipo puesto a propósito para que los demás salgan por él.
- **El dato:** en qué puerto está `:88`, qué aparato es y quién lo conectó.

**El anuncio:**

```text
 5  09:00:00.120  00:00:5e:00:53:88 > 33:33:00:00:00:01
    fe80::200:5eff:fe00:5388 > ff02::1  anuncio de router: prefijo 2001:db8:99::/64, sirve como router 1800 s
 6  09:00:00.400  00:00:5e:00:53:20 > 33:33:ff:35:d2:1f
    :: > ff02::1:ff35:d21f  pregunta quién tiene 2001:db8:99:0:77e1:c4b:9a35:d21f (comprueba que esté libre)
 7  09:00:06.000  00:00:5e:00:53:20 > 00:00:5e:00:53:88
    2001:db8:99:0:77e1:c4b:9a35:d21f > 2001:db8:500::5  ping, pedido
```

**No corresponde el 5.** `router` (2 y 8) y `respaldo` (3) figuran en la lista y anuncian el prefijo previsto.

- **Está probado:** que `:88` se anunció como router (5), que `mesa` armó una dirección con ese prefijo (6) y que mandó por `:88` un paquete hacia afuera (7). No se ve respuesta.
- **Dos explicaciones:** las mismas dos. Otra que vale: un cable unió esta red con otra.
- **El dato:** el mismo. Además, qué prefijo anuncia ese aparato en su configuración.

**Lo que tienen en común:** la MAC `:88`. El §2.2 dice que la función de compartir internet suele traer también un servidor DHCP. Eso lo hace verosímil. No lo prueba: una MAC se puede copiar. Lo confirma encontrar el aparato.

```text
== casos
bien     arp: coincide
bien     dhcp: coincide
bien     anuncios: coincide
Capturas: 3 de 3
Todo bien
```

## 4. Una red que no conocés

Cambia en cada corrida, así que no hay una respuesta fija. Lo que más confunde:

- **La cámara** cambia de placa y está previsto.
- **Una oferta que copia la dirección del servidor.** Coincide la IP y no la MAC ni el router que entrega.
- **Un anuncio con otro prefijo que viene de un router de la lista.** La contradicción está en el prefijo, y la MAC que va es la de ese router.

## 5. Seguir el cable y elegir

**`:77`, en el puerto 7.** Es la computadora que hacía de `planos` hasta enero, con la misma dirección puesta a mano. Arrancó a las 09:08, y Ramiro cuenta que la encendió para buscar un diseño. Queda la explicación del error, con tres datos que coinciden: la configuración vieja, la hora del arranque y el relato de Ramiro. Nada apoya la otra. Se arregla apagándola o dándole otra dirección.

**`:88`, en el puerto 8.** Es un router hogareño. Se sabe qué es y que hace las dos cosas. **No se sabe quién lo enchufó ni para qué**: el error sigue siendo lo más verosímil, y el dato no descarta la otra. Se desconecta igual, se guarda lo encontrado y se revisa qué configuración le quedó a `catalogo` y a `mesa`.

**Cada medida, con los dos equipos todavía enchufados:**

| | ARP de `:77` | DHCP de `:88` | Anuncio de `:88` |
| --- | --- | --- | --- |
| Aislar los tres puertos de escritorio, el 7 y el 8 | Frena hacia los tres | Frena hacia los tres | Frena hacia los tres |
| Aceptar DHCP y anuncios del puerto previsto | Nada | Frena | Frena |
| Vigilar | Avisa | Avisa | Avisa |

Aislar no frena lo que va a los puertos sin aislar. El ARP y el anuncio, que van a todos, siguen llegando a `planos` y a los demás. Una oferta de `:88` también le llegaría a un equipo de esos puertos que pidiera dirección.

**Una elección que sirve:** `dhcp solo desde: 2`, `anuncios solo desde: 1, 9`, `vigilar: si`.

```text
Qué pasa con cada contradicción:
  vigilada   ARP, desde el 7: llega a mesa, costura, catalogo, y hay alguien mirando
  frenada    DHCP, desde el 8: no llega a mesa, costura, catalogo
  frenada    anuncio, desde el 8: no llega a mesa, costura, catalogo
El trabajo:
  sigue todo
Todo bien
```

Cuesta mantener al día qué puertos son. No depende de dónde se enchufe el aparato: en cualquier puerto que no sea el 1, el 2 o el 9, se frena. Y alguien tiene que leer los avisos de ARP.

**Otras que sirven:**

- `aislar: 4, 5, 7, 8, 10`, sin nada más. Frena las tres hacia los escritorios. Si el aparato pasa a un puerto sin aislar, como el 3 o el 6, deja de cubrir. Y `:77` sigue llegando al router y a los servidores.
- Aislar y además filtrar. Cubre más, y hay dos listas para mantener.
- Solo `vigilar: si`. No corta nada y no frena nada: vale si alguien puede ir enseguida. La cuenta supone que el programa ve el mensaje. Una oferta para un solo equipo, como la que recibió `catalogo`, puede no verse desde donde vigila.

**Las que no:**

- Filtrar DHCP y anuncios, sin vigilar: el ARP de `:77` llega y nadie se entera.
- `anuncios solo desde: 1`: frena también a `respaldo`, que figura en la lista.
- Aislar también el 6: `mesa` y `costura` se quedan sin `plotter`. O el 3, y se quedan sin `planos`.
- Aislar solo el 7 y el 8: dejan de hablarse entre ellos y siguen llegando a todos los demás.

## 6. El museo del tranvía

**El dictamen:**

1. **Equivocado.** Trae `:01`, que es la MAC de `router` en la lista. Lo que no coincide es el prefijo.
2. **Equivocado.** Entró por el puerto 1. Ese filtro lo deja pasar.
3. **Sin sustento.** Encaja con los datos: mismo puerto, y `:09` no volvió a aparecer. También encaja con que hayan enchufado otro equipo en ese lugar.
4. **Correcto.** Entró por el puerto 8, con otra MAC y con otro router.
5. **Equivocado.** Pidió la `.50`, que es la que ofreció `:02`. Las dos ofertas dicen el mismo servidor, así que decide la dirección pedida.
6. **Sin sustento.** Copiar la dirección del servidor puede ser a propósito, o de una máquina vieja que hacía de servidor. El paquete no lo dice.

**Las tres contradicciones:**

| | Probado | Dos explicaciones | Dato que las separa |
| --- | --- | --- | --- |
| **3** | Desde el puerto 3, `:19` dice tener la `.9` | Placa nueva en `entradas`; otro equipo en su lugar | `ip link` en `entradas` |
| **4** | Por el puerto del router salió un prefijo de otra red | Alguien cargó mal esa interfaz del router; el router lleva las dos redes por el mismo cable, y el switch, que las separa por configuración (VLAN), quedó mal configurado y las mezcló | La configuración del router y la del switch, y qué cambió el jueves |
| **7** | En el puerto 8 hay algo que ofrece direcciones con otro router | Un servidor viejo encendido por error; uno puesto a propósito | Qué hay en el puerto 8, su configuración y quién lo encendió |

**Las medidas.** Para el 7, aceptar DHCP solo desde el puerto 2: no cubre un error de `reparto`. Para el 4, el filtro por puerto no sirve, porque viene del lugar previsto. Algunos switches comparan también el prefijo; si el del museo no puede, queda vigilar los anuncios, que avisa y no frena.

**Cuál primero.** Se puede defender el 7: el próximo equipo que pida puede salir por un router que nadie conoce. También el 4: un anuncio llega a todos a la vez. Lo que no se sostiene es empezar por el 3 porque «cambió una MAC»: es el que tiene la explicación más simple y se comprueba en un minuto. La lista tiene un año, y corregirla es parte del trabajo.

**Lo que estos datos no demuestran:** que alguien haya leído tráfico ajeno, ni qué pasó con los equipos que no son `boleteria`.
