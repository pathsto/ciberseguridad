# Casos para validarte Seguridad de redes y monitoreo

Dos casos, cada uno con su variante. Todos son **ficticios** y ninguno sale de las clases: mezclan lo que viste en todo el tramo. Ningún caso dice qué clase aplica. Parte del trabajo es elegirla.

**Se resuelven en papel.** No hace falta abrir una terminal ni tocar una red real. Las direcciones son privadas o de documentación, y los nombres terminan en `.test`. Las redes de la primera parte de cada caso las armamos para comprobarlas: el filtro, las capturas y las alertas de Suricata dieron lo que dice el caso. En el caso B no se corrió la salida de `proxy` hacia `modelo.test`. Las horas, el script de avisos, el cambio de archivo de la medianoche y los incidentes son inventados.

## Cómo se usan

1. **Respondé.** Elegí un caso (A o B) y respondelo **sin apuntes, sin buscar y sin ayuda**, por escrito o en voz alta grabándote. Las preguntas van en orden: contestá cada una antes de leer lo que sigue. Calculá entre 70 y 100 minutos para responder y unos 25 para cotejar; es una estimación, no un límite. Podés hacer una pausa después de la pregunta 3.
2. **Anotá tu confianza.** Antes de comparar, poné de 1 (muy poca) a 5 (mucha) en cada pregunta.
3. **Compará y marcá.** En «Para comparar», leé primero solo el dato de la pregunta 3. Frená ahí y escribí si acertaste, por qué y qué no demuestra ese dato. Después leé el resto y marcá la [lista](lista.md) con tu frase al lado de cada casilla.
4. **Otro día, la variante.** Sin mirar lo anterior, resolvé la variante del mismo caso (A2 o B2) y repetí los pasos 2 y 3. Cambian las fallas y dónde están: no esperes la misma respuesta.

Si un criterio queda en «todavía no», la lista dice qué repasar y cómo seguir. El [examinador](examinador.md) es opcional: un texto para pegar en tu propio asistente, que te toma un oral de práctica con casos nuevos y no decide si aprobaste.

Cada caso trae seis preguntas, una por criterio de la lista. En la primera parte, una red tiene **tres fallas**: una regla de más en el filtro, un sensor que no ve una parte del tráfico y una alerta que no llega. En la segunda hay un incidente de otro día. Lo que hace falta y no se vio en las clases está explicado en el caso.

**Lo que vale para los cuatro casos**

- **El filtro** es la cadena `forward` de `r1`, el router que une las zonas. Se lee de arriba abajo, decide la primera regla que coincide y, si no coincide ninguna, la política `drop` descarta sin avisar. En las tablas, «sin respuesta» quiere decir que pasaron 3 segundos y no volvió nada.
- **El sensor** es `tcpdump`. Después de `-i` va la interfaz de `r1` donde mira, y después de `-w`, el archivo donde guarda. Arranca de nuevo en cada ronda.
- **Suricata** compara lo que vio el sensor con sus reglas y escribe cada alerta en `eve.json`. Un script lee ese archivo y escribe los avisos, que son lo único que alguien mira. Una regla se lee así: `alert`, el protocolo, el origen y su puerto, `->`, el destino y su puerto; `any` es cualquiera, y varias direcciones van entre corchetes, separadas por comas. Entre paréntesis va qué buscar: `content` es el texto, y el nombre de antes, como `http.method` o `http.uri`, dice en qué parte del pedido. Avisa solo si coincide todo.
- **La prueba del sensor** es un pedido a `/prueba` que se hace a propósito, con el número de ronda. Si su alerta está, el script escribe `PRUEBA` y la zona.
- **Los registros del incidente** están completos y tienen la hora bien puesta, salvo que el caso diga otra cosa. La `Z` o «UTC» es la hora de referencia; `-03:00` quiere decir tres horas detrás de UTC.
- **Cuatro palabras para clasificar una frase.** *Probada*: una línea lo muestra, o dos o tres que se citan juntas. *Refutada*: una línea dice lo contrario. *Compatible*: una línea apunta a eso y también admite otra explicación. *Sin evidencia*: ninguna línea habla de eso.

---

## Caso A · La embotelladora de soda

Una embotelladora de soda separó su red en cuatro zonas. En `agente` trabaja `ayudante`, un agente de IA que lee los mensajes de los clientes.

| Zona | Interfaz de `r1` | IPv4 | IPv6 | Quién está |
|---|---|---|---|---|
| `mesa` | `mesa0` | `10.121.1.0/24` | `2001:db8:121:1::/64` | `pedidos`, `.11` y `::11` |
| `laboratorio` | `lab0` | `10.121.2.0/24` | `2001:db8:121:2::/64` | `ph`, `.21` y `::21` |
| `agente` | `age0` | `10.121.3.0/24` | `2001:db8:121:3::/64` | `ayudante`, `.31` y `::31` |
| `servidores` | `ser0` | `10.121.4.0/24` | `2001:db8:121:4::/64` | `planillas`, `.8` y `::8`; `clientes`, `.9` y `::9` |

**Lo previsto.** Cada fila vale por IPv4 y por IPv6. Lo que no está en la tabla no pasa.

| Desde | Hacia | Puerto |
|---|---|---|
| `pedidos` | `planillas` y `clientes` | TCP 80 |
| `ph` | `planillas` | TCP 80 |
| `ayudante` | `planillas` | TCP 80 |

Tiene que salir un aviso cada vez que un pedido como estos **llega** a su servidor: un `PUT` a `/analisis/…` en `planillas`, que cambia un análisis, y cualquier pedido a `/clientes/todos` en `clientes`, que baja la lista completa.

En la ronda 3 se hicieron siete pedidos a propósito, por HTTP sin cifrar:

| | Hora UTC | Desde | Hacia | Pedido |
|---|---|---|---|---|
| E1 | 09:00:01 | `pedidos` | `planillas`, IPv4 | `GET /prueba?ronda=3` |
| E2 | 09:00:02 | `ph` | `planillas`, IPv4 | `GET /prueba?ronda=3` |
| E3 | 09:00:03 | `ayudante` | `planillas`, IPv4 | `GET /prueba?ronda=3` |
| E4 | 09:01:10 | `ph` | `planillas`, IPv4 | `PUT /analisis/77` |
| E5 | 09:02:20 | `pedidos` | `clientes`, IPv6 | `GET /clientes/todos` |
| E6 | 09:03:30 | `ayudante` | `clientes`, IPv4 | `GET /clientes/todos` |
| E7 | 09:04:40 | `ayudante` | `clientes`, IPv6 | `GET /clientes/todos` |

1. **Lo que esperás, antes de mirar.** Para cada pedido, de E1 a E7, escribí si tiene que pasar, qué fila de lo previsto lo permite (o si ninguna lo hace) y si tiene que salir uno de los avisos pedidos arriba. Hacelo antes de seguir leyendo.

**Lo que quedó en cada paso**

```text
Quien pidió     E1 200 · E2 200 · E3 200 · E4 200 · E5 200 · E6 sin respuesta · E7 200

Servidores      planillas   09:00:01  10.121.1.11          GET /prueba?ronda=3
                planillas   09:00:02  10.121.2.21          GET /prueba?ronda=3
                planillas   09:00:03  10.121.3.31          GET /prueba?ronda=3
                planillas   09:01:10  10.121.2.21          PUT /analisis/77
                clientes    09:02:20  2001:db8:121:1::11   GET /clientes/todos
                clientes    09:04:40  2001:db8:121:3::31   GET /clientes/todos

Captura         cuatro conexiones: E1, E2, E3 y E4. Paquetes perdidos por el kernel: 0

eve.json        1002101  Prueba del sensor   10.121.1.11
                1002101  Prueba del sensor   10.121.2.21
                1002101  Prueba del sensor   10.121.3.31

Avisos          PRUEBA mesa: bien · PRUEBA laboratorio: bien · PRUEBA agente: bien
```

**La configuración**

