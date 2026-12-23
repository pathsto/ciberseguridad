# Una resolución de referencia

Las salidas son del laboratorio, con Python 3.14 en macOS. Tus frases pueden ser otras y tus funciones pueden estar escritas de otra manera. Lo que tiene que coincidir son las horas, los pares, los rastros y las tres palabras del alcance.

## 1. Lo que piden las dos guías

- **Qué queda mal.** Todo el registro de ese equipo: «If a host’s clock is inaccurate, the timestamps in its logs will also be inaccurate».
- **Uno o varios.** Con varios: «particularly when logs from multiple hosts are being analyzed».
- **R1.** La secuencia de los eventos, y qué equipos y recursos participaron en cada uno. La secuencia va en las partes 2 a 4; lo tocado, en la 5.
- **R3.** Las causas de fondo del incidente. Acá se ordena lo que pasó. Por qué el agente podía leer `/socios/` es otra pregunta.

**Lo que esto no demuestra:** que nuestros márgenes estén bien medidos. Eso depende de quien comparó los relojes.

## 2. Seis horas

| Evento | Marcada | Fila de relojes | Corregida | Margen |
| --- | --- | --- | --- | --- |
| `ingresos.log:3` | 14:07:20 | `puesto-1`, antes de las 15:10:00: 372 | 14:01:08 | ±8 |
| `agente.log:4` | 14:06:05 | `agentes`: 2 | 14:06:03 | ±1 |
| `lecturas.log:4` | 14:06:05 | `archivos`: 4 | 14:06:01 | ±3 |
| `base.log:3` | 14:12:04 | `catalogo`: −35 | 14:12:39 | ±4 |
| `flujos.log:5` | 14:07:10 | `router`: −170 | 14:10:00 | ±6 |
| `ingresos.log:5` | 15:22:05 | `puesto-1`, desde las 15:10:00: 0 | 15:22:05 | ±1 |

**La columna `llegó`.** Las cuatro primeras líneas de `ingresos` llegaron unos seis minutos **antes** de la hora que marcan. Nada llega antes de pasar: ese reloj adelantaba 362 segundos o más. Coincide con los 372 ±8 de la ficha. La quinta llegó cinco segundos después de su hora, porque el reloj ya estaba puesto en hora.

## 3. Las treinta y los pares

**Sin corregir:** antes de la lectura de `donacion-83.txt`, a las 14:06:05, solo había entrado `irene`, que además cerró 25 segundos antes. La conexión con `203.0.113.80`, de las 14:07:10, cae **durante** la lectura de `/socios/`.

Una forma de completar las funciones:

```python
def corregir(marcada, marca_de_mas):
    return marcada - timedelta(seconds=marca_de_mas)


def en_duda(a, b):
    distancia = abs((a["corregida"] - b["corregida"]).total_seconds())
    return a["equipo"] != b["equipo"] and distancia <= a["margen"] + b["margen"]
```

Acá alcanza con mirar el equipo: el único ajuste, el de `puesto-1`, separa eventos que están a más de una hora.

