# Que el servidor pueda cortar la sesión

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, la guía de sesiones de OWASP y la documentación de Flask, de Python y de MDN. Sirven para buscar cómo se escribe algo, no para que te den las pruebas o el arreglo hechos. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 180 minutos en siete partes. Podés cortar al terminar cualquiera; el mejor lugar para partirla en dos días es después de la parte 3.

**Si ya armaste una tabla de sesiones,** por ejemplo en Desarrollo de software y web, prepará los archivos, corré los programas de la parte 1 sin hacer la lectura y empezá por la parte 2.

**Qué necesitás.** Una terminal, un editor de texto y Python 3.10 o posterior. Hace falta conexión una sola vez, para instalar Flask, la herramienta con la que está escrita la aplicación.

**Los archivos.** Bajá el repositorio y copiá la carpeta inicial. Después armá un **entorno virtual**: una carpeta, `.venv`, donde se instala Flask sin tocar el Python de tu sistema.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/09-la-sesion/inicial taller09
cd taller09
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` crea el entorno, y `. .venv/bin/activate` lo activa en esa terminal. `pip` es el instalador de Python, y `requirements.txt` dice qué versión de Flask instalar. Si cerrás la terminal, volvé a la carpeta y repetí solo la línea que activa.

Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. En Windows, creá el entorno con `py -m venv .venv`, activalo con `.venv\Scripts\activate` y después escribí `python` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

Los minutos de cada parte no cuentan esta preparación.

| Archivo | Qué es |
| --- | --- |
| `taller/sesion_firmada.py` | La sesión de Flask, en una cookie firmada. Es la que usa la aplicación al empezar |
| `taller/sesion_tabla.py` | La sesión en una tabla. Funciona y le faltan reglas: es donde vas a escribir |
| `taller/ingreso.py` | Las rutas para entrar, salir y cambiar la contraseña. Vas a cambiar un renglón |
| `taller/__init__.py` | La configuración. Vas a cambiar dos renglones |
| `apoyo.py` | Un taller de prueba con base temporal, un reloj que se adelanta y navegadores que se copian |
| `ver_cookie.py` | Lee la cookie firmada sin la clave |
| `momentos.py` | Prueba una copia de la cookie en ocho momentos |
| `pruebas/test_sesion.py` | Dos controles. Faltan tus pruebas |
| `servir.py` | Optativo: abre el taller en el navegador, con la configuración local |

Flask llama a `reconocer` antes de cada pedido y a `terminar` después; las dos están en `ingreso.py`. La primera usa `leer` y la segunda, `escribir_cookie`. `g` es un lugar para anotar datos mientras dura ese pedido, y `current_app.config` es la configuración.

El caso, las cuentas y los datos son ficticios. Los programas mandan pedidos a la aplicación sin abrir ningún puerto.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `No module named 'flask'`: el entorno no está activado, o falta instalar.
- `No module named 'apoyo'` o `'taller'`: no estás en la carpeta `taller09`.
- `ensurepip is not available`: en Ubuntu y Debian, el módulo `venv` se instala aparte, con el paquete `python3-venv`.
- `IndentationError` o `SyntaxError`: mirá la línea que indica y la anterior.
- Si `pip` no puede descargar, seguí con las salidas guardadas, como se explica abajo.

**Si no podés instalar Flask,** leé los programas, escribí igual las predicciones, las pruebas y las reglas, y compará con las salidas que trae la solución. En tu informe anotá «leído», no «ejecutado».

## 1. Una copia de la cookie firmada (30 min)

Leé dos textos en inglés: «Sessions», en el [Quickstart de Flask](https://flask.palletsprojects.com/en/stable/quickstart/#sessions), y «Session Expiration», hasta «Logout Button» incluido, en la [guía de sesiones de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Contestá con tus palabras:

1. Según Flask, ¿qué puede hacer con la cookie la persona que la tiene, y qué no?
2. Según OWASP, ¿en qué lado es obligatorio terminar la sesión?
3. ¿Qué no limita el vencimiento por falta de uso, si alguien ya tiene la cookie?

Si las páginas no abren o no leés en inglés, contestá con las lecturas de la clase y anotá que no lo cotejaste.

4. Leé `ver_cookie.py` y corré `python3 ver_cookie.py`. ¿Dónde aparece la clave con la que se firmó?
5. Mirá en `momentos.py` cómo se prepara cada uno de los ocho momentos. `navegador("ana")` es un navegador donde Ana ya entró, y `copiar()` arma otro con las mismas cookies.
6. **Predicción.** Completá la primera columna de esta tabla antes de correrlo. Las otras dos son para después:

   | Momento | Copia, con la cookie firmada | Copia, con la tabla como viene | Copia, con tus reglas |
   | --- | --- | --- | --- |
   | copiada antes de entrar | | | |
   | recién entró | | | |
   | 31 minutos sin uso | | | |
   | 8 horas y 1 minuto, con uso | | | |
   | salió | | | |
   | cambió la clave | | | |
   | cambió la clave en el teléfono | | | |
   | salió en el teléfono | | | |

7. Corré `python3 momentos.py` y guardá la salida en `firmada.txt`:

   ```sh
   python3 momentos.py > firmada.txt
   ```

   `>` manda la salida a un archivo. Miralo con el editor.
8. Después de «salió», el navegador de Ana no entra y la copia sí. ¿Qué cambió en cada uno?

**Para retomar:** guardá la tabla y `firmada.txt`.

## 2. La tabla, como viene (15 min)

1. Leé `taller/sesion_tabla.py` y la tabla `sesiones` en `taller/esquema.sql`. ¿Qué guarda el navegador y qué guarda la base?
2. En `taller/ingreso.py`, cambiá `sesion_firmada` por `sesion_tabla` en este renglón:

   ```python
   from . import sesion_firmada as sesion
   ```

3. **Predicción.** Completá la segunda columna. ¿Qué filas van a cambiar por el solo hecho de usar la tabla?
4. Corré `python3 momentos.py > tabla.txt` y compará con `firmada.txt`. La primera línea tiene que decir `sesion_tabla`.
5. Una fila empeoró. Explicá por qué con la cookie firmada no pasaba.

**Para retomar:** guardá `tabla.txt`.

## Las reglas del taller

Desde acá, para cada regla: **primero la prueba, después verla fallar y recién entonces el arreglo**. Una prueba que falla antes y pasa después muestra que mira esa regla.

| Momento | Regla |
| --- | --- |
| Al entrar | La persona recibe un identificador nuevo. El que tenía ese navegador deja de servir |
| Sin uso | La sesión termina si pasan más de 30 minutos entre un pedido y el siguiente |
| Tiempo total | Termina cuando pasan más de 8 horas desde que entró, aunque la use |
| Al salir | Termina la sesión de ese navegador, también para una copia. Los otros navegadores de la cuenta siguen |
| Al cambiar la contraseña | Terminan todas las sesiones de la cuenta, copias incluidas. Quien la cambió sigue adentro, con un identificador nuevo |
| La cookie, en producción | El nombre empieza con `__Host-`; lleva `Secure`, `HttpOnly`, `SameSite=Lax` y `Path=/`, y no lleva `Domain` |

Otra aplicación podría decidir otros tiempos, o cerrar todo al salir. Estas son las de este taller y las que mira el verificador.

En `sesion_tabla.py`, cambiá solo el contenido de `leer`, `entrar`, `salir`, `cambio_de_clave` y `escribir_cookie`. La tabla queda como está.

## 3. Un identificador nuevo al entrar (25 min)

1. En la guía de OWASP, leé «Renew the Session ID After Any Privilege Level Change». ¿Qué hay que hacer con el identificador anterior?
2. Leé los dos controles de `pruebas/test_sesion.py` y corré:

   ```sh
   python3 -m unittest discover -s pruebas
   ```

   `unittest` viene con Python. `discover -s pruebas` busca los archivos de esa carpeta que empiezan con `test` y corre sus pruebas. Cada punto es una que pasó.
3. Escribí la prueba, adentro de la clase `Sesion`. Un navegador sin cuenta pide una página y recibe su cookie; se copia; después entra Ana. Comprobá las dos cosas: que ella esté adentro y que la copia no. `assertTrue` y `assertFalse` esperan un valor verdadero y uno falso.
4. **Predicción.** ¿En qué línea va a fallar? Corré las pruebas y guardá la salida:

   ```sh
   python3 -m unittest discover -s pruebas 2>> antes.txt
   ```

   `unittest` escribe por la salida de errores; `2>>` la agrega al final del archivo. Tiene que decir `FAIL`, en la línea de la copia. Si dice `ERROR`, la prueba se cortó por otra cosa: corregila.
5. Arreglá `entrar` en `sesion_tabla.py`. `crear(cuenta_id)` arma una sesión nueva y guarda los cambios con `commit`. `g.sesion` es la fila que ya tenía este navegador, o `None`.
6. Corré todo otra vez. Los dos controles tienen que seguir pasando: Ana todavía llega a la página que quería.

**Para retomar:** guardá `sesion_tabla.py`, `test_sesion.py` y `antes.txt`. Es un buen lugar para cortar.

## 4. Dos vencimientos, sin esperar (30 min)

`self.taller.reloj.adelantar(31 * MINUTO)` adelanta la hora que ve la aplicación. No hay que esperar.

1. Escribí tres pruebas:
   - después de 29 minutos sin uso, Ana sigue adentro; después de otros 31, no;
   - con un pedido cada 20 minutos, sigue adentro a las 7 horas y 40, y ya no a las 8 horas y 1 minuto;
   - la que elijas para mostrar que una sesión vencida no impide volver a entrar.
2. **Predicción.** ¿Cuáles van a fallar? Correlas con `2>> antes.txt`.
3. Una prueba que adelanta 9 horas de golpe y ve que Ana no entra, ¿cuál de los dos vencimientos comprueba?
4. Arreglá `leer`. Ya están las constantes `SIN_USO` y `TOTAL`, y las columnas `creada` y `usada`. Una sesión vencida es como si no hubiera: `leer` devuelve `None`, y no actualiza `usada`.
5. Corré todo otra vez.

**Para retomar:** guardá los dos archivos.

## 5. Salir y cambiar la contraseña (30 min)

1. Escribí las pruebas de estos dos momentos. Para cada uno, decidí qué navegadores hacen falta: el que hace el cambio, una copia de ese, otro navegador de Ana y uno de Bruno. `ana.salir()` y `ana.cambiar_clave("ana")` mandan los pedidos.
2. Cada prueba tiene que mirar lo que se corta **y** lo que sigue abierto. ¿Qué arreglo malo pasaría si solo miraras lo que se corta?
3. **Predicción.** Escribí cuáles van a fallar y en qué línea. Correlas con `2>> antes.txt`.
4. Arreglá `salir` y `cambio_de_clave`. En `salir`, el cambio en la base necesita su `commit`: `con = abierta()`, y al final `con.commit()`.
5. Alguien propone borrar, al cambiar la contraseña, «todas las sesiones menos la mía». ¿Quién quedaría adentro?

**Para retomar:** guardá los dos archivos.

## 6. Lo que se le pide al navegador (25 min)

1. Completá una fila por atributo, con la lectura 3 o con [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) en MDN, en inglés:

   | Atributo | Qué limita | Un caso que no evita |
   | --- | --- | --- |

   Van `HttpOnly`, `Secure`, `SameSite=Lax` y el prefijo `__Host-`.
2. Escribí la prueba de producción. `Taller()` usa la configuración de `taller/__init__.py`, y `ana.recibidas` es la lista de cabeceras `Set-Cookie` que llegaron, cada una entera. Mirá la de entrar y la de salir. Para separar los atributos sirve `renglon.split("; ")`.
3. Escribí la prueba de la configuración local. `Taller(COOKIE_NOMBRE="sesion", COOKIE_SEGURA=False)` es la misma de `servir.py`: Ana tiene que poder entrar, sin `Secure` y todavía con `HttpOnly`.
4. Correlas con `2>> antes.txt`. Después arreglá `escribir_cookie` y los valores de `COOKIE_NOMBRE` y `COOKIE_SEGURA` en `taller/__init__.py`. `set_cookie` y `delete_cookie` aceptan `path`, `secure`, `httponly` y `samesite`. La cookie que borra lleva los mismos atributos: un navegador rechaza una `__Host-` sin `Secure` o sin `Path=/`, también si es para borrarla.
5. Corré las pruebas y guardá la salida en `despues.txt`, con `2> despues.txt`.
6. **Predicción.** Completá la última columna de la tabla de momentos. ¿En qué filas va a seguir entrando la copia? Corré `python3 momentos.py > reglas.txt` y compará.
7. **Rompelo a propósito.** Sacá una de tus reglas y corré las pruebas. ¿Falla la que esperabas? Volvé a ponerla.
8. Corré el verificador desde `taller09`, con el entorno activado. Puede tardar hasta un minuto:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/09-la-sesion/check.sh .
   ```

   En Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\09-la-sesion\comprobar.py .`

El verificador trabaja sobre una copia. Primero prueba tu aplicación con sus propios casos. Después le hace trece cambios, de a uno, y con cada uno tiene que fallar alguna de tus pruebas: diez deshacen una regla y tres cierran de más. Un «Todo bien» no dice que tus predicciones y tus explicaciones estén bien.

Tus pruebas miran la cabecera que manda el servidor. Lo que hace un navegador con ella no lo ves acá.

**Optativo.** `python3 servir.py` abre el taller en `http://127.0.0.1:8018`, solo para tu máquina, y muestra una contraseña al azar para cada cuenta. Usa la configuración local, escrita al principio del archivo. Se corta con Ctrl y C.

