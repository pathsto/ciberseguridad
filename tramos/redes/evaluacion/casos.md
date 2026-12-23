# Casos para validarte Redes de datos

Dos casos, cada uno con su variante. Todos son **ficticios** y ninguno sale de las clases: mezclan lo que viste de la clase 1 a la 16. Ningún caso dice qué clase aplica. Parte del trabajo es elegirla.

**Se resuelven en papel.** Los planos, las reglas y las capturas están **preparados**: los escribimos para el caso y no salen de una red que hayamos armado. Las capturas están resumidas, con un paquete por renglón. No hace falta abrir una terminal ni tocar una red real. Los equipos de los casos duplican la espera entre una repetición y la siguiente; otros pueden repetir en otros momentos. Las direcciones son privadas o de documentación, y los nombres terminan en `.test`.

## Cómo se usan

1. **Respondé.** Elegí un caso (A o B) y respondelo **sin apuntes, sin buscar y sin ayuda**, por escrito o en voz alta grabándote. Guardá lo que respondiste, también las cuentas. Calculá entre 45 y 70 minutos para responder y unos 20 para cotejar; es una estimación, no un límite. Podés hacer una pausa después de la pregunta 3.
2. **Anotá tu confianza.** Antes de comparar, poné de 1 (muy poca) a 5 (mucha) en cada pregunta.
3. **Compará y marcá.** En «Para comparar», leé primero solo el dato nuevo de la pregunta 5. Frená ahí y escribí si acertaste, por qué y qué no demuestra ese dato. Después leé el resto y marcá la [lista](lista.md) con tu frase o tu cuenta al lado de cada casilla.
4. **Otro día, la variante.** Sin mirar lo anterior, resolvé la variante del mismo caso (A2 o B2) y repetí los pasos 2 y 3. Cambia cómo se relacionan las partes: no esperes la misma respuesta.

Si un criterio queda en «todavía no», la lista dice qué repasar y cómo seguir. El [examinador](examinador.md) es opcional: un texto para pegar en tu propio asistente, que te toma un oral de práctica con casos nuevos y no decide si aprobaste.

Cada caso trae seis preguntas, una por criterio de la lista. Lo que hace falta y no se vio en las clases está explicado en el caso.

**Para leer las reglas.** Son las de la cadena `forward` del router. Se leen de arriba abajo, decide la primera que coincide y, si no coincide ninguna, la política `drop` descarta sin avisar. Todos los routers del kit llevan la cuenta de las conexiones que dejaron pasar.

---

## Caso A · El aviso de la cava

Una quesería vigila la temperatura de su cava. `sonda` la mide. Dos pantallas, `tablero` y `visor`, abren cada una una conexión TCP con `sonda` al encenderse y la dejan abierta. No vuelven a mandar nada: esperan. Cuando la temperatura se sale de lo normal, `sonda` manda un aviso de 48 bytes por cada conexión abierta. Mientras no recibe avisos, la pantalla dice «Sin avisos», y no dice nada más.

| Red | Prefijo | Router | Quién está |
|---|---|---|---|
| `sala` | `172.30.8.0/23` | `r1`, `172.30.8.1` | `tablero`, `172.30.8.40`; `visor`, `172.30.9.25` |
| `cava` | `172.30.10.0/25` | `r1`, `172.30.10.1` | `sonda`, `172.30.10.90` |

Los equipos usan `r1` como router y tienen bien puestos la dirección y el prefijo. Lo previsto es una sola fila: **`sala` abre conexiones con `sonda`, TCP 8600. Nada más cruza.**

Las reglas de `r1`, con política `drop`:

```text
1  ct state established,related accept
2  iifname "sala" ip saddr 172.30.8.0/24 ip daddr 172.30.10.90 tcp dport 8600 accept
```

`r1` está configurado para olvidar una conexión cuando pasan 600 segundos sin ningún paquete. Un paquete que no es un SYN, de una conexión que ya olvidó, lo trata como nuevo.

Hoy las dos pantallas se encendieron a las 05:30. El registro de `sonda` dice que mandó tres avisos: a las 05:33, a las 05:40 y a las 06:12. `tablero` mostró los dos primeros. `visor` no mostró ninguno. Durante el tercero alguien estaba capturando el TCP 8600 en las dos interfaces de `r1`. Esto es **todo** lo que se vio entre las 06:12:00 y las 06:12:10. Los números de secuencia son relativos al comienzo de cada conexión.

```text
Captura 1, en r1, interfaz cava
06:12:00.000  172.30.10.90:8600 > 172.30.8.40:51844  [P.]  seq 97:145, ack 1, 48 bytes
06:12:00.200  172.30.10.90:8600 > 172.30.8.40:51844  [P.]  seq 97:145, ack 1, 48 bytes
06:12:00.600  172.30.10.90:8600 > 172.30.8.40:51844  [P.]  seq 97:145, ack 1, 48 bytes
06:12:01.400  172.30.10.90:8600 > 172.30.8.40:51844  [P.]  seq 97:145, ack 1, 48 bytes
06:12:03.000  172.30.10.90:8600 > 172.30.8.40:51844  [P.]  seq 97:145, ack 1, 48 bytes
06:12:06.200  172.30.10.90:8600 > 172.30.8.40:51844  [P.]  seq 97:145, ack 1, 48 bytes

Captura 2, en r1, interfaz sala
06:12:02.000  172.30.9.25:40112 > 172.30.10.90:8600  [S]  seq 0, 0 bytes
06:12:03.000  172.30.9.25:40112 > 172.30.10.90:8600  [S]  seq 0, 0 bytes
06:12:05.000  172.30.9.25:40112 > 172.30.10.90:8600  [S]  seq 0, 0 bytes
06:12:09.000  172.30.9.25:40112 > 172.30.10.90:8600  [S]  seq 0, 0 bytes
```