```text
$ python3 taller.py mostrar corregida
corregida  margen  marcada   id              equipo    actor               accion    objeto                      origen
13:40:18   ±8      13:46:30  ingresos.log:1  puesto-1  irene               ingreso   -                           10.4.1.21
13:41:21   ±3      13:41:25  lecturas.log:1  archivos  irene               leer      /paradas/0041               10.4.1.21
13:58:08   ±1      13:58:10  agente.log:1    agentes   asistente-catalogo  empezar   -                           -
13:58:22   ±4      13:57:47  base.log:1      catalogo  rocio               cambiar   fichas/529                  10.4.1.22
13:58:27   ±3      13:58:31  lecturas.log:2  archivos  asistente-catalogo  leer      /catalogo/0211              10.4.1.40
13:58:28   ±1      13:58:30  agente.log:2    agentes   asistente-catalogo  leer      /catalogo/                  -
13:58:36   ±6      13:55:46  flujos.log:1    router    -                   conexión  198.51.100.7:443            10.4.1.40
13:59:16   ±3      13:59:20  lecturas.log:3  archivos  irene               leer      /paradas/0042               10.4.1.21
13:59:28   ±8      14:05:40  ingresos.log:2  puesto-1  irene               salida    -                           10.4.1.21
14:01:08   ±8      14:07:20  ingresos.log:3  puesto-1  mostrador           ingreso   -                           10.4.1.21
14:01:10   ±1      14:01:12  agente.log:3    agentes   asistente-catalogo  cambiar   fichas/214                  -
14:01:11   ±4      14:00:36  base.log:2      catalogo  asistente-catalogo  cambiar   fichas/214                  10.4.1.40
14:02:00   ±6      13:59:10  flujos.log:2    router    -                   conexión  192.0.2.44:443              10.4.1.21
14:06:01   ±3      14:06:05  lecturas.log:4  archivos  asistente-catalogo  leer      /recibidos/donacion-83.txt  10.4.1.40
14:06:03   ±1      14:06:05  agente.log:4    agentes   asistente-catalogo  leer      /recibidos/donacion-83.txt  -
14:06:16   ±3      14:06:20  lecturas.log:5  archivos  asistente-catalogo  leer      /socios/0001                10.4.1.40
14:06:17   ±1      14:06:19  agente.log:5    agentes   asistente-catalogo  leer      /socios/                    -
14:09:05   ±3      14:09:09  lecturas.log:6  archivos  asistente-catalogo  leer      /socios/0340                10.4.1.40
14:09:12   ±6      14:06:22  flujos.log:3    router    -                   conexión  198.51.100.7:443            10.4.1.40
14:09:50   ±6      14:07:00  flujos.log:4    router    -                   conexión  192.0.2.44:443              10.4.1.21
14:09:56   ±8      14:16:08  ingresos.log:4  puesto-1  mostrador           salida    -                           10.4.1.21
14:10:00   ±6      14:07:10  flujos.log:5    router    -                   conexión  203.0.113.80:443            10.4.1.40
14:12:38   ±1      14:12:40  agente.log:6    agentes   asistente-catalogo  cambiar   fichas/216                  -
14:12:39   ±4      14:12:04  base.log:3      catalogo  asistente-catalogo  cambiar   fichas/216                  10.4.1.40
14:12:44   ±3      14:12:48  lecturas.log:7  archivos  rocio               leer      /cartas/0017                10.4.1.22
14:31:05   ±4      14:30:30  base.log:4      catalogo  rocio               cambiar   fichas/530                  10.4.1.22
14:31:12   ±4      14:30:37  base.log:5      catalogo  rocio               cambiar   fichas/531                  10.4.1.22
14:31:20   ±6      14:28:30  flujos.log:6    router    -                   conexión  192.0.2.44:443              10.4.1.22
15:22:05   ±1      15:22:05  ingresos.log:5  puesto-1  irene               ingreso   -                           10.4.1.21
15:24:06   ±3      15:24:10  lecturas.log:8  archivos  irene               leer      /paradas/0043               10.4.1.21
(30 filas)
```

Son **14 pares en duda**:

| Par | Distancia | Márgenes | Qué es |
| --- | --- | --- | --- |
| `base.log:1` y `lecturas.log:2` | 5 | 7 | Dos cosas distintas |
| `lecturas.log:2` y `agente.log:2` | 1 | 4 | Una lectura y su pedido |
| `lecturas.log:2` y `flujos.log:1` | 9 | 9 | Dos cosas distintas, justo en el borde |
| `ingresos.log:3` y `agente.log:3` | 2 | 9 | Dos cosas distintas |
| `ingresos.log:3` y `base.log:2` | 3 | 12 | Dos cosas distintas |
| `agente.log:3` y `base.log:2` | 1 | 5 | El mismo cambio, en dos fuentes |
| `lecturas.log:4` y `agente.log:4` | 2 | 4 | La misma lectura, en dos fuentes |
| `lecturas.log:5` y `agente.log:5` | 1 | 4 | Una lectura y su pedido |
| `lecturas.log:6` y `flujos.log:3` | 7 | 9 | Dos cosas distintas |
| `flujos.log:4` y `ingresos.log:4` | 6 | 14 | Dos cosas distintas |
| `ingresos.log:4` y `flujos.log:5` | 4 | 14 | Dos cosas distintas |
| `agente.log:6` y `base.log:3` | 1 | 5 | El mismo cambio, en dos fuentes |
| `base.log:3` y `lecturas.log:7` | 5 | 7 | Dos cosas distintas |
| `base.log:5` y `flujos.log:6` | 8 | 10 | Dos cosas distintas |