**Para retomar:** guardá los archivos, `despues.txt`, `reglas.txt` y la salida del verificador.

## 7. Sin ayuda: el estudio de grabación (25 min)

En papel. Caso ficticio. Un estudio de grabación reserva salas con una aplicación propia. Quiere que una sesión termine si pasa más de 1 hora sin uso o más de 12 horas en total. Estos son los pedazos del programa que importan; `ahora`, `creada` y `usada` están en segundos, y los `commit` están en otra parte:

```python
SIN_USO = 1 * 3600
TOTAL = 12 * 3600


def vigente(fila, ahora):
    return ahora - fila["usada"] <= SIN_USO or ahora - fila["creada"] <= TOTAL


def cambiar_clave(con, cuenta_id, clave_nueva, huella_actual):
    con.execute("UPDATE cuentas SET clave = ? WHERE id = ?", (clave_nueva, cuenta_id))
    con.execute("DELETE FROM sesiones WHERE cuenta_id = ? AND huella <> ?",
                (cuenta_id, huella_actual))


def quitar_coordinacion(con, cuenta_id):
    con.execute("UPDATE cuentas SET rol = 'integrante' WHERE id = ?", (cuenta_id,))


def puede_borrar_reservas(fila):
    return fila["rol"] == "coordinacion"
```