Y dos salidas de `ss`, a las 06:12:05. `Send-Q`, en una conexión abierta, son los bytes mandados que el otro lado todavía no confirmó.

```text
En sonda
State   Send-Q  Local               Peer
LISTEN  128     0.0.0.0:8600        0.0.0.0:*
ESTAB   48      172.30.10.90:8600   172.30.8.40:51844

En tablero
State   Send-Q  Local               Peer
ESTAB   0       172.30.8.40:51844   172.30.10.90:8600
```

En la quesería proponen:

- Beto: «`tablero` está conectado, lo dice `ss`. El problema es `sonda`.»
- Carmen: «Que `r1` acepte todo lo que venga de `cava`: `iifname "cava" accept`.»
- Dami: «Reinicien las pantallas cada mañana.»

1. **El recorrido previsto.** ¿En qué red está cada pantalla? Hacé la cuenta del prefijo. Seguí el SYN de `visor` y el aviso de las 05:40 a `tablero`: a quién le entregan la trama y qué regla de `r1` decide cada uno.
2. **Qué muestra la evidencia.** ¿Qué dice cada captura y dónde se tomó? ¿Qué muestran el `48` y el `ESTAB` de las salidas de `ss`, y qué no prueba el `ESTAB` de `tablero`? Separá lo que se ve de lo que deducís.
3. **Dónde se corta.** Las dos pantallas dicen lo mismo. ¿Hasta dónde llega lo que le falta a cada una? ¿Qué tramo o equipo queda descartado, y con qué observación?
4. **Dos causas y una prueba.** El aviso de las 06:12 no apareció en `tablero`. Compará por lo menos dos causas y decí qué observación las separa, con el resultado que daría cada una. ¿Por qué llegaron los de las 05:33 y las 05:40? ¿Qué dato falta para dejarlo probado?
5. **Un cambio y una predicción.** A las 08:00 cambian solo la regla 2, que ahora dice `172.30.8.0/23`, y reinician los programas de las dos pantallas. Van a mandar un aviso de prueba a las 08:05 y otro a las 08:40, y ninguno más. Antes de leer «Para comparar», escribí qué pantalla va a mostrar cada uno, y por qué. Después decí qué otro cambio hace falta.
6. **Solo lo previsto.** Decí qué consigue y qué no cada propuesta, y qué deja pasar de más. Escribí el permiso mínimo para que se cumpla la fila de lo previsto entera: desde dónde, hacia dónde y qué puerto. ¿Qué prueba tiene que seguir fallando después del arreglo, y con qué control sabés que falla por el filtro?

### Para comparar (A)