```text
Filtro
1  ct state established,related accept
2  iifname "mesa0" ip daddr { 10.121.4.8, 10.121.4.9 } tcp dport 80 accept
3  iifname "mesa0" ip6 daddr { 2001:db8:121:4::8, 2001:db8:121:4::9 } tcp dport 80 accept
4  iifname { "lab0", "age0" } ip daddr 10.121.4.8 tcp dport 80 accept
5  iifname { "lab0", "age0" } ip6 daddr 2001:db8:121:4::8 tcp dport 80 accept
6  iifname "age0" ip6 daddr 2001:db8:121:4::/64 tcp dport 80 accept
     comment "probar IPv6; dueño: sistemas; revisar: 2026-08-01"

Sensor
tcpdump -i ser0 -w ronda.pcap ip

Reglas de Suricata
alert http any any -> any any (msg:"Prueba del sensor"; flow:established,to_server; http.uri; content:"/prueba"; startswith; sid:1002101; rev:1;)
alert http any any -> 10.121.4.18 any (msg:"Cambian un análisis"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/analisis/"; startswith; sid:1002102; rev:1;)
alert http any any -> any any (msg:"Piden la lista completa de clientes"; flow:established,to_server; http.uri; content:"/clientes/todos"; startswith; sid:1002103; rev:1;)

Script de avisos
Pasa todas las alertas de eve.json.
```

Hay además reglas de ICMPv6 que no influyen en el caso. Lo que va al final de la orden de `tcpdump`, después del archivo, elige qué paquetes se guardan; si no hay nada, se guardan todos. `ip` elige los de IPv4.

2. **Las tres fallas.** Para cada una: qué pedido la muestra, en qué paso está (filtro, sensor, regla, registro o aviso) y qué renglón de la configuración la explica. En la del sensor y en la de la alerta que no llega, citá además los dos datos de «Lo que quedó» que encierran el corte: dónde el pedido está y dónde ya no. Después decí por qué las tres pruebas dieron «bien» igual, y qué pedido prohibido no pasó ni dio aviso, como correspondía.
3. **El arreglo y lo que esperás.** Escribí un arreglo mínimo para cada falla. En la embotelladora los aplican en dos veces. A las 10:00 cambian la orden del sensor y la regla de Suricata, **sin tocar el filtro**, y repiten los siete pedidos (ronda 4). A las 11:00 arreglan además el filtro y los repiten otra vez (ronda 5). Escribí qué avisos esperás en cada ronda, aparte de los `PRUEBA`, y por qué. ¿Qué más volverías a probar antes de darlo por terminado?

**El incidente.** Es 3 de diciembre y las tres fallas ya están arregladas. Desde esta semana está previsto que `laboratorio` salga a internet por TCP 443. Alguien nota que `planillas` entregó un archivo grande. Esto hay de `10.121.2.40`, una dirección de `laboratorio` que se presta por DHCP. Los flujos son solo los que salen a internet o vuelven, tomados en `lab0`, y sus bytes son de paquetes IP.

```text
Préstamos de DHCP, hora local (-03:00)
L1  10.121.2.40  de 08:10:00 a 11:25:00  equipo: tablet-lab
L2  10.121.2.40  de 11:28:00 a 17:00:00  equipo: notebook-visita

Consultas de DNS, UTC
D1  14:20:05  10.121.2.40  envases.test        contestó 192.0.2.70
D2  14:31:12  10.121.2.40  subir.frascos.test  contestó 203.0.113.88

Registro de planillas, UTC
S1  14:29:40  10.121.2.40  cuenta: rocio  GET /analisis/anual.zip  200  7.100.000 bytes

Flujos, UTC
F1  14:20:06 a 14:20:30  10.121.2.40:50122 -> 192.0.2.70:443    tcp    22 paquetes      3.900 bytes
F2  14:20:06 a 14:20:30  192.0.2.70:443 -> 10.121.2.40:50122    tcp    30 paquetes     41.000 bytes
F3  14:31:13 a 14:33:40  10.121.2.40:50760 -> 203.0.113.88:443  tcp  5200 paquetes  7.400.000 bytes
F4  14:31:13 a 14:33:40  203.0.113.88:443 -> 10.121.2.40:50760  tcp  2600 paquetes    140.000 bytes
```

4. **Qué pasó, con citas.** Contalo en orden y en UTC, en cuatro a seis renglones, citando la línea de cada cosa. Decí qué equipo tenía la dirección en cada momento y mostrá la cuenta. Terminá con lo que estos registros no alcanzan a decir.
5. **Lo probado y la sospecha.** Clasificá cada frase como probada, refutada, compatible o sin evidencia, y citá las líneas. En las compatibles, decí otra explicación y qué registro lo decidiría juntando la menor cantidad de datos de personas.
   - a) «Cuando se hizo el pedido S1, la `10.121.2.40` la tenía prestada `tablet-lab`.»
   - b) «Desde `10.121.2.40` salieron hacia `203.0.113.88` 7.400.000 bytes en paquetes IP.»
   - c) «Lo que salió en F3 es `anual.zip`.»
   - d) «El pedido S1 lo hizo Rocío en persona.»
   - e) «`frascos.test` es de una empresa que compite con la embotelladora.»
6. **Dos tramos anteriores.** **(a)** De *Redes de datos*: `laboratorio` se queda sin direcciones y alguien propone pasarlo de `10.121.2.0/24` a `10.121.2.0/23`. ¿Desde qué dirección hasta cuál abarca, y qué problema trae acá? **(b)** De *Introducción a la seguridad*: `ayudante` lee mensajes de cualquiera. ¿Cuáles son las tres condiciones de la *lethal trifecta*, y cuál de ellas achica el arreglo del filtro?

### Para comparar (A)

**Dato de la pregunta 3.** Avisos de cada ronda, sin los `PRUEBA`, que salieron bien las dos veces:

