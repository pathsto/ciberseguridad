# Dos defensas contra un pedido ajeno

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, las páginas de MDN y de OWASP que se nombran, y la documentación de Flask y de Python. Sirven para buscar cómo se escribe algo, no para que te den las pruebas o el arreglo hechos. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 185 minutos en siete partes. Podés cortar al terminar cualquiera; el mejor lugar para partirla en dos días es después de la parte 3.

**Qué necesitás.** Una terminal, un editor de texto, un navegador y Python 3.10 o posterior. Hace falta conexión una sola vez, para instalar Flask, la herramienta con la que está escrita la aplicación.

**Los archivos.** Bajá el repositorio y copiá la carpeta inicial. Después armá un **entorno virtual**: una carpeta, `.venv`, donde se instala Flask sin tocar el Python de tu sistema.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/10-un-pedido-que-no-quiso/inicial taller10
cd taller10
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` crea el entorno, y `. .venv/bin/activate` lo activa en esa terminal. `pip` es el instalador de Python, y `requirements.txt` dice qué versión de Flask instalar. En cada terminal nueva, volvé a la carpeta y repetí solo la línea que activa.

Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. En Windows, creá el entorno con `py -m venv .venv`, activalo con `.venv\Scripts\activate` y después escribí `python` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `taller/proteccion.py` | Las dos defensas, vacías: hoy dejan pasar todo. Es donde vas a escribir |
| `taller/cuenta.py` | Las rutas que cambian el correo y los avisos. Vas a cambiar una |
| `taller/templates/` | Las páginas. Vas a tocar `cuenta.html` y `marco.html` |
| `taller/ingreso.py` | Entrar, salir y la tabla de sesiones. No hace falta tocarlo |
| `servir.py` | Abre el taller en `http://127.0.0.1:8018` y anota qué trajo cada pedido |
| `otra_pagina.py` | Una página que no es del taller, en el puerto 8019 |
| `apoyo.py` | Un taller de prueba, con navegadores simulados que dicen de qué página sale cada pedido |
| `quien_pasa.py` | Manda el mismo cambio con cabeceras de distintos orígenes |
| `pruebas/test_origen.py` | Un control. Faltan tus pruebas |

El caso, las cuentas y los correos son ficticios. Los dos programas escuchan solo en tu máquina. Esta copia tiene fallas a propósito: no la publiques, y usá la otra página solo contra ella.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `No module named 'flask'`: el entorno no está activado en esa terminal, o falta instalar.
- `No module named 'apoyo'` o `'taller'`: no estás en la carpeta `taller10`.
- `Address already in use`: otro programa usa ese puerto. Casi siempre es otra copia de `servir.py` o de `otra_pagina.py` que quedó abierta: cortala con Ctrl y C.
- `ensurepip is not available`: en Ubuntu y Debian, el módulo `venv` se instala aparte, con el paquete `python3-venv`.
- Perdiste la contraseña de Ana: cortá `servir.py`, borrá `taller.db` y volvé a abrirlo. Arma una base nueva.
- `localhost:8019` no abre: probá con otro navegador, y si tampoco, usá las observaciones de la solución para esas filas.

**Si no podés instalar Flask,** leé los programas, escribí igual las predicciones, las pruebas y el arreglo, y compará con las salidas y las observaciones que trae la solución. En tu informe anotá «leído», no «ejecutado».

## 1. Qué manda el navegador (40 min)

1. Leé en inglés, en la página de [MDN sobre CSRF](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/CSRF), «Fetch metadata» y «Defense in depth: SameSite cookies». Anotá en qué dos condiciones una cookie `Lax` viaja en un pedido que sale de otro sitio.
2. Abrí una terminal para el taller y otra para la página ajena, las dos con el entorno activado:

   ```sh
   python3 servir.py
   ```

   ```sh
   python3 otra_pagina.py
   ```

   La primera vez, `servir.py` arma la base y muestra una contraseña al azar por cuenta. Copiala: no la vuelve a mostrar. Los programas quedan corriendo hasta que los cortes con Ctrl y C.
3. Entrá como `ana` en `http://127.0.0.1:8018`. Escribí la dirección así, con números: para el navegador, `localhost` es otro nombre y tiene otras cookies. Dejá abierta «Mi cuenta».
4. En otra pestaña, abrí `http://localhost:8019`. Tiene tres botones: un formulario, un enlace y un formulario mandado con `fetch`, la función con la que un script hace pedidos. Leé en `otra_pagina.py` qué manda cada uno.
5. **Predicción.** Completá las dos columnas que dicen «Predigo» antes de apretar nada. En «cookie» va si el navegador la manda.

   | Cookie | Página | Botón | Predigo: cookie | Predigo: ¿cambia? | Vi: cookie | Vi: Sec-Fetch-Site | Vi: ¿cambió? |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | `Lax` | `localhost:8019` | 1. formulario | | | | | |
   | `Lax` | `localhost:8019` | 2. enlace | | | | | |
   | sin el atributo, recién creada | `localhost:8019` | 1. formulario | | | | | |
   | sin el atributo, con más de dos minutos | `localhost:8019` | 1. formulario | | | | | |