**Dato nuevo, también preparado.** Las dos pantallas se conectan a las 08:00:30. El aviso de las 08:05 aparece en las dos. El de las 08:40, en ninguna. A las 09:00 cambian el programa de `sonda`: ahora manda un mensaje corto de «sigo acá» por cada conexión cada 5 minutos. Reinician todo, y un aviso de prueba a las 09:45 aparece en las dos.

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **El recorrido previsto.** `172.30.8.0/23` va de `172.30.8.0` a `172.30.9.255`: las dos pantallas están en `sala`. `sonda` está en otra red, así que `visor` le entrega la trama a `r1`, con la dirección física de `r1` y la IP de `sonda`. Es un SYN nuevo y le tocaría la regla 2. Pero esa regla dice `/24`, que termina en `172.30.8.255`: `172.30.9.25` queda afuera y decide la política. El aviso de las 05:40 hace el camino inverso, de `sonda` a `r1` y de `r1` a `tablero`. Lo decide la regla 1, porque es de una conexión que `tablero` abrió y `r1` recordaba. Clases 2, 3, 4 y 14.
- **Qué muestra la evidencia.** Captura 1: `sonda` manda el tercer aviso (los bytes 97 a 144; los dos primeros ocuparon del 1 al 96) y lo repite cinco veces, con una espera que se duplica: 0,2, 0,4, 0,8, 1,6 y 3,2 segundos. No vuelve ninguna confirmación. Captura 2: `visor` pide abrir y repite el SYN a 1, 3 y 7 segundos. El `48` coincide: es un aviso sin confirmar. En `sonda` no hay renglón para `visor`. El `ESTAB` de `tablero` dice que **él** no se enteró de ningún cierre. No prueba que el camino siga sirviendo: con una conexión callada, un extremo no nota que el medio dejó de pasar. Clases 8, 9 y 16.
- **Dónde se corta.** Los dos cortes son en `r1`, en sentidos opuestos. El aviso para `tablero` entra por `cava` y no sale por `sala`. El SYN de `visor` entra por `sala` y no sale por `cava`. `visor` nunca tuvo conexión, y su pantalla dice «Sin avisos» igual. Queda descartado `sonda` para el tercer aviso: lo mandó, y se ve en `cava`. También el cable entre `visor` y `r1`: su SYN llega. Clases 15 y 16.
- **Dos causas y una prueba.** Darían el mismo síntoma, entre otras, que `r1` descarte el aviso o que el programa de `tablero` esté trabado. Las separa la captura en `sala`: con el programa trabado se vería salir el aviso hacia `tablero`, y también volver la confirmación, que la manda el sistema y no el programa. No sale nada. Queda `r1`. La causa que cierra es el olvido. Entre las 05:30 y las 05:33 pasaron 3 minutos y hasta las 05:40, otros 7: menos de 10. Entre las 05:40 y las 06:12 pasaron 32: `r1` olvidó la conexión a las 05:50. El aviso no es una respuesta conocida, así que no le vale la regla 1. Tampoco viene de `sala`, así que no le vale la 2. **Falta** ver el olvido: la lista de conexiones de `r1` antes de las 06:12 (`conntrack -L`) o un registro de lo que descartó la política. Clases 9, 14 y 16.
- **Un cambio y una predicción.** Con la regla corregida, `visor` se conecta. A las 08:05 pasaron menos de 5 minutos desde que abrieron: el aviso llega a las dos. A las 08:40 pasaron 35: no llega a ninguna. Arreglar la primera falla de `visor` dejó a la vista la segunda, que ya tenía `tablero`. El otro cambio tiene que evitar que pasen 600 segundos en silencio, o que importe: un mensaje periódico de cualquiera de los dos lados, los avisos de conexión viva de TCP (*keepalive*) cada menos de 10 minutos, un tiempo de olvido más largo, o que las pantallas pregunten cada tanto. Con el tiempo más largo hay que elegir un número y puede volver a pasar. **No demuestra** qué hizo `r1` por dentro, ni que las pantallas avisen si `sonda` se apaga: con «Sin avisos» no se distingue una cava tranquila de una conexión muerta. Clases 9, 14 y 16.
- **Solo lo previsto.** Beto se apoya en una salida que no prueba eso, y la captura 1 muestra que `sonda` mandó. Lo de Carmen haría llegar los avisos a `tablero`, y no repara a `visor`. Además deja que cualquier equipo de `cava` empiece cualquier conexión hacia `sala`, y eso no está en la tabla. Una versión más chica (`ip saddr 172.30.10.90 tcp sport 8600`) abre menos, pero el puerto de origen lo elige quien manda, así que tampoco es solo lo previsto. Lo de Dami renueva las conexiones y dura hasta los primeros 10 minutos de silencio. El permiso mínimo: `iifname "sala" ip daddr 172.30.10.90 tcp dport 8600 accept`. Con `ip saddr 172.30.8.0/23` vale igual. Tiene que seguir fallando, por ejemplo, que `visor` abra el TCP 22 de `sonda`. El control: el mismo pedido desde la propia `cava`, para saber que algo escucha ahí, o las dos capturas, donde el SYN entra por `sala` y no sale. También vale una prueba que empiece en `cava`. Clases 14 y 15.

---

## Caso A2 · Variante (otro día)

En una vinoteca, `caja` y `pizarra` se conectan al programa de pedidos, en `pedidos`, TCP 7350. Hoy las dos muestran «Sin conexión con pedidos». Ayer andaban.

| Red | Prefijo | Routers | Quién está |
|---|---|---|---|
| `salon` | `10.66.16.0/21` | `r1`, `10.66.16.1`; `r2`, `10.66.16.2` | `caja`, `10.66.21.12`; `pizarra`, `10.66.18.30` |
| `deposito` | `10.66.40.0/24` | `r1`, `10.66.40.1`; `r2`, `10.66.40.2` | `pedidos`, `10.66.40.14` |

**Los dos routers están unidos a las dos redes.** Hasta ayer se usaba `r2`. Lo van a retirar a fin de mes, así que anoche cambiaron el DHCP de `salon`: desde hoy entrega `r1` como router. `r2` sigue encendido. La configuración de `pedidos` está puesta a mano y nadie la tocó. Su tabla de rutas:

```text
10.66.40.0/24   conectada
0.0.0.0/0       por 10.66.40.2
```

Lo previsto es una sola fila: **`salon` abre conexiones con `pedidos`, TCP 7350. Nada más cruza.** Las reglas, con política `drop` en los dos routers:

```text
En r1
1  ct state established,related accept
2  iifname "salon" ip saddr 10.66.20.0/22 tcp dport 7350 reject with tcp reset
3  iifname "salon" ip daddr 10.66.40.14 tcp dport 7350 accept

En r2
1  ct state established,related accept
2  iifname "salon" ip daddr 10.66.40.14 tcp dport 7350 accept
```

La regla 2 de `r1` es de cuando ese rango lo usaban las visitas. Ahora las visitas tienen otra red. `r1` y `r2` no se cuentan nada: cada uno recuerda solo las conexiones que vio pasar.

Alguien captura el TCP 7350 en dos equipos, a la vez, y pide a las dos pantallas que vuelvan a intentar. Esto es todo lo que se vio en 5 segundos. En la captura 1 cada renglón trae primero las direcciones físicas, de quién a quién. Las de la red `deposito` son: `00:00:5e:00:53:12`, `r1`; `00:00:5e:00:53:22`, `r2`; `00:00:5e:00:53:4e`, `pedidos`.