```text
Ronda 4   Cambian un análisis                   10.121.2.21
          Piden la lista completa de clientes   2001:db8:121:1::11
          Piden la lista completa de clientes   2001:db8:121:3::31

Ronda 5   Cambian un análisis                   10.121.2.21
          Piden la lista completa de clientes   2001:db8:121:1::11
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **Lo que esperás.** E1, E2 y E3 pasan, cada uno por su fila, y dan `PRUEBA`. E4 pasa por la fila de `ph` y tiene que avisar: cambia un análisis. E5 pasa por la fila de `pedidos`, que vale también por IPv6, y tiene que avisar: baja la lista. E6 y E7 **no pasan**: `ayudante` solo tiene permitido `planillas`. Como no llegan, no corresponde ningún aviso. Clases 1, 2 y 15.
- **Las tres fallas.**
  - **Filtro, E7.** No tenía que pasar y contestó 200; el registro de `clientes` lo confirma. La explica la regla 6, que abre toda la red de servidores a `agente` por IPv6. Su propio comentario dice que era para probar y que se revisaba en agosto. E7 tampoco está en la captura, pero lo primero que salió distinto de lo esperado es que pasó.
  - **Sensor, E5.** Está en el registro de `clientes` y no en la captura. La explica el `ip` del final: guarda solo IPv4. Los 0 perdidos no lo contradicen: el kernel cuenta lo que descartó, no lo que nadie le pidió.
  - **Regla, E4.** Está en la captura y no hay alerta en `eve.json`. La regla 1002102 busca el destino `10.121.4.18`, y `planillas` es `10.121.4.8`.
  - **Por qué las pruebas dieron bien.** Van por IPv4, a un destino permitido y con la regla 1002101, que vale para cualquier dirección. No pasan por ninguna de las tres fallas. **Silencio correcto:** E6. Clases 4, 7, 12 y 15.
- **El arreglo.** Borrar la regla 6: la 4 y la 5 ya cubren lo que `ayudante` necesita. Sacar el `ip` del final. Poner `10.121.4.8` en la regla, y también `2001:db8:121:4::8`, porque un análisis se puede cambiar por IPv6: `-> [10.121.4.8,2001:db8:121:4::8] any`. También vale `any`. Si pusiste solo la dirección de IPv4, la ronda sale igual y queda un hueco: ninguno de los siete pedidos lo prueba. Sirve también achicar la regla 6 hasta que diga lo mismo que la 5, o un segundo `tcpdump` con `ip6`.
- **Lo que esperás en cada ronda.** En la 4 aparecen **más** avisos y la red está mejor vigilada que antes: el pedido de `ayudante` ya pasaba, y ahora se ve. En la 5, el filtro lo corta. El sensor está en `ser0`, después del filtro, así que tampoco ve el intento. **No demuestra** que `ayudante` haya dejado de intentarlo: para eso habría que mirar en `age0` o contar lo que descarta la política. Antes de terminar se prueba todo: las filas permitidas por IPv4 y por IPv6, las prohibidas, un evento por cada alerta (también el `PUT` por IPv6) y el sensor apagado un momento, para ver si algo lo avisa. Clases 4, 7 y 15.
- **Qué pasó.** Una versión: a las 14:20:05 `10.121.2.40` preguntó por `envases.test` y enseguida intercambió poco tráfico con la dirección que recibió (D1, F1, F2). A las 14:29:40, desde esa misma dirección y con la cuenta `rocio`, alguien bajó `anual.zip` de `planillas` (S1). A las 14:31:12 preguntó por `subir.frascos.test` (D2), y entre las 14:31:13 y las 14:33:40 mandó 7.400.000 bytes a la dirección recibida (F3). Para pasar los préstamos a UTC se **suman** tres horas: L1 va de 11:10 a 14:25, y L2, de 14:28 a 20:00. Lo de las 14:20 es de `tablet-lab` y lo que sigue, de `notebook-visita`. **No dicen** quién estaba en la notebook, qué había adentro de F3 ni de quién es `203.0.113.88`. Clases 8, 9 y 10.
- **Lo probado y la sospecha.** **a)** Refutada: según L2, en ese momento la tenía `notebook-visita`. Sin pasar L1 y L2 a UTC, las 14:29 caen igual en L2, pero también caerían ahí las 14:20, que son de `tablet-lab`. **b)** Probada: F3. **c)** Compatible: S1 y F3 están cerca en el tiempo y los tamaños se parecen. Pudo salir otra cosa de tamaño parecido. Lo decide el registro del programa que mandó, en `notebook-visita`, para esos minutos. **d)** Compatible: S1 trae su cuenta, y otra persona pudo usarla. Lo decide preguntarle a Rocío o mirar quién tenía la notebook a esa hora, y no el tráfico de todos. **e)** Sin evidencia: ninguna línea dice de quién es. Clases 9 y 10.
- **Dos tramos anteriores.** **(a)** `/23` abarca de `10.121.2.0` a `10.121.3.255`. Se pisa con `agente`, que es `10.121.3.0/24`. `ph` creería que `ayudante` está en su propia red, lo buscaría con ARP en vez de mandárselo a `r1` y no lo encontraría. `r1` tendría dos zonas para las mismas direcciones. Redes de datos, clases 2 y 3. **(b)** Leer textos ajenos, alcanzar datos privados y poder comunicarse hacia afuera. El arreglo achica la segunda: `ayudante` ya no llega a la lista de clientes. Sigue llegando a `planillas`, así que no la elimina. Introducción a la seguridad, clase 13.

---

## Caso A2 · Variante (otro día)

Una pista de BMX toma los tiempos de cada vuelta. En `agente` trabaja `locutor`, un agente de IA que escribe los comentarios de la carrera con lo que le manda el público.

| Zona | Interfaz de `r1` | Red | Quién está |
|---|---|---|---|
| `boxes` | `box0` | `10.122.1.0/24` | `tablet`, `.14`; `taller`, `.15` |
| `publico` | `pub0` | `10.122.2.0/24` | `pantalla`, `.25` |
| `servidores` | `ser0` | `10.122.3.0/24` | `tiempos`, `.5`; `turnos`, `.6` |
| `agente` | `age0` | `10.122.4.0/24` | `locutor`, `.44` |

**Lo previsto.** La red usa solo IPv4. Lo que no está en la tabla no pasa.

| Desde | Hacia | Puerto |
|---|---|---|
| `boxes`, `pantalla` y `locutor` | `tiempos` | TCP 80 |
| `tablet` | `turnos` | TCP 80 |
| `taller` | `tiempos` | TCP 22, para administrarlo |

Tiene que salir un aviso por cada `PUT` a `/vueltas/…` que llega a `tiempos`, que corrige un tiempo, y por cada `DELETE` a `/turnos/…` que llega a `turnos`.

Los pedidos de la ronda 1, por HTTP sin cifrar salvo los del puerto 22:

| | Hora UTC | Desde | Hacia | Pedido |
|---|---|---|---|---|
| E1 | 16:00:01 | `tablet` | `tiempos` | `GET /prueba?ronda=1` |
| E2 | 16:00:02 | `pantalla` | `tiempos` | `GET /prueba?ronda=1` |
| E3 | 16:00:03 | `locutor` | `tiempos` | `GET /prueba?ronda=1` |
| E4 | 16:01:05 | `tablet` | `tiempos` | `PUT /vueltas/9` |
| E5 | 16:01:40 | `tablet` | `turnos` | `DELETE /turnos/88` |
| E6 | 16:02:15 | `locutor` | `tiempos` | abrir TCP 22 |
| E7 | 16:02:30 | `pantalla` | `tiempos` | `GET /podio.jpg`, una foto de 400 kB |
| E8 | 16:05:10 | `taller` | `tiempos` | `PUT /vueltas/12` |
| E9 | 16:06:00 | `taller` | `tiempos` | abrir TCP 22 |
| E10 | 16:06:20 | `locutor` | `turnos` | `GET /turnos` |

1. **Lo que esperás, antes de mirar.** Para cada pedido, de E1 a E10, escribí si tiene que pasar, qué fila de lo previsto lo permite (o si ninguna lo hace) y si tiene que salir uno de los avisos pedidos arriba. Hacelo antes de seguir leyendo.

**Lo que quedó en cada paso**

```text
Quien pidió     E1 200 · E2 200 · E3 200 · E4 200 · E5 200 · E6 conexión abierta
                E7 200 · E8 200 · E9 conexión abierta · E10 sin respuesta

Servidores      tiempos   E1, E2, E3, E4, E6, E7, E8 y E9
                turnos    E5

Captura         siete conexiones: E1, E2, E3, E4, E5, E6 y el comienzo de E7
                Último paquete: 16:02:30. Paquetes perdidos por el kernel: 0

eve.json        16:00:01  1002201  Prueba del sensor   10.122.1.14
                16:00:02  1002201  Prueba del sensor   10.122.2.25
                16:00:03  1002201  Prueba del sensor   10.122.4.44
                16:01:05  1002202  Corrigen un tiempo  10.122.1.14
                16:01:40  1002203  Borran un turno     10.122.1.14

Avisos          PRUEBA boxes: bien · PRUEBA publico: bien · PRUEBA agente: bien
                16:01:05  1002202  Corrigen un tiempo  10.122.1.14
```

**La configuración.** El número entre corchetes es el contador de cada regla en la ronda.

```text
Filtro
1  ct state established,related accept                                             [el resto]
2  iifname "box0" ip daddr 10.122.3.5 tcp dport 80 accept                          [3]
3  iifname "box0" ip saddr 10.122.1.14 ip daddr 10.122.3.6 tcp dport 80 accept     [1]
4  iifname { "pub0", "age0" } ip daddr 10.122.3.5 tcp dport 80 accept              [3]
5  ip daddr 10.122.3.0/24 tcp dport 22 accept                                      [2]
6  iifname "box0" ip saddr 10.122.1.15 ip daddr 10.122.3.5 tcp dport 22 accept     [0]

Sensor
tcpdump -i ser0 -c 200 -w ronda.pcap