- **Los dos que no están.** `flujos.log:4` y `flujos.log:5` se llevan 10 segundos y sus márgenes suman 12. `base.log:4` y `base.log:5`, 7 y 8. Cada par es del mismo reloj: el orden se conserva.
- **Si te dieron 13,** seguramente usaste `<` en lugar de `<=` y perdiste el par de 9 y 9. **Si te dieron 16,** no miraste el reloj.

**Lo que cambió.** Con las horas corregidas, antes de la lectura habían entrado **las dos** cuentas: `irene` cerró a las 13:59:28 y `mostrador` entró a las 14:01:08. Sin corregir, el orden señalaba solo a `irene`. Y la conexión con `203.0.113.80` empezó **después** de la última lectura: 55 segundos, con márgenes que suman 9.

**La lectura y el pedido.** Los relojes no dan el orden de `lecturas.log:5` y `agente.log:5`; en la lista, la lectura hasta sale primero por un segundo. La lógica sí lo da: para entregar el archivo, el servidor tuvo que recibir el pedido. El par queda en duda en `pares.csv`, y el orden se escribe en «se deduce».

**Un mismo acto en dos fuentes.** Son tres: el cambio de la ficha 214, la lectura de `donacion-83.txt` y el cambio de la 216. Su orden no importa: es una sola cosa vista desde dos lugares, y van juntos en un bloque. En los otros dos pares con el agente, una línea es el pedido de una carpeta y la otra, la lectura de un archivo: están cerca y no son el mismo acto.

**Lo que esto no demuestra:** por qué pasó cada cosa. Que `mostrador` haya entrado antes de la lectura no dice que copiara el archivo.

## 4. Ocho renglones

```text
cita: ingresos.log:3
hora: 14:01:08 ±8
hecho: La cuenta mostrador entró a puesto-1.
se deduce: Quien la usó pudo copiar archivos a /recibidos/ desde ahí antes de la lectura del agente.
hueco: La cuenta es compartida: no dice qué persona fue. Las copias de ese día no llegaron.
después de: ingresos.log:2

cita: agente.log:4 lecturas.log:4
hora: 14:06:03 ±1
hecho: La cuenta asistente-catalogo leyó /recibidos/donacion-83.txt, que trae escrita la orden de leer /socios/.
se deduce: El archivo ya estaba en la carpeta. Se vació el 18 a la noche, así que llegó entre esa noche y esta hora.
hueco: No dice quién lo puso ahí, ni cuándo, ni por cuál de los dos caminos.
después de: ingresos.log:3 agente.log:3

cita: agente.log:5
hora: 14:06:17 ±1
hecho: El programa del agente pidió leer /socios/, 340 archivos, con el permiso P-56.
se deduce: La orden del texto pudo ser el motivo: pide justo esa carpeta, 14 segundos antes. P-56 era para el catálogo.
hueco: El registro no anota por qué el agente da cada paso.
después de: agente.log:4 lecturas.log:4

cita: lecturas.log:5
hora: 14:06:16 ±3
hecho: La cuenta asistente-catalogo leyó /socios/0001 desde 10.4.1.40.
se deduce: Fue después del pedido, aunque los relojes no lo muestran: el servidor entrega lo que le piden.
hueco: No dice qué se hizo con el contenido.
después de: agente.log:4

cita: lecturas.log:6
hora: 14:09:05 ±3
hecho: La misma cuenta leyó /socios/0340, desde la misma dirección.
se deduce: Con esta se completaron los 340 archivos pedidos.
hueco: No dice qué se hizo con el contenido.
después de: lecturas.log:5 agente.log:5

cita: ingresos.log:4
hora: 14:09:56 ±8
hecho: La cuenta mostrador salió de puesto-1.
se deduce: La sesión estuvo abierta durante toda la lectura de /socios/.
hueco: No dice quién la usaba. No se sabe si salió antes o después de que empezara la conexión con 203.0.113.80.
después de: ingresos.log:3 lecturas.log:6

cita: flujos.log:5
hora: 14:10:00 ±6
hecho: Desde 10.4.1.40 empezó una conexión con 203.0.113.80, y salieron 1840512 bytes.
se deduce: Pudo llevar datos de /socios/: empezó después de la última lectura, y es una dirección que nadie conoce.
hueco: No dice qué viajó ni qué programa la abrió.
después de: lecturas.log:6 agente.log:5

cita: agente.log:6 base.log:3
hora: 14:12:38 ±1
hecho: La cuenta asistente-catalogo cambió la ficha 216. Lo anotaron el programa y la base.
se deduce: Puede ser parte de su tarea del catálogo, o un cambio hecho con algo de lo que leyó.
hueco: La base no guarda qué decía la ficha antes ni después.
después de: lecturas.log:6 flujos.log:5
```