```text
Captura 1, en pedidos
10:20:00.000  ..:53:12 > ..:53:4e  10.66.18.30:45210 > 10.66.40.14:7350  [S]   seq 5000
10:20:00.000  ..:53:4e > ..:53:22  10.66.40.14:7350 > 10.66.18.30:45210  [S.]  seq 900, ack 5001
10:20:01.000  ..:53:12 > ..:53:4e  10.66.18.30:45210 > 10.66.40.14:7350  [S]   seq 5000
10:20:01.000  ..:53:4e > ..:53:22  10.66.40.14:7350 > 10.66.18.30:45210  [S.]  seq 900, ack 5001
10:20:03.000  ..:53:12 > ..:53:4e  10.66.18.30:45210 > 10.66.40.14:7350  [S]   seq 5000
10:20:03.000  ..:53:4e > ..:53:22  10.66.40.14:7350 > 10.66.18.30:45210  [S.]  seq 900, ack 5001

Captura 2, en caja
10:20:02.000  10.66.21.12:39004 > 10.66.40.14:7350  [S]   seq 7100
10:20:02.001  10.66.40.14:7350 > 10.66.21.12:39004  [R.]  seq 0, ack 7101
```

Y `ss` en `pedidos`, a las 10:20:02:

```text
State     Local              Peer
LISTEN    0.0.0.0:7350       0.0.0.0:*
SYN-RECV  10.66.40.14:7350   10.66.18.30:45210
```

En la vinoteca proponen:

- Fabi: «`caja` recibe un rechazo que viene de `10.66.40.14`. El programa de pedidos está cerrado.»
- Gael: «Pongan la política de `r2` en `accept` hasta que lo retiren.»
- Hebe: «Que el DHCP vuelva a entregar `r2`.»

1. **El recorrido previsto.** ¿En qué red está cada pantalla, y cuál de las dos cae en `10.66.20.0/22`? Hacé las cuentas. Seguí el SYN de `pizarra` y el SYN+ACK que le contesta: a qué equipo le entrega la trama cada uno.
2. **Qué muestra la evidencia.** ¿Qué dice cada captura? El RST dice venir de `10.66.40.14`: ¿quién lo mandó, y con qué dato lo sabés? Decí algo que una de las salidas no prueba. Separá lo que se ve de lo que deducís.
3. **Dónde se corta.** Las dos pantallas dicen lo mismo. ¿Hasta dónde llega el intento de cada una? ¿Qué tramo o equipo queda descartado, y con qué observación?
4. **Dos causas y una prueba.** `pizarra` no recibe nada. Compará por lo menos dos causas y decí qué observación las separa, con el resultado que daría cada una. ¿Por qué ayer andaba con el mismo `r2`? ¿Qué dato falta para dejarlo probado?
5. **Un cambio y una predicción.** A las 11:00 borran solo la regla 2 de `r1`. A las 11:10, además, cambian la ruta por defecto de `pedidos` a `10.66.40.1`. Antes de leer «Para comparar», escribí qué va a pasar con cada pantalla después de cada cambio, y qué va a mostrar una captura en `caja` a las 11:05, y de dónde sale tu predicción.
6. **Solo lo previsto.** Decí qué consigue y qué no cada propuesta, y qué deja pasar de más. ¿Qué cambia si se borra la regla 2 de `r1`: se permite algo que no estaba previsto? Escribí qué queda permitido: desde dónde, hacia dónde y qué puerto. ¿Qué prueba tiene que seguir fallando al final, y con qué control?

### Para comparar (A2)

**Dato nuevo, también preparado.** A las 11:05, las dos pantallas siguen en «Sin conexión con pedidos». La captura en `caja`:

```text
11:05:00.000  10.66.21.12:39020 > 10.66.40.14:7350  [S]   seq 2600
11:05:01.000  10.66.21.12:39020 > 10.66.40.14:7350  [S]   seq 2600
11:05:03.000  10.66.21.12:39020 > 10.66.40.14:7350  [S]   seq 2600
```