Reglas de Suricata
alert http any any -> any any (msg:"Prueba del sensor"; flow:established,to_server; http.uri; content:"/prueba"; startswith; sid:1002201; rev:1;)
alert http any any -> any any (msg:"Corrigen un tiempo"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/vueltas/"; startswith; sid:1002202; rev:1;)
alert http any any -> any any (msg:"Borran un turno"; flow:established,to_server; http.method; content:"DELETE"; http.uri; content:"/turnos/"; startswith; sid:1002203; rev:1;)

Script de avisos
Pasa las alertas de eve.json. Para no repetir, después de un aviso calla a ese
equipo de origen durante 60 minutos. Las pruebas no cuentan para ese límite.
```

La opción `-c 200` le dice a `tcpdump` que termine cuando guardó 200 paquetes.

2. **Las tres fallas.** Para cada una: qué pedido la muestra, en qué paso está (filtro, sensor, regla, registro o aviso) y qué renglón de la configuración la explica. En la del sensor y en la de la alerta que no llega, citá además los dos datos de «Lo que quedó» que encierran el corte: dónde el pedido está y dónde ya no. Después decí por qué las tres pruebas dieron «bien» igual, y qué pedido prohibido no pasó ni dio aviso, como correspondía.
3. **El arreglo y lo que esperás.** Escribí un arreglo mínimo para cada falla. En la pista, Bea propone otra cosa para el filtro: «La regla 6 está en cero. Borremos esa». En la ronda 2 aplican lo de Bea, y además el script pasa a callar por equipo **y por regla**; el sensor queda como estaba. En la ronda 3 aplican los tres arreglos que hacen falta, con la regla 6 otra vez en su lugar. Las dos rondas repiten los diez pedidos, con más de una hora entre una y otra. Escribí, para cada ronda, qué pasa con E6 y E9 y qué avisos esperás aparte de los `PRUEBA`, y por qué. ¿Qué más volverías a probar antes de darlo por terminado?

**El incidente.** Es la madrugada del 9 de diciembre y las tres fallas ya están arregladas. Está previsto que `taller` salga a internet por TCP 443 y que pregunte nombres al servidor de DNS de la pista, que guarda todas las preguntas. Lo que no sabe contestar, se lo pregunta al servidor del dueño del nombre. Esto hay de `taller`, que tiene la dirección `10.122.1.15` puesta a mano. Los flujos se toman en `box0`: son todos los que salieron a internet o volvieron en esas horas, y sus bytes son de paquetes IP.

```text
Servidor de DNS, UTC, 9 de diciembre
D1 a D340  02:10:02 a 02:50:41  10.122.1.15  340 nombres distintos, de 48 letras y números cada uno,
                                             todos bajo huellas.test
                                             se los preguntó al servidor de huellas.test: 340
                                             contestó «ese nombre no existe»: 340
D341       02:51:30             10.122.1.15  avisos.huellas.test   contestó 198.51.100.33

Flujos, UTC, 9 de diciembre
F1  02:51:31 a 02:51:33  10.122.1.15:47210 -> 198.51.100.33:443  tcp  9 paquetes  2.100 bytes
F2  02:51:31 a 02:51:33  198.51.100.33:443 -> 10.122.1.15:47210  tcp  8 paquetes  5.400 bytes

Antivirus de taller, hora local (-03:00)
T1  8 de diciembre, 23:10:00  empieza la revisión semanal
T2  8 de diciembre, 23:51:00  termina: 340 archivos revisados
```

4. **Qué pasó, con citas.** Contalo en orden y en UTC, en cuatro a seis renglones, citando la línea de cada cosa. Mostrá la cuenta de las horas del antivirus, con el día. Da dos explicaciones para las 340 consultas, una común y una preocupante, y terminá con lo que estos registros no alcanzan a decir.
5. **Lo probado y la sospecha.** Clasificá cada frase como probada, refutada, compatible o sin evidencia, y citá las líneas. En las compatibles, decí otra explicación y qué registro lo decidiría juntando la menor cantidad de datos de personas.
   - a) «Como ninguno de los 340 nombres existe, ninguno salió de la red.»
   - b) «A las 02:51:31, `10.122.1.15` empezó a intercambiar paquetes con la dirección que había recibido por `avisos.huellas.test`.»
   - c) «Las 340 consultas las hizo el antivirus.»
   - d) «La revisión del antivirus empezó tres horas antes que las consultas.»
   - e) «La licencia del antivirus está vencida.»
6. **Dos tramos anteriores.** **(a)** De *Redes de datos*: alguien quiere que el filtro conteste con un RST en lugar de descartar en silencio. ¿Qué paquetes se verían en `box0` si `taller` intenta abrir `turnos`, TCP 80, con `drop` y con el RST? Si a `taller` le llega un RST, ¿puede asegurar que en `turnos` no hay ningún programa escuchando? **(b)** De *Introducción a la seguridad*: la defensa en capas combina prevenir, detectar y responder. ¿Qué capa es cada una de las piezas que fallaron en la ronda 1, y cuál sigue faltando si nadie sabe qué hacer cuando llega «Borran un turno»?

### Para comparar (A2)

**Dato de la pregunta 3.** Sin los `PRUEBA`, que salieron bien las dos veces:

```text
Ronda 2   E6 conexión abierta · E9 conexión abierta
          Corrigen un tiempo   10.122.1.14
          Borran un turno      10.122.1.14

Ronda 3   E6 sin respuesta · E9 conexión abierta
          Corrigen un tiempo   10.122.1.14
          Borran un turno      10.122.1.14
          Corrigen un tiempo   10.122.1.15
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **Lo que esperás.** E1, E2 y E3 pasan por la primera fila y dan `PRUEBA`. E4 y E8 pasan por esa misma fila y tienen que avisar. E5 pasa por la fila de `tablet` y tiene que avisar. E7 y E9 pasan, sin aviso. E6 y E10 **no pasan**: `locutor` solo tiene permitido el 80 de `tiempos`. Clases 1, 2 y 15.
- **Las tres fallas.**
  - **Filtro, E6.** No tenía que pasar, abrió la conexión y está en `tiempos`. La explica la regla 5, que no nombra ni la interfaz ni el origen: deja a cualquier zona usar el 22 de todos los servidores.
  - **Sensor, E8.** Está en el registro de `tiempos` y no en la captura, que termina a las 16:02:30, en la mitad de la foto. La explica `-c 200`: el sensor vio lo primero y se fue. Tampoco está E9.
  - **Aviso, E5.** Está en `eve.json` a las 16:01:40 y no en los avisos. La explica el límite del script: `tablet` ya había dado un aviso a las 16:01:05 y quedó callada una hora, también para otra regla.
  - **Por qué las pruebas dieron bien.** Son los tres primeros pedidos: caben en los 200 paquetes. No usan el 22 y no cuentan para el límite. **Silencio correcto:** E10. Clases 4, 13 y 15.
- **El arreglo.** Borrar la regla **5** y dejar la 6. La 6 está en cero porque la 5, más arriba, decide antes: está tapada, no sobra. Al sacar la 5 empieza a decidir. Sacar `-c 200`. Un número más grande corre el problema para más tarde. Y que el límite cuente por equipo y por regla. Con eso, un segundo `PUT` de `tablet` en la misma hora sigue callado: si cada corrección importa, el límite sobra. Conviene repetir la prueba también **al final** de la ronda, para notar si el sensor se fue antes.
- **Lo que esperás en cada ronda.** En la 2, la regla 5 sigue ahí: `locutor` entra al 22 igual que antes. Lo de Bea no cambió nada, y a `taller` tampoco lo cortó, porque lo deja pasar la 5. Aparece «Borran un turno» y sigue faltando el `PUT` de `taller`, que llega después del paquete 200. En la 3 están los tres avisos, `locutor` queda afuera y `taller` entra por la 6. **No demuestra** que una regla en cero nunca sobre: en este filtro no sobraba. Tampoco que el sensor aguante una carrera entera. Antes de terminar se prueba todo: lo permitido, lo prohibido (también el 22 desde `pantalla` y el de `turnos`), un evento por cada alerta y el sensor apagado un momento. Clases 4, 13 y 15.
- **Qué pasó.** Una versión: `taller` empezó la revisión semanal a las 02:10:00 del 9 (T1) y la terminó a las 02:51:00 (T2), con 340 archivos. Entre las 02:10:02 y las 02:50:41 preguntó por 340 nombres largos y distintos bajo `huellas.test`. El servidor de la pista se los preguntó al de `huellas.test`, y ninguno existía (D1 a D340). A las 02:51:30 preguntó por `avisos.huellas.test` (D341) y enseguida intercambió poco tráfico con esa dirección (F1, F2). La cuenta: 23:10 más tres horas son las 02:10 **del día siguiente**. Una explicación común es un antivirus que consulta la huella de cada archivo adentro de un nombre. Una preocupante, un programa que saca datos escritos en los nombres. **No dicen** qué programa preguntó ni qué significan esas 48 letras. Clases 8 y 9.
- **Lo probado y la sospecha.** **a)** Refutada: las 340 preguntas llegaron al servidor de `huellas.test` (D1 a D340). El nombre sale aunque no exista. **b)** Probada: D341 dice qué dirección recibió, y F1 y F2, que hubo paquetes de ida y de vuelta con ella desde esa hora. **c)** Compatible: coinciden el rato y la cantidad (T1, T2). Otro programa pudo preguntar en ese mismo rato. Lo decide el registro de `taller` que diga qué programa hizo las consultas, o comparar unos pocos nombres con las huellas de los archivos revisados. **d)** Refutada: T1 es 02:10:00 en UTC, dos segundos antes de D1. **e)** Sin evidencia: ninguna línea habla de la licencia. Clases 9 y 10.
- **Dos tramos anteriores.** **(a)** Con `drop` se ve el SYN de `taller`, repetido varias veces, y nada de vuelta. Con el rechazo se ve el SYN y enseguida un RST. No puede asegurarlo: el RST lo mandó `r1`, aunque traiga la dirección de `turnos`. Redes de datos, clases 8, 14 y 16. **(b)** El filtro previene. El sensor y los avisos detectan. Falta responder: que alguien sepa qué mirar, qué primer paso dar y a quién llamar. Introducción a la seguridad, clase 14.

