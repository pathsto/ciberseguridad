# De la falla a la prueba, en las dos puertas

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, las guías de OWASP y la documentación de Flask y de Python. Sirven para buscar cómo se escribe algo, no para que te den las pruebas o el arreglo hechos. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 190 minutos en seis partes. Podés cortar al terminar cualquiera y seguir otro día.

**Qué necesitás.** Una terminal, un editor de texto y Python 3.10 o posterior. Hace falta conexión una sola vez, para instalar Flask, la herramienta con la que está escrita la aplicación.

**Los archivos.** Bajá el repositorio y copiá la carpeta inicial. Después armá un **entorno virtual**: una carpeta, `.venv`, donde se instala Flask sin tocar el Python de tu sistema.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/08-entrar-y-recuperar/inicial taller08
cd taller08
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` crea el entorno, y `. .venv/bin/activate` lo activa en esa terminal. `pip` es el instalador de Python, y `requirements.txt` dice qué versión de Flask instalar. Si cerrás la terminal, volvé a la carpeta y repetí solo la línea que activa.

Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. En Windows, creá el entorno con `py -m venv .venv`, activalo con `.venv\Scripts\activate` y después escribí `python` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo. Los minutos de cada parte no cuentan esta preparación.

| Archivo | Qué es |
| --- | --- |
| `taller/cuenta.py` | El ingreso y la recuperación. Las fallas están acá. Es el único archivo de la aplicación que hace falta cambiar |
| `taller/esquema.sql` | Las tablas. Mirá `restablecimientos` |
| `apoyo.py` | Arma un taller de prueba, con su base, su archivo de mensajes y su reloj simulado |
| `explorar.py` | Muestra lo que ve quien prueba con `ana` y con `nadie` |
| `pruebas/test_cuenta.py` | Tres pruebas hechas. Faltan las tuyas |
| `servir.py` | Optativo: abre el taller en el navegador |

El resto de `taller/` se ocupa de las sesiones, los permisos y las reparaciones. Funciona y no hace falta leerlo. Cada clase trae su propia copia del taller: no pases archivos de una a otra.

El caso, las cuentas y las claves son ficticios. `ana`, `bruno`, `tomas` y `carla` tienen cuenta; `nadie`, no. Los programas dicen `clave` donde los textos dicen contraseña.

En `cuenta.py` vas a encontrar estas piezas. Se usan como están:

| Pieza | Qué hace |
| --- | --- |
| `ahora()` | Los segundos que marca el reloj de la aplicación. En las pruebas, el simulado |
| `buscar_cuenta(nombre)` | La fila de esa cuenta, o `None` |
| `abierta()` | La conexión con la base. Lo que cambies se guarda con `con.commit()` |
| `dar_sesion(id)` | Abre la sesión y manda a la lista de reparaciones |
| `cortar_sesiones(id)` | Cierra las sesiones de esa cuenta |
| `escribir(para, texto)` | Agrega un mensaje al archivo, en lugar de mandar un correo |

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `No module named 'flask'`: el entorno no está activado, o falta instalar.
- `No module named 'apoyo'` o `'taller'`: no estás en la carpeta `taller08`.
- `ensurepip is not available`: en Ubuntu y Debian, el módulo `venv` se instala aparte, con el paquete `python3-venv`.
- `IndentationError` o `SyntaxError`: mirá la línea que indica y la anterior.
- `500` en lugar del código que esperabas, o una prueba que dice `ERROR`: la aplicación se cortó. El motivo está en las últimas líneas del mensaje.
- Si `pip` no puede descargar, seguí con las salidas guardadas, como se explica abajo.

**Si no podés instalar Flask,** leé los programas, escribí igual las predicciones, las pruebas y el arreglo, y compará con las salidas que trae la solución. En tu informe anotá «leído», no «ejecutado».

## 1. Qué ve quien prueba (25 min)

Leé, en inglés, «Authentication and Error Messages» y «Login Throttling» en la [guía de autenticación de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), y «URL Tokens» en la de [recuperación de contraseña](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html). Contestá con tus palabras:

1. ¿Por qué la primera versión del pseudocódigo revela algo aunque las dos ramas den el mismo mensaje?
2. ¿A qué conviene asociar la cuenta de fallos, y por qué no a la dirección IP?
3. ¿Cómo hay que armar la dirección del enlace?

Si las páginas no abren o no leés en inglés, contestá con las tres lecturas de la clase y la tabla de la parte 3, y anotá que no lo cotejaste. Con eso alcanza para seguir.

Ahora leé `taller/cuenta.py` entero. Después:

4. **Predicción.** `explorar.py` prueba con `ana` y con `nadie`. Para cada una, escribí qué código, qué aviso y cuántos hashes esperás al entrar con una clave equivocada y al pedir el enlace.
5. Corré `python3 explorar.py` y compará.
6. En el punto 4 de la salida, ¿de quién era el enlace y a quién le cambió la clave? Buscá en `cambiar_clave` la línea que lo permite.
7. Mirá el token del mensaje. ¿De qué está hecho? Si supieras a qué hora se pidió, ¿cuántos tendrías que probar?

**Para retomar:** guardá tus respuestas y la salida.

## 2. Igualar el ingreso (25 min)

1. Corré las pruebas que ya están:

   ```sh
   python3 -m unittest discover -s pruebas
   ```

   `discover -s pruebas` busca los archivos de esa carpeta que empiezan con `test` y corre sus pruebas. Una falla, y es la de la lectura 1. ¿En qué línea se corta?
2. Arreglá `entrar` para que las dos respuestas tengan el mismo código, `401`, la misma página y la misma cantidad de hashes. Vas a necesitar `import secrets` arriba.
3. **De a una.** Hacelo en tres pasos y corré las pruebas después de cada uno: primero el código, después el texto, después el hash. Anotá en qué línea se corta cada vez.
4. ¿Por qué `CLAVE_DE_NADIE` se calcula una sola vez, afuera de la función? ¿Qué contaría la prueba si se calculara adentro?

**Para retomar:** guardá `cuenta.py` y las tres salidas.

## 3. El límite, con un reloj simulado (50 min)

Estas son las reglas:

| Situación | Qué hace el servidor |
| --- | --- |
| Los tres primeros fallos seguidos | Contesta `401` |
| Después del tercer fallo | 30 segundos de espera. Cada fallo siguiente la duplica, hasta un tope de 900 |
| Un intento durante la espera | Contesta `429`, también con la clave buena. No calcula un hash, no suma un fallo y no alarga la espera |
| Justo al cumplirse la espera | Ya se puede probar |
| Alguien entra bien | Su cuenta de fallos vuelve a cero |
| El nombre no tiene cuenta | Exactamente lo mismo: se cuenta por el nombre escrito |

1. **Primero las pruebas.** En `pruebas/test_cuenta.py`, dentro de `Entrar`, escribí una por cada fila:

   | Prueba | Qué hace |
   | --- | --- |
   | La espera | Tres fallos de `ana`; el cuarto intento, con la clave **buena**, contesta 429 |
   | Iguales también después | Seis intentos seguidos con `ana` y con `nadie`; en cada uno, compara lo que se vio |
   | Crece y termina | Después de tres fallos y 30 segundos, otro fallo. A los 30 segundos todavía espera; a los 60, `ana` entra |
   | Los demás no esperan | `ana` tiene que esperar y `bruno` entra |

   `self.taller.entrar(nombre, clave)` devuelve lo que se vio; dos de esos resultados se comparan enteros con `assertEqual`. `self.taller.reloj.avanzar(segundos)` adelanta el reloj, y `CLAVES["ana"]` es la clave buena.
2. **Predicción.** Sin el límite, ¿cuáles van a fallar y cuáles van a pasar? Corré las pruebas y guardá la salida:

   ```sh
   python3 -m unittest discover -s pruebas 2> antes-limite.txt
   ```

   `unittest` escribe por la salida de errores. `2>` la manda al archivo.
3. Hay dos que pasan sin que haya límite. ¿Cuáles, y para qué sirven entonces?
4. Escribí el límite en `cuenta.py`. Alcanza con un diccionario que guarde, para cada nombre escrito, cuántos fallos van y hasta qué segundo hay que esperar. `fallos.get(nombre, (0, 0))` devuelve esos dos datos, o ceros si el nombre no está. Para guardar el diccionario en la aplicación y que cada taller de prueba tenga el suyo:

   ```python
   def fallos():
       return current_app.extensions.setdefault("fallos", {})
   ```

5. Corré las pruebas hasta que pasen todas y guardá la salida en `despues-limite.txt`.
6. **Rompelo a propósito.** Hacé que solo se cuenten los fallos si la cuenta existe. ¿Qué prueba falla, y en qué intento? Volvé a dejarlo como estaba.
7. Alguien prueba la contraseña `taller2027` una sola vez con cada una de 500 cuentas. ¿Cuántas veces contesta 429 tu aplicación? Escribí dos medidas que sí servirían y qué deja pasar cada una.

**Para retomar:** guardá `cuenta.py`, `test_cuenta.py` y las dos salidas.

## 4. El enlace (55 min)

| Situación | Qué hace el servidor |
| --- | --- |
| Alguien pide un enlace | Contesta `200` y la misma página, exista o no la cuenta. Solo si existe, guarda una fila y escribe un mensaje |
| El token | Sale de `secrets`, con 16 bytes o más. En la base queda su hash: `huella(token)`, en `taller/ingreso.py`, calcula el SHA-256 |
| La dirección | Sale de `current_app.config["DIRECCION"]` |
| El enlace sirve | Durante 30 minutos y una sola vez, para la cuenta de la fila guardada, diga lo que diga el formulario |
| El enlace no sirve | Contesta `400` y no cambia nada. `enlace_malo()` ya está hecha |
| La clave nueva es corta | Contesta `400` y el enlace sigue sirviendo |
| La clave cambia | Dejan de servir los demás enlaces de esa cuenta, se cortan sus sesiones y se borra su espera |

1. **Primero las pruebas**, dentro de `Recuperar`:

   | Prueba | Qué comprueba |
   | --- | --- |
   | Iguales al pedir | `ana` y `nadie` ven lo mismo, y hay un solo mensaje, para `ana@correo.example` |
   | La dirección | Con la cabecera `{"Host": "otro.example"}`, el enlace empieza igual que siempre |
   | A la vista | El token del enlace no está en ninguna fila |
   | Usado | La segunda vez no cambia la clave |
   | Vencido | 31 minutos después no cambia la clave |
   | De otra cuenta | Con el enlace de `ana` y `bruno` en el formulario, la clave de `bruno` sigue siendo la suya |

   Tenés `pedir_enlace(nombre, cabeceras)`, `mensajes()`, que da una lista de diccionarios con `para` y `texto`, `enlace()`, que da la dirección del último mensaje, `restablecimientos()`, que da las filas guardadas, y `restablecer(enlace, nombre, clave)`. La clave nueva puede ser `NUEVA`. Que no cambió se mira **entrando**: el código del formulario es lo que la aplicación dice que hizo.
2. **Predicción.** ¿Cuántas fallan? Corré y guardá la salida en `antes-enlace.txt`. Podés cortar acá: guardá `test_cuenta.py` y la salida, y seguí otro día con el arreglo.
3. Arreglá `pedir_enlace`, `buscar_enlace` y `cambiar_clave`. Si preferís, de a una prueba por vez.
4. Para que valga una sola vez hay que **gastar** el enlace en la misma operación que cambia la clave, antes del `commit`. Podés borrar la fila. `DELETE FROM restablecimientos WHERE huella = ?` devuelve un resultado con `rowcount`, la cantidad de filas que borró: si no es 1, otro pedido lo usó recién.
5. Corré todo, guardá la salida en `despues-enlace.txt` y volvé a correr `explorar.py`. Compará con la salida de la parte 1.

**Optativo.** `python3 servir.py` abre el taller en `http://127.0.0.1:8018`, solo para tu máquina, y muestra una clave al azar para cada cuenta. Los enlaces quedan en `mensajes.jsonl`. Se corta con Ctrl y C. Fijate que la terminal muestra cada dirección pedida, con el token: por eso conviene que venza pronto y que sirva una sola vez.