A las 11:12, las dos pantallas se conectan.

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **El recorrido previsto.** `10.66.16.0/21` va de `10.66.16.0` a `10.66.23.255`: las dos están en `salon`. `10.66.20.0/22` va de `10.66.20.0` a `10.66.23.255`: `caja` cae adentro y `pizarra` no. El SYN de `pizarra` va a `r1`, que lo acepta con la regla 3 y se lo entrega a `pedidos`. Para `pedidos`, `10.66.18.30` está en otra red, así que contesta por su ruta por defecto: `r2`. La ida y la vuelta usan routers distintos. Clases 2, 3 y 4.
- **Qué muestra la evidencia.** Captura 1: el SYN de `pizarra` llega desde la dirección física de `r1`, y `pedidos` contesta hacia la de `r2`. En esos 5 segundos no aparece **nada** de `caja`. Captura 2: `caja` manda un SYN y recibe un RST. Como ese SYN no llegó a `pedidos`, el RST no lo mandó `pedidos`, aunque lleve su dirección. La regla 2 de `r1` hace justo eso, y `r1` es el router que usa `caja`: que fue `r1` se deduce de las dos cosas juntas. Los números del RST no ayudan: `seq 0` y `ack` del SYN más uno son los que tendría cualquiera. `ss` lo confirma: el programa escucha. La captura 1 no prueba que la respuesta a `pizarra` haya salido de `r2`: muestra solo que `pedidos` se la mandó. Clases 3, 8 y 16.
- **Dónde se corta.** El intento de `caja` termina en `r1`, a la ida. El de `pizarra` llega a `pedidos` y se corta a la vuelta, después de salir hacia `r2`. Por eso `ss` lo muestra en `SYN-RECV`: `pedidos` contestó y espera el último paso. Para `pizarra` queda descartada la ida, y también `pedidos`, que contestó. Clases 8 y 16.
- **Dos causas y una prueba.** El silencio de `pizarra` podría venir de que el SYN no llega, de que `pedidos` no contesta o de que la respuesta se pierde. La captura en `pedidos` descarta las dos primeras. Queda por qué se pierde. Las reglas dan una causa: `r2` nunca vio el SYN, así que para él ese SYN+ACK no es de una conexión conocida, no le vale la regla 1 y lo descarta. Ayer andaba porque la ida también pasaba por `r2`. **Falta** una captura en las dos interfaces de `r2`: si el SYN+ACK entra por `deposito` y no sale por `salon`, lo frenó `r2`; si no entra, se perdió antes; si sale, hay que seguir buscando en `salon`. Clases 4, 14 y 16.
- **Un cambio y una predicción.** Sin la regla 2, el SYN de `caja` pasa con la 3 y llega a `pedidos`. La respuesta sale por `r2` y se pierde, igual que la de `pizarra`. `caja` pasa del rechazo al silencio, y en la pantalla no cambia nada. No es un retroceso: ahora llega más lejos. Con la ruta por `r1`, la ida y la vuelta pasan por el mismo router y las dos se conectan. En el orden inverso, a las 11:00 se habría conectado `pizarra` y `caja` habría seguido rechazada. **No demuestra** qué hacía `r2` con las respuestas: solo que evitarlo alcanzó. Clases 4, 14 y 16.
- **Solo lo previsto.** Fabi confunde la dirección que trae el RST con quién lo mandó. Lo de Gael saca el descarte de `r2`, pero acepta todo lo que cruce por ahí, y `caja` sigue rechazada. Lo de Hebe **funciona** para las dos sin tocar nada más, cuando los equipos de `salon` renueven: vale como arreglo provisorio, y vence a fin de mes con `r2`. Borrar la regla 2 no permite nada fuera de la tabla: `caja` es de `salon`, y la 3 ya nombra el destino y el puerto. También vale cambiar la ruta de `pedidos` solo hacia `10.66.16.0/21`. Tiene que seguir fallando, por ejemplo, que `pizarra` abra el TCP 22 de `pedidos`. El control: el mismo pedido desde `deposito`, o ver en `r1` que el SYN entra y no sale. Clases 14 y 15.

---

## Caso B · Ocho segundos exactos

En una escuela de vela, las fichas de los alumnos están en `https://fichas.vela.test/`. La página abre bien, pero desde `aula` tarda. Todas las veces tarda lo mismo.

| Red | IPv4 | IPv6 | Quién está |
|---|---|---|---|
| `aula` | `192.168.84.0/24` | `2001:db8:84::/64` | `puesto`, `192.168.84.70` y `2001:db8:84::70` |
| `servicios` | `192.168.93.0/24` | `2001:db8:93::/64` | `nombres`, el DNS, `192.168.93.6`; `fichas`, `192.168.93.20` y `2001:db8:93::20` |

`r1` une las dos redes y tiene la dirección que termina en 1 en cada una. Lo previsto:

| Desde | Hacia | Protocolo y puerto | Por |
|---|---|---|---|
| `aula` | `nombres` | UDP y TCP 53 | IPv4 |
| `aula` | `fichas` | TCP 443 | IPv4 **y** IPv6 |

Nada más cruza. Las reglas de `r1`, en una tabla `inet`, con política `drop`:

```text
1  ct state established,related accept
2  iifname "aula" ip daddr 192.168.93.6 meta l4proto { tcp, udp } th dport 53 accept
3  iifname "aula" ip daddr 192.168.93.20 tcp dport 443 accept
```

Hay además reglas de ICMPv6 que no influyen en el caso. El DHCP de `aula` entrega dos servidores de nombres, en este orden: `192.168.93.5` y `192.168.93.6`.

Cómo se comporta `puesto`: pregunta al primer servidor de nombres y, si en 5 segundos no contesta, le pregunta al segundo. El programa que abre la página prueba primero por IPv6 y, si en 3 segundos no se conecta, sigue por IPv4. Su registro, de recién:

```text
nombre resuelto        5,006 s
conexión abierta       8,008 s
certificado aceptado   8,020 s
página completa        8,061 s
```

Dos capturas del mismo pedido, con todo lo que se vio en los puertos 53 y 443 hasta que se abrió la conexión. El tiempo se cuenta desde el comienzo.

```text
Captura 1, en puesto
0.000  192.168.84.70:40100 > 192.168.93.5:53    A? fichas.vela.test.
0.000  192.168.84.70:40100 > 192.168.93.5:53    AAAA? fichas.vela.test.
5.005  192.168.84.70:41200 > 192.168.93.6:53    A? fichas.vela.test.
5.005  192.168.84.70:41200 > 192.168.93.6:53    AAAA? fichas.vela.test.
5.006  192.168.93.6:53 > 192.168.84.70:41200    A 192.168.93.20
5.006  192.168.93.6:53 > 192.168.84.70:41200    AAAA 2001:db8:93::20
5.007  [2001:db8:84::70]:50010 > [2001:db8:93::20]:443   [S]
6.007  [2001:db8:84::70]:50010 > [2001:db8:93::20]:443   [S]
8.007  192.168.84.70:50020 > 192.168.93.20:443  [S]
8.008  192.168.93.20:443 > 192.168.84.70:50020  [S.]
8.008  192.168.84.70:50020 > 192.168.93.20:443  [.]

Captura 2, en r1, interfaz servicios
5.005  192.168.84.70:41200 > 192.168.93.6:53    A? fichas.vela.test.
5.005  192.168.84.70:41200 > 192.168.93.6:53    AAAA? fichas.vela.test.
5.006  192.168.93.6:53 > 192.168.84.70:41200    A 192.168.93.20
5.006  192.168.93.6:53 > 192.168.84.70:41200    AAAA 2001:db8:93::20
8.007  192.168.84.70:50020 > 192.168.93.20:443  [S]
8.008  192.168.93.20:443 > 192.168.84.70:50020  [S.]
8.008  192.168.84.70:50020 > 192.168.93.20:443  [.]
```