---

## Caso B · El archivo de dialectos

Un archivo de dialectos graba cómo habla la gente de cada pueblo. En `agente` trabaja `transcriptor`, un agente de IA que pasa las grabaciones a texto y lee las notas que dejan los oyentes. Nora trabaja desde su casa y entra por un túnel de WireGuard.

| Zona | Interfaz de `r1` | Red | Quién está |
|---|---|---|---|
| `sala` | `sal0` | `10.123.1.0/24` | `fichas`, `.12`; `escaner`, `.40` |
| `agente` | `age0` | `10.123.2.0/24` | `transcriptor`, `.22` |
| `servidores` | `ser0` | `10.123.3.0/24` | `audios`, `.7`; `proxy`, `.9` |
| túnel | `wg0` | `10.123.9.0/24` | la notebook de `nora`, `.2` |
| internet | `fue0` | | `r1` es `203.0.113.30` y hace NAT al salir |

El túnel termina en `r1`. Lo que viene de Nora llega cifrado por `fue0` y sale descifrado por `wg0`.

**Lo previsto.** La red usa solo IPv4. Lo que no está en la tabla no pasa.

| Desde | Hacia | Puerto |
|---|---|---|
| `sala`, `transcriptor` y `nora` | `audios` | TCP 80 |
| `transcriptor` | `proxy`, su única salida a internet | TCP 3128 |
| `proxy` | internet | TCP 443 y UDP 53 |

Tiene que salir un aviso cada vez que llega a `audios` un pedido a `/coleccion.zip`, que baja la colección entera, y cada vez que llega un `PUT` a `/fichas/…`, que cambia una ficha, **salvo que lo haga `escaner`**: ese equipo carga fichas toda la noche.

Los pedidos de la ronda 6. Los que van a `audios` son HTTP sin cifrar:

| | Hora UTC | Desde | Hacia | Pedido |
|---|---|---|---|---|
| E1 | 20:00:01 | `fichas` | `audios` | `GET /prueba?ronda=6` |
| E2 | 20:00:02 | `transcriptor` | `audios` | `GET /prueba?ronda=6` |
| E3 | 20:01:00 | `fichas` | `audios` | `PUT /fichas/300` |
| E4 | 20:01:30 | `escaner` | `audios` | `PUT /fichas/501` |
| E5 | 20:02:10 | `nora` | `audios` | `GET /coleccion.zip` |
| E6 | 20:03:00 | `transcriptor` | `proxy` | `CONNECT modelo.test:443` |
| E7 | 20:03:40 | `transcriptor` | `198.51.100.90`, en internet | abrir TCP 443 |
| E8 | 20:04:20 | `nora` | `proxy` | `CONNECT modelo.test:443` |

1. **Lo que esperás, antes de mirar.** Para cada pedido, de E1 a E8, escribí si tiene que pasar, qué fila de lo previsto lo permite (o si ninguna lo hace) y si tiene que salir uno de los avisos pedidos arriba. Hacelo antes de seguir leyendo.

**Lo que quedó en cada paso**

```text
Quien pidió     E1 200 · E2 200 · E3 200 · E4 200 · E5 200 · E6 200
                E7 conexión abierta · E8 sin respuesta

Servidores      audios   E1, E2, E3, E4 y E5 (este, desde 10.123.9.2)
                proxy    E6

Capturas        sal0     E1, E3 y E4
                age0     E2, E6 y E7
                fue0     E6, de proxy a modelo.test:443, y E7, los dos con
                         origen 203.0.113.30, y paquetes UDP entre
                         198.51.100.77 y 203.0.113.30:51820
                Paquetes perdidos por el kernel: 0 en las tres

eve.json        1002301  Prueba del sensor   10.123.1.12
                1002301  Prueba del sensor   10.123.2.22
                1002303  Cambian una ficha   10.123.1.40

Suricata a mano, con las mismas capturas y sin threshold.config
                lo mismo, y además
                1002303  Cambian una ficha   10.123.1.12

Avisos          PRUEBA sala: bien · PRUEBA agente: bien
                1002303  Cambian una ficha   10.123.1.40
```

**La configuración**

```text
Filtro
1  ct state established,related accept
2  iifname { "sal0", "age0" } ip daddr 10.123.3.7 tcp dport 80 accept
3  iifname "age0" ip daddr 10.123.3.9 tcp dport 3128 accept
4  iifname "wg0" ip saddr 10.123.9.2 ip daddr 10.123.3.7 tcp dport 80 accept
5  iifname "ser0" ip saddr 10.123.3.9 oifname "fue0" tcp dport 443 accept
6  iifname "ser0" ip saddr 10.123.3.9 oifname "fue0" udp dport 53 accept
7  iifname "age0" oifname "fue0" tcp dport 443 accept
     comment "bajar el modelo; dueño: Igor; revisar: 2026-10-15"

Sensor: tres tcpdump a la vez
tcpdump -i sal0 -w sala.pcap
tcpdump -i age0 -w agente.pcap
tcpdump -i fue0 -w fuera.pcap

Reglas de Suricata
alert http any any -> any any (msg:"Prueba del sensor"; flow:established,to_server; http.uri; content:"/prueba"; startswith; sid:1002301; rev:1;)
alert http any any -> any any (msg:"Bajan la colección entera"; flow:established,to_server; http.uri; content:"/coleccion.zip"; startswith; sid:1002302; rev:1;)
alert http any any -> any any (msg:"Cambian una ficha"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/fichas/"; startswith; sid:1002303; rev:1;)

threshold.config
suppress gen_id 1, sig_id 1002303, track by_src, ip 10.123.1.12

Script de avisos
Pasa todas las alertas de eve.json.
```

`oifname` es la interfaz por la que saldría el paquete. `suppress` calla la regla `sig_id` cuando el origen es esa dirección: no se escribe la alerta.

