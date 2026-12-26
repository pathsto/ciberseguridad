# El mismo código, otra carpeta

La práctica suma 200 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Un buen lugar para partirla en dos días es el final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio: una cooperativa de vivienda anota en una página los **arreglos** que hay que hacer, es decir, las reparaciones. **Un pedido** es siempre un pedido de HTTP. La aplicación ya anda: tiene cuentas, sesiones y una base SQLite. Vos no le agregás funciones; la preparás para que otra persona la pueda instalar.

Hacen falta Python 3.10 o posterior, Git, un navegador e Internet para bajar los paquetes. Todo corre en tu máquina, y **no se publica en Internet**: a la aplicación le faltan HTTPS y otras defensas. Los comandos son para Linux y macOS; donde cambian, está también el de PowerShell, en Windows. Ahí, `python3` es `py`. Si no podés instalar, usá las **salidas guardadas** del final: escribí igual tu código y tus predicciones antes de mirarlas, y anotá «leído», no «ejecutado».

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README del laboratorio.

## 1. Leer y separar (30 min)

1. Leé «Configuring from Environment Variables» en [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/), de Flask, en inglés. Copiá la frase que dice qué valores booleanos acepta y la que dice qué hace Python con un texto que no está vacío.
2. Leé [Configuración](https://12factor.net/es/config), de The Twelve-Factor App, en español. Anotá la prueba que propone para saber si la configuración está bien separada.
3. Leé «Running» y «Binding Externally» en [Waitress](https://flask.palletsprojects.com/en/stable/deploying/waitress/), de Flask, en inglés. ¿Qué pasa si no se escribe `--host`? En la práctica no vas a usar el comando de esa página, sino la función `serve`, que tiene las mismas opciones.
4. Conseguí el laboratorio. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio. Entrá en `tramos/desarrollo-web/labs/14-configuracion-y-puesta-en-marcha` y armá tu copia:

   ```sh
   python3 laboratorio.py preparar
   cd trabajo/cooperativa
   ```

   `trabajo/cooperativa` es un repositorio de Git nuevo, con un commit. **Hasta la parte 4, todo se corre ahí.**
5. Creá un **entorno virtual**, una carpeta con su propio Python y sus propios paquetes; activalo e instalá lo que dice `requirements.txt`:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

   En PowerShell, el segundo comando es `.venv\Scripts\Activate.ps1`. Si abrís otra terminal, activalo también ahí.
6. Estos ocho datos están hoy en el código. Buscá cada uno en `configuracion.py`, `app.py`, `sesiones.py`, `servir.py` y las plantillas. Para cada uno, decidí si cambia de una instalación a otra o si es parte de la aplicación, y por qué: la ruta de la base; el puerto; los minutos que dura una sesión; si la cookie lleva `Secure`; si la cookie lleva `HttpOnly`; el largo máximo de un título; el orden de la lista; y por qué dirección escucha, que todavía no está escrito.

**Para retomar:** guardá tus notas y tu lista. La próxima vez, entrá en `trabajo/cooperativa` y activá el entorno.

## 2. La configuración (45 min)

La cooperativa decidió esto:

| Variable | ¿Obligatoria? | Qué acepta | En el diccionario |
| --- | --- | --- | --- |
| `ARREGLOS_DATABASE` | Sí | Una ruta completa. El archivo puede no existir todavía | `DATABASE`, texto |
| `ARREGLOS_PUERTO` | Sí | Un entero de 1 a 65535 | `PUERTO`, número |
| `ARREGLOS_COOKIE_SECURE` | Sí | `true` o `false` | `COOKIE_SECURE`, `True` o `False` |
| `ARREGLOS_MINUTOS_DE_SESION` | No: si falta, 480 | Un entero de 1 a 1440 | `MINUTOS_DE_SESION`, número |

1. Con tus palabras: ¿por qué `ARREGLOS_COOKIE_SECURE` es obligatoria y los minutos no? Pensá quién se da cuenta si el valor por defecto no era el que hacía falta.
2. Abrí `../comprobaciones.txt`. **Antes de seguir**, completá «previsto» en los once renglones. Los vas a comprobar en las partes 2 a 5. Desde acá no cambies ningún «previsto».
3. En `configuracion.py`, reescribí `leer(entorno)`. Recibe un diccionario con las variables y devuelve otro con los cuatro valores, cada uno con su tipo. Si falta algo obligatorio, está vacío o no sirve, termina con un mensaje que **nombra la variable**. Vale terminar con `sys.exit` o con una excepción.
4. Probala sin tocar tu terminal, con un diccionario escrito a mano:

   ```sh
   python -c "from configuracion import leer; print(leer({'ARREGLOS_PUERTO': '8141'}))"
   ```

   Cambiá el diccionario y comprobá también la 1 y la 2 de tu tabla. En la 2, el resto de las variables tiene que estar bien.
5. Leer un valor no es usarlo. Dos de los cuatro siguen fijos en otro archivo. Encontralos y hacé que salgan de la configuración. En una ruta de `app.py` está en `app.config["…"]`; en `sesiones.py`, en `current_app.config["…"]`, que se importa de `flask`.
6. En `test_app.py`, escribí `test_cookie_secure`. Tiene que mirar la cabecera `Set-Cookie` con el cliente de prueba y fallar si la aplicación no hace caso de la configuración, **para cualquiera de los dos valores**. `self.cliente(secure=True)` y `self.entrar(cliente)` ya están hechas. Corré todas:

   ```sh
   python -m unittest
   ```

7. Rompela a propósito: volvé a poner `secure=False` fijo en `app.py`. Predecí qué prueba falla y corrélas. Probá también con `secure=True` fijo. Después dejá el valor de la configuración y completá la 3.
8. Guardá el cambio en un commit. Antes, mirá qué va a entrar:

   ```sh
   git status
   git add configuracion.py app.py sesiones.py test_app.py
   git diff --staged
   git commit -m "Leer la configuración del entorno"
   ```

**Para retomar:** con el commit alcanza. Guardá aparte tu tabla.

## 3. Servir, avisar y fallar (35 min)

1. En `servir.py`, cambiá la última línea: mostrá qué base se va a usar y llamá a `serve` con la aplicación, el puerto de la configuración y `127.0.0.1`. La dirección queda fija en el código, a propósito: esta aplicación no está lista para que otros la alcancen. **No la corras hasta haber escrito la dirección.**
2. Corré `python servir.py` sin poner ninguna variable. ¿Qué nombra tu mensaje? Después ponelas, creá la base y levantá el servidor:

   ```sh
   export ARREGLOS_DATABASE="$PWD/arreglos.db"
   export ARREGLOS_PUERTO=8141
   export ARREGLOS_COOKIE_SECURE=false
   python crear_base.py
   python servir.py
   ```

   `$PWD` es la carpeta en la que estás. En PowerShell:

   ```powershell
   $env:ARREGLOS_DATABASE = "$PWD\arreglos.db"
   $env:ARREGLOS_PUERTO = "8141"
   $env:ARREGLOS_COOKIE_SECURE = "false"
   ```

   Waitress no muestra cada pedido. Dejá esa terminal a la vista.
3. En **otra terminal**, en `trabajo/cooperativa`, con el entorno activado, corré `escucha.py`. Prueba el puerto por `127.0.0.1` y por la dirección que tu máquina tiene en su red, sin mostrarla. Completá la 8. Si dice `sin_dato`, tu máquina no está en ninguna red: anotá eso.

   ```sh
   python ../escucha.py 8141
   ```

4. `/estado` contesta siempre lo mismo. Cambiala para que lea una fila de `arreglos` y conteste 503 si la base falla. El error que hay que atrapar es `sqlite3.Error`. La respuesta dice que la base no contesta y nada más. Cerrá el servidor con Ctrl-C, volvé a levantarlo y pedila desde la otra terminal. Completá la 4:

   ```sh
   python ../pedir.py 8141 GET /estado
   ```

5. Sin cerrar el servidor, cambiale el nombre a la base, `mv arreglos.db guardada.db`, y pedí estas dos. Completá la 5, la 6 y la 7:

   ```sh
   python ../pedir.py 8141 GET /estado
   python ../pedir.py 8141 POST /entrar usuario=taller clave=solo-para-practicar
   ```

   Compará lo que recibió quien visita con lo que apareció en la terminal del servidor. Después volvé a ponerle su nombre, `mv guardada.db arreglos.db`, y comprobá que `/estado` se recupera sin reiniciar.
6. ¿Por qué no alcanza con `SELECT 1`? Buscá un caso en el que `/estado` diría que todo anda y la lista daría un error.
7. Cerrá el servidor y mirá `git status`. Hay un archivo que no tiene que entrar en ningún commit. Agregá a `.gitignore` una regla que sirva para cualquier base, no solo para esta. Después guardá los tres archivos que cambiaste en un commit, o en más de uno.

**Para retomar:** `git status` tiene que quedar limpio. Este es un buen lugar para cortar.

## 4. Una carpeta limpia (40 min)

1. Leé el `README.md` de la aplicación sin corregirlo. **Predecí** en qué paso se va a frenar alguien que siga solo eso.
2. Abrí una **terminal nueva**, sin activar ningún entorno ni poner ninguna variable. Entrá en `trabajo` y cloná:

   ```sh
   git clone cooperativa limpia
   cd limpia
   ```

   Antes de seguir, corré `ls -a` (en PowerShell, `ls -Force`). ¿Qué tenía `cooperativa` que acá no está?
3. Seguí el README al pie de la letra. Cada vez que algo no ande, o que tengas que usar un dato que el README no dice, anotá una fila: **paso, qué pasó, qué tuve que adivinar**. Resolvelo y seguí hasta ver la lista de arreglos.
4. Corregí el README en `cooperativa`, no en el clon. Tiene que llevar, con los comandos para copiar y en el orden en que se usan: qué hace falta antes de empezar, instalar, **poner cada variable obligatoria** y qué acepta cada una de las cuatro, crear la base, correr las pruebas, servir, y con qué cuenta se entra. Avisá también que no está lista para publicarla. Guardalo en un commit.
5. Cerrá el servidor del clon anterior con Ctrl-C. Terminal nueva, clon nuevo: `git clone cooperativa limpia-2`. Seguí el README corregido sin abrir ningún otro archivo. Si adivinaste algo, volvé al paso 4 y usá otro clon. Terminás cuando la lista de lo que hubo que adivinar queda vacía.
6. En ese último clon, después de haber hecho todo, corré esto y completá la 11:

   ```sh
   git status --porcelain
   ```

   Muestra un renglón por cada archivo cambiado o sin registrar, y nada si no hay ninguno.

**Para retomar:** guardá la lista de lo que adivinaste y el nombre del último clon. Cerrá los servidores.

## 5. Dos instancias (30 min)

Todo pasa en el último clon, con dos terminales, el entorno activado en las dos y **el mismo código**.

1. En la primera, la instancia uno: base `uno.db`, puerto 8141. En la segunda, la dos: base `dos.db`, puerto 8142. En cada una, poné las tres variables, creá la base y levantá el servidor.
2. En una **tercera terminal**, en el clon, cargá un arreglo en la uno y pedí las dos listas. Completá la 9 y la 10 con el total que muestra cada una:

   ```sh
   python ../pedir.py 8141 POST /arreglos --como taller titulo="Puerta que no cierra" detalle="Roza abajo." sector="Entrada"
   python ../pedir.py 8141 GET /arreglos --como taller
   python ../pedir.py 8142 GET /arreglos --como taller
   ```

3. Ahora con el navegador. Entrá en `http://127.0.0.1:8141/entrar` con la cuenta `taller` y la contraseña `solo-para-practicar`. En otra pestaña, entrá en `http://127.0.0.1:8142/entrar`. **Predecí** qué vas a ver al volver a la primera y recargar `/arreglos`. Después hacelo. ¿Se mezclaron las bases? ¿Qué se compartió?
4. Cambiale el nombre a `uno.db` y pedí `/estado` en los dos puertos. ¿Qué muestra eso sobre las dos instancias? Volvé a ponerle su nombre.
5. **Antes de revisar**, anotá qué parte te da más dudas. Cerrá los servidores, volvé a `trabajo/cooperativa`, con su entorno activado, y corré:

   ```sh
   python ../../laboratorio.py revisar
   ```

   No levanta servidores ni usa tus bases. Clona tu repositorio y busca en el README lo que pide la parte 4; si alcanza para otra persona, lo mostró tu último clon. Haber previsto mal no es un error.

**Para retomar:** guardá `comprobaciones.txt` y la salida del revisor.

## 6. Los turnos de la huerta (20 min)

En papel, sin ayuda. Caso ficticio: el código se escribió para la clase.

Una huerta comunitaria reparte los turnos de riego con una aplicación como la tuya. `configuracion.py`:

```python
def leer(entorno):
    return {
        "DATABASE": entorno.get("HUERTA_DATABASE", "turnos.db"),
        "PUERTO": int(entorno["HUERTA_PUERTO"]),
        "COOKIE_SECURE": bool(entorno.get("HUERTA_COOKIE_SECURE", "false")),
    }
```

El final de `servir.py`, y la ruta de estado:

```python
if __name__ == "__main__":
    config = leer(os.environ)
    serve(create_app(config), port=config["PUERTO"])
```

```python
    @app.get("/estado")
    def estado():
        return "bien\n"
```

Lo demás es igual a tu aplicación: `crear_base.py` usa la misma `leer`, y al entrar se llama a `set_cookie` con `secure=app.config["COOKIE_SECURE"]`. Hay dos diferencias: `base.py` abre la base con `sqlite3.connect(current_app.config["DATABASE"])`, y en `sesiones.py` la duración de la sesión está fija.

Malena la mantiene y escribió seis frases:

1. «Con `HUERTA_COOKIE_SECURE=false`, la cookie sale sin `Secure`.»
2. «Si falta `HUERTA_PUERTO`, no arranca y el error nombra la variable.»
3. «Si falta `HUERTA_DATABASE`, `servir.py` no arranca.»
4. «El programa hace que el servidor escuche solo en `127.0.0.1`.»
5. «Dos instancias levantadas desde la misma carpeta, con otro puerto y sin `HUERTA_DATABASE`, usan la misma base.»
6. «Si `/estado` contesta 200, la base está contestando.»

Entregá:

- cada frase, cierta o falsa, con la línea que lo decide; si es falsa, qué pasa en su lugar;
- los cambios que harías en el código, escritos;
- qué cambio harías primero y por qué;
- cómo comprobarías la frase 1 sin abrir un navegador.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son de la prueba del laboratorio, corrida en el CI el 26 de diciembre de 2026 con Ubuntu 24.04, Python 3.12.3, Flask 3.1.3 y Waitress 3.0.2, y con el código de la solución. Los avisos de tu programa pueden tener otras palabras. **Muestran las respuestas de tu tabla:** completá «previsto» antes de seguir.

**Parte 2.** `leer` con el puerto solo:

```text
Falta ARREGLOS_DATABASE, ARREGLOS_COOKIE_SECURE. Mirá «Configurar» en el README.
```

Con las tres obligatorias y `ARREGLOS_COOKIE_SECURE=False`:

```text
ARREGLOS_COOKIE_SECURE tiene que ser true o false.
```

`Set-Cookie` con `true` y después con `false`. El token se reemplazó por `…`:

```text
sesion=…; Secure; HttpOnly; Path=/; SameSite=Lax
sesion=…; HttpOnly; Path=/; SameSite=Lax
```

Las pruebas, con el tiempo reemplazado:

```text
Ran 4 tests in …s

OK
```

**Parte 3.** `servir.py` sin variables, `crear_base.py` y `servir.py` con las tres:

```text
Falta ARREGLOS_DATABASE, ARREGLOS_PUERTO, ARREGLOS_COOKIE_SECURE. Mirá «Configurar» en el README.
Listo / Done: 2 personas, 3 arreglos.
http://127.0.0.1:8141 con la base /…/cooperativa/arreglos.db
```

`escucha.py`:

```text
127.0.0.1: si
la otra dirección / the other address: no
```

`/estado`, con la base en su lugar y después renombrada:

```text
GET /estado -> 200 OK

en marcha
```

```text
GET /estado -> 503 SERVICE UNAVAILABLE

la base no contesta
```

`POST /entrar` con la base renombrada, y la última línea del error en la terminal del servidor:

```text
POST /entrar -> 500 INTERNAL SERVER ERROR

<!doctype html>
<html lang=en>
<title>500 Internal Server Error</title>
<h1>Internal Server Error</h1>
<p>The server encountered an internal error and was unable to complete your request. Either the server is overloaded or there is an error in the application.</p>
```

```text
sqlite3.OperationalError: unable to open database file
```

**Parte 4.** Dónde se frena el README de partida. En el último clon, `git status --porcelain` no mostró nada:

```text
ModuleNotFoundError: No module named 'waitress'
```

**Parte 5.** Cargar en la primera, y el total que muestra cada una, primero el 8141. De la página, solo ese renglón:

```text
POST /arreglos -> 303 SEE OTHER
Location: /arreglos
```

```text
GET /arreglos -> 200 OK
<p>Total: 4. <a href="/arreglos/nuevo">Cargar uno</a></p>
```

```text
GET /arreglos -> 200 OK
<p>Total: 3. <a href="/arreglos/nuevo">Cargar uno</a></p>
```

En Chrome 158, entrar en la segunda y volver a la primera mandó a `/entrar`. Había una sola cookie.

> **Fuente:** [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/) y [Waitress](https://flask.palletsprojects.com/en/stable/deploying/waitress/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt), y [Configuración](https://12factor.net/es/config), de Adam Wiggins y colaboradores, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), se enlazan y se leen en la parte 1. Los entornos virtuales, del [tutorial de Python](https://docs.python.org/es/3/tutorial/venv.html), que solo se enlaza. El laboratorio y los casos son propios.