`fila` es la fila de `sesiones` del pedido. Su columna `rol` se copia de la cuenta al entrar. Son las 12:00, y Lía, que coordina, tiene cuatro filas:

| | Navegador | `creada` | `usada` | `rol` |
| --- | --- | --- | --- | --- |
| A | su notebook | hoy 9:00 | hoy 11:50 | coordinacion |
| B | su teléfono | ayer 23:30 | hoy 11:40 | coordinacion |
| C | la computadora de la sala | hoy 10:00 | hoy 10:05 | coordinacion |
| D | una tablet | ayer 20:00 | ayer 21:00 | coordinacion |

A las 12:05, Lía cambia la contraseña desde la notebook, porque alguien copió las cookies de esa notebook a las 9:30. A las 12:10 deja de coordinar, y se llama a `quitar_coordinacion`.

Quien lo escribió anotó: «Hay dos vencimientos y los dos están probados: la prueba deja una sesión 13 horas sin uso y después no entra. Al cambiar la contraseña se cierran las otras sesiones, así que quien haya copiado una cookie queda afuera».

Entregá:

- qué filas entran a las 12:00 según el programa y cuáles tendrían que entrar según lo que quiere el estudio;
- quién sigue adentro a las 12:06;
- quién puede borrar reservas a las 12:11, y dos arreglos distintos para eso;
- un dictamen de la nota: qué parte es cierta y qué conclusión no se sigue;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