- **La orden escrita** va en «hecho» como contenido: el registro muestra que el texto la traía. Es un dato y no se obedece. Que el agente la haya seguido es una deducción.
- **`mostrador` y la conexión.** Es la tentación más grande de la lista: «cerró la sesión y salieron los datos». Los relojes no dan ese orden, y aunque lo dieran, una cosa después de la otra no es una causa.
- **Los hechos hablan de cuentas y direcciones,** no de personas. `flujos.log:5` ni siquiera trae una cuenta.

**Lo que esto no demuestra:** que hayan salido datos de socios.

## 5. Hasta dónde llega el caso

```text
primer rastro seguro: agente.log:4
último rastro seguro: lecturas.log:6
último rastro posible: agente.log:6

cuenta asistente-catalogo: seguro
cuenta irene: quizás, usó puesto-1 antes de la lectura y faltan las copias de ese día
cuenta mostrador: quizás, usó puesto-1 antes de la lectura y faltan las copias de ese día
cuenta rocio: fuera

equipo agentes: seguro
equipo archivos: seguro
equipo catalogo: quizás, la base no guarda qué se escribió en la ficha 216
equipo puesto-1: quizás, faltan las copias de ese día y el formulario no guarda registro

archivo /recibidos/donacion-83.txt: seguro
archivo /socios/: seguro
archivo /cartas/0017: fuera
archivo fichas/214: fuera
archivo fichas/216: quizás, la base no guarda qué se escribió
```

- **Primer seguro y último posible:** valen también `lecturas.log:4` y `base.log:3`. Son los mismos actos, vistos por la otra fuente.
- **Los más discutibles.** `irene` parece no tener nada que ver, y tuvo la sesión abierta en el equipo desde donde se copia a `/recibidos/`. Con lo que había el 26, está en la misma situación que `mostrador`.
- **`fichas/214` y `fichas/216`.** El mismo agente cambió las dos. La 214, casi cinco minutos **antes** de leer el texto, y las dos cosas las anotó el mismo reloj: ese orden es seguro. La 216, después.
- **`rocio`:** le dio al agente el permiso para el catálogo, no para `/socios/`. Leyó `/cartas/0017` y cambió fichas desde su equipo, y no entró a `puesto-1`. La conexión de su equipo, `flujos.log:6`, fue al servicio de mapas. Ningún hueco conocido la une al caso.
- **La conexión con `203.0.113.80`** también es un rastro posible, y es anterior a la ficha 216.
- **Qué pedir primero:** las copias de `puesto-1` del 19. Un solo registro puede cerrar tres «quizás»: `irene`, `mostrador` y `puesto-1`.

## 6. El registro que llegó tarde

```text
$ python3 taller.py atrasado
Llegó un registro a las 2027-01-27T09:00:04Z y ya está en trabajo/eventos.csv:

ingresos.log:6  2027-01-19T14:10:02Z puesto-1 copiar cuenta=mostrador objeto=/recibidos/donacion-83.txt resultado=éxito desde=10.4.1.21

alcance.txt queda como está. Lo que cambie va en alcance-2.txt, que es una copia, y en cambios.txt.
```

**Sin corregir** marca 14:10:02, cuatro minutos después de que el agente leyera el archivo. Alguien diría: «esta copia es posterior, no es la que leyó el agente», y descartaría a `mostrador`.

**Corregida:** a esa hora `puesto-1` adelantaba 372 segundos, así que son las **14:03:50 ±8**. Es anterior a la lectura: 133 segundos contra márgenes que suman 9. No queda en duda con ningún evento. `linea.csv` pasa a tener 31 renglones y los pares siguen siendo 14.

En `alcance-2.txt` cambian cuatro renglones, y `cambios.txt` queda así:

```text
qué: primer rastro seguro
antes: agente.log:4
ahora: ingresos.log:6
por: ingresos.log:6
se supo: 2027-01-27T09:00:04Z

qué: cuenta mostrador
antes: quizás
ahora: seguro
por: ingresos.log:6
se supo: 2027-01-27T09:00:04Z

qué: cuenta irene
antes: quizás
ahora: fuera
por: ingresos.log:6
se supo: 2027-01-27T09:00:04Z

qué: equipo puesto-1
antes: quizás
ahora: seguro
por: ingresos.log:6
se supo: 2027-01-27T09:00:04Z
```

