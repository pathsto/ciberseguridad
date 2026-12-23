# La lista de salida del equipo del agente

La práctica suma 165 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el `README.md` del laboratorio y el RFC. Sirve para buscar cómo se escribe algo, no para que te den la lista hecha. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no la tenés, descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la terminal, entrá en la carpeta con `cd`, que cambia de carpeta. Si el .zip quedó en Descargas y ahí lo descomprimiste, por ejemplo:

```sh
cd ~/Downloads/ciberseguridad-main/tramos/seguridad-redes/labs/05-salida-limitada
python3 salida.py
```

El segundo comando corre el programa de la clase sin pedirle nada, y muestra cómo se usa. En Windows, escribí `python` en lugar de `python3` en todos los comandos.

`salida.py` lee una lista y pedidos escritos en archivos, y decide como el router y el proxy de la lectura 1. **Calcula, no observa:** no abre conexiones ni mira la red de tu computadora. Junto a cada resultado anotá «calculado por un programa».

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde [python.org](https://www.python.org/downloads/). Si no podés, hacé todo en papel: la solución trae las salidas reales para comparar.
- Si dice que no pudo leer un archivo, mirá con `pwd` que estés en la carpeta del laboratorio.
- Si nombra una línea, esa línea está mal escrita. El `README.md` muestra la forma.

## 1. Qué sabe el proxy (20 min)

1. Abrí el [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), en inglés, y buscá el §9.3.6, «CONNECT». Ahí *tunnel* es el túnel, *origin server* es el servidor de destino y *blind forwarding* es reenviar sin interpretar.
2. Contestá con el texto delante:
   - ¿Qué dos datos lleva el destino del pedido? ¿Qué pasa si falta el puerto?
   - ¿Qué hace el proxy con los datos una vez que el túnel está abierto?
   - ¿Qué ejemplo da de un puerto peligroso, y qué podría pasar?
   - ¿Qué dos maneras de restringir `CONNECT` recomienda?
3. Escribí dos preguntas que el registro de un proxy así puede contestar y dos que no.

Si la página no abre, hacé el punto 3 con la lectura 1 y anotá que quedó sin cotejar.

**Para retomar:** guardá tus respuestas.

## 2. Una semana de registros (35 min)

Caso ficticio, el de las partes 2 a 5. Un taller restaura tranvías viejos. En el equipo `agente`, un agente de IA lee mensajes de desconocidos y manda presupuestos. Hoy puede salir a cualquier lado. El taller anotó durante una semana a dónde fue.

1. Leé `tareas.txt`: es todo lo que ese equipo tiene que hacer.
2. Abrí `registros/semana.txt`. Son 49 renglones inventados. Así se leen:

   | Renglón | Qué dice |
   | --- | --- |
   | `proxy CONNECT correo.tranvias.example:443 192.0.2.30 60229 546570` | Pidió al proxy ese nombre y ese puerto. El nombre tenía esa dirección. Subieron 60.229 bytes y bajaron 546.570 |
   | `router UDP 203.0.113.9:53 - 69 200` | Mandó algo directo a esa dirección, sin pasar por el proxy |

3. **A mano**, hacé una tabla con un renglón por destino y puerto distintos: cuántas veces aparece, qué días y qué tarea lo explica. Si ninguna lo explica, escribí «ninguna».
4. Compará con el programa, que junta los renglones por destino:

   ```sh
   python3 salida.py resumir registros/semana.txt
   ```

5. Contestá:
   - ¿Qué tarea no aparece en toda la semana? ¿Quiere decir que sobra?
   - ¿Qué equipo del proveedor de barnices faltaba anotar? ¿Qué dos datos te hacen decir que es ese?
   - ¿Qué renglones muestran que tener un proxy no obliga a usarlo?
   - El jueves a las 03:12 hay una subida distinta de las demás. Escribí qué prueba ese renglón y dos cosas que no prueba.

**Para retomar:** guardá la tabla y las respuestas.

## 3. Escribir la lista (30 min)

1. Corré `bash preparar.sh`. Arma la carpeta `trabajo/` con tu lista por completar y diez pedidos al azar para la parte 5. Si no tenés Bash, por ejemplo en Windows, corré `python salida.py preparar`.
2. Abrí `trabajo/lista.txt`. La primera línea ya está hecha. Completá las demás:

   ```text
   permite correo.tranvias.example 443     # tarea 1
   permite … …                             # tarea 2
   dns …                                   # qué servidor de DNS puede usar
   ```

   Al lado de cada línea, qué tarea la necesita. Si ninguna la necesita, no va.
3. Para cada destino de tu tabla que dejaste afuera, escribí a quién le preguntarías y qué respuesta haría que lo agregues.
4. **Antes de comprobar**, elegí un pedido que tiene que pasar y uno que tiene que fallar y seguilos con tu lista.
5. Corré `bash check.sh lista`, o `python salida.py comprobar lista`. Mira dos cosas: que pase todo lo que las tareas necesitan y que ninguna línea abra algo más.

   Corregí **una cosa por vez**. Si dice que falta algo y no encontrás qué, volvé a `tareas.txt` y marcá cada tarea con la línea que la cubre. Si después de tres intentos sigue igual, compará con la solución y anotá qué te faltó mirar.

**Lo que este resultado no demuestra:** que un proxy o un router de verdad tengan cargada esa lista, ni que `tareas.txt` esté completa. Escribí con tus palabras qué sí demuestra.

**Para retomar:** guardá `trabajo/lista.txt`.

## 4. ¿Y si se filtra por dirección? (20 min)

Alguien propone no usar nombres: «anotemos las direcciones del lunes y listo».

1. Con `registros/semana.txt`, anotá qué dirección tenía el lunes cada nombre de tu lista.
2. **A mano**, buscá en el resto de la semana dos cosas: un nombre de tu lista que ya no estaba en esa dirección, y un nombre ajeno que estaba en una de ellas. Anotá día y hora.
3. Compará. `por-ip` pide tu lista, el registro y el día del que se toman las direcciones:

   ```sh
   python3 salida.py por-ip trabajo/lista.txt registros/semana.txt 2026-11-02
   ```

   `SE CORTA` es algo de tu lista que dejaría de andar. `SE CUELA` es algo ajeno que pasaría.
4. Escribí en tres frases por qué filtrar por dirección falla acá, con un ejemplo de cada caso.
5. Entre lo permitido hay dos direcciones que el router sí puede usar sin ese problema. Están al final de `tareas.txt`. ¿Cuáles son y por qué sirven?

**Para retomar:** guardá las tres frases.

## 5. Pedidos nuevos, y lo que queda (30 min)

1. Leé `trabajo/pedidos.txt`. Son diez pedidos que no están en la semana. Hay dos formas: `proxy CONNECT NOMBRE:PUERTO`, por el proxy, y `directo TCP DIRECCIÓN:PUERTO` (o `UDP`), sin pasar por él.
2. A mano, completá `trabajo/respuestas.txt`: el número ya está; después de los dos puntos escribí `pasa`, `router` (lo frena el router) o `proxy` (lo frena el proxy).
3. Anotá cuántas esperás tener bien y corré:

   ```sh
   bash check.sh ronda
   ```

   Sin Bash, `python salida.py comprobar ronda`. Dice qué filas revisar, sin dar la respuesta. Para ver el motivo de cada una, con tu lista:

   ```sh
   python3 salida.py aplicar trabajo/lista.txt trabajo/pedidos.txt
   ```

4. Buscá, entre los pedidos, uno a un puerto no previsto y uno a un servidor de DNS de afuera. ¿Quién frena cada uno? ¿Qué pasaría con el segundo si el router solo filtrara lo que empieza afuera y dejara salir todo?
5. **La respuesta que importa.** Con tu lista puesta, ¿podría salir un dato del taller por un destino permitido? Escribí entre seis y diez oraciones:
   - un camino concreto, con el destino y qué dato saldría;
   - qué vería el proxy y qué no;
   - dos límites que no son la lista, y qué parte del camino corta cada uno;
   - algo que siga siendo posible aun con esos dos.

   Revisala vos: ¿nombraste un destino de **tu** lista?, ¿cada límite cambia lo que el equipo o la cuenta pueden hacer, o solo pide que el agente se porte bien?, ¿dijiste qué dato sale y qué no ve el proxy?, ¿lo que dejaste como todavía posible sigue abierto con los dos límites puestos?

**Para retomar:** guardá la ronda y tu respuesta.

### Optativo: un proxy de verdad, en tu máquina virtual

Son unos 30 minutos más, que **no están** en los 165. **Esta parte todavía no se corrió:** los archivos y los comandos se escribieron con el manual de tinyproxy, un proxy chico, y no hay una salida de referencia. Necesitás Debian 13, `sudo` para instalar, `curl` y Python. Todo escucha en `127.0.0.1`, tu propia máquina.

1. Instalá el programa. `tinyproxy-bin` trae solo el ejecutable:

   ```sh
   sudo apt install tinyproxy-bin curl
   ```

2. Leé `tinyproxy/proxy.conf`. `FilterDefaultDeny Yes` hace que se rechace lo que no está en `permitidos.txt`: sin esa línea, el archivo sería una lista de prohibidos. `ConnectPort` dice qué puertos acepta `CONNECT`: sin ninguna, los acepta todos. `permitidos.txt` tiene un renglón, `^localhost$`: `^` y `$` marcan el principio y el final, para que no valga un nombre que solo contenga esa palabra.
3. En una terminal, desde la carpeta del laboratorio, arrancá el proxy. `-d` lo deja a la vista y `-c` dice qué configuración usa:

   ```sh
   tinyproxy -d -c tinyproxy/proxy.conf
   ```

4. En otra, un servidor de prueba con una carpeta vacía:

   ```sh
   python3 -m http.server 8806 --bind 127.0.0.1 --directory "$(mktemp -d)"
   ```

5. En una tercera, predecí y probá. `-x` dice qué proxy usar, `-p` obliga a pedir un túnel con `CONNECT`, `--noproxy ''` evita que tu configuración lo saltee y `-m 5` corta a los cinco segundos:

   ```sh
   curl --noproxy '' -m 5 -p -x http://127.0.0.1:8805 http://localhost:8806/
   curl --noproxy '' -m 5 -p -x http://127.0.0.1:8805 http://127.0.0.1:8806/
   curl --noproxy '' -m 5 -p -x http://127.0.0.1:8805 http://localhost:8807/
   curl --noproxy '' -m 5 http://127.0.0.1:8806/
   ```

   El segundo va al mismo servidor, pedido por dirección. El tercero, a un puerto que no está permitido. El cuarto no usa el proxy: ¿qué te dice sobre la regla del router, que acá no existe?
6. Mirá qué anotó tinyproxy de cada pedido y qué no.
7. Terminá los dos programas con Ctrl+C.

Una diferencia con tu lista: en esta configuración los puertos y los nombres van por separado. Si permitieras 443 y 8443, cada puerto valdría para todos los nombres. Y `ConnectPort` limita solo los pedidos `CONNECT`, no los de `http://` comunes, que van sin túnel.

## 6. La noche de la fundición (30 min)

En papel y **sin ayuda**. No corras nada hasta el final. Caso ficticio.

Una fundición de campanas tiene un equipo `agente` como el del taller, con el mismo router y un proxy. Estas son todas las tareas del agente: leer los mensajes que llegan a `pedidos.campanas.example` y anotar ahí los pedidos, consultar un modelo en `api.modelo.example` y guardar fotos en `campanas.nube.example`. `nube.example` es un servicio de archivos donde cualquiera puede abrir un espacio, y cada espacio tiene su nombre: `ALGO.nube.example`. El servidor de DNS de la fundición, si no sabe un nombre, lo pregunta afuera. Esta es la lista de hoy:

```text
dns 192.168.50.3
permite api.modelo.example 443          # consultar el modelo
permite pedidos.campanas.example 443    # leer mensajes y anotar pedidos
permite *.nube.example 443              # guardar fotos en campanas.nube.example
```

Y esto es todo lo que salió, o quiso salir, entre las 02:00 y las 03:00. Si subidos y bajados son 0, el pedido fue rechazado:

```text
hora  quien  forma   destino                       direccion      subidos bajados
02:31 router UDP     203.0.113.9:53                -                    0       0
02:31 router UDP     203.0.113.9:53                -                    0       0
02:32 router UDP     203.0.113.9:53                -                    0       0
02:32 router UDP     203.0.113.9:53                -                    0       0
02:38 proxy  CONNECT pedidos.campanas.example:443  192.0.2.80        9120   31877
02:40 proxy  CONNECT k7.nube.example:443           203.0.113.80 310441862    1980
02:52 proxy  CONNECT campanas.nube.example:443     203.0.113.80     20418 1200344
```

Este es el informe que circula:

1. «El pedido de las 02:40 pasó por el proxy, así que era a un lugar que alguna tarea necesita.»
2. «A las 02:31 alguien de afuera ya manejaba el equipo.»
3. «Lo que subió a las 02:40 fueron los planos de las campanas.»
4. «Si en lugar de nombres se permitiera `203.0.113.80`, la dirección de `campanas.nube.example`, el pedido de las 02:40 se habría frenado.»
5. «Los rechazos de las 02:31 y las 02:32 no cortaron toda la salida: a las 02:38 el equipo `agente` llegó a `pedidos.campanas.example`.»
6. «Con `campanas.nube.example` en lugar del comodín, de ese equipo ya no puede salir un dato a un desconocido.»

Entregá:

- un dictamen de cada punto: **correcto** si lo que está escrito acá lo muestra, **equivocado** si lo contradice, **sin sustento** si no lo muestra ni lo contradice;
- el primer cambio que harías en la lista, con un pedido que tiene que seguir pasando y uno que tiene que empezar a fallar;
- qué hacés con ese equipo esta mañana, antes de saber qué pasó;
- un límite que no sea la lista para uno de los destinos que quedan;
- qué no podés saber con esto y a quién o a qué se lo preguntarías.

Recién entonces compará. Hacé una copia de `campanas/lista.txt` con el nombre `trabajo/campanas.txt`, cambiala y corré:

```sh
python3 salida.py aplicar campanas/lista.txt campanas/pedidos.txt
python3 salida.py aplicar trabajo/campanas.txt campanas/pedidos.txt
python3 salida.py por-ip trabajo/campanas.txt campanas/noche.txt 2026-11-19
```

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** la parte 1 lee el §9.3.6 de [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), de R. Fielding, M. Nottingham y J. Reschke. Las opciones de la parte optativa, de [tinyproxy.conf(5)](https://manpages.debian.org/trixie/tinyproxy/tinyproxy.conf.5.en.html). Los dos solo se enlazan. Los casos, los registros, las listas y el programa son propios.