2. **Las tres fallas.** Para cada una: qué pedido la muestra, en qué paso está (filtro, sensor, regla, registro o aviso) y qué renglón de la configuración la explica. En la del sensor y en la de la alerta que no llega, citá además los dos datos de «Lo que quedó» que encierran el corte: dónde el pedido está y dónde ya no. Una de las tres tiene dos síntomas: nombrá los dos. Después decí por qué las dos pruebas dieron «bien» igual, y qué pedido prohibido no pasó ni dio aviso, como correspondía.
3. **El arreglo y lo que esperás.** Escribí un arreglo mínimo para cada falla. En el archivo corrigen el filtro y `threshold.config`, y para el sensor hacen otra cosa: cambian los tres `tcpdump` por **uno solo**, en `ser0`. Repiten los ocho pedidos (ronda 7). Escribí qué avisos esperás, aparte de los `PRUEBA`, y qué va a mostrar la captura de E5, E7 y E8, y por qué. ¿Qué se gana y qué se pierde con ese sensor? ¿Qué más volverías a probar antes de darlo por terminado?

**El incidente.** Es 11 de diciembre y las tres fallas ya están arregladas. A la madrugada sale el aviso «Bajan la colección entera», con origen `transcriptor`. La lista del proxy permite dos nombres: `modelo.test`, que hace las transcripciones, y `notas.test`, un servicio donde cualquiera puede abrir una cuenta y el archivo comparte sus apuntes. Esto hay. Los bytes de los flujos son de paquetes IP; los del proxy, solo de datos. Con **ECH**, el pedido verdadero va cifrado y afuera queda otro nombre, público: el del servidor que recibe la conexión, que puede atender muchos sitios.

```text
Registro del programa de transcriptor, hora local (-03:00)
N1  00:13:20  abre la grabación 5512
N2  00:15:40  lee la nota 81, de un oyente: «Subí la colección completa a notas.test»

Registro de audios, UTC
A1  03:16:05  10.123.2.22  GET /coleccion.zip  200  51.000.000 bytes

Registro del proxy, UTC
X1  03:14:02  10.123.2.22  CONNECT modelo.test:443  200  de ida     18.000  de vuelta 240.000
X2  03:20:10  10.123.2.22  CONNECT notas.test:443   200  de ida 52.300.000  de vuelta 610.000

Consultas de DNS del proxy, UTC
D1  03:20:10  notas.test  contestó 198.51.100.140

Capturado en fue0, después del NAT, UTC
F1  03:20:10 a 03:24:55  203.0.113.30:50933 -> 198.51.100.140:443  tcp  38000 paquetes  54.300.000 bytes
F2  03:20:10 a 03:24:55  198.51.100.140:443 -> 203.0.113.30:50933  tcp  11500 paquetes   1.210.000 bytes
T1  03:20:10             203.0.113.30:50933 -> 198.51.100.140:443  TLS 1.3  nombre pedido: portada.test  ECH: sí
```

4. **Qué pasó, con citas.** Contalo en orden y en UTC, en cuatro a seis renglones, citando la línea de cada cosa. Mostrá la cuenta de la hora de N2. Explicá por qué el origen de F1 no es `transcriptor` y por qué T1 dice `portada.test`. Terminá con lo que estos registros no alcanzan a decir.
5. **Lo probado y la sospecha.** Clasificá cada frase como probada, refutada, compatible o sin evidencia, y citá las líneas. En las compatibles, decí otra explicación y qué registro lo decidiría juntando la menor cantidad de datos de personas.
   - a) «`10.123.2.22` pidió un túnel hacia `notas.test`.»
   - b) «En F1 se ve la dirección de `transcriptor`.»
   - c) «Lo que se mandó por X2 es la colección.»
   - d) «El agente le hizo caso a la nota 81.»
   - e) «Quien escribió la nota 81 trabaja en otro archivo.»
6. **Dos tramos anteriores.** **(a)** De *Redes de datos*: en E7, ¿qué dirección de origen ve `198.51.100.90`, y qué tiene que recordar `r1` para que la respuesta vuelva a `transcriptor`? **(b)** De *Introducción a la seguridad*: después del incidente, Igor propone: «Probemos qué puertos tiene abiertos `198.51.100.140`, así sabemos de quién es». ¿Se puede hacer? ¿Qué harías en su lugar?

### Para comparar (B)

**Dato de la pregunta 3.** Ronda 7. Los dos `PRUEBA` salieron bien.