- **Por qué `irene` queda fuera.** Las copias del 19 llegaron completas y hay una sola, hecha con `mostrador`. El hueco que la dejaba abierta se cerró.
- **`se supo`** es la hora de llegada, con su día. La hora del hecho es otra, y ya está en `linea.csv`.

**Para los tres:** «Hasta el 26 decíamos que el texto pudo haber entrado por `puesto-1` con `irene` o con `mostrador`, o por el formulario. El 27 llegó el registro de las copias: se copió desde `puesto-1` con la cuenta `mostrador`, a las 14:03:50 ±8, unos dos minutos antes de que el agente lo leyera. La cuenta `irene` ya no está en el caso. El registro no dice qué persona usaba `mostrador`, ni si sabía lo que el archivo traía adentro.»

**Lo que esto no demuestra:** que Irene, la persona, no haya usado `mostrador`. Es una cuenta compartida. Lo que salió del caso es su cuenta.

## 7. La radio

**Las horas, en orden:**

| Evento | Corregida | Qué pasó |
| --- | --- | --- |
| d1 | 19:58:15 ±10 | entra Nilda |
| d2 | 20:12:20 ±10 | entra Oscar |
| e1 | 20:14:10 ±5 | se borra la grilla |
| d3 | 20:14:27 ±10 | sale Nilda |
| a1 | 20:14:30 ±2 | se corta la transmisión |
| a2 | 20:14:32 ±2 | arranca la batería |
| e2 | 20:14:51 ±5 | se vuelve a cargar la grilla |
| d4 | 20:15:05 ±10 | sale Oscar |

**En duda hay tres pares:** d3 con a1 (3 y 12), d3 con a2 (5 y 12) y e2 con d4 (14 y 15). e1 y d3 no lo están: 17 contra 15. a1 y a2 tampoco, porque son del mismo reloj.

**El resumen, por partes:**

- **«Veinte segundos después borraron la grilla»:** los registros lo contradicen. La borraron 20 segundos **antes** del corte (e1 y a1).
- **«Nilda ya se había ido»:** también. Salió después del borrado (e1 y d3).
- **«Fue Oscar»:** no se sabe. Estaban los dos adentro y la cuenta la usan todos.
- **«Al salir volvió a cargarla»:** no se sabe. e2 y d4 están en duda, y el registro nombra una cuenta.

**Reescrito:** «A las 20:14:10 ±5 se borró la grilla con la cuenta `turno`, unos 20 segundos antes de que se cortara la transmisión. En ese momento, según la puerta, estaban Nilda y Oscar. La grilla se volvió a cargar a las 20:14:51 ±5, con la misma cuenta. No se sabe quién hizo ninguna de las dos cosas, ni si el borrado causó el corte.»

**La línea de Tania.** Corregida, 20:13:35 ±10: entró antes del borrado, 35 segundos contra 15. Eran **tres** personas adentro. Queda escrito: hasta ese día se creía que eran dos; cambió por d5, y se supo al día siguiente. También cae la idea de que el registro de la puerta estaba completo, así que conviene preguntar qué más quedó sin enviar. No hay una línea de su salida.

## Los casos de las lecturas

**Segunda lectura.** P4 se corrige con la fila que empieza a las 21:30:00, porque marcó 22:04:58: queda **22:04:58 ±1**. C2 es 22:04:20 más 45 segundos, **22:05:05 ±3**. Distancia 7, suma de márgenes 4: Delia entró **antes** de que se borrara el informe. Si restaste 200 segundos a P4, usaste el error de antes del ajuste. Que haya entrado antes no dice que lo borró: `turno` es compartida.

**Tercera lectura.** La hora corregida es **21:01:10 ±5**. Fue antes de C1, que es de las 21:03:15 ±3: 125 segundos contra 8. Sigue siendo cierto que Delia salió a las 21:00:50. Lo que ya no se puede sostener es que estuviera afuera cuando se apagó: volvió a entrar 20 segundos después de salir. Tampoco se puede decir que estaba adentro, porque pudo salir otra vez y no se sabe si los registros están completos. En las columnas: *qué*, dónde estaba Delia cuando se apagó el proyector; *antes*, afuera; *ahora*, no se sabe, y hay un ingreso anterior; *por*, L1; *se supo*, el día siguiente, cuando llegó la línea.
