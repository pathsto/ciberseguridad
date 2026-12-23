# Dos programas, un puerto y mensajes que se pierden

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, la [documentación de socket](https://docs.python.org/es/3/library/socket.html) y las páginas de manual. Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En las partes 5 y 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 200 minutos en seis partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

**Qué necesitás.** Una terminal de Linux, como la de tu máquina virtual de Arquitectura, y Python 3.10 o posterior (`python3 --version`). Hacé una carpeta, por ejemplo `~/redes07`, y trabajá ahí con dos terminales: una para la cocina y otra para el mostrador. Todo pasa por `127.0.0.1`: no sale nada de la máquina y no hace falta `sudo`.

**Si usás otro sistema,** los programas también deberían correr, pero en la parte 3 el resultado puede ser distinto: anotá cuál es tu sistema. `ss` es de Linux; sin él, salteá ese paso. **Si no podés correr Python,** escribí igual los programas y las predicciones, y compará con las salidas guardadas que trae la solución. Anotá «leído», no «ejecutado».

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `Address already in use`: otro programa tiene el puerto. Fijate si dejaste una cocina abierta y cerrala con Ctrl+C. Si no es tuya, usá otro número entre 20000 y 30000 en las dos terminales.
- `IndentationError` o `SyntaxError`: mirá la línea que indica y la anterior.
- El cliente queda en «tiempo agotado» cuando esperabas una respuesta: mirá si la cocina sigue abierta y si el puerto es el mismo. La cocina se cierra sola después de diez minutos sin mensajes.
- Para empezar limpio, cerrá la cocina con Ctrl+C y volvé a abrirla: la cuenta arranca de cero.

## 1. Qué identifica un puerto (25 min)

1. Leé en inglés [§5.1 de Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/udp.html), desde el principio hasta la figura 126. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Por qué no se usa el número de proceso para decir a quién va el mensaje?
   - ¿Por qué alcanza con 16 bits, si en Internet hay muchos más procesos?
   - ¿Cómo sabe el servidor el puerto del cliente? ¿Y el cliente el del servidor?
   - ¿Qué pasa con un mensaje que llega cuando la cola está llena?

   Si la página del libro no abre, seguí con los puntos 2 y 3, contestá estas preguntas con la lectura 1 y anotá que no las cotejaste con el libro.
2. Esta cabecera UDP se armó a mano para la clase, en hexadecimal, con el checksum sin completar:

   ```text
   c3 50   4e 27   00 13   ?? ??
   ```

   Separá los campos. Como ayuda, `0xc350` es 50000 y `0x4e27` es 20007. ¿Cuántos bytes de datos vienen después? ¿Cuál es el mensaje más largo que podría anunciar el campo Length, sin contar otros límites?
3. La cocina contesta `anotado, van 1`. Escribí los tres primeros campos de esa cabecera, en decimal.

**Para retomar:** guardá las cuatro respuestas y las dos cabeceras.

## 2. Dos programas que hablan (40 min)

1. Escribí a mano `servidor_1.py` y `cliente_1.py`, de la lectura 1. No los pegues: mientras los escribís, anotá al lado de cada línea que use `s` quién hace el trabajo, el programa o el kernel.
2. **Predicción.** Vas a abrir la cocina y a correr tres veces el mostrador. Anotá qué puerto de origen esperás en cada vez, si va a ser el mismo, y qué número va a decir la última respuesta.

   ```sh
   python3 servidor_1.py 20007               # terminal 1
   python3 cliente_1.py 20007 "a1 2 pizzas"  # terminal 2, tres veces
   ```

3. Con la cocina abierta, corré `ss -lunp 'sport = :20007'` en la terminal 2. `-u` elige UDP y `-l`, los sockets que esperan. ¿Qué parte de la salida dice el puerto y cuál, el programa? ¿Dónde está el puerto del mostrador?
4. **Predicción.** ¿Qué pasa en cada caso, con la cocina todavía abierta?
   - Abrís otra cocina en el mismo puerto: `python3 servidor_1.py 20007`.
   - Abrís un servidor web, que usa TCP, en el mismo número: `python3 -m http.server 20007 --bind 127.0.0.1`. Pedile algo con `curl -I http://127.0.0.1:20007/` desde otra terminal y volvé a correr el mostrador.

   Comprobalo. Cerrá el servidor web con Ctrl+C.
5. Con lo que viste, corregí esta frase: «el puerto 20007 es la cocina».

**Para retomar:** guardá los dos programas y las salidas. Cerrá la cocina.

## 3. Nadie escucha (35 min)

1. Completá `cliente_2.py`, de la lectura 2, y escribí por qué el envío va adentro del `try`.
2. Copiá `servidor_1.py` como `servidor_2.py`. Le vas a dar una **regla** para simular una pérdida. Así la pérdida pasa siempre en el mismo mensaje y podés repetir la prueba. Agregá la regla y un contador al principio:

   ```python
   regla = sys.argv[2] if len(sys.argv) > 2 else "normal"
   recibidos = 0
   ```

   y esto justo después de `recvfrom`, antes de sumar en `anotados`:

   ```python
               recibidos += 1
               if regla == "pierde-pedido" and recibidos == 1:
                   print("hago de cuenta que este pedido no llegó", flush=True)
                   continue
   ```

   El datagrama sí llegó: el servidor lo tira. Para el mostrador es igual que si se hubiera perdido en el camino.
3. **Predicción.** Completá la tabla antes de probar, con «respuesta», «rechazado» o «tiempo agotado» en cada casilla, y por qué:

   | Situación | `cliente_1.py`, sin conectar | `cliente_2.py`, conectado |
   | --- | --- | --- |
   | La cocina está cerrada | … | … |
   | Cocina con `pierde-pedido`, primer mensaje | … | … |
   | Cocina con la regla `normal` | … | … |

4. Comprobá las seis. Para la segunda fila, cerrá y volvé a abrir `python3 servidor_2.py 20007 pierde-pedido` antes de cada cliente: la regla solo vale para el primer mensaje que recibe.
5. ¿En qué filas da distinto según el cliente? Si solo tuvieras `cliente_1.py`, ¿qué causas no podrías separar? ¿Qué mirarías en la máquina de la cocina para separarlas?
6. La lectura contó que el manual udp(7) y el código del kernel no dicen lo mismo. ¿A cuál le da la razón tu primera fila? ¿Para qué sistemas vale lo que comprobaste?

**Para retomar:** guardá la tabla con las casillas en las que fallaste. Cerrá la cocina.

## 4. Pedido perdido, respuesta perdida (45 min)

1. Copiá `cliente_2.py` como `cliente_3.py` y hacelo insistir:
   - hasta **tres** envíos del mismo mensaje, con un segundo de espera cada uno;
   - si llega una respuesta, la muestra y termina con código de salida 0 (`sys.exit(0)`);
   - si se agota el tiempo o lo rechazan, lo escribe con el número de intento y sigue con el próximo. Después de un rechazo, que espere un segundo (`time.sleep(1)`);
   - si los tres fallan, lo dice y termina con código 1.
2. Agregale a `servidor_2.py` la regla `pierde-respuesta`: con el primer mensaje, **anota** el pedido, escribe que hace de cuenta que la respuesta se perdió y no contesta. ¿Dónde va, antes o después de sumar en `anotados`?
3. **Predicción.** Completá antes de probar:

   | Regla de `servidor_2.py` | Qué escribe `cliente_3.py`, renglón por renglón | Pedidos anotados al final |
   | --- | --- | --- |
   | `normal` | … | … |
   | `pierde-pedido` | … | … |
   | `pierde-respuesta` | … | … |

4. Comprobalo, con una cocina recién abierta para cada fila, y mandando siempre `"a1 2 pizzas"`.
5. Tapá la terminal de la cocina. Compará lo que escribió el mostrador en las dos últimas filas. ¿Hay algo ahí que te diga qué se perdió? Mirá el número de la respuesta: ¿serviría si hubiera otro mostrador?
6. Cambiá la espera de `cliente_3.py` de 1 a 3 segundos y repetí `pierde-respuesta`. Anotá antes qué esperás: ¿cambia algo?

   Después probá con otro mostrador. Abrí de nuevo la cocina, con `pierde-pedido`. En una tercera terminal dejá escrito `python3 cliente_1.py 20007 "b7 1 empanada"`, sin correrlo. Corré `cliente_3.py` con `a1 2 pizzas` y, mientras espera, corré el otro. Si no llegás a tiempo, volvé a abrir la cocina y repetí con una espera más larga.

   Compará lo que escribió `cliente_3.py` en las dos corridas y cuántas veces quedó anotado `a1` en cada una. Volvé a dejar la espera en 1.
7. Con la cocina cerrada, corré `cliente_3.py` y después `echo $?`. ¿Qué sabés en este caso sobre el pedido que no sabías con tres «tiempo agotado»?

**Para retomar:** guardá los dos programas, la tabla y las dos salidas del paso 6. Cerrá la cocina.

## 5. Sin ayuda: que no salgan cuatro pizzas (25 min)

Copiá `servidor_2.py` como `servidor_3.py` y cambialo para que un reintento no se anote dos veces.

- El mensaje es `ID PEDIDO`: hasta el primer espacio, el identificador. En `a1 2 pizzas`, el identificador es `a1`.
- La respuesta tiene que terminar con el número de pedidos anotados.
- Las tres reglas siguen funcionando igual.

`cliente_3.py` no cambia: ¿por qué ya cumple su parte? Antes de probar, anotá qué va a decir cada terminal con `pierde-respuesta`. Después comprobalo a mano y con el verificador:

```sh
git clone https://github.com/pathsto/ciberseguridad
sh ciberseguridad/tramos/redes/labs/07-puertos-udp/check.sh ~/redes07
```

El verificador abre tus programas en puertos libres de `127.0.0.1`, tarda menos de un minuto y dice qué falta. Si no podés bajarlo, probá a mano seis cosas: un pedido nuevo, el mismo identificador otra vez, el mismo texto con otro identificador, un identificador anterior después de otro pedido y las dos reglas de pérdida. Un «Todo bien» no dice que tus predicciones y tu explicación estén bien.

**Para retomar:** guardá tu programa y la salida del verificador. Cerrá la cocina.

## 6. Sin ayuda: el riego del vivero (30 min)

En papel. Caso ficticio, con registros armados a mano para la clase.

Un teléfono le manda a un controlador `ID regar 5`, que riega cinco minutos más. El controlador hace lo mismo que tu `servidor_3.py`: recuerda los identificadores en la memoria del proceso. El teléfono hace hasta tres intentos, y espera más antes del último. Esa mañana, la encargada quiso regar **cuatro veces: 20 minutos**.

```text
TELÉFONO
08:00:00  desde 41001  r1 regar 5   intento 1: tiempo agotado
08:00:01  desde 41001  r1 regar 5   intento 2: respuesta
08:10:00  desde 41001  r2 regar 5   intento 1: respuesta
08:20:00  desde 41001  r3 regar 5   intento 1: tiempo agotado
08:20:01  la encargada cierra la aplicación y la abre de nuevo
08:20:30  desde 52310  r4 regar 5   intento 1: respuesta
08:30:00  desde 52310  r5 regar 5   intento 1: tiempo agotado
08:30:01  desde 52310  r5 regar 5   intento 2: rechazado
08:30:02  la encargada anota: «lo rechazó, así que no regó»

CONTROLADOR
08:00:00  de 41001  r1  ordena regar 5
08:00:01  de 41001  r1  repetido
08:10:00  de 41001  r2  ordena regar 5
08:20:00  de 41001  r3  ordena regar 5
08:20:30  de 52310  r4  ordena regar 5
08:30:00  de 52310  r5  ordena regar 5
08:30:01  el programa se cierra por una falla
08:31:00  el programa arranca de nuevo
```

A las 08:32 el teléfono hace el tercer intento de `r5`. Entregá:

- cuántos minutos quiso la encargada con cada decisión, cuántos llevaba **ordenados** el controlador a las 08:31 y cuántos después de atender el intento de las 08:32. Contá órdenes, no agua;
- un dictamen de la nota de las 08:30:02;
- qué propondrías cambiar, con qué falla se arregla con cada cambio y qué falla queda;
- qué no podés saber con estos registros.

**Para retomar:** guardá la cuenta y tu dictamen antes de abrir la solución.
