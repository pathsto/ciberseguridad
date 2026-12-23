# Abrir, cerrar y quedarse esperando

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, `man ss` y la [documentación de socket](https://docs.python.org/es/3/library/socket.html). Sirve para buscar cómo se escribe algo, no para que te den la predicción hecha. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

Son 200 minutos en siete partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar». Si la hacés en dos veces, el mejor corte es entre la 3 y la 4.

**Qué necesitás.** Una terminal de Linux, como la de tu máquina virtual de Arquitectura, Python 3.10 o posterior, `ss` y la carpeta del laboratorio. Lo obligatorio pasa por `127.0.0.1`, sin `sudo`. Hacé una carpeta para tus programas, por ejemplo `~/redes08`, y cloná el camino si no lo tenés:

```sh
git clone https://github.com/pathsto/ciberseguridad.git
cd ciberseguridad/tramos/redes/labs/08-tcp-abrir-y-cerrar
```

**Si usás otro sistema,** las partes 1, 2, 6 y 7 son iguales. `ss` es de Linux, y los tiempos y los textos de error pueden cambiar: en las partes 3 a 5 escribí las predicciones y compará con las salidas guardadas de la solución. Anotá «leído», no «ejecutado».

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- `Address already in use` cuando no lo esperás: quedó otro programa en ese puerto o un `TIME-WAIT` de hace un momento. No sigas con `listen`. Cerrá las consolas de Python con `exit()`, esperá un minuto y empezá la parte de nuevo. Si sigue, cambiá 20008 por otro número entre 20000 y 30000 en todos lados.
- `timed out` en `accept` o en `recv`: pasó un minuto sin que llegara nada. El socket sigue sirviendo: hacé el paso que faltaba en la otra consola y repetí la línea.
- `Broken pipe` o `Connection reset by peer`: el otro lado ya cerró. Cerrá las dos consolas y empezá la parte de nuevo.
- `ss` no muestra algo que esperabas: fijate si pasó más de un minuto desde el paso anterior. Si pasó, el `FIN-WAIT-2` o el `TIME-WAIT` ya venció. Cerrá las dos consolas y repetí la conexión desde `fonoteca 1`.

## 1. El cierre en la fuente (20 min)

En [Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/tcp.html), en inglés, leé el §5.2.3, «Connection Establishment and Termination», con sus dos figuras. Contestá con tus palabras y copiá la frase corta en la que te apoyás:

1. ¿Qué dos datos quieren acordar los extremos al abrir? ¿Por qué cada uno confirma un número más que el que recibió?
2. Si se pierde el tercer segmento de la apertura, ¿la conexión sirve igual? ¿Por qué?
3. ¿Qué estados recorre el lado que cierra primero? ¿Y el otro?
4. ¿Qué problema evita `TIME_WAIT`? El libro pide esperar dos veces lo que un datagrama puede vivir en la red, y toma esa vida como 120 segundos (lo explica al final del §5.2.1). ¿Cuánto da la espera? Anotalo, porque en la parte 4 vas a mirar cuánto espera Linux.

Si la página no abre, contestá con las lecturas 1 y 3 y anotá que no lo cotejaste.

**Para retomar:** guardá las cuatro respuestas.

## 2. Los números, a mano (30 min)

1. El estudio empieza en 7300 y la fonoteca, en 42000. Pasa esto, en orden: se abre la conexión; el estudio manda 25 bytes; la fonoteca manda 300; **la fonoteca cierra**; el estudio todavía manda 12; el estudio cierra. Cada envío de datos se confirma con un ACK aparte, y cada FIN también.

   Escribí la tabla completa: número de segmento, quién lo manda, tipo, `seq`, `ack` y bytes de datos. Son 13 segmentos. Al lado, anotá en qué estado queda cada extremo desde el primer FIN.
2. Comprobá tu tabla con una suma: ¿cuántos números ocupó cada lado en total, y coincide con el último `ack` que recibió?
3. Compará con el programa, que aplica la misma regla y no abre ninguna conexión:

   ```sh
   python3 tcp.py numeros casos/practica.txt
   ```

4. Escribí los flags de los segmentos 1, 2, 3 y 8 como los mostraría `tcpdump`.
5. **Una ronda nueva.** `bash preparar.sh` arma otra conexión en `trabajo/`. Leé `trabajo/ronda.txt` y completá `trabajo/respuestas.txt`. Anotá cuántas esperás tener bien y corré `bash check.sh`. En `caso.txt` está escrito lo que pasó; mirarlo no arruina nada, pero la tabla ya lo dice todo. Para otra ronda, cambiale el nombre a `trabajo`.

**Para retomar:** guardá tu tabla y la ronda, con las respuestas que corregiste.

## 3. Abrir, de a una línea (30 min)

Vas a hacer de fonoteca y de estudio en dos consolas de Python, y a mirar desde una tercera terminal. Escribí las líneas de a una.

**Terminal 1**, la fonoteca. Abrí `python3` y escribí:

```python
# fonoteca 1
import socket
escucha = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
escucha.bind(("127.0.0.1", 20008))
escucha.listen()
escucha.settimeout(60)
```

**Terminal 3**, para mirar. Esta función muestra las conexiones de un puerto, de los dos lados:

```sh
mirar() { ss -tanp "( sport = :${1:-20008} or dport = :${1:-20008} )"; }
mirar
```

1. **Predicción.** Ahora el estudio se conecta y manda su pedido, pero la fonoteca **no** llama a `accept`. ¿`connect` termina bien, falla o espera? ¿Y `sendall`? ¿Cuántos renglones va a mostrar `mirar`, y en qué estado?

   **Terminal 2**, el estudio. Abrí `python3`:

   ```python
   # estudio 1
   import socket
   s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   s.settimeout(60)
   s.connect(("127.0.0.1", 20008))
   s.sendall(b"disco 312")
   s.getsockname()
   ```

2. Corré `mirar`. Los dos extremos están en la misma máquina, así que cada conexión aparece dos veces. ¿Cuál es cuál? En la columna `Recv-Q` hay dos números distintos de cero: ¿qué cuenta cada uno? La página de `ss` no lo dice: deducilo de lo que hizo el estudio y de lo que falta hacer en la fonoteca. ¿Qué le falta a uno de los renglones en la columna del programa, y por qué?
3. Ahora sí, la fonoteca atiende:

   ```python
   # fonoteca 2
   conexion, origen = escucha.accept()
   conexion.settimeout(60)
   origen
   conexion.recv(100)
   conexion.sendall(b"disponible")
   ```

   Compará `origen` con lo que devolvió `s.getsockname()`. En el estudio, `s.recv(100)`. Corré `mirar` de nuevo: ¿qué cambió?
4. **Rechazada.** Elegí un puerto donde no haya nadie: `mirar 20009` no tiene que mostrar conexiones. **Predecí** qué ve el estudio, cuánto tarda y qué queda en `ss`. Después, en la terminal 2:

   ```python
   # estudio 2
   otro = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   otro.settimeout(5)
   otro.connect(("127.0.0.1", 20009))
   ```

5. Completá esta frase con lo que viste: «que `connect` termine bien prueba que…, y no prueba que…».

**Opcional, con `sudo`** (unos 5 minutos más, fuera del total). Para ver los segmentos de verdad, en otra terminal: `sudo tcpdump -n -S -i lo 'tcp port 20008 or tcp port 20009'`. Cerrá las consolas, esperá un minuto y repetí la parte. Buscá los tres segmentos de la apertura y el RST del 20009, y seguí sus números como en la parte 2. Se corta con Ctrl+C. **No hay una salida de referencia:** el CI trabaja con un usuario común y no captura.

**Para retomar:** guardá las salidas de `mirar`. La parte 4 sigue con estas mismas consolas: si cortás acá, cerralas con `exit()` y, al volver, repetí `fonoteca 1`, `estudio 1`, `fonoteca 2` y `s.recv(100)`.

## 4. Cerrar, primero uno y después el otro (40 min)

Hacé esta parte de una vez: tiene pasos que dependen de un reloj de un minuto.

1. **Predicción.** El estudio cierra y la fonoteca todavía no. ¿En qué estado queda cada extremo? Anotalo, y recién entonces escribí en el estudio `s.close()` y corré `mirar`. Fijate también en el `Recv-Q` de la fonoteca: el estudio no mandó ningún byte de datos nuevo. ¿Qué cuenta ese número?
2. En la fonoteca, dentro del minuto:

   ```python
   # fonoteca 3
   conexion.recv(100)
   conexion.close()
   ```

   ¿Qué devolvió `recv`? Corré `mirar`. ¿Qué renglón queda y de quién es el puerto? Mirá otra vez, con el reloj: `ss -tano 'sport = :20008 or dport = :20008'`. ¿Cuánto falta?
3. **¿Se puede reiniciar la fonoteca?** Con ese `TIME-WAIT` todavía ahí, predecí si el `bind` va a andar:

   ```python
   # fonoteca 4
   escucha.close()
   escucha = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   escucha.bind(("127.0.0.1", 20008))
   escucha.listen()
   escucha.settimeout(60)
   ```

4. **Ahora cierra primero la fonoteca.** En el estudio, otra conexión:

   ```python
   # estudio 3
   s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   s.settimeout(60)
   s.connect(("127.0.0.1", 20008))
   s.sendall(b"disco 7")
   ```

   En la fonoteca:

   ```python
   # fonoteca 5
   conexion, origen = escucha.accept()
   conexion.recv(100)
   conexion.sendall(b"prestado")
   conexion.close()
   ```

   Antes de seguir, leé el paso 5 y anotá sus dos predicciones: el minuto del próximo `TIME-WAIT` arranca con el `s.close()` del estudio. Recién entonces escribí en el estudio, y fijate en los dos `recv`:

   ```python
   # estudio 4
   s.recv(100)
   s.recv(100)
   s.close()
   ```

   **Predecí** de quién va a ser el `TIME-WAIT` y corré `mirar`.
5. **Reiniciar otra vez.** Este paso tiene que entrar en el minuto del `TIME-WAIT`. **Predecí antes de empezar:** ¿vuelve a andar `fonoteca 4`? ¿Alcanza con agregar `SO_REUSEADDR` recién ahora, como en `fonoteca 6`?

   Los bloques que ya escribiste una vez los podés pegar, hasta la línea de `bind`. Las dos que siguen van solo si `bind` anduvo: un `listen` sin `bind` toma un puerto cualquiera y escucha en todas las direcciones de tu máquina.

   Repetí `fonoteca 4` y, enseguida, escribí:

   ```python
   # fonoteca 6
   escucha.close()
   escucha = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   escucha.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
   escucha.bind(("127.0.0.1", 20008))
   escucha.listen()
   escucha.settimeout(60)
   ```

   Corré `mirar` enseguida. Si el `TIME-WAIT` con el 20008 como puerto local ya no está, la prueba no vale: repetí `fonoteca 4` entera, para volver a un servidor sin la opción, y empezá de nuevo desde el paso 4.

   Si todavía está, no anduvo ninguno de los dos. Explicá el primer error comparando los `mirar` de los pasos 2 y 4. El segundo tiene otra razón: en Linux, la opción la tienen que haber pedido el socket que dejó el `TIME-WAIT` y el que llega. Repetí `mirar` hasta que ese `TIME-WAIT` se vaya, alrededor de un minuto, y escribí `fonoteca 6` de nuevo: esta vez no hay error.
6. **La misma prueba, con la opción desde el principio.** Repetí `estudio 3`, `fonoteca 5` y `estudio 4`, y corré `mirar`: el `TIME-WAIT` es otra vez de la fonoteca. Predecí, y repetí `fonoteca 6` enseguida, también dentro del minuto. ¿Qué fue lo único que cambió entre esta prueba y la del paso 5?
7. Compará los segundos que viste con la espera que calculaste en la parte 1. ¿Por qué pueden no coincidir?

**Para retomar:** guardá las salidas y tus explicaciones de los pasos 5 y 6. Cerrá las dos consolas con `exit()`.

## 5. Un `CLOSE-WAIT` que no se va (25 min)

La fonoteca ahora es un programa que atiende a muchos. Guardalo en `~/redes08/servidor_1.py`. Contesta bien, y tiene una falla:

```python
# servidor_1.py
import socket
import sys

puerto = int(sys.argv[1])
conexiones = []

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as escucha:
    escucha.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    escucha.bind(("127.0.0.1", puerto))
    escucha.listen()
    escucha.settimeout(600)
    print("escucho en el puerto", puerto, flush=True)
    try:
        while True:
            conexion, origen = escucha.accept()
            conexiones.append(conexion)
            conexion.settimeout(5)
            try:
                pedido = conexion.recv(100)
                if pedido:
                    conexion.sendall(b"disponible")
                print("pedido:", pedido.decode(errors="replace"), flush=True)
            except OSError as error:
                print("un cliente falló:", error, flush=True)
    except TimeoutError:
        print("diez minutos sin clientes: cierro")
    except KeyboardInterrupt:
        print("cierro")
```

Y este es el estudio, en `cliente_1.py`:

```python
# cliente_1.py
import socket
import sys

puerto = int(sys.argv[1])

with socket.create_connection(("127.0.0.1", puerto), timeout=5) as s:
    s.sendall(b"disco 312")
    print(s.recv(100).decode())
```

1. Abrí el servidor en la terminal 1, `python3 servidor_1.py 20010`, y corré el cliente **tres veces** en la 2. El cliente lleva el mismo puerto: `python3 cliente_1.py 20010`. Los tres reciben su respuesta. **Predecí** cuántos renglones y en qué estados va a mostrar `mirar 20010`, y comprobalo.
2. ¿Qué extremo cerró? ¿Qué programa tiene que hacer algo?
3. Esperá un poco más de un minuto y volvé a mirar. ¿Qué se fue y qué quedó? ¿Qué pasaría después de un año?
4. Cerrá el servidor con Ctrl+C y mirá otra vez. Alguien propone reiniciarlo todas las noches. ¿Qué arregla y qué no?
5. Copialo como `servidor_2.py` y arreglalo: después de cada cliente, la conexión tiene que quedar cerrada **siempre**, también si el cliente se conecta y no pide nada, se va sin pedir o corta de golpe. Los cinco segundos de paciencia, la respuesta y el aviso «escucho en el puerto» no cambian. Comprobalo a mano y con el verificador, que tarda menos de un minuto:

   ```sh
   bash check.sh servidor ~/redes08/servidor_2.py
   ```

**Para retomar:** guardá tu programa, la salida del verificador y las tres salidas de `mirar`.

## 6. La que queda sin respuesta (30 min)

Dentro de tu máquina la ruta de vuelta no puede faltar. Este caso se **calcula**: el programa lee una red escrita en un archivo, aplica la regla de las rutas y dice qué segmento llega. No manda nada.

```text
estudio ------------ r1 ------------ fonoteca
192.168.30.20        .30.1  .40.1    192.168.40.10, escucha en 20008
```

1. Leé `redes/completa.txt` y `redes/sin-vuelta.txt`. ¿Qué línea falta en la segunda?
2. **Predecí** los ocho casos antes de correr nada. Para cada uno: qué segmentos llegan, qué ve el programa del estudio y qué mostraría `ss` en cada extremo mientras espera. En `dos-routers.txt` la fonoteca está en otro edificio, detrás de `r2`.

   | Red | Puerto 20008, abierto | Puerto 20009, cerrado |
   | --- | --- | --- |
   | `completa.txt` | … | … |
   | `sin-vuelta.txt` | … | … |
   | `dos-routers.txt` | … | … |
   | `sin-ida.txt` | … | … |

3. Comprobá de a uno:

   ```sh
   python3 tcp.py conectar redes/completa.txt estudio fonoteca 20008
   ```

4. ¿Cuántos casos se ven igual desde el estudio? De esos, ¿cuáles separa una captura en la interfaz de la fonoteca, y cuáles separa solo `ss` en la fonoteca?
5. Reparalas en una copia, con una línea `ruta … via …` en el equipo que corresponde, y volvé a correr las dos columnas. ¿Por qué conviene probar también el puerto cerrado?
6. El programa supone que no hay filtros. Tampoco tiene en cuenta `rp_filter`, un ajuste con el que Linux puede descartar un paquete si no tiene ruta hacia su origen. Si estuviera activo en la fonoteca de `sin-vuelta.txt`, ¿cambiaría algo de lo que se ve en el estudio?

**Opcional, en tu máquina virtual** (unos 20 minutos más, que no están en el total). `laboratorio.sh` arma la red de `sin-vuelta.txt` con network namespaces. **Todavía no se corrió:** se escribió con la documentación y no hay una salida de referencia. Leelo antes de darle `sudo`. Hacen falta `iproute2`, `tcpdump` y `curl`.

1. `sudo bash laboratorio.sh armar` y `sudo bash laboratorio.sh ver`.
2. En otra terminal, un servidor en la fonoteca: `sudo ip netns exec rd8-fonoteca python3 -m http.server 20008 --bind 192.168.40.10 --directory redes`.
3. En otra, la captura: `sudo ip netns exec rd8-fonoteca tcpdump -n -S -i eth0 tcp`.
4. En la primera, `sudo ip netns exec rd8-estudio curl --noproxy '*' --max-time 20 http://192.168.40.10:20008/`. Mientras espera, desde otra terminal, `sudo ip netns exec rd8-estudio ss -tan` y lo mismo con `rd8-fonoteca`. ¿Entra el SYN? ¿Sale algo?
5. Agregá la ruta: `sudo ip -n rd8-fonoteca route add default via 192.168.40.1`. Repetí con el puerto 20008 y con el 20009. Buscá en la captura `[S]`, `[S.]`, `[F.]` y `[R.]`, y seguí los números como en la parte 2.
6. Cortá todo con Ctrl+C y corré `sudo bash laboratorio.sh borrar`.

Si un paso falla, anotá la orden y el mensaje, borrá y quedate con lo calculado.

**Para retomar:** guardá la tabla de ocho casos, con «calculado» u «observado» al lado de cada uno.

## 7. Sin ayuda: el club que no toma reservas (25 min)

En papel. Caso ficticio, con datos armados a mano para la clase.

Un club tiene un servidor, `reservas`, que escucha en el puerto 8443. La pantalla de la entrada, `cartelera`, le pide los turnos **30 veces por minuto**, con una conexión nueva cada vez. En la misma red no hay filtros. Desde hoy, `porteria`, que está en otro edificio, también tiene que conectarse, y no puede.

Alguien contó las conexiones del puerto 8443 tres veces:

| Hora | `reservas`: `CLOSE-WAIT` | `reservas`: `TIME-WAIT` | `cartelera`: `TIME-WAIT` | `cartelera`: `FIN-WAIT-2` |
| --- | --- | --- | --- | --- |
| 09:00 | 40 | 0 | 29 | 1 |
| 10:00 | 100 | 0 | 29 | 1 |
| 11:00 | 160 | 0 | 29 | 1 |

También anotó tres pruebas, todas de las 11:

- Desde `cartelera`, conectarse al 8443 anda. Al 8444, donde no hay nada, da «rechazada» enseguida.
- Desde `porteria`, el 8443 da timeout. El 8444, también.
- Mientras `porteria` esperaba, `ss` en `reservas` mostró una conexión en `SYN-RECV` con la dirección de `porteria`.

Y escribió esto:

> 1. `cartelera` tiene siempre unas 30 conexiones colgadas en `TIME-WAIT`. Hay que arreglar su programa para que cierre bien.
> 2. Los `CLOSE-WAIT` de `reservas` crecen porque `cartelera` corta sin avisar.
> 3. `porteria` no entra porque `reservas` está lleno: ya tiene 160 conexiones.
> 4. Reiniciar `reservas` cada noche resuelve las dos cosas.

Entregá:

- un dictamen de cada punto: qué sostienen los datos y qué no;
- cuántas conexiones por minuto quedan sin cerrar y qué parte del total son, con los números de la tabla que lo confirman;
- qué tramo del camino entre `porteria` y `reservas` anda seguro, cuál está en duda y qué mirarías ahora;
- para cada uno de los dos problemas, la prueba que te haría descartar tu explicación;
- qué no podés saber con estos datos.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** las preguntas de la parte 1 salen del §5.2.3 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/tcp.html), de Larry Peterson y Bruce Davie. Las opciones de `ss`, de [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html). Qué cuenta `Recv-Q` según el estado, de `tcp_diag_get_info` en [net/ipv4/tcp_diag.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/tcp_diag.c), versión 6.12. Las órdenes de los opcionales, de [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html), [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html) y [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). `rp_filter`, de la [documentación del kernel](https://docs.kernel.org/networking/ip-sysctl.html). Todo eso solo se enlaza. Los casos y los programas son propios.
