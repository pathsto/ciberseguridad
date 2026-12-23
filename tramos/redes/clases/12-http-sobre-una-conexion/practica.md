# Un pedido a mano y ocho fallas

La práctica suma 175 minutos en cinco partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar para seguir otro día.

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el README del laboratorio, `man curl` y las páginas enlazadas. Sirve para buscar cómo se escribe algo, no para que te den el resultado. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux:** la máquina virtual del tramo de Arquitectura, u otro Linux con Python 3.10 o posterior, Bash y `curl`. Hacés todo.
- **Sin Linux:** escribís los mismos pedidos y las mismas predicciones, y donde dice «comprobá» usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción. Si trabajás con Linux, no las necesitás.

El laboratorio escucha solo en `127.0.0.1`. La única consulta que puede salir de tu máquina es la de un nombre terminado en `.test`, que está reservado para pruebas y no es de nadie.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Podés cerrar el servidor con Ctrl-C y volver a abrirlo cuando quieras: no guarda nada.

## 1. Un pedido escrito a mano (30 min)

1. **De memoria**, dibujá un pedido y una respuesta con sus partes. Después leé en [Mensajes HTTP](https://developer.mozilla.org/es/docs/Web/HTTP/Guides/Messages) la introducción, «Peticiones HTTP» y «Respuestas HTTP». Anotá qué tienen igual, qué cambia en la primera línea y qué parte puede faltar. Corregí tu dibujo.
2. Conseguí el laboratorio. Con Internet, `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio. Entrá en `ciberseguridad/tramos/redes/labs/12-http-sobre-una-conexion` en dos terminales. En la primera, corré `python3 servidor.py` y dejala a la vista. Tiene que decir «listo».
3. En la segunda, escribí a mano tres archivos. `printf` convierte cada `\r\n` en los dos bytes del fin de línea:

   ```sh
   printf 'GET /precio HTTP/1.1\r\nHost: ferreteria.test\r\n\r\n' > uno.txt
   printf 'GET /precio HTTP/1.1\r\nHost: ferreteria.test\r\n' > sin-final.txt
   printf 'GET /precio HTTP/1.1\r\n\r\n' > sin-host.txt
   ```

4. **La predicción.** Para cada archivo, anotá qué código va a contestar el servidor y si va a tardar.
5. Comprobá con `python3 enviar.py uno.txt`, y lo mismo con los otros dos. `enviar.py` no sabe HTTP: manda el archivo tal cual y lee hasta que el servidor cierra. Con `uno.txt`, compará cuándo llegó el último byte y cuándo terminó la conexión. ¿Quién tendría que haberse dado cuenta de que la respuesta ya estaba completa, y con qué dato?

Sin Linux: **salidas A**.

**Para retomar:** guardá los tres archivos y la tabla de predicciones.

## 2. Dos mensajes, una conexión (40 min)

1. Escribí `tres.txt`: los pedidos de `/horario`, `/precio` y otra vez `/horario`, uno pegado al otro. Solo el último lleva la cabecera `Connection: close`. Anotá cuántas líneas vacías tiene que haber y dónde.
2. **Antes de mandarlo**, calculá en qué byte van a empezar la segunda respuesta y la tercera. La salida de `uno.txt` te sirve para medir las cabezas; el cuerpo de `/horario` es `Abre a las 9`.
3. Comprobá con `python3 enviar.py tres.txt --guardar tres.bin`. Después cortá en los dos lugares que calculaste, cambiando `N` por cada número:

   ```sh
   tail -c +N tres.bin | head -n 1
   ```

   `tail -c +N` muestra desde el byte N. ¿Qué tiene que aparecer si acertaste? Para la tercera, probá también con uno menos. ¿Qué error de cuenta da ese corte?
4. Mirá la primera terminal. ¿Cuántas conexiones y cuántos pedidos anotó el servidor para `tres.txt`? Ahora hacelo con `curl`, que sí sabe HTTP. Predecí los dos números que va a mostrar y comprobalo:

   ```sh
   curl -sS --noproxy '*' -w ' [conexiones nuevas: %{num_connects}]\n' http://127.0.0.1:8012/precio http://127.0.0.1:8012/horario
   ```

5. Escribí `lista.txt`, un pedido de `/lista` con `Connection: close`, y mandalo. Pasá cada tamaño a decimal y sumá el contenido. ¿Por qué `enviar.py` dice que llegaron más bytes? Mirá a los cuántos segundos llegó el último byte: el servidor hace una pausa de dos décimas después de cada chunk. ¿Qué parte de la lista tendría un programa que deja de leer después de una décima sin recibir nada?

Sin Linux: **salidas B**.

**Para retomar:** guardá tus cuentas y la línea del registro del servidor en la que te basás. Podés cerrar el servidor hasta la parte 4.

## 3. Una conexión para separar (35 min)

1. Corré `bash preparar.sh`. Deja en `trabajo/` una conexión con varias respuestas, distinta para cada número de ronda, y no usa la red. Sin Linux: **ronda 12**, en las salidas guardadas.
2. En `trabajo/conexion.txt` marcá, a mano o en una copia, dónde empieza y dónde termina cada respuesta, y con qué regla. La conexión se cerró después del último byte.
3. En `trabajo/respuestas.txt` escribí una línea por respuesta: código, bytes de contenido que llegaron y `completo` o `incompleto`. No cuentes los tamaños de los chunks ni el `\r\n` que sigue a cada uno; el `\n` de adentro de un chunk sí es contenido.
4. **Antes de comprobar**, anotá qué línea te da más dudas y por qué. Corré `bash check.sh`. Dice qué revisar, no la respuesta. También acepta `complete` e `incomplete`. Si algo no coincide, volvé a la regla que usaste antes de cambiar el número. Para probar un corte, `conexion.bin` tiene los mismos bytes sin los `\r\n` escritos y sirve con `tail -c`.
5. ¿Alguna línea parece el comienzo de una respuesta y no lo es? Explicá qué dato lo decide.

**Para retomar:** guardá la conexión marcada, tus líneas y el número de ronda.

## 4. ¿De qué lado está la falla? (40 min)

Con `servidor.py` abierto, definí en la segunda terminal esta función. `--resolve` le da a `curl` la dirección del nombre, como si DNS ya hubiera contestado; `--max-time 3` corta a los tres segundos, y `-w` muestra a los cuántos segundos se conectó:

```sh
pedir() {
    curl -sS -i --noproxy '*' --max-time 3 --resolve "ferreteria.test:$1:127.0.0.1" \
        -w '\n[conexión: %{time_connect} s]\n' "http://ferreteria.test:$1$2"
    echo "[salida: $?]"
}
```

En el 8012 está la ferretería; en el 8013, el mostrador, que es un intermediario; el 8014 no contesta, y en el 8015 no hay nadie. El 8014 se arma con un comportamiento de Linux: en otro sistema puede dar otra cosa.

**Antes de empezar**, `pedir 8012 /precio` tiene que dar 200 y salida 0. Si da 7, el servidor está cerrado: se cierra solo a los 90 minutos. Volvé a abrirlo. Si cortás y abrís otra terminal, definí `pedir` de nuevo.

**La tabla, antes de probar.** Una fila por pedido y cuatro columnas: hasta qué momento se llega (nombre, conexión o respuesta), qué código de salida va a dar `curl`, quién contesta, si alguien contesta, y qué queda descartado.

1. `curl -sS -i --noproxy '*' --max-time 3 http://ferreteria.test:8012/precio; echo "[salida: $?]"`, sin darle la dirección
2. `pedir 8015 /precio`
3. `pedir 8014 /precio`
4. `pedir 8012 /lenta`
5. `pedir 8012 /preciso`
6. `pedir 8012 /cortada`
7. `pedir 8013 /deposito`
8. `pedir 8013 /falla`

Comprobá cada fila, y mirá en la otra terminal si el pedido llegó y a quién. El servidor anota cada pedido cuando termina de atenderlo: el de `/lenta` aparece recién a los 15 segundos. Después contestá:

- Dos filas salen con un mismo código distinto de 0. ¿Qué dato las separa? Otras tres salen con 0: ¿qué dato separa a esas?
- Dos filas dan un 5xx. En cada una, ¿qué programa tuvo el problema? ¿Qué línea del registro lo muestra?
- ¿En qué fila mirar solo el código de estado te haría dar por buena una respuesta que no lo es?
- Si la fila 1 te da algo distinto de 6, leé el texto del error. Con 28 y `Resolving timed out`, tu servidor DNS no contestó a tiempo: sigue siendo una falla del nombre. Si no, puede ser que tu DNS conteste con una dirección propia para los nombres que no existen. Anotalo: ¿con quién se conectó `curl`?

Sin Linux: **salidas C**.

Al terminar, cerrá el servidor con Ctrl-C.

**Para retomar:** guardá la tabla con las casillas en las que fallaste.

## 5. El informe de Iván (30 min)

Las dos vías hacen esta parte igual, en papel. Caso ficticio.

En el consultorio de Nora, la tablet de la sala muestra los turnos. La tablet pide a `turnos.test`, que es la máquina `recepcion`. Ahí hay un intermediario: contesta `/avisos` él mismo, y `/hoy` se lo pide al programa de turnos, en el puerto 8080 de la máquina `archivo` (10.20.8.9), que está en otra red del consultorio.

Hoy la tablet no muestra los turnos. Iván hizo estas pruebas entre las 10:00 y las 10:20, repitió cada una varias veces y siempre le dio lo mismo. En ese rato nadie cambió nada. La tabla resume los datos del caso, escritos para la clase; no son salidas de un programa.

| | Desde | Qué pidió | Qué obtuvo |
| --- | --- | --- | --- |
| A | la tablet | `http://turnos.test/hoy` | 504, `Server: recepcion`; anuncia 48 bytes y llegan 48 |
| B | `recepcion` | `http://10.20.8.9:8080/hoy` | `curl` sale con 28; el tiempo de conexión es 0 |
| C | `recepcion` | `http://10.20.8.9:8099/` | `curl -v` sale con 7, enseguida, y dice `Connection refused`. Una captura en `archivo` muestra llegar el intento y salir el rechazo |
| D | `archivo` | `http://127.0.0.1:8080/hoy` | 200; anuncia 300 bytes y llegan 300 |
| E | `archivo` | `ss -ltn` | Se aceptan conexiones en `0.0.0.0:8080`; en el 8099 no hay nada |
| F | la tablet | `http://turnos.test/avisos` | 200; anuncia 90 bytes y llegan 60; `curl` sale con 18 |

Este es su informe:

1. «Un 504 es un error de red: la tablet no llega bien a `recepcion`. Hay que revisar el wifi de la sala.»
2. «`archivo` está apagada o no sabe cómo devolver los paquetes a `recepcion`: por eso B se queda sin respuesta.»
3. «El programa de turnos funciona cuando se le pide desde su propia máquina.»
4. «Los avisos andan bien: F dio 200.»
5. «Con reiniciar el programa de turnos se arregla.»

Entregá:

- un dictamen de cada punto del informe: qué prueba lo sostiene o lo contradice;
- entre qué dos programas se corta `/hoy` y en qué momento: nombre, conexión o respuesta;
- qué causa explica **todas** las pruebas de `/hoy`, y qué causas descartás con cada una;
- la próxima prueba que harías, y qué esperás ver según dónde esté el problema;
- qué no podés saber con esta evidencia.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin Linux

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3 y curl 8.5.0. Con otra versión de `curl` el texto de un error puede cambiar; el código de salida, no. Los tiempos cambian en cada corrida. De las salidas A se sacó la primera parte, que repite el pedido; de las C, las cabeceras `Content-Type` y algunas líneas vacías.

**Salidas A.** Con `uno.txt`, `sin-final.txt` y `sin-host.txt`:

```text
--- llegaron 117 bytes
HTTP/1.1 200 OK\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Content-Length: 17\r\n
\r\n
Caño: 4200 pesos
--- último byte: 0.0 s; fin de la conexión: 5.0 s (la cerró el servidor)
```

```text
--- llegaron 153 bytes
HTTP/1.1 408 Request Timeout\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Content-Length: 21\r\n
Connection: close\r\n
\r\n
El pedido no terminó
--- último byte: 5.0 s; fin de la conexión: 5.0 s (la cerró el servidor)
```

```text
--- llegaron 150 bytes
HTTP/1.1 400 Bad Request\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Content-Length: 22\r\n
Connection: close\r\n
\r\n
No entiendo ese pedido
--- último byte: 0.0 s; fin de la conexión: 0.0 s (la cerró el servidor)
```

**Salidas B.** Con `tres.txt` llegaron 360 bytes: las respuestas de la lectura 1, en el orden de tus pedidos y con `Connection: close` solo en la última. La de `/lista` es la de la lectura 2: llegaron 190 bytes, y el último, a los 0.6 s. Los cortes, el registro del servidor y `curl`:

```text
con 113: HTTP/1.1 200 OK
con 230: HTTP/1.1 200 OK
con 229: sHTTP/1.1 200 OK

[ferreteria] conexión 4: abierta
[ferreteria] conexión 4, pedido 1: GET /horario -> 200
[ferreteria] conexión 4, pedido 2: GET /precio -> 200
[ferreteria] conexión 4, pedido 3: GET /horario -> 200
[ferreteria] conexión 4: la cierra el servidor

Caño: 4200 pesos [conexiones nuevas: 1]
Abre a las 9 [conexiones nuevas: 0]
```

**Ronda 12**, armada con `ronda.py`:

```text
HTTP/1.1 200 OK\r\n
Content-Length: 101\r\n
\r\n
Si la caja muestra esto:\r\n
\r\n
HTTP/1.1 500 Internal Server Error\r\n
Content-Length: 0\r\n
\r\n
avisale a Marta.HTTP/1.1 200 OK\r\n
Content-Length: 10\r\n
\r\n
Cupla: 640HTTP/1.1 204 No Content\r\n
\r\n
HTTP/1.1 200 OK\r\n
Transfer-Encoding: chunked\r\n
\r\n
a\r\n
Codo: 950\n
\r\n
14\r\n
Llave de paso: 7800\n
\r\n
0\r\n
\r\n
HTTP/1.1 200 OK\r\n
Transfer-Encoding: chunked\r\n
\r\n
16\r\n
Cinta de teflón: 900\n
\r\n
a\r\n
Tapa: 310\n
\r\n
```

**Salidas C.** Las ocho filas de la parte 4, en orden:

```text
1  curl: (6) Could not resolve host: ferreteria.test
   [salida: 6]

2  curl: (7) Failed to connect to ferreteria.test port 8015 after 0 ms: Couldn't connect to server
   [conexión: 0.000000 s]
   [salida: 7]

3  curl: (28) Connection timed out after 3002 milliseconds
   [conexión: 0.000000 s]
   [salida: 28]

4  curl: (28) Operation timed out after 3002 milliseconds with 0 bytes received
   [conexión: 0.000137 s]
   [salida: 28]

5  HTTP/1.1 404 Not Found
   Server: ferreteria
   Content-Length: 26

   No hay nada con ese nombre
   [conexión: 0.000106 s]
   [salida: 0]

6  curl: (18) transfer closed with 21 bytes remaining to read
   HTTP/1.1 200 OK
   Server: ferreteria
   Content-Length: 40

   Oferta del día: ca
   [conexión: 0.000125 s]
   [salida: 18]

7  HTTP/1.1 502 Bad Gateway
   Server: mostrador
   Content-Length: 48

   El mostrador no pudo hablar con el otro servidor
   [conexión: 0.000077 s]
   [salida: 0]

8  HTTP/1.1 500 Internal Server Error
   Server: ferreteria
   Content-Length: 24
   Via: 1.1 mostrador

   No se pudo leer la lista
   [conexión: 0.000078 s]
   [salida: 0]
```

El registro del servidor para las filas 7 y 8:

```text
[mostrador] conexión 2: abierta
[mostrador] no pudo hablar con el puerto 8015: Connection refused
[mostrador] conexión 2, pedido 1: GET /deposito -> 502
[mostrador] conexión 2: la cerró el cliente
[mostrador] conexión 3: abierta
[ferreteria] conexión 12: abierta
[ferreteria] conexión 12, pedido 1: GET /falla -> 500
[ferreteria] conexión 12: la cierra el servidor
[mostrador] conexión 3, pedido 1: GET /falla -> 500
[mostrador] conexión 3: la cerró el cliente
```

> **Fuente:** «Mensajes HTTP», de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es), se enlaza para leer. Las opciones y los códigos de salida, del [manual de curl](https://curl.se/docs/manpage.html). Que `.test` está reservado para pruebas, del §6.2 del [RFC 6761](https://www.rfc-editor.org/rfc/rfc6761.html). Los dos solo se enlazan. El laboratorio y los casos son propios.