**Para retomar:** guardá `cuenta.py`, `test_cuenta.py` y las salidas.

## 5. El verificador y lo que falta (15 min)

1. Corrélo desde `taller08`, con el entorno activado:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/08-entrar-y-recuperar/check.sh .
   ```

   En Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\08-entrar-y-recuperar\comprobar.py .`

   Trabaja sobre una copia. Primero le manda pedidos propios a tu aplicación. Después le hace quince cambios, de a uno, y cada cambio tiene que hacer fallar alguna de tus pruebas. Un «Todo bien» no dice que tus predicciones y tus explicaciones estén bien.
2. Escribí tres cosas que tus pruebas **no** muestran sobre el ingreso o la recuperación de este taller. Por lo menos una tiene que ser sobre el tiempo.

**Para retomar:** guardá la salida y tu lista.

## 6. Sin ayuda: el club de ajedrez (20 min)

En papel. Caso ficticio. Un club tiene su propia aplicación. `irene` es socia; `nadie`, no. `buscar` devuelve la ficha de una socia o `None`; `comprobar` calcula un hash y dice si la contraseña coincide, y `huella` calcula el SHA-256. Los tokens salen de `secrets`.

```python
fallos = {}
enlaces = {}  # huella del token -> a quién pertenece y cuándo vence


def entrar(escrito, clave, ahora):
    cantidad, hasta = fallos.get(escrito, (0, 0))
    if ahora < hasta:
        return 429
    socia = buscar(escrito.strip().lower())
    guardada = socia["clave"] if socia else CLAVE_DE_NADIE
    coincide = comprobar(guardada, clave)
    if socia and coincide:
        fallos.pop(escrito, None)
        return 200
    cantidad += 1
    espera = min(60 * 2 ** (cantidad - 3), 1800) if cantidad >= 3 else 0
    fallos[escrito] = (cantidad, ahora + espera)
    return 401


def cambiar_clave(token, nueva, ahora):
    enlace = enlaces.get(huella(token))
    if enlace is None or ahora > enlace["vence"]:
        return 400
    if len(nueva) < 15:
        del enlaces[huella(token)]
        return 400
    enlace["socia"]["clave"] = hash_de(nueva)
    return 200
```

`.strip()` saca los espacios de las puntas y `.lower()` pasa todo a minúsculas. Cada renglón empieza de cero, los pedidos van uno por segundo y los enlaces están recién pedidos:

| | Qué se manda |
| --- | --- |
| A | Cuatro claves equivocadas con `irene` |
| B | Cuatro claves equivocadas con `nadie` |
| C | Una clave equivocada con `irene`, otra con `Irene`, otra con `IRENE` y otra con `irene` y un espacio al final |
| D | El enlace de Irene con una clave de 5 letras y, después, el mismo enlace con una clave de 20 |
| E | El enlace de Irene con una clave de 20 letras y, después, el mismo enlace con otra de 20 |

Quien lo escribió anotó: «Al entrar, una socia y una persona cualquiera reciben los mismos códigos, también después de varios fallos. Nadie puede probar cuatro claves seguidas contra una socia. Y cada enlace sirve una sola vez, porque se borra».

Entregá:

- los códigos que devuelve cada renglón;
- un dictamen de cada una de las tres frases de la nota, con el renglón que la sostiene o la refuta;
- el cambio mínimo para cada falla, y la prueba que la mostraría;
- qué no podés saber sobre la recuperación con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
