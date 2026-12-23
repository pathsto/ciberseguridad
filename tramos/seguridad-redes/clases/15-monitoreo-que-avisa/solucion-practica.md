# Solución: tu sensor, y una red con tres fallas

Tus palabras pueden ser otras. Compará qué evidencia usaste en cada paso.

## 1. Qué cuenta el kernel

- **`kernel_drops`** son los paquetes que el kernel descartó en lugar de entregárselos al programa: *«discarded instead of being sent to userspace»*.
- **No es toda la historia** porque la placa de red también puede haber descartado: *«the NIC may also have dropped packets»*. *NIC* es la placa.
- **Menos del 1 %** de `kernel_packets`. Con una pérdida alta puede haber menos eventos y menos alertas.
- **`tcp.reassembly_gap`** también sube con sumas de control equivocadas y si a Suricata se le termina la memoria para esas conexiones. La primera es la de la parte 3.
- **La cuenta:** 1.300 de 52.000 es 2,5 %, más de lo recomendado. Si contaste sobre el total, 53.300, da 2,4 %. Del pedido se escribe «no está en los registros, y el sensor perdió 1.300 paquetes». Eso no prueba que no existió.

## 2. Tu sensor

Suricata guarda **tres** alertas: dos pruebas y `/sueldos`. El script escribe el encabezado, una `ALERTA` y dos `PRUEBA … bien`. Las pruebas no salen como alerta: el script las usa para decir que esa zona está bien.

La prueba de `agente` por los cinco pasos:

| Paso | Dónde se ve |
| --- | --- |
| Filtro | `curl` mostró la respuesta, y `servidor.txt` tiene el pedido de `10.15.3.10` |
| Sensor | `r1.pcap`, segundo renglón de `leer.py captura` |
| Regla y registro | `eve.json`, alerta 1001500 desde `10.15.3.10` |
| Aviso | `avisos.txt`, `PRUEBA  agente: bien` |

Regla y registro se ven juntos cuando anda todo. Para separarlos hay que repetir Suricata a mano.

En `avisar.py`, la marca se arma en `marca = PRUEBA + ronda`. Si una alerta tiene un número que no está en la configuración, **no la pasa y no dice nada**. Acordate de eso en la parte 4.

## 3. Cuatro maneras de dejar de mirar

| Ronda | Qué pasó | Qué escribió el script |
| --- | --- | --- |
| 2, apagado | No hay captura | `FALLA` de las dos zonas: no está en la captura |
| 2, archivos de la 1 | Lee lo de antes | Lo mismo, y además repite la `ALERTA` de `/sueldos` |
| 3, `taller0` | No ve `agente` | `taller: bien` y `FALLA` de `agente` |
| 1, sin `-k none` | Suricata descarta los paquetes | `FALLA` de las dos: está en la captura, pero no hay alerta |

- **Con los archivos de antes**, un script que solo busca «una alerta de prueba» habría dicho que está todo bien. El renglón que engaña es la `ALERTA`: es la de la ronda 1, y se nota únicamente por la hora.
- **Con el sensor en `taller0`**, te salvó la prueba de `agente`. Con una sola prueba, desde `taller`, habrías visto `bien`, y el pedido a `/sueldos` de esa ronda habría pasado en silencio.
- **Sin `-k none`**, el corte está en la regla: el pedido está en la captura, y Suricata no llegó a compararlo. La regla no tiene nada malo. Suricata lo dice en su renglón `W: pcap`: las sumas no coinciden, y sugiere `-k none`. Usalo con capturas tomadas en equipos virtuales como estos, no como costumbre: con tráfico que llegó por un cable, haría que Suricata analice paquetes que el destino descartó.
- **Si nadie corre el script**, `avisos.txt` queda igual que antes. Una respuesta posible: «yo, todos los días a las 9, miro que la última pasada sea de hoy». Vale otra, si dice quién, qué mira y cuándo.

## 4. El taller de hojalata

Lo esperado y lo que pasó:

| | ¿Tiene que pasar? | ¿Tiene que avisar? | Qué pasó | Paso |
| --- | --- | --- | --- | --- |
| E1 | Sí, C1 | Prueba | Todo | bien |
| E2 | Sí, C2 | Prueba | Todo | bien |
| E3 | Sí, C2 | Sí, 1001603 | Llegó a los avisos | bien |
| E4 | Sí, C1 | Sí, 1001612 | Está en `eve.jsonl` y no en los avisos | **aviso** |
| E5 | Sí, C4 | Sí, 1001601 | El servidor lo tiene y la captura no | **sensor** |
| E6 | **No** | No | Contestó 200 | **filtro** |
| E7 | No | No | Sin respuesta | bien |
| E8 | Sí, C1 | No | Contestó, sin aviso | bien |
| E9 | Sí, C3 | No | Contestó, sin aviso | bien |

- **E5:** el filtro lo deja pasar porque `asistente` puede llegar a `catalogo`. Lo que no debería es pedir esa página, y de eso tenía que avisar la regla.
- **E6 tampoco está en la captura.** Pero lo primero que salió distinto de lo esperado es que pasó.
- **E7 y E8** son silencios correctos. En E7, el sensor de `taller0` vio el intento, que quedó sin respuesta.
- **Los contadores** están en 0. El kernel no perdió nada: a esos sensores nunca les llegó lo de `agente`.

**Las tres causas:**