6. Apretá el primer botón y mirá dos cosas: el renglón nuevo en la terminal de `servir.py`, y el correo en «Mi cuenta», después de recargarla. Volvé a abrir la otra página y probá el enlace. Entre una prueba y otra, dejá los avisos en «si». 303 quiere decir «andá a esta otra página»; no dice si algo cambió.
7. Ahora sin el atributo. Cortá `servir.py` y abrilo así:

   ```sh
   python3 servir.py --sin-samesite
   ```

   La cookie que ya tenés es la vieja. Apretá «Salir», entrá otra vez y, **antes de que pasen dos minutos**, mandá el formulario. Después esperá a que pasen más de dos minutos desde que entraste y mandalo de nuevo, sin volver a entrar. La hora está en cada renglón: contá desde el `POST /ingresar`.
8. Anotá el navegador y su versión. Está en «Acerca de», en el menú. ¿Por qué hace falta ese dato para que tu tabla sirva?

**Si tu navegador muestra algo distinto de lo que dice la solución, no lo corrijas.** Anotá lo que viste y con qué versión.

**Para retomar:** guardá la tabla y los renglones de `servir.py`, y cortá los dos programas.

## 2. El mismo sitio y otro origen (20 min)

1. Abrí otra vez los dos programas, `servir.py` sin opciones. Salí y volvé a entrar, para que la cookie lleve `SameSite=Lax`.
2. **Predicción.** La página ajena también contesta en `http://127.0.0.1:8019`. Es el mismo programa. ¿Va a viajar la cookie?

   | Cookie | Página | Botón | Predigo: cookie | Predigo: ¿cambia? | Vi: cookie | Vi: Sec-Fetch-Site | Vi: ¿cambió? |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | `Lax` | `127.0.0.1:8019` | 1. formulario | | | | | |
   | `Lax` | `127.0.0.1:8019` | 3. fetch | | | | | |

3. Probá los dos botones y completá. En el tercero, anotá también qué dice la página sobre la respuesta.
4. Explicá por qué `127.0.0.1:8019` y `127.0.0.1:8018` son el mismo sitio y dos orígenes. Apoyate en qué partes de la dirección compara cada palabra.
5. El taller no manda ninguna cabecera de CORS. Alguien dice: «entonces el navegador bloquea el pedido». ¿Qué renglón de tu tabla lo contradice? ¿Qué fue lo que sí impidió el navegador?

**Para retomar:** guardá la tabla y cortá los dos programas.

## 3. Ningún GET cambia datos (20 min)

Desde acá, para cada regla: **primero la prueba, después verla fallar y recién entonces el arreglo**.

1. Leé el control de `pruebas/test_origen.py` y corré:

   ```sh
   python3 -m unittest discover -s pruebas
   ```

   `unittest` viene con Python. `discover -s pruebas` busca los archivos de esa carpeta que empiezan con `test` y corre sus pruebas. Cada punto es una que pasó.
2. En `apoyo.py`, `ana.pedir(metodo, ruta, desde, **datos)` manda un pedido **siempre con la cookie**. `desde` es el juego de cabeceras de una página: `PROPIA`, si no decís otra cosa, `MISMO_SITIO` u `OTRO_SITIO`. ¿Por qué conviene probar el servidor con la cookie puesta, aunque un navegador a veces no la mande?
3. Escribí dos pruebas adentro de la clase `Origen`:
   - después de `self.ana.pedir("GET", "/avisos?recibir=no")`, los avisos de Ana siguen en `si`. `self.taller.guardado("ana", "avisos")` lee la base;
   - Ana puede cambiarlos con un `POST` a `/avisos`, que lleva `recibir` en el formulario. Sumale los campos ocultos, `**self.ana.ocultos("/avisos")`: hoy no hay ninguno, y te van a hacer falta en la parte 5.
4. **Predicción.** ¿Fallan las dos? Corrélas y guardá la salida:

   ```sh
   python3 -m unittest discover -s pruebas 2>> antes.txt
   ```

   `unittest` escribe por la salida de errores; `2>>` la agrega al final del archivo.