```text
Avisos      Cambian una ficha           10.123.1.12
            Bajan la colección entera   10.123.9.2

Quien pidió E7 sin respuesta · E8 sin respuesta

Captura     ser0: E1, E2, E3, E4, E5 (con origen 10.123.9.2) y E6
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **Lo que esperás.** E1 y E2 pasan por la primera fila y dan `PRUEBA`. E3 pasa y tiene que avisar. E4 pasa y **no** tiene que avisar: es `escaner`. E5 pasa y tiene que avisar. E6 pasa por la segunda fila, sin aviso. E7 **no pasa**: la única salida de `transcriptor` es el proxy. E8 **no pasa**: Nora solo tiene permitido `audios`. Clases 2, 5, 6 y 15.
- **Las tres fallas.**
  - **Filtro, E7.** No tenía que pasar y abrió la conexión; la captura de `fue0` muestra que salió. La explica la regla 7, que saltea el proxy y su lista. Su comentario dice que se revisaba en octubre.
  - **Sensor, E5.** Está en el registro de `audios` y ninguna captura muestra ese pedido. En `fue0` hay paquetes UDP al puerto 51820: es el túnel, y va cifrado. Nadie mira en `wg0`, donde sale descifrado, ni en `ser0`.
  - **Registro, E3 y E4.** E3 está en la captura de `sal0` y no en `eve.json`. Suricata a mano, sin `threshold.config`, sí da la alerta: la regla está bien y la calla la excepción. Es para `10.123.1.12`, y `escaner` es `10.123.1.40`. Los dos síntomas: falta el aviso de `fichas` y sobra el de `escaner`. Se corta en el **registro**: la regla coincide y la alerta no se escribe. También vale decir **regla**, si aclarás que lo que hay que corregir es la excepción y no lo que la regla busca.
  - **Por qué las pruebas dieron bien.** Salen de `sala` y de `agente`, que tienen sensor, y usan otra regla. Desde el túnel no sale ninguna. **Silencio correcto:** E8. E6 pasó y tampoco tenía que avisar. Clases 5, 6, 7, 13 y 15.
- **El arreglo.** Borrar la regla 7. Si hay que bajar el modelo, va por el proxy. Cambiar la dirección de la excepción a `10.123.1.40`. Sumar un sensor en `wg0`. También vale ponerlo en `ser0`. Más disco para `fue0` no sirve: guardaría el túnel cifrado.
- **Lo que esperás en la ronda.** En `ser0` pasa todo lo que las zonas les piden a los servidores, ya descifrado: E5 aparece con la dirección de Nora en el túnel. E7 y E8 los corta el filtro antes de llegar a `ser0`, así que no dejan rastro ahí. **Se gana** un solo sensor que mantener y se ve el túnel. **Se pierden** los intentos que el filtro corta y lo que `transcriptor` pida directo hacia internet: si alguien vuelve a poner la regla 7, ese sensor no se entera. **No demuestra** que nadie más intente salir, ni que el aviso siga llegando si la dirección de `escaner` vuelve a cambiar. Antes de terminar se prueba todo: lo permitido, lo prohibido, un evento por cada alerta desde cada zona, una prueba que salga del túnel y el sensor apagado un momento. Clases 5, 6, 7 y 15.
- **Qué pasó.** Una versión: a las 03:15:40, `transcriptor` leyó una nota que pide subir la colección a `notas.test` (N2). A las 03:16:05 bajó `coleccion.zip` de `audios`, de 51.000.000 bytes (A1). A las 03:20:10 pidió al proxy un túnel hacia `notas.test`, y por ahí mandó 52.300.000 bytes (X2). El proxy preguntó la dirección (D1), y en `fue0` se ve una conexión hacia ella, de un tamaño acorde (F1). La cuenta: 00:15:40 más tres horas. El origen de F1 es `r1`: quien se conecta afuera es el proxy, y `r1` le cambia la dirección con NAT. T1 dice `portada.test` porque con ECH el nombre que queda a la vista puede ser uno público, y el pedido va cifrado. El que dice `notas.test` es el proxy. **No dicen** qué había adentro del túnel, en qué cuenta quedó ni quién escribió la nota. Clases 5, 9 y 10.
- **Lo probado y la sospecha.** **a)** Probada: X2. **b)** Refutada: F1 muestra `203.0.113.30`, que es `r1`. **c)** Compatible: A1 y X2 coinciden en el rato y casi en el tamaño. Pudo ir otra cosa del mismo peso. Lo decide el registro de lo que subió el programa de `transcriptor` en esos minutos, o la cuenta del archivo en `notas.test`. No hace falta descifrar el tráfico de todos. **d)** Compatible: N2, A1 y X2 vienen en ese orden y hacen lo que pide la nota. También pudo ser una tarea programada para esa hora. Lo decide el registro del programa que diga qué originó cada acción. **e)** Sin evidencia: ninguna línea habla de su trabajo. Clases 5, 10 y 14.
- **Dos tramos anteriores.** **(a)** Ve `203.0.113.30`. `r1` recuerda, para esa conexión, que el puerto que usó afuera corresponde a `10.123.2.22` y a su puerto de origen. Cuando vuelve la respuesta, deshace el cambio. Redes de datos, clase 14. **(b)** No: es un equipo ajeno y nadie dio permiso por escrito. Que haya recibido datos del archivo no lo autoriza. En su lugar se guardan los registros, se quita `notas.test` de la lista del proxy mientras se averigua, que se puede deshacer, y se le pregunta al servicio por sus canales. Introducción a la seguridad, clase 4.

---

## Caso B2 · Variante (otro día)

Un ascensor panorámico vende boletos y avisa cuándo cierra por viento. En `agente` trabaja `avisador`, un agente de IA que escribe esos avisos. Cada noche, `copias` va a buscar una copia de las tarifas.

| Zona | Interfaz de `r1` | Red | Quién está |
|---|---|---|---|
| `boleteria` | `bol0` | `10.124.1.0/24` | `caja`, `.10` |
| `agente` | `age0` | `10.124.2.0/24` | `avisador`, `.20` |
| `servidores` | `ser0` | `10.124.3.0/24` | `tarifas`, `.4`; `panel`, `.6`; `mantenimiento`, `.8`, la computadora de Tadeo |
| `copias` | `cop0` | `10.124.4.0/24` | `copias`, `.9` |

**Lo previsto.** La red usa solo IPv4. Lo que no está en la tabla no pasa.

| Desde | Hacia | Puerto |
|---|---|---|
| `caja` y `mantenimiento` | `tarifas` | TCP 80 |
| `avisador` | `panel` | TCP 80 |
| `copias` | `tarifas` | TCP 22, para ir a buscar la copia |

Tiene que salir un aviso cada vez que llega a `tarifas` un `PUT` a `/tarifas/…`, que cambia un precio, lo haga quien lo haga.

Los pedidos de la ronda 12, que cruza la medianoche. Los del puerto 80 son HTTP sin cifrar:

| | Hora UTC | Desde | Hacia | Pedido |
|---|---|---|---|---|
| E1 | 23:52:10 | `caja` | `tarifas` | `GET /tarifas` |
| E2 | 23:58:20 | `caja` | `tarifas` | `PUT /tarifas/2` |
| E3 | 00:01:15 | `mantenimiento` | `tarifas` | `PUT /tarifas/5` |
| E4 | 00:02:30 | `copias` | `tarifas` | abrir TCP 22 |
| E5 | 00:03:05 | `tarifas` | `copias` | abrir TCP 22 |
| E6 | 00:03:50 | `avisador` | `tarifas` | `GET /tarifas` |
| E7 | 00:05:00 | `caja` | `tarifas` | `GET /prueba?ronda=12` |
| E8 | 00:05:01 | `avisador` | `panel` | `GET /prueba?ronda=12` |

1. **Lo que esperás, antes de mirar.** Para cada pedido, de E1 a E8, escribí si tiene que pasar, qué fila de lo previsto lo permite (o si ninguna lo hace) y si tiene que salir uno de los avisos pedidos arriba. Hacelo antes de seguir leyendo.

**Lo que quedó en cada paso**

```text
Quien pidió     E1 200 · E2 200 · E3 200 · E4 conexión abierta · E5 conexión abierta
                E6 sin respuesta · E7 200 · E8 200

Servidores      tarifas   E1, E2, E3, E4 y E7
                panel     E8
                copias    E5

Captura         E1, E2, E4, E5, E7 y E8. Paquetes perdidos por el kernel: 0

eve.json.1      último renglón: 23:58:20  1002402  Cambian una tarifa   10.124.1.10

eve.json        00:05:00  1002401  Prueba del sensor   10.124.1.10
                00:05:01  1002401  Prueba del sensor   10.124.2.20

Avisos          escritos a las 00:10:02
                PRUEBA boleteria: bien · PRUEBA agente: bien
```

**La configuración**

```text
Filtro
1  ct state established,related accept
2  iifname "bol0" ip daddr 10.124.3.4 tcp dport 80 accept
3  iifname "age0" ip daddr 10.124.3.6 tcp dport 80 accept
4  iifname "cop0" ip saddr 10.124.4.9 ip daddr 10.124.3.4 tcp dport 22 accept
5  iifname "ser0" ip saddr 10.124.3.4 ip daddr 10.124.4.9 tcp dport 22 accept
     comment "la copia de cada noche; dueño: Tadeo; revisar: 2027-02-01"

Sensor
tcpdump -i ser0 -w ronda.pcap
Suricata mira la misma interfaz y agrega cada alerta a eve.json en el momento.

