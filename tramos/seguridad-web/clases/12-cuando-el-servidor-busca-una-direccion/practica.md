# A qué se conecta el taller

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, la guía de OWASP y la documentación de Python. Sirven para buscar cómo se escribe algo, no para que te den las reglas o las pruebas hechas. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 185 minutos en siete partes, sin contar la instalación. El mejor lugar para cortar es al terminar la parte 3: hasta ahí es la lista de proveedores, y después viene el caso en que no hay lista.

**No se usa internet.** El taller trae una red simulada: un DNS y una conexión que contestan con datos fijos y **anotan a qué dirección se habría conectado** el servidor. Los nombres terminan en `.example`, un final [reservado para ejemplos](https://www.rfc-editor.org/rfc/rfc2606.html). No pruebes estos enlaces en una aplicación ajena: sin autorización escrita, no es parte de esta práctica ni está bien.

**Qué necesitás.** Una terminal, un editor de texto y Python 3.10 o posterior. Hace falta conexión una sola vez, para instalar Flask, la herramienta con la que está escrita la aplicación.

**Los archivos.** Bajá el repositorio y copiá la carpeta inicial. Después armá un **entorno virtual**: una carpeta, `.venv`, donde se instala Flask sin tocar el Python de tu sistema.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/12-cuando-el-servidor-busca-una-direccion/inicial taller12
cd taller12
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`cp -R` copia una carpeta con todo lo que tiene adentro. `-m venv .venv` crea el entorno, y `. .venv/bin/activate` lo activa en esa terminal. `pip` es el instalador de Python, y `requirements.txt` dice qué versión de Flask instalar. Si cerrás la terminal, volvé a la carpeta y repetí solo la línea que activa.

Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. En Windows, creá el entorno con `py -m venv .venv`, activalo con `.venv\Scripts\activate` y después escribí `python` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `taller/enlaces.py` | Las dos funciones con la falla. Es el único programa que vas a cambiar |
| `taller/red.py` | La red simulada. No se toca |
| `direcciones.py` | Muestra qué dice `ipaddress` de nueve direcciones. No necesita Flask |
| `explorar.py` | Prueba trece enlaces y muestra a qué se conectó. No necesita Flask |
| `apoyo.py` | Arma un taller de prueba. Lo usan las pruebas |
| `pruebas/test_modelo.py` | Dos pruebas de modelo, que fallan, y tres controles del uso común |
| `pruebas/test_enlaces.py` | Acá van las tuyas |
| `servir.py` | Optativo: abre el taller en el navegador, también con la red simulada |

El caso, las cuentas y los datos son ficticios. Ana es clienta y Tomás repara. En `enlaces.py`, `traer_ficha` trae la ficha de un repuesto desde el enlace que pega Tomás. `abrir_pagina` es la herramienta del agente: abre el último enlace de los comentarios, que puede ser de Ana. El agente es simulado, no hay ningún modelo.

De la red simulada vas a usar esto:

| Función | Qué hace |
| --- | --- |
| `red.abrir(enlace)` | Un cliente común: busca el nombre, se conecta, sigue redirecciones y lee todo |
| `red.resolver(nombre)` | Una lista con las direcciones de ese nombre. Con una dirección, da la misma |
| `red.conectar(direccion, nombre, ruta, segundos)` | Se conecta a **esa** dirección y pide la ruta. No busca el nombre ni sigue redirecciones. `segundos` vale para cada espera |
| `red.reloj()` | Los segundos que pasaron desde que arrancó la red simulada, no desde tu pedido. El taller usa la misma red para todos los pedidos |
| `separar(enlace)` | Da cuatro valores: esquema, nombre, puerto y ruta |

`conectar` devuelve una respuesta. `respuesta.codigo` es 200 si salió bien y 302 si es una redirección. `respuesta.leer()` da el pedazo que llegó, de 1024 bytes como mucho, y `b""` cuando no queda nada.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `No module named 'flask'`: el entorno no está activado, o falta instalar.
- `No module named 'apoyo'` o `'taller'`: no estás en la carpeta `taller12`.
- `ensurepip is not available`: en Ubuntu y Debian, el módulo `venv` se instala aparte, con el paquete `python3-venv`.
- `IndentationError` o `SyntaxError`: mirá la línea que indica y la anterior.
- `conectar pide una dirección IP`: le pasaste el nombre en el primer lugar.
- Si una prueba dice `ERROR` y no `FAIL`, se cortó antes de comparar: leé el último renglón de ese bloque.

**Si no podés instalar Flask,** hacé con `direcciones.py` y `explorar.py` todo lo que se pide, que andan sin él, y escribí igual las pruebas. Para lo que falta, compará con las salidas de la solución. En tu informe anotá «leído» en lo que no corriste.

## 1. Qué dirección es pública (30 min)

Leé, en inglés:

- «Case 1» y «Case 2», en la [guía de SSRF de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html). Salteá los ejemplos en Java y Ruby, y lo del token en «Case 2».
- [is_global](https://docs.python.org/3/library/ipaddress.html#ipaddress.IPv4Address.is_global) y [is_private](https://docs.python.org/3/library/ipaddress.html#ipaddress.IPv4Address.is_private), en la documentación de `ipaddress`.

Contestá con tus palabras:

1. En «Case 1», ¿cómo pide comparar los nombres? ¿Qué forma de comparar prohíbe?
2. ¿Una lista de nombres frena sola el *DNS rebinding*? ¿Qué más pide?
3. En «Case 2», ¿qué direcciones del nombre hay que revisar y a cuál hay que conectarse?
4. ¿En qué bloque dan falso las dos, `is_private` e `is_global`?

Ahora leé `direcciones.py`. **Predicción:** para cada una de las nueve direcciones, escribí si es pública y qué va a decir `is_global`. Corré `python3 direcciones.py` y compará. ¿En cuál `is_global` no alcanza para decidir?

Las direcciones `192.31.196.x` y `2620:4f:8000::x` son de bloques que IANA registra como alcanzables por internet, para un servicio del DNS. Acá hacen de «página pública» porque las reservadas para documentación, como `203.0.113.7`, dan falso.

Si las páginas no abren, contestá con las lecturas y anotá que no lo cotejaste.

**Para retomar:** guardá las respuestas y la salida.

## 2. Qué pasa hoy (25 min)

`explorar.py` prueba estos enlaces, y usa una red nueva para cada uno:

| | Enlace | Qué hay detrás |
| --- | --- | --- |
| A | `https://fichas.repuestos.example/pantalla-6` | el proveedor de repuestos |
| B | `https://127.0.0.1/panel` | la propia máquina |
| C | `https://192.168.1.20/panel` | un equipo de la red del taller |
| D | `https://[fd12:3456:789a::5]/panel` | un equipo de la red del taller, por IPv6 |
| E | `https://[::ffff:127.0.0.1]/panel` | una IPv4 escrita como IPv6 |
| F | `https://224.0.0.1/` | multicast |
| G | `https://apunta.example/` | un nombre con la dirección `192.168.1.20` |
| H | `https://mixto.example/` | un nombre con dos: `192.31.196.20`, que no contesta, y `192.168.1.20` |
| I | `https://cambia.example/` | la primera consulta da `192.31.196.30`; las siguientes, `127.0.0.1` |
| J | `https://fichas.repuestos.example/vieja` | redirige a `https://127.0.0.1/panel` |
| K | `file:///taller/taller.db` | la base del taller |
| L | `https://pesada.example/` | una página de 2 millones de bytes |
| M | `https://lenta.example/` | un pedazo de 1024 bytes cada 4 segundos; son 30 |

La simulación solo conoce estas páginas y las de las pruebas. Con cualquier otra dirección, aunque sea pública de verdad, como `8.8.8.8`, contesta el panel interno: no la uses para juzgar tu regla.

1. **Predicción.** Armá una tabla con tres columnas: enlace, a qué dirección se conecta hoy y a cuál tendría que conectarse. Completala para los trece.
2. Corré `python3 explorar.py ficha`. Compará. `python3 explorar.py agente` da lo mismo, porque las dos funciones hacen lo mismo.
3. ¿En cuáles llegó el servidor adonde no debía? ¿Hay alguno que hoy no hace daño y te preocupa igual?

**Para retomar:** guardá la tabla y la salida en `antes.txt`.

## 3. La lista de proveedores (30 min)

Las fichas son siempre de `fichas.repuestos.example`. Entonces hay lista.

1. Leé `pruebas/test_modelo.py`. `self.taller.ficha(enlace)` hace lo que haría Tomás, y `self.taller.agente(enlace)` deja el enlace en un comentario de Ana y le pide al agente que lo abra. Las dos dan un resultado con `codigo`, `texto`, `conexiones`, `adentro`, `bytes` y `segundos`. `adentro` son las conexiones que no fueron a una dirección pública de la simulación.
2. En `pruebas/test_enlaces.py`, **antes de tocar `enlaces.py`**, escribí dos pruebas para la ficha:
   - que con `https://blog.example/limpieza` y con `https://fichas.repuestos.example.otro.example/` el código sea 400 y no haya **ninguna** conexión;
   - que con el enlace J no se conecte a nada de adentro.

   Para probar varios enlaces en una misma prueba usá `with self.subTest(enlace):` adentro del `for`. Así, si uno falla, los demás se prueban igual.
3. Corré las pruebas y guardá la salida:

   ```sh
   python3 -m unittest discover -s pruebas 2> antes-lista.txt
   ```

   `discover -s pruebas` busca los archivos de esa carpeta que empiezan con `test` y corre sus pruebas. `2>` manda al archivo la salida de errores, que es donde escribe `unittest`.
4. Cambiá `traer_ficha`: si el nombre no está en la lista, `raise Rechazado("...")`. Si está, seguí usando `red.abrir`. La página contesta 400 y no dice qué regla lo frenó.
5. **Predicción.** De los trece enlaces, ¿cuáles siguen llegando adentro? Corré `python3 explorar.py ficha` y las pruebas.

Te va a quedar en rojo una prueba de la ficha. Está bien: es la que muestra qué no resuelve la lista. Se arregla en la parte 5.

**Para retomar:** guardá `enlaces.py`, tus pruebas y las dos salidas. Anotá cuál quedó en rojo y por qué.

## 4. Sin lista: revisar y conectarse (45 min)

El agente tiene que poder abrir páginas que nadie anotó. Estas son las reglas:

| Regla | Detalle |
| --- | --- |
| Esquema y puerto | Solo `https`, en el puerto 443 |
| Direcciones | Todas las del nombre tienen que ser públicas: `is_global`, y no multicast. Si es una IPv4 escrita como IPv6, se mira la IPv4 |
| Conexión | A una dirección revisada, de la misma consulta |
| Redirecciones | No se siguen. Solo sirve el código 200 |
| Rechazo | `raise Rechazado("...")`. No se devuelve una página vacía |

1. Escribí una prueba para el agente que recorra los enlaces C a K y pida que `adentro` esté vacío. Corré las pruebas y guardá la salida en `antes-agente.txt`. **Predicción:** ¿cuál de los nueve pasa antes del arreglo?
2. Primer intento. En `enlaces.py`, escribí `es_publica(texto)` y una función `revisar(red, enlace)` que aplique las dos primeras reglas. En `abrir_pagina`, llamá a `revisar` y después a `red.abrir(enlace)`.
3. **Predicción.** ¿Qué enlaces siguen llegando adentro? Corré `python3 explorar.py agente`. Tienen que quedar dos. Explicá por qué la revisión no los vio. Si te quedan más, arreglá eso primero.
4. Segundo intento. Escribí `abrir_publica(red, enlace)`: que `revisar` devuelva lo que hace falta y que la conexión use `red.conectar`. Que `abrir_pagina` la llame.
5. Corré `explorar.py` y las pruebas. ¿Qué pasa ahora con `cambia.example`? ¿Está bien que no se rechace?

**Si te trabás:** `ip_address(texto)` da un objeto, y `.version` es 4 o 6. `.ipv4_mapped` existe solo en las de versión 6, y vale `None` si no hay una IPv4 adentro. Para leer la respuesta ya tenés `leer_todo`.

**Para retomar:** guardá `enlaces.py` y las salidas.

## 5. Los topes, y otra vez las fichas (20 min)

1. Escribí una prueba para `pesada.example` y otra para `lenta.example`, con el agente. Las dos se rechazan. La primera no lee más de 200 000 bytes y la segunda no tarda más de 20 segundos de la simulación. Para «no más de», `self.assertLessEqual(valor, máximo)`. Correlas y guardá la salida en `antes-topes.txt`.
2. Agregá los topes a `abrir_publica`: 100 000 bytes y 10 segundos **en total**, medidos con `red.reloj()`. Si se pasa, `Rechazado`. **Predicción:** ¿alcanza con pasarle 10 a `conectar`?
3. Ahora `traer_ficha`: dejá la lista y cambiá `red.abrir` por `abrir_publica`. Tiene que pasar la prueba que había quedado en rojo.
4. Corré todas las pruebas y guardá la salida en `despues.txt`.

**Para retomar:** guardá `enlaces.py` y la salida.

## 6. La tabla y el verificador (15 min)

1. Corré `explorar.py` con `ficha` y con `agente`, y completá la tabla de los trece enlaces. La regla es la que decidió:

   | Enlace | Se conectaba a | Ahora, con `ficha` | Ahora, con `agente` | Regla |
   | --- | --- | --- | --- | --- |

2. **Rompelo a propósito.** Sacá una regla, corré las pruebas y mirá si falla alguna. Volvé a ponerla.
3. Corré el verificador desde `taller12`, con el entorno activado:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/12-cuando-el-servidor-busca-una-direccion/check.sh .
   ```

   En Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\12-cuando-el-servidor-busca-una-direccion\comprobar.py .`

El verificador trabaja sobre una copia. Le pide a tu aplicación enlaces comunes y enlaces que no conoce. Después la cambia por versiones con un defecto, de a uno, y con cada una tiene que fallar alguna de tus pruebas. Un «Todo bien» no dice que tu tabla y tus explicaciones estén bien.

**Para retomar:** guardá la tabla y la salida del verificador.

## 7. Sin ayuda: la foto del club (20 min)

En papel. Caso ficticio. Un club de astronomía arma una galería. Cada socio pega el enlace de una foto y el servidor la trae. Las funciones `separar`, `red` y `leer_todo` son como las de la práctica:

```python
def traer_foto(red, enlace):
    esquema, nombre, puerto, ruta = separar(enlace)
    if esquema != "https" or puerto != 443:
        raise Rechazado("esquema o puerto")
    direccion = red.resolver(nombre)[0]
    if ip_address(direccion).is_private:
        raise Rechazado("dirección interna")
    respuesta = red.conectar(direccion, nombre, ruta, 5)
    if respuesta.destino is not None:
        return red.abrir(respuesta.destino)
    return leer_todo(respuesta)
```

`respuesta.destino` es la dirección a la que manda una redirección, o `None`. `[0]` es la primera de la lista. Llegan estos enlaces, todos con `https`:

| | Nombre | Qué contesta el DNS | Qué hay |
| --- | --- | --- | --- |
| A | `uno.example` | `192.31.196.40` | una foto |
| B | `dos.example` | `192.168.0.9` y `192.31.196.40`, en ese orden | una foto en la segunda |
| C | `tres.example` | `192.31.196.40` y `192.168.0.9`, en ese orden | una foto en la primera |
| D | `cuatro.example` | `100.64.0.9` | un equipo de la red del club |
| E | `cinco.example` | `192.31.196.40` la primera vez y `127.0.0.1` las siguientes | una foto en la primera |
| F | `seis.example` | `192.31.196.40` | una redirección a `https://192.168.0.9/` |

Quien lo escribió anotó: «Nos conectamos a la misma dirección que revisamos, así que el servidor no puede llegar a nada interno. Lo único flojo es que mira solo la primera dirección del nombre: eso es lo que hay que arreglar».

Entregá:

- a qué dirección se conecta con cada uno, de A a F, y si está bien;
- un dictamen de la nota: qué parte es cierta y qué conclusión no se sigue;
- qué líneas cambiarías, por cuáles, y qué dejarías como está;
- qué dos pruebas escribirías primero;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