5. Arreglá la ruta en `taller/cuenta.py` y el enlace en `taller/templates/cuenta.html`, que pasa a ser un formulario. La ruta sigue siendo `/avisos`. En un formulario los datos llegan en `request.form`, y un botón con `name` y `value` manda ese valor.
6. Corré todo otra vez. Después buscá si hay otra ruta con `GET` que cambie datos.

**Para retomar:** guardá los archivos. Es un buen lugar para cortar.

## Las reglas del taller

| Qué se mira | Regla, para todo pedido que no sea `GET`, `HEAD` ni `OPTIONS` |
| --- | --- |
| De dónde salió | Si trae `Sec-Fetch-Site`, tiene que decir `same-origin`. Si no la trae, `Origin` tiene que ser el del taller. Si no trae ninguna de las dos, se rechaza |
| El token | Cada sesión tiene uno, al azar. Todo formulario de quien ya entró lo lleva, y tiene que ser el de esa misma sesión |
| Qué contesta | 403, y no cambia nada |

Al ingresar todavía no hay sesión ni token: ese formulario queda a cargo de la primera regla. Otra aplicación podría decidir otra cosa. Estas son las reglas de este taller y las que mira el verificador.

## 4. De dónde salió el pedido (35 min)

En esta parte todavía no hay token. Es a propósito: así ves qué frena esta defensa sola.

1. Corré `python3 quien_pasa.py > sin-defensas.txt`. `>` manda la salida a un archivo. ¿Por qué da lo mismo en las dos columnas?
2. Escribí la prueba. Tiene que mandar `/correo` y `/avisos` desde el mismo sitio, desde otro sitio, con `{"Origin": ...}` ajeno y sin `Sec-Fetch-Site`, y con `{}`, sin ninguna. Cada pedido espera un 403, y al final la base tiene que estar igual. Agregale a cada uno los campos ocultos de Ana: cuando exista el token, esos pedidos van a llevar **el correcto**. ¿Para qué sirve eso?
3. Escribí también lo que tiene que seguir andando: el formulario del taller sin `Sec-Fetch-Site` y con el `Origin` del taller.
4. Corrélas con `2>> antes.txt`. `with self.subTest(...)` deja que una prueba siga con el caso siguiente aunque uno falle.
5. Escribí `origen_propio` en `taller/proteccion.py`. `request.headers.get("Sec-Fetch-Site")` devuelve `None` si la cabecera no vino. `request.host_url` es la dirección del taller, con una barra al final. **Empezá con la regla del ejemplo de MDN,** que acepta `same-origin` y `same-site`.
6. **Predicción.** ¿Qué caso va a seguir pasando? Corré las pruebas y `python3 quien_pasa.py > regla-mdn.txt`. Explicá por qué ese ejemplo, que sirve donde se confía en todo el sitio, acá deja entrar a `127.0.0.1:8019`.
7. Cambiala por la regla del taller. Corré las pruebas y `python3 quien_pasa.py > solo-origen.txt`.
8. Comprobalo en el navegador, con `servir.py` y `otra_pagina.py`: el formulario ajeno desde los dos nombres, y el del taller, que tiene que andar.

**Para retomar:** guardá los archivos y las tres salidas.

## 5. Un token por sesión (35 min)

1. En la guía de [OWASP sobre CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), en inglés, leé «Synchronizer Token Pattern». Anotá tres condiciones que tiene que cumplir el token.
2. Escribí la prueba, con `/correo` y `/avisos`. Todos los pedidos salen de la página propia, así que la primera defensa los deja pasar. Van tres casos, y cada uno espera un 403:
   - **ausente:** sin campos ocultos;
   - **viejo:** los campos que tenía Ana antes de salir y volver a entrar;
   - **de otra sesión:** los que ve Bruno en su propia cuenta.

   Antes de mandar «viejo», comprobá que esos campos no estén vacíos. ¿Qué pasaría si no lo miraras y te olvidaras del campo en la plantilla?
3. Corrélas con `2>> antes.txt`.
4. Escribí `token_nuevo` y `token_correcto`. `secrets.token_urlsafe(32)` da 32 bytes al azar, escritos como texto. `g.sesion["token"]` es el de la sesión, y `request.form.get("token", "")`, el que llegó. Comparalos con `hmac.compare_digest`, que tarda lo mismo acierte o no; dale los dos valores con `.encode()`.
5. Agregá el campo a los formularios de `cuenta.html` y al de «Salir», que está en `marco.html`:

   ```html
   <input type="hidden" name="token" value="{{ token }}">
   ```

