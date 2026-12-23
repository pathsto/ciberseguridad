# Solución: el inventario del criadero

**Caso ficticio.** Tus palabras y el orden de tus renglones pueden ser otros.

## 1. Qué muestra cada opción

| Opción | El manual | Qué pide |
| --- | --- | --- |
| `-l` | *Display only listening sockets (these are omitted by default)* | Solo los que esperan |
| `-t` | *Display TCP sockets* | Los de TCP |
| `-u` | *Display UDP sockets* | Los de UDP |
| `-n` | *Do not try to resolve service names* | El puerto en número |
| `-p` | *Show processes using sockets* | El programa de cada uno |

- **Sin `-l`** aparecen las conexiones abiertas y faltan los que esperan. Un servicio al que nadie le habla en ese momento no se vería: justo el que se busca.
- **Sin `-n`**, `ss` cambia el número por el nombre que esa máquina tiene anotado para el puerto: `ssh` por 22, `http-alt` por 8080. Es el nombre de la costumbre, no el del programa que está ahí.
- **Sin `sudo`** se ve tu `python3` y queda vacío el lugar de `sshd`, que es de otro usuario. El puerto 22 aparece igual. Si predijiste que no iba a aparecer el renglón entero, esa es la diferencia que importa: falta el programa, no el servicio.
- Con `--bind 127.0.0.1`, tu 8080 es local. En el listado A dice `0.0.0.0`: se alcanzaría desde otro equipo.

## 2. Quién está en la red

La predicción: en los préstamos aparecen los que piden dirección. Los que la tienen a mano, no. Con el plano solo no se sabe cuáles son; es razonable esperar que los servidores y el router no estén.

| MAC, el final | Plano | Préstamos | Vecinos |
| --- | --- | --- | --- |
| `:01` router | .1 | — | — |
| `:10` sondas | .10 | — | .10 |
| `:20` archivos | .20 | — | .20 |
| `:30` balanza | .30 | — | .30 |
| `:41` sensor-1 | .41 | .41 | .41 |
| `:42` sensor-2 | **.42** | **.46** | **.46** |
| `:9c` | **—** | **.57** | **.57** |

- **No figura en el plano:** la `:9c`, en 192.168.60.57. La muestran `dhcp.leases` y `vecinos.txt`.
- **Tiene un dato viejo:** `sensor-2`. Su MAC está en el plano y ahora tiene la .46. La .42 dice `FAILED` porque ya no la usa nadie.
- El router no figura en `vecinos.txt` porque es quien mira: la tabla es suya. No falta.

Del equipo de la .57:

| Está probado | No se sabe |
| --- | --- |
| Un equipo con esa MAC pidió una dirección y el router le prestó la .57 | Qué es, de quién y quién lo conectó |
| Hacía muy poco el router había confirmado que estaba ahí | Qué servicios tiene |
| En los préstamos figura como `sonda-nueva` | Si es una sonda |

El nombre va partido: que figura así está probado; que sea una sonda, no. Sirve para saber a quién preguntarle primero: Hugo cuida las sondas.

## 3. El inventario

```text
router   | udp/53   | red   | T7    | Irma
router   | tcp/53   | red   | T7    | Irma
router   | udp/67   | red   | T7    | Irma
router   | tcp/22   | red   | T6    | Irma
sondas   | tcp/22   | red   | T6    | Hugo
sondas   | tcp/1883 | red   | T2    | Hugo
sondas   | tcp/8080 | red   | T3    | Hugo
sondas   | tcp/5432 | local | T4    | Hugo
archivos | tcp/22   | red   | T6    | Irma
archivos | tcp/445  | red   | T1    | Irma
archivos | tcp/21   | red   | nadie | Irma
archivos | tcp/631  | local | nadie | Irma
balanza  | tcp/22   | red   | T6    | Celia
balanza  | tcp/5000 | red   | T5    | Celia
```

Los hallazgos:

```text
equipo sin plano | 192.168.60.57 | dhcp.leases | vecinos.txt
servicio sin uso | archivos | tcp/21 | ss/archivos.txt | intentos.txt
cambió de dirección | sensor-2 | 192.168.60.46
```

Donde es fácil equivocarse:

- **`archivos` tcp/21** dice `*`: acepta por IPv4 y por IPv6. Es `red`.
- **`archivos` tcp/445** y **`balanza` tcp/5000** nombran una dirección de la red. No es «todas», y se alcanzan igual.
- **`balanza` tcp/5000** se usa una vez por mes. Es poco, y es una tarea.

**Los intentos.** Los rechazos del 5432 y el 631 coinciden con `ss`: esperan solo en la propia máquina. El que parece contradecirse es **`sondas` tcp/1883**: escucha en `0.0.0.0` y desde la oficina no contestó. Dos explicaciones:

1. El router descarta lo que va de la oficina a ese puerto.
2. Lo descarta un filtro en el propio `sondas`.

