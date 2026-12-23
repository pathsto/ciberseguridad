# Buscar un token propio

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Solo con tokens tuyos.** Los fabricás vos, en tu computadora, y no abren ninguna cuenta. Probar tokens contra un sistema ajeno no es parte de esta práctica y, sin autorización escrita, no se hace.

**Qué necesitás.** Python 3.8 o más nuevo y un editor de texto simple. No se instala ninguna biblioteca. Si no podés usar Python, hacé las cuentas igual, escribí las predicciones y usá las salidas guardadas del final; anotá «leído» y no «ejecutado».

## 1. Contar a mano (35 min)

1. Completá en una hoja la tabla del final de la segunda lectura y decidí los tres casos del final de la tercera. Los vas a comparar con la solución.
2. Calculá cuántos valores hay para probar en cada caso, y entre qué dos cantidades de bits cae. Usá que 10 bits son 1.024 y que cada bit más duplica:
   - la hora en segundos, sabiendo que el pedido se hizo entre las 9:00:00 y las 9:09:59;
   - la hora en segundos, sabiendo solo el día;
   - un número de cliente de cinco cifras, del 00000 al 99999.
3. Abrí el [RFC 4086](https://www.rfc-editor.org/rfc/rfc4086.html), en inglés, y leé el [§3.4](https://www.rfc-editor.org/rfc/rfc4086.html#section-3.4) y el [§6.1.1](https://www.rfc-editor.org/rfc/rfc4086.html#section-6.1.1). Es de 2005 y sus ejemplos son viejos; el razonamiento sirve igual. *Seed* es semilla y *adversary*, quien ataca. Contestá:
   - Según el §3.4, ¿por qué un reloj que muestra microsegundos puede aportar menos de lo que promete?
   - El §6.1.1 pone una condición sobre lo que quien ataca puede averiguar y otra sobre la semilla. ¿Cuáles son?
   - ¿Qué les pasa a los 128 bits del token del taller, dicho con las palabras del §6.1.1?

Si la página no abre, seguí con la parte 2 y anotá que ese punto quedó sin hacer.

**Para retomar:** guardá las cuentas y las tres respuestas.

## 2. Correr un programa en tu computadora (25 min)

Si ya usaste la terminal y `import`, hacé los pasos igual: son cortos.

1. **Abrí una terminal**, la ventana donde se escriben órdenes. En macOS es la aplicación Terminal; en Windows, PowerShell; en Linux, Terminal. Escribí `python3 --version` y Enter. Tiene que contestar `Python 3.` y un número desde 8. En Windows puede ser `py --version`; si es así, usá `py` donde acá dice `python3`. Si no lo encuentra, o si Windows abre una tienda, se baja de [python.org](https://www.python.org/downloads/). Si macOS te ofrece instalar herramientas de desarrollo, cancelá y bajalo también de ahí. Después de instalarlo, abrí una terminal nueva.
2. **Conseguí el laboratorio.** En [github.com/pathsto/ciberseguridad](https://github.com/pathsto/ciberseguridad), el botón «Code» ofrece «Download ZIP». Descomprimilo. Si usás Git, alcanza con `git clone --depth 1 https://github.com/pathsto/ciberseguridad`.
3. **Entrá en la carpeta** del laboratorio. La orden `cd` cambia de carpeta. Escribí `cd` y un espacio, arrastrá a la terminal la carpeta `tramos/criptografia/labs/02-tokens-que-no-se-adivinan` y apretá Enter. Comprobalo con `ls`, que muestra los archivos: tiene que estar `fabrica.py`.
4. **Leé `fabrica.py`** con tu editor. No le hagas doble clic: abrí primero el editor y buscá el archivo desde ahí. Tiene dos funciones. `import random` pide el módulo y `random.Random(semilla)` arma un generador que parte de esa semilla. No hace falta entender `format`: escribe el número con dígitos hexadecimales. ¿Qué función recibe un dato y cuál no? ¿Qué te dice eso?
5. **La predicción.** Vas a llamar tres veces a `con_semilla`, con 5, con 5 y con 6. ¿Cuáles van a ser iguales? ¿El de 6 se va a parecer al de 5?
6. Escribí `python3` y Enter, sin nada más. Aparece `>>>`: ahora cada línea que escribas es Python y se ejecuta al apretar Enter.

   ```python
   from fabrica import con_semilla, con_secrets
   con_semilla(5)
   con_semilla(5)
   con_semilla(6)
   con_secrets()
   con_secrets()
   exit()
   ```

   `from fabrica import …` busca el archivo `fabrica.py` en esa carpeta y trae las funciones. `exit()` vuelve a la terminal.

**Si algo falla:** `No such file or directory` quiere decir que la terminal está en otra carpeta: repetí el paso 3. `ModuleNotFoundError: No module named 'fabrica'` es lo mismo, visto desde Python: salí con `exit()` y repetí el paso 3. Y una trampa para después: nunca le pongas `random.py` o `secrets.py` a un archivo tuyo. `import` encontraría el tuyo en lugar del de Python.

**Para retomar:** guardá los cinco tokens y tu respuesta sobre las dos funciones.

## 3. El token de la hora (40 min)

1. Corré `python3 preparar.py`. Crea `trabajo/busqueda.py`, el único archivo que vas a cambiar.
2. Abrilo y mirá la función `buscar`. Está casi hecha. `range(desde, hasta + 1)` da todos los números enteros desde `desde` hasta `hasta`: el segundo valor de `range` no entra, y por eso se le suma 1. `None` quiere decir «nada». Falta el caso en que lo encuentra: **escribí un `if`** que compare el token de esa semilla con el buscado y, si son iguales, devuelva la semilla y los intentos. Para devolver dos cosas se las separa con una coma, como en la última línea de la función. Tiene que quedar adentro del `for`.
3. Guardá y corré `python3 comprobar.py`. Las cuatro líneas de `buscar` tienen que decir `bien`. Las tres de `bits` van a decir `MAL`: son de la parte 5. Si una de `buscar` dice `MAL`, leé qué esperaba, corregí y repetí.
4. Leé `generar.py`. Con `python3 generar.py segundos` fabrica un token con la hora de ese instante. La palabra que va después del nombre del archivo se llama **argumento**. El programa muestra también una hora aproximada, redondeada para abajo a la media hora. `time.time()` da la hora como una cantidad de segundos contados desde 1970: por eso es un número de diez cifras.
5. Corré `python3 generar.py segundos` y copiá las dos líneas.
6. **La predicción.** Vas a buscar desde una hora antes de la hora aproximada hasta una hora después. Restale y sumale 3.600: esos son `desde` y `hasta`. ¿Cuántos intentos hace falta permitir como máximo? Como sabés que la hora se redondeó para abajo a la media hora, ¿entre qué intento y cuál tiene que aparecer? ¿Cuánto creés que va a tardar?
7. Buscalo, con tus valores:

   ```sh
   python3 buscar.py segundos TOKEN DESDE HASTA
   ```

   ¿El intento cayó donde dijiste?
8. **Con un dato mejor.** Elegí `desde` y `hasta` para probar solo los segundos posibles de esa media hora. ¿Cuántos son? Predecí el intento exacto en el que va a aparecer, a partir de la semilla que ya encontraste, y comprobalo.

**Para retomar:** guardá tu función, el token, las dos búsquedas y tus predicciones.

## 4. Lo que no aparece (30 min)

1. Corré `python3 generar.py secrets`. Mirá este token al lado del de la parte 3. Sin saber de dónde salió cada uno, ¿podrías decir cuál es el bueno?
2. **La predicción.** ¿Qué va a contestar la misma búsqueda, de una hora antes a una hora después? ¿Cuántos intentos va a hacer? Comprobalo con `python3 buscar.py segundos …`.
3. Corré `python3 generar.py milisegundos`. También usa `random` y la hora, ahora en milésimas de segundo. Repetí la búsqueda **por segundos**, de una hora antes a una hora después. Antes, escribí qué esperás.
4. Compará los resultados de los puntos 2 y 3. ¿Alguno te dice cuál de los dos tokens se puede adivinar?
5. Ahora buscá el token del punto 3 con `python3 buscar.py milisegundos …`, dando `desde` y `hasta` en segundos y solo para la media hora posible. El programa prueba las 1.000 milésimas de cada segundo. ¿Cuántos candidatos son? Partí de lo que tardó la parte 3 y estimá cuánto puede tardar. Comprobalo. Si pasa de cinco minutos, cortalo con Ctrl-C y usá la salida guardada.
6. Escribí en dos columnas qué demuestra y qué no demuestra que el token de `secrets` no haya aparecido. Usá el resultado del punto 3 como argumento. ¿Dónde mirarías para saber si un token está bien hecho?

**Para retomar:** guardá los dos tokens, las tres búsquedas y las dos columnas.

## 5. Cuatro formatos (25 min)

1. En `trabajo/busqueda.py`, completá `bits(simbolos, largo)`. Un código de `largo` caracteres elegidos entre `simbolos` tiene `simbolos ** largo` valores: `**` es la potencia. `math.log2(x)` contesta a qué potencia hay que elevar 2 para llegar a `x`: esos son los bits. Corré `python3 comprobar.py`: las siete líneas tienen que decir `bien`.
2. Estos son los cuatro formatos que evalúa el taller. En todos, el token se usa una sola vez y vence a los 15 minutos:

   | | Cómo se fabrica | Ejemplo |
   | --- | --- | --- |
   | A | Seis dígitos, cada uno con `secrets` | `402917` |
   | B | `secrets.token_urlsafe(16)`: 16 bytes al azar, escritos con 22 caracteres | `Z4DgYfQV-4E_TJ7IykZYfg` |
   | C | SHA-256 de la hora del pedido en segundos: 64 dígitos hexadecimales | `8894…` y 60 más |
   | D | Ocho caracteres, cada uno elegido con `secrets` entre 26 letras minúsculas y 10 dígitos | `t4mz09qe` |

3. **A mano primero:** ordenalos del más fácil al más difícil de adivinar, para alguien que sabe cómo se fabrican y conoce la hora con una hora de margen para cada lado.
4. Calculá los bits de cada uno. Un byte son 8 bits. ¿En cuál no podés usar `bits(simbolos, largo)` con los caracteres que se ven? ¿Por qué? Para usar tu función, abrí `python3` y escribí `from trabajo.busqueda import bits`.
5. Con la regla de la tercera lectura, decidí para cada formato si sirve **en un enlace que trae solo el token** y si sirve **como código que se escribe junto con la cuenta**, con un tope de 100 fallos. Son ocho decisiones, cada una con su razón.

**Para retomar:** guardá la tabla con los bits y las ocho decisiones.

## 6. La propuesta del ticket (20 min)

En papel, sin ayuda y sin Python. Caso ficticio.

El taller quiere un token más fácil de leer por teléfono. La propuesta es un enlace así:

```text
https://cuenta.taller.test/recuperar?t=BDN-20261223-04817-QXZM
```

- `BDN` es fijo. `20261223` es la fecha del pedido. `04817` es el número de reparación: está impreso en el ticket que se lleva cada cliente.
- `QXZM` son cuatro letras mayúsculas, de 26 posibles, elegidas con `secrets`.
- El enlace vence a las 24 horas y sirve una sola vez.
- La página acepta hasta 100 fallos por cada número de reparación y después anula el enlace. Pedir otro enlace no reinicia esa cuenta.

Quien lo revisó escribió: «El token tiene 23 caracteres. Probé 10.000 enlaces al azar, cambiando todos los caracteres, y no entró ninguno. Usa `secrets`, vence y sirve una vez. Aprobado».

Entregá tu dictamen para el taller, con las cuentas que lo sostienen, y el cambio más chico que lo dejaría aprobado.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

---

Cuando termines, pegá tus cuentas, tu función, las búsquedas, las ocho decisiones y el dictamen. Después podés abrir la resolución de referencia.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido el 23 de diciembre de 2026 en macOS con Python 3.14.3. Los tiempos cambian de una computadora a otra. No las abras antes de escribir tu predicción.

**Parte 2.** Los tres primeros salen iguales en tu máquina si usa el mismo generador; los dos últimos, no:

```text
con_semilla(5)  5bc8fbbcbde5c0994164d8399f767c45
con_semilla(5)  5bc8fbbcbde5c0994164d8399f767c45
con_semilla(6)  14a03569d26b949692e5dfe8cb1855fe
con_secrets()   369b402392ae7c3a517bfac65d5667c9
con_secrets()   f0d4235a8a85a9fad951414ad824d26e
```

**Parte 3:**

```text
$ python3 generar.py segundos
token:           3870a237ed18fd659bd4fb83552f474b
hora aproximada: 1798047000
$ python3 buscar.py segundos 3870a237ed18fd659bd4fb83552f474b 1798043400 1798050600
Apareció con la semilla 1798047348 en el intento 3949
Tardó 0.04 segundos
$ python3 buscar.py segundos 3870a237ed18fd659bd4fb83552f474b 1798047000 1798048799
Apareció con la semilla 1798047348 en el intento 349
Tardó 0.0 segundos
```

**Parte 4:**

```text
$ python3 generar.py secrets
token:           280e24f15a182cf0413e3de09887dbc0
hora aproximada: 1798047000
$ python3 buscar.py segundos 280e24f15a182cf0413e3de09887dbc0 1798043400 1798050600
No apareció. Intentos: 7201
Tardó 0.06 segundos
$ python3 generar.py milisegundos
token:           387f737d9c16da068af416509fdbf20d
hora aproximada: 1798047000
$ python3 buscar.py segundos 387f737d9c16da068af416509fdbf20d 1798043400 1798050600
No apareció. Intentos: 7201
Tardó 0.05 segundos
$ python3 buscar.py milisegundos 387f737d9c16da068af416509fdbf20d 1798047000 1798048799
Apareció con la semilla 1798047349300 en el intento 349301
Tardó 2.73 segundos
```

> **Fuente:** la lectura es de los §§3.4 y 6.1.1 del [RFC 4086](https://www.rfc-editor.org/rfc/rfc4086.html). Las funciones, de la documentación de Python: [random](https://docs.python.org/es/3/library/random.html), [secrets](https://docs.python.org/es/3/library/secrets.html) y [time](https://docs.python.org/es/3/library/time.html). Todos solo se enlazan. El laboratorio y los casos son propios.