En la escuela proponen:

- Iris: «El servidor `fichas` está lento. Hay que cambiarlo.»
- Juani: «Borren el registro AAAA de `fichas.vela.test`.»
- Kim: «Que `r1` acepte todo el IPv6 que entre por `aula`.»

1. **El recorrido previsto.** Si todo anduviera como dice la tabla, ¿qué paquetes cruzarían `r1` para abrir la página, en qué orden y qué regla decidiría cada uno? ¿A quién le entrega `puesto` las tramas para `nombres`, y por qué?
2. **Qué muestra la evidencia.** ¿En qué se van los 8 segundos? Hacé la cuenta con el registro. ¿Qué muestra la captura 2 que no se sabía con la 1, y qué no prueba? Separá lo que se ve de lo que deducís.
3. **Dónde se corta.** Hay más de una espera. ¿Hasta dónde llega lo que se estaba esperando en cada una? ¿Qué tramo o equipo queda descartado, y con qué observación?
4. **Dos causas y una prueba.** El SYN por IPv6 no tiene respuesta. Compará por lo menos dos causas y decí qué observación las separa, con el resultado que daría cada una. ¿Qué dato falta para prometer que un solo cambio lo repara?
5. **Un cambio y una predicción.** Corrigen solo el DHCP, que ahora entrega `192.168.93.6` y nada más, y reinician `puesto`. Antes de leer «Para comparar», escribí cuánto va a tardar la conexión en abrirse y de dónde sale el número. Escribí también cuánto tardaría si en lugar de eso hubieran reparado solo lo de IPv6.
6. **Solo lo previsto.** Decí qué consigue y qué no cada propuesta, y qué deja pasar de más. Escribí la regla mínima que falta. ¿Qué prueba tiene que seguir fallando después, y con qué control?

### Para comparar (B)

**Dato nuevo, también preparado.** Con el DHCP corregido y `puesto` reiniciado:

```text
nombre resuelto        0,002 s
conexión abierta       3,004 s
página completa        3,058 s
```

Después agregan una regla en `r1` para IPv6, sin tocar otra cosa:

```text
nombre resuelto        0,002 s
conexión abierta       0,004 s
página completa        0,057 s
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **El recorrido previsto.** `puesto` compara el destino con su prefijo: `192.168.93.6` no está en `192.168.84.0/24`, así que le entrega la trama a `r1`. Cruzan las preguntas A y AAAA hacia `nombres` (regla 2) y sus respuestas (regla 1). Después, el SYN por IPv6 hacia `fichas`, que está en la tabla y **no tiene regla**: la 3 dice `ip daddr`, que es solo IPv4. Si se conecta por IPv6, no hace falta IPv4. Clases 3, 4, 6, 11 y 14.
- **Qué muestra la evidencia.** Son 5,006 segundos hasta tener el nombre y 3,002 más hasta conectarse: 5,006 + 3,002 = 8,008. Desde ahí hasta la página completa pasan 0,053 segundos. Los dos tramos largos coinciden con las dos esperas de `puesto`: 5 y 3. La captura 1 muestra qué salió de `puesto` y qué no tuvo respuesta. La 2 agrega que ni las preguntas a `.5` ni los SYN por IPv6 salieron hacia `servicios`. Que `r1` los descartó se deduce: ninguna de las dos capturas mira su interfaz `aula`. La captura 2 tampoco prueba que `fichas` ande por IPv6. Clases 9, 11 y 16.
- **Dónde se corta.** Las dos esperas se cortan antes de `servicios`. La primera es de un servidor de nombres que no figura en el plano ni en las reglas. La segunda, de la versión del protocolo que falta en las reglas. No se tapan: se suman, porque una empieza cuando termina la otra. `fichas` queda descartado como causa de la demora: por IPv4 contestó en un milisegundo. Clases 11 y 16.
- **Dos causas y una prueba.** Darían ese silencio que falte la regla, que `r1` no reenvíe IPv6 o que `fichas` no conteste por IPv6. La captura 2 descarta la tercera como causa de este silencio: el SYN no llegó a salir hacia `fichas`. Una captura en la interfaz `aula` de `r1` diría si el SYN llegó hasta ahí: si no llega, el problema está antes. Que falta la regla se lee en la lista. **Falta** saber si, con la regla puesta, el resto anda: si el reenvío de IPv6 está activado en `r1`, y si `fichas` escucha en `[::]:443` y sabe volver a `2001:db8:84::/64`. Hasta acá nadie lo vio. Clases 6, 14, 15 y 16.
- **Un cambio y una predicción.** Sin la espera del nombre quedan los 3 segundos de IPv6: alrededor de **3**. Al revés, reparando solo IPv6, quedarían los 5 del nombre: alrededor de **5**. Con las dos cosas, casi nada. Si predijiste 8 porque «la causa era la otra», ahí está la idea del caso: dos esperas que se suman se reparan por separado y cada arreglo saca la suya. El segundo resultado muestra que el reenvío y `fichas` andaban por IPv6. **No demuestra** que los demás equipos de `aula` ya estén bien: cada uno sigue con los servidores viejos hasta que renueve. Clases 10, 11 y 16.
- **Solo lo previsto.** Lo de Iris no tiene apoyo: el servidor contestó el SYN en un milisegundo y entregó la página en 53. Lo de Juani saca los 3 segundos y deja los 5, y la fila de IPv6 de la tabla sigue sin cumplirse: tapa la falla. Puede servir mientras se corrige la regla. Lo de Kim saca los 3 segundos y deja que `aula` llegue por IPv6 a cualquier puerto de cualquier equipo de `servicios`. La regla mínima: `iifname "aula" ip6 daddr 2001:db8:93::20 tcp dport 443 accept`. Tiene que seguir fallando, por ejemplo, el TCP 22 de `fichas` **por IPv6**. El control: que el TCP 443 ande por el mismo camino, y que el 22 conteste desde `servicios`. Permitir `192.168.93.5` no repara nada: el servidor de nombres es `.6`. Clases 14 y 15.

---

## Caso B2 · Variante (otro día)

Un taller de encuadernación recibe encargos en `https://encargos.tapas.test/`. Desde la calle abre. Desde adentro, en `banco` y en `ventas`, el navegador espera y dice «tardó demasiado en responder».