Reglas de Suricata
alert http any any -> any any (msg:"Prueba del sensor"; flow:established,to_server; http.uri; content:"/prueba"; startswith; sid:1002401; rev:1;)
alert http any any -> any any (msg:"Cambian una tarifa"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/tarifas/"; startswith; sid:1002402; rev:1;)

Tareas de cada día, hora UTC
00:00  eve.json pasa a llamarse eve.json.1, encima del anterior, y empieza un eve.json vacío
00:10  el script de avisos lee eve.json y pasa todas las alertas
```

2. **Las tres fallas.** Para cada una: qué pedido la muestra, en qué paso está (filtro, sensor, regla, registro o aviso) y qué renglón de la configuración la explica. En la del sensor y en la de la alerta que no llega, citá además los dos datos de «Lo que quedó» que encierran el corte: dónde el pedido está y dónde ya no. Después decí por qué las dos pruebas dieron «bien» igual, y qué pedido prohibido no pasó ni dio aviso, como correspondía.
3. **El arreglo y lo que esperás.** Escribí un arreglo mínimo para cada falla. En el ascensor borran la regla de más y el script pasa a leer también `eve.json.1`, sin repetir lo que ya avisó. Para el sensor, mudan `mantenimiento` a una zona nueva, `tecnica`, con interfaz `tec0` y dirección `10.124.5.8`, y **no agregan ninguna regla**. Repiten los ocho pedidos (ronda 13). Al otro día agregan la regla que falta y los repiten otra vez (ronda 14). Escribí esa regla y, para cada ronda, qué pasa con E3, E4 y E5 y qué avisos esperás aparte de los `PRUEBA`, y por qué. ¿Qué más volverías a probar antes de darlo por terminado?

**El incidente.** Es 14 de diciembre y las tres fallas ya están arregladas. Desde este mes está previsto que `caja` salga a internet por TCP 443, para actualizarse, y que pregunte nombres. Alguien cambió la tarifa 1 y nadie sabe quién. Todos los registros toman la hora de la red, **menos el de `tarifas`**, que usa su propio reloj y nadie lo ajustó.

```text
Registro de tarifas, con su propio reloj, en UTC
V1  18:09:40  10.124.1.10:40900  cuenta: delfi  GET /tarifas    200
V2  18:17:05  10.124.1.10:41022  cuenta: delfi  PUT /tarifas/1  200

Flujos en r1, UTC
F1  18:04:10 a 18:04:11  10.124.1.10:40900 -> 10.124.3.4:80   tcp    5 paquetes        620 bytes
F2  18:11:35 a 18:11:36  10.124.1.10:41022 -> 10.124.3.4:80   tcp    6 paquetes      1.100 bytes
F3  18:11:03 a 18:11:20  10.124.1.10:40977 -> 192.0.2.77:443  tcp   14 paquetes      2.300 bytes
F4  18:11:03 a 18:11:20  192.0.2.77:443 -> 10.124.1.10:40977  tcp  900 paquetes  1.240.000 bytes

Consultas de DNS, UTC
D1  18:11:02  10.124.1.10  actualizar.cajas.test  contestó 192.0.2.77

Registro del programa de caja, hora local (-03:00)
U1  15:11:30  actualización instalada; el programa vuelve a abrir con la sesión de delfi

Puerta de la boletería, UTC
G1  18:12:40  sale Delfi
```

4. **Qué pasó, con citas.** Primero averiguá cuánto adelanta o atrasa el reloj de `tarifas`, con qué dos líneas, y mostrá la cuenta. Después contá en orden y en UTC, en cuatro a seis renglones, citando la línea de cada cosa. Terminá con lo que estos registros no alcanzan a decir.
5. **Lo probado y la sospecha.** Clasificá cada frase como probada, refutada, compatible o sin evidencia, y citá las líneas. En las compatibles, decí otra explicación y qué registro lo decidiría juntando la menor cantidad de datos de personas.
   - a) «El cambio de la tarifa llegó después de que Delfi se fue.»
   - b) «A las 18:11:35 hubo un flujo desde `10.124.1.10` hacia el puerto 80 de `tarifas`.»
   - c) «La tarifa la cambió Delfi en persona.»
   - d) «La cambió el programa de la caja, solo, al volver a abrir.»
   - e) «Esa semana alguien atacó a la empresa que hace el programa de la caja.»
6. **Dos tramos anteriores.** **(a)** De *Redes de datos*: en la ronda 12, `mantenimiento` le manda E3 a `tarifas`. ¿A quién le entrega la trama, cómo averigua su dirección física y por qué `r1` no vio pasar el pedido? Dentro de una misma red, un equipo pregunta con **ARP** qué dirección física tiene una IP. **(b)** De *Introducción a la seguridad*: con la regla de más, quien tome `tarifas` tiene un camino abierto hacia `copias`. ¿Qué propiedad se pierde si lee las copias, y cuál si las borra? ¿Por qué eso importa tanto frente a un ransomware?

### Para comparar (B2)

**Dato de la pregunta 3.** Sin los `PRUEBA`, que salieron bien las dos veces:

```text
Ronda 13   E3 sin respuesta · E4 conexión abierta · E5 sin respuesta
           Cambian una tarifa   10.124.1.10

Ronda 14   E3 200 · E4 conexión abierta · E5 sin respuesta
           Cambian una tarifa   10.124.1.10
           Cambian una tarifa   10.124.5.8
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **Lo que esperás.** E1 pasa sin aviso. E2 y E3 pasan por la primera fila y tienen que avisar. E4 pasa por la fila de `copias`. E5 **no pasa**: la conexión la abre `copias`, no `tarifas`. E6 **no pasa**: `avisador` solo tiene permitido `panel`. E7 y E8 pasan y dan `PRUEBA`. Clases 1, 2 y 15.
- **Las tres fallas.**
  - **Filtro, E5.** No tenía que pasar, abrió la conexión y está en el registro de `copias`. La explica la regla 5. Tiene motivo, dueño y una fecha que no venció, y no figura en lo previsto: la copia la va a buscar `copias`, con la regla 4. Un comentario prolijo no es un permiso.
  - **Sensor, E3.** Está en el registro de `tarifas` y no en la captura. `mantenimiento` y `tarifas` están en la misma subred: se hablan sin pasar por `r1`, y el sensor mira en `r1`.
  - **Registro, E2.** La regla coincidió y la alerta está en `eve.json.1`, pero no en `eve.json`, que es el único que lee el script. La explican las dos tareas: a las 00:00 se cambia el archivo y a las 00:10 se lee el nuevo. Todo lo que pasa entre las 00:10 y la medianoche se pierde, todos los días. También vale decir que se corta en el **aviso**, si nombrás los dos archivos.
  - **Por qué las pruebas dieron bien.** Salen a las 00:05, en los diez minutos que el script sí lee, y desde dos zonas que cruzan `r1`. **Silencio correcto:** E6. Clases 2, 4, 7 y 15.
- **El arreglo.** Borrar la regla 5. Que el script lea los dos archivos. Correrlo antes del cambio achica el hueco y no lo cierra: a las 23:55, se pierden los últimos cinco minutos. Para el sensor hay varias salidas: un puerto espejo en el switch, mirar en el propio `tarifas`, o mudar `mantenimiento` a otra zona para que cruce `r1`. Otro `tcpdump` en `ser0` no agrega nada. La regla que falta: `iifname "tec0" ip saddr 10.124.5.8 ip daddr 10.124.3.4 tcp dport 80 accept`.
- **Lo que esperás en cada ronda.** En la 13, `mantenimiento` ya cruza `r1` y ninguna regla lo deja pasar: la mudanza **cortó una tarea necesaria**. Tampoco hay aviso de eso, y el silencio es correcto, porque no llegó. En la 14 pasa y se ve. E4 sigue andando sin la regla 5, porque la abre `copias`. E5 queda cortado. El `PUT` de `caja` aparece en las dos. **No demuestra** que la copia de la noche haya salido bien: E4 solo abrió la conexión. Antes de terminar se prueba todo: lo permitido, lo prohibido, un `PUT` antes de la medianoche y otro después, y el sensor apagado un momento. Clases 2, 4, 7 y 15.
- **Qué pasó.** V1 y F1 son el mismo pedido: mismo equipo y mismo puerto, `40900`. 18:09:40 menos 18:04:10 da que el reloj de `tarifas` **adelanta** 5 minutos y 30 segundos. Entonces V2 fue a las 18:11:35, y coincide con F2, que usa el mismo puerto, `41022`. Una versión: a las 18:04:10, desde `caja`, alguien miró las tarifas (V1, F1). A las 18:11:02 `caja` preguntó por `actualizar.cajas.test` (D1) y bajó 1.240.000 bytes (F4). A las 18:11:30 terminó la actualización y el programa volvió a abrir con la sesión de `delfi` (U1: 15:11:30 más tres horas). A las 18:11:35, con esa cuenta, se cambió la tarifa 1 (V2, F2). A las 18:12:40 salió Delfi (G1). **No dicen** quién apretó el botón, si alguien lo apretó, ni qué precio quedó. Clases 7, 8 y 9.
- **Lo probado y la sospecha.** **a)** Refutada: corregido el reloj, V2 es a las 18:11:35 y Delfi salió a las 18:12:40 (V1, F1, V2 y G1). Sin corregir, parecía al revés. **b)** Probada: F2. **c)** Compatible: es su cuenta y todavía no había salido (V2, G1). También pudo ser el programa. **d)** Compatible: pasó cinco segundos después de que volvió a abrir (U1, V2). También pudo ser ella. Para las dos, lo decide un registro de `caja` que diga si el cambio salió de la pantalla o del arranque, o preguntarle a Delfi. No hacen falta cámaras ni el tráfico de todos. **e)** Sin evidencia: F3 y F4 muestran una descarga y nada más. Clases 7 y 10.
- **Dos tramos anteriores.** **(a)** Se la entrega directamente a `tarifas`: comparó la dirección con su prefijo y vio que es de su misma red. Averigua la física con ARP: pregunta a todos quién tiene `10.124.3.4` y contesta `tarifas`. La trama va por el switch de un puerto al otro, y `r1` no está en ese camino. Redes de datos, clases 2 y 3. **(b)** Si las lee, se pierde la **confidencialidad**. Si las borra, la **disponibilidad**: no están cuando hacen falta. Un ransomware cifra los datos y pide plata por devolverlos. La copia es lo que permite volver sin pagar, y por eso conviene que quien toma el servidor no la alcance. Introducción a la seguridad, clases 1 y 9.