1. **Filtro.** La última regla: `iifname "agente0" ip saddr 10.16.3.0/24 ip daddr 10.16.4.0/24 tcp dport { 80, 8080 } accept`. Abre toda la zona `agente` a los tres servidores. El comentario dice que era para la instalación, a revisar el 30 de octubre.
2. **Sensor.** En `sensor.txt` hay un `tcpdump` en `taller0` y otro en `ofi0`. Nadie sumó uno en `agente0`.
3. **Aviso.** `avisar.txt` pide la alerta **1001621** y la regla es la **1001612**: dos cifras cambiadas de lugar.

**Por qué la prueba salió bien igual:** solo se pide desde `taller` y `oficina`, que tienen sensor, y usa el número 1001600, que está bien escrito. Un permiso de más tampoco la molesta. Ninguna de las tres fallas está en el camino de esas pruebas.

**Un arreglo que cumple:**

- borrar la última regla del filtro; la de C4 ya deja pasar lo necesario;
- agregar `tcpdump -i agente0 -U -w captura/agente.pcap`;
- cambiar 1001621 por 1001612 y agregar `zona agente 10.16.3.31`.

Con eso, `bash check.sh arreglo` da:

```text
Accesos (calculados):
  370 como en permisos.txt, 0 necesarias cortadas, 0 de más
Un evento por alerta (calculado):
  PUT /precios/30 desde 10.16.2.21: llega a los avisos
  DELETE /planos/9 desde 10.16.1.11: llega a los avisos
  GET /clientes?letra=b desde 10.16.3.31: llega a los avisos
Si se apagan los sensores (calculado):
  sin el de taller0: FALLA de taller
  sin el de ofi0: FALLA de oficina
  sin el de agente0: FALLA de agente
arreglo: bien.
```

- **También vale** achicar la regla de más hasta que diga lo mismo que C4, o poner un solo sensor en `serv0`.
- **Punto 7.** Aparece `Borran un plano`: la alerta siempre estuvo en `eve.jsonl`. El pedido a `/clientes` no: nadie lo capturó, y corregir la lista no cambia el pasado. Por eso sale `FALLA   agente`. Desde la ronda siguiente, con el sensor nuevo, se vería.
- **Punto 8.** En `agente0` se ven también los intentos que el filtro corta, como `asistente` a `cobros`. En `serv0` no, porque no llegan. A cambio, un solo sensor en `serv0` ve lo que las tres zonas les piden a los servidores, y es más fácil de mantener. No ve lo que va de una zona a otra.

## 5. Seis casos nuevos

La ronda 5, la de las salidas D:

| | Paso | Con qué se ve |
| --- | --- | --- |
| a | **filtro** | Se esperaba que lo cortara, y contestó 200 |
| b | **filtro** | Se esperaba que contestara, y lo descartó. La captura muestra el intento, porque el sensor está antes del filtro |
| c | **regla** | Está en la captura, y repetir Suricata a mano no da alerta |
| d | **bien** | Pasó y avisó, como se esperaba |
| e | **sensor** | El servidor lo tiene y la captura no |
| f | **aviso** | `eve.json` tiene la alerta y `avisos.txt` no |

El método es el mismo en todas: leer «se espera», comparar con el cliente y seguir hacia abajo hasta el primer renglón que no corresponde. Los paquetes perdidos distraen en los dos sentidos: con 11 perdidos el pedido puede estar en la captura, y con 0 puede faltar, porque el sensor mira otra interfaz.

## 6. La fábrica de peines

| | Dictamen | Con qué |
| --- | --- | --- |
| 1 | **No se sostiene** | La última pasada es de las 11:06 y son las 14:30. Faltan las de las 12, las 13 y las 14. La `FALLA` la escribe el mismo script que no aparece |
| 2 | Se sostiene | El registro del servidor tiene el pedido de las 12:05:01, con un 200 |
| 3 | **No se sostiene** | La prueba sale de `corte`, con una sola regla y a las 11:05. No muestra que lo de `ventas` llegue al sensor, ni que cada regla avise, ni qué pasó a otras horas. Puede ser cierto, pero no por esa razón |
| 4 | Se sostiene | A las 13 se descartaron 4.190 paquetes: el pedido pudo estar entre esos |
| 5 | **No se sostiene** | Hay alertas de las 12, las 13 y las 14: el sensor captura y Suricata escribe |

- **Dónde se corta la prueba de las 12:** en el **aviso**. La encierran `ronda-12/eve.json`, que tiene la alerta de las 12:05:01, y `avisos.txt`, que no tiene la ronda 12.
- **Una sola cosa a mano:** correr el script con la captura y el `eve.json` de la ronda 12, y con otro archivo de avisos, para no sumar un renglón a la lista real. Si escribe `PRUEBA  corte: bien`, el script anda y falla quien lo arranca cada hora. Si da un error, el mensaje dice por qué.
- **La pérdida de las 13:** 4.190 de 52.400 es un 8 %, muy por encima del 1 %. No explica la falta de avisos, porque la prueba de las 13 está. Igual hay que atenderla: mirar qué pasó a esa hora, y si se repite, capturar menos o en un equipo con más capacidad.
- **Dos cambios:** que alguien, o un programa en otro equipo, revise que la última pasada tenga menos de dos horas; y una prueba también desde `ventas`. El primero se prueba salteando una pasada a propósito. El segundo, salteando la prueba de `ventas` en una ronda y esperando una `FALLA` de esa zona.
- **No se puede saber** por qué dejó de correr el script, qué había en los 4.190 paquetes ni si hubo alertas reales entre las 11:06 y las 14:30 que nadie leyó. Lo último se averigua ya: están en los `eve.json`.

Si tu primer impulso fue reiniciar el sensor, mirá el orden: habrías tocado un paso que andaba. Si marcaste la 4 como equivocada, fijate que no dice que el pedido existió.