| Red | Prefijo | Router | Quién está |
|---|---|---|---|
| `taller` | `192.168.150.0/24` | `r1`, `192.168.150.1` | `banco`, `192.168.150.21`; `web`, `192.168.150.80` |
| `mostrador` | `192.168.151.0/24` | `r1`, `192.168.151.1` | `ventas`, `192.168.151.30` |
| `fuera` | | `r1`, `203.0.113.118` | internet |

No hay IPv6. Para todo el mundo, el DNS dice que `encargos.tapas.test` es `203.0.113.118`, la dirección pública de `r1`. `r1` cambia el **destino** de lo que llega a esa dirección por TCP 443, entre por donde entre, y pone `192.168.150.80`. No cambia el origen. Lo hace antes de mirar las reglas. A las respuestas que **pasan por él** les deshace el cambio.

Las reglas de `r1`, con política `drop`:

```text
1  ct state established,related accept
2  iifname { "fuera", "taller" } ip daddr 192.168.150.80 tcp dport 443 accept
3  iifname { "taller", "mostrador" } oifname "fuera" accept
```

En la regla 2, lo de `"taller"` lo agregó alguien ayer para ver si `banco` abría. No cambió nada. Lo previsto: **`fuera`, `taller` y `mostrador` abren la página de `web`, TCP 443; `taller` y `mostrador` salen a internet. Nada más cruza.**

Tres capturas de TCP, mientras `banco` y `ventas` intentan una vez cada uno. Es todo lo que se vio en los primeros 2 segundos:

```text
Captura 1, en banco
0.000  192.168.150.21:52100 > 203.0.113.118:443   [S]   seq 4000
0.001  192.168.150.80:443 > 192.168.150.21:52100  [S.]  seq 701200300, ack 4001
0.001  192.168.150.21:52100 > 192.168.150.80:443  [R]   seq 4001
1.000  192.168.150.21:52100 > 203.0.113.118:443   [S]   seq 4000
1.001  192.168.150.80:443 > 192.168.150.21:52100  [S.]  seq 716825300, ack 4001
1.001  192.168.150.21:52100 > 192.168.150.80:443  [R]   seq 4001

Captura 2, en r1, interfaz mostrador
0.000  192.168.151.30:47000 > 203.0.113.118:443   [S]   seq 6200
1.000  192.168.151.30:47000 > 203.0.113.118:443   [S]   seq 6200

Captura 3, en r1, interfaz taller
0.000  192.168.150.21:52100 > 203.0.113.118:443   [S]   seq 4000
0.000  192.168.150.21:52100 > 192.168.150.80:443  [S]   seq 4000
1.000  192.168.150.21:52100 > 203.0.113.118:443   [S]   seq 4000
1.000  192.168.150.21:52100 > 192.168.150.80:443  [S]   seq 4000
```

El certificado de `web` vale para `encargos.tapas.test` y para ningún otro nombre ni dirección. En el taller proponen:

- Lu: «En la captura de `banco` hay un RST. `web` está rechazando.»
- Mora: «Usen `https://192.168.150.80/` desde adentro.»
- Nico: «Que `r1` acepte todo lo que entre por `mostrador`.»