6. En `taller.db` quedó abierta la sesión de Ana de la parte 4, que nació con el token vacío. Si llega un formulario sin token, ¿son iguales? Decidí qué tiene que contestar `token_correcto`.
7. Corré las pruebas y guardá la salida en `despues.txt`, con `2> despues.txt`.
8. En el navegador, salí y volvé a entrar. Si «Salir» contesta 403, explicá por qué y borrá la cookie de `127.0.0.1` desde el navegador, o borrá `taller.db` con `servir.py` cortado. Después cambiá el correo desde «Mi cuenta».

**Para retomar:** guardá los archivos y `despues.txt`.

## 6. Qué frena cada una, y qué no frena ninguna (15 min)

1. **Predicción.** Volvé a poner la regla de MDN en `origen_propio`, ahora con el token puesto. ¿En qué columna de `quien_pasa.py` se va a notar? Corré `python3 quien_pasa.py > regla-mdn-con-token.txt` y explicá qué habrías creído si solo miraras la primera columna. Volvé a dejar la regla del taller.
2. En «Mi cuenta», abrí las herramientas del navegador con F12 y escribí en la consola:

   ```js
   document.querySelector("[name=token]").value.length
   ```

   Es código que corre en la página del taller. ¿Qué pudo leer? Si ese código mandara un pedido al taller, ¿con qué `Sec-Fetch-Site` saldría? Con eso, explicá por qué una falla de XSS, que deja correr un script ajeno en tu página, saltea las dos defensas. Algunos navegadores piden una confirmación antes de dejarte pegar en la consola: escribí la línea a mano.
3. Corré el verificador desde `taller10`, con el entorno activado:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/10-un-pedido-que-no-quiso/check.sh .
   ```

   En Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\10-un-pedido-que-no-quiso\comprobar.py .`

El verificador trabaja sobre una copia. Primero prueba tu aplicación con sus propios casos. Después le hace once cambios, de a uno, y con cada uno tiene que fallar alguna de tus pruebas: nueve deshacen una regla y dos rechazan de más. No abre un navegador ni mira tus tablas.

**Para retomar:** guardá la salida del verificador.

## 7. Sin ayuda: la biblioteca de herramientas (20 min)

En papel. Caso ficticio. Una biblioteca presta herramientas con una aplicación en `https://prestamos.example.org`. Los socios publican sus propias páginas, con el HTML y los scripts que quieran, en `https://foro.example.org`. La cookie de sesión lleva `Secure`, `HttpOnly`, `SameSite=Strict` y `Path=/`, y no lleva `Domain`. La aplicación no manda cabeceras de CORS. Esto es lo que corre antes de cada ruta:

```python
def origen_ok(pedido):
    if pedido.method == "GET":
        return True
    sitio = pedido.headers.get("Sec-Fetch-Site")
    if sitio is not None:
        return sitio != "cross-site"
    return pedido.headers.get("Origin", "").startswith("https://prestamos.example.org")


def token_ok(pedido, base):
    if pedido.method == "GET":
        return True
    fila = base.execute("SELECT 1 FROM sesiones WHERE token = ?",
                        (pedido.form.get("token", ""),)).fetchone()
    return fila is not None
```

Si una de las dos da `False`, contesta 403. Todas las sesiones tienen un token al azar, y ninguna lo tiene vacío. Las rutas son `GET /reservas/8/cancelar`, que cancela la reserva 8, y `POST /reservas/8/extender`, que la extiende. Las dos comprueban que la reserva sea de quien tiene la sesión. La 8 es de Nora, que tiene su sesión abierta en un navegador actual. Dante es otro socio, con su propia sesión.

| | Qué pasa |
| --- | --- |
| A | Nora sigue un enlace a `/reservas/8/cancelar` que está en `https://otra.example.net` |
| B | Nora sigue el mismo enlace, que está en una página del foro |
| C | Una página del foro manda, desde el navegador de Nora, el formulario para extender, sin token |
| D | Igual que C, con el token que Dante ve en su propia sesión |
| E | Un script de una página del foro pide `/reservas` con `fetch`, con la cookie, para leer el token de Nora |
| F | Nora extiende la reserva desde la aplicación |

Quien la escribió anotó: «Con `SameSite=Strict` la cookie no sale en ningún pedido que arme otra página. Además mandamos el formulario desde el foro sin token y dio 403, así que las dos comprobaciones funcionan».

Entregá:

- para cada fila, si viaja la cookie de Nora, qué contesta cada comprobación y qué pasa con la reserva;
- los cambios que harías, y qué fila corrige cada uno;
- una falla de `origen_ok` que ninguna de las seis filas muestra, y el pedido con el que la probarías;
- un dictamen de la nota: qué parte es cierta y qué conclusión no se sigue;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