Primero, el mismo puerto desde `balanza`, que está en la subred de `sondas`: ese pedido no pasa por el router. Si no contesta, el router no explica ese segundo silencio, y queda como sospechoso un filtro en `sondas`. Si contesta, que es lo esperable porque los sensores ya le mandan lecturas, todavía quedan las dos explicaciones: un filtro en `sondas` puede aceptar al galpón y descartar a la oficina. Para separarlas, se repite el intento desde la oficina mientras en `sondas` se mira, con `tcpdump`, si el pedido llega. Si no llega, se cortó antes, en el camino. Si llega y `sondas` no contesta, el corte está en `sondas`. Si propusiste solo `balanza`, es un buen primer paso: fijate qué te deja sin contestar. Igual es `red`: los sensores llegan, y otro equipo del galpón puede probar. Que el programa se haya cerrado entre las 09:09 y las 09:30 no lo explica: si nadie escucha, lo esperable es un rechazo y no un silencio.

**Lo que no se probó.** Los dos servicios UDP del router, porque los intentos eran de TCP. Y tres equipos: los dos sensores y el de la .57. Las direcciones salieron del plano, y el de la .57 no podía aparecer: quien probó no sabía que existía.

**El otro servicio sin uso** es `archivos` tcp/631. Solo lo alcanza un programa del propio equipo, así que no está expuesto. También conviene apagarlo; va después.

**Los sensores.** Falta saber qué servicios tienen y si se actualizan. Se le pregunta a Hugo y se mira el manual del aparato. Hasta entonces, en el inventario van con «servicios: sin averiguar», no con «ninguno».

## 4. Una red nueva

Cada red es distinta y `check.sh` compara con sus archivos. En todas:

- el servicio que sobra puede tener un nombre moderno, y el que se usa una vez por mes, uno viejo: decide `tareas.txt`;
- hay un servicio en uso que desde la oficina no contesta: es `red` igual, por la dirección en la que escucha;
- dos direcciones no están en el plano: una es de un termómetro anotado, y se ve por la MAC.

## 5. Qué hacer con cada cosa

**1. El FTP de `archivos`** (`vsftpd`, tcp/21).

1. Le pregunto a Irma: «¿Para qué está el FTP de `archivos`? ¿Alguien lo necesita, aunque sea una vez por año?».
2. Si no hace falta, anoto el estado de hoy, la fecha y cómo volver atrás.
3. `sudo systemctl disable --now vsftpd`
4. En `archivos`, `sudo ss -ltunp`: no tiene que aparecer el 21. Desde la oficina, ahora espero un rechazo.
5. Para volver: `sudo systemctl enable --now vsftpd`. Si en un tiempo nadie reclama, se desinstala.

Si tu plan empieza por el comando, le falta lo más importante: la lista puede estar incompleta. Si comprueba solo desde la oficina, un silencio no distingue «apagado» de «filtrado».

**2. El equipo de la .57.** Hoy le pregunto a Hugo si conectó una sonda y le pido que me la muestre: que la MAC del aparato sea la `:9c`. Si nadie lo reconoce, busco su boca en el switch y lo desconecto mientras se averigua. Que se llame `sonda-nueva` no cambia el paso.

**3. El club de radioaficionados.** De las tres afirmaciones no se sostiene ninguna.

- **«El 3000 no preocupa».** `grafana` escucha en `*`. El silencio se vio desde la oficina: `antena` y cualquier otro equipo de esa subred no pasan por el router para llegar. Y ninguna tarea lo usa.
- **«Lo urgente es apagar rsync».** Tiene una tarea: la copia de `antena`. Una vez por mes también es usarlo. Apagarlo la corta, y quizás nadie lo note hasta que haga falta una copia. Lo cierto es que se alcanza desde la oficina y solo lo necesita `antena`: es candidato a una regla.
- **«Los equipos son los del plano».** DHCP no muestra a quien se puso la dirección a mano. En los vecinos hay una MAC que no está en el plano, la `:e1`, en la .66. Acá la muestra una sola fuente, y alcanza para saber que estuvo ahí hace muy poco.

Qué haría, en orden:

1. Averiguar qué es la .66, y preguntarle a Noe por `grafana`. Las dos cosas hoy: hay un equipo desconocido en la misma subred que un servicio que quizá sobra.
2. Si `grafana` no hace falta, apagarlo y mirar `ss` en `bitacora`.
3. Dejar rsync y pensar una regla para que lo alcance solo `antena`.
4. Dejar SSH, que se usa, y redis, que es local y se usa.

Se puede poner primero `grafana` y después la .66, si se explica. Lo que no puede quedar primero es apagar rsync.

**Qué me haría cambiar de idea:** que Noe use `grafana` y se haya olvidado de decirlo; que la copia de `antena` ya se haga por otro lado; o que la `:e1` sea la placa nueva de un equipo anotado.