1. **El recorrido previsto.** Seguí el SYN de `banco` y la respuesta de `web`: a quién le entrega la trama cada uno, y por qué. ¿Qué direcciones lleva el paquete antes y después de `r1`? Hacé lo mismo con el SYN de `ventas`, hasta la regla que lo decide.
2. **Qué muestra la evidencia.** ¿Qué dice cada captura? ¿Quién manda el RST y por qué? ¿Qué falta en la captura 3, y qué te dice eso? Decí algo que una de las capturas no prueba. Separá lo que se ve de lo que deducís.
3. **Dónde se corta.** Los dos navegadores dicen lo mismo. ¿Hasta dónde llega el intento de cada uno? ¿Qué tramo o equipo queda descartado, y con qué observación?
4. **Dos causas y una prueba.** Compará por lo menos dos causas para el mensaje de `ventas` y decí qué observación las separa, con el resultado que daría cada una. ¿Qué dato falta para prometer que, arreglado eso, `ventas` va a abrir?
5. **Un cambio y una predicción.** El DNS de adentro pasa a decir que `encargos.tapas.test` es `192.168.150.80`, solo para `taller` y `mostrador`. Nadie toca `r1`. Antes de leer «Para comparar», escribí qué va a pasar en `banco` y en `ventas`, y qué va a mostrar una captura en la interfaz `mostrador`, y de dónde sale tu predicción. Después decí qué otro cambio hace falta.
6. **Solo lo previsto.** Decí qué consigue y qué no cada propuesta, y qué deja pasar de más. Escribí cómo queda la regla 2 con el DNS de adentro ya cambiado, sin permisos que no se usen. ¿Qué prueba tiene que seguir fallando al final, y con qué control?

### Para comparar (B2)

**Dato nuevo, también preparado.** Con el nombre nuevo, y después de cerrar y abrir los dos navegadores, `banco` abre la página. `ventas` sigue esperando. En `r1`, interfaz `mostrador`:

```text
0.000  192.168.151.30:47010 > 192.168.150.80:443  [S]   seq 3100
1.000  192.168.151.30:47010 > 192.168.150.80:443  [S]   seq 3100
```

Después cambian la regla 2 para que nombre a `mostrador`, y `ventas` abre.

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **El recorrido previsto.** `203.0.113.118` no está en `192.168.150.0/24`: `banco` le entrega el SYN a `r1`. `r1` cambia el destino a `192.168.150.80`, la regla 2 lo acepta y vuelve a salir **por la misma interfaz**, con `192.168.150.21` todavía como origen. `web` ve un origen de su propia red y le contesta directo a `banco`, sin pasar por `r1`. Nadie deshace el cambio. El SYN de `ventas` también va a `r1` y también cambia de destino, pero entra por `mostrador`. No le vale la regla 2. Tampoco la 3, porque va hacia `taller` y no hacia `fuera`. Decide la política. Clases 3, 4 y 14.
- **Qué muestra la evidencia.** Captura 1: `banco` le habló a `203.0.113.118` y le contesta `192.168.150.80`. No tiene ninguna conexión con esa dirección, así que el RST lo manda **el propio `banco`**: es el origen de ese paquete, en una captura tomada en él, y su `seq` es el `ack` que acababa de recibir. Después repite el SYN, porque lo que esperaba no llegó. Captura 3: el SYN de `banco` aparece dos veces, antes y después del cambio de destino. Falta la respuesta de `web`, que no pasó por `r1`. También falta el SYN de `ventas`. Captura 2: `ventas` pide y nada vuelve. Que lo frenó una regla se deduce: la captura sola no dice por qué. Clases 8, 14 y 16.
- **Dónde se corta.** El intento de `banco` llega a `web`, y la respuesta llega a `banco`, que no la reconoce. El de `ventas` entra a `r1` y no sale. Las dos fallas están en lugares distintos y dan el mismo mensaje. Queda descartado `web`: contestó con un SYN+ACK. Clases 14 y 16.
- **Dos causas y una prueba.** El mensaje de `ventas` podría venir de que `r1` lo descarta, o de que le pasa lo mismo que a `banco`. Las separa la captura en `taller`: con lo de `banco` se vería el SYN de `ventas` saliendo hacia `web`, y no se ve. Además `web` tendría que contestarle por `r1`, porque está en otra red. **Falta** ver que la vuelta sirve: que `web` tiene a `r1` como router. Que la página abra desde la calle lo hace esperable, porque esas respuestas también salen de su red. Clases 4, 14 y 16.
- **Un cambio y una predicción.** Con la dirección de adentro, `banco` y `web` hablan directo en su red y coinciden las direcciones: abre. El certificado vale, porque el nombre pedido no cambió. `ventas` ahora pide `192.168.150.80`, y la regla 2 sigue sin nombrar a `mostrador`: silencio otra vez, con otro destino en la captura. El segundo cambio es la regla. En el orden inverso, `ventas` habría abierto primero, por la dirección pública, porque su respuesta sí pasa por `r1`. **No demuestra** que un equipo de adentro que tenga guardado el nombre viejo, o que use otro DNS, vaya a abrir. Clases 11, 13 y 14.
- **Solo lo previsto.** Lu ve un RST y no mira quién lo manda. Lo de Mora abre la conexión desde `banco` y falla el certificado, que no cubre esa dirección; pedir que lo ignoren es peor que la falla. Desde `ventas` ni se conecta. Lo de Nico haría abrir a `ventas` y deja que `mostrador` llegue a todo lo que hay en `taller`. La regla 2 queda `iifname { "fuera", "mostrador" } ip daddr 192.168.150.80 tcp dport 443 accept`: con el DNS de adentro, `banco` no cruza `r1`, y lo de `"taller"` sobra. **Valen otras reparaciones:** que `r1` cambie también el origen de lo que va de `taller` a `web` hace que la respuesta vuelva por él. Ahí `"taller"` sí se usa, y `web` deja de ver quién pide. O mudar `web` a una red propia, con sus reglas. Tiene que seguir fallando, por ejemplo, que `ventas` abra el TCP 22 de `web`. El control: el mismo pedido desde `banco`, que no cruza `r1`, o las dos capturas de `r1`. Clases 13, 14 y 15.
