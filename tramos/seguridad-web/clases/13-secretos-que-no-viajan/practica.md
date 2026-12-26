# Cuatro claves escapadas

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, las guías enlazadas y la documentación de Git, Python y Flask. Sirven para buscar cómo se escribe algo, no para que te den las pruebas o el arreglo hechos. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 185 minutos en siete partes. El mejor lugar para cortar es al terminar la parte 4: ahí ya no queda ninguna clave escapada que sirva.

**Qué necesitás.** Una terminal, un editor de texto, Git 2.28 o posterior y Python 3.10 o posterior. Hace falta conexión una sola vez, para instalar Flask, la herramienta con la que está escrita la aplicación.

**Los archivos.** Bajá el repositorio y copiá la carpeta inicial. Después armá un **entorno virtual**: una carpeta, `.venv`, donde se instala Flask sin tocar el Python de tu sistema.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/13-secretos-que-no-viajan/inicial taller13
cd taller13
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 preparar.py
```

`cp -R` copia una carpeta con todo lo que tiene adentro. `-m venv .venv` crea el entorno, y `. .venv/bin/activate` lo activa en esa terminal. Si la cerrás, volvé a la carpeta y repetí solo esa línea. En Windows, creá el entorno con `py -m venv .venv`, activalo con `.venv\Scripts\activate` y escribí `python` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

`preparar.py` crea lo que sigue. Las claves son inventadas y salen al azar: las tuyas no son las de nadie más.

| Archivo | Qué es |
| --- | --- |
| `repo/` | El repositorio del taller, con seis commits. Acá trabajás |
| `copia/` | Una copia que Tomás ya había bajado. No se toca |
| `servicio.py` | El servicio simulado: emite claves, las revoca y dice si acepta una. No usa la red |
| `detector.py` | Acá va tu regla |
| `medir.py` | Prueba tu regla con renglones de muestra |
| `reescribir.py` | Arma `limpio/`, el mismo repositorio con la historia reescrita |
| `plantilla/` | De acá sale `repo/`. No la uses ni la edites |

Dentro de `repo/` vas a cambiar `taller/claves.py`, `taller/__init__.py`, `taller/servicios.py`, `taller/static/turnos.js` y `pruebas/test_secretos.py`. El resto funciona. El caso, las cuentas y los datos son ficticios: Ana es clienta y Tomás repara.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `No module named 'flask'`: el entorno no está activado, o falta instalar.
- `No module named 'apoyo'` o `'taller'`: las pruebas se corren desde `repo`.
- `not a git repository`: los comandos de Git también van desde `repo`.
- `Ya hay una carpeta repo/`: para empezar de cero, mové `repo`, `copia` y `limpio` a otro lado y corré `preparar.py` otra vez.
- `ensurepip is not available`: en Ubuntu y Debian, el módulo `venv` se instala aparte, con el paquete `python3-venv`.
- Si una prueba dice `ERROR` y no `FAIL`, se cortó antes de comparar: leé el último renglón de ese bloque.

**Si no podés instalar Flask,** las partes 1 a 4 y la 6 andan sin él. En la parte 5 escribí igual el código y las pruebas, compará con las salidas de la solución y anotá «leído» en lo que no corriste.

## 1. Buscar las cuatro (30 min)

Leé dos textos cortos:

- §8.1, «General detection approaches», y §9.2, «Remediation», en la [guía de manejo de secretos de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), en inglés.
- «Acerca de eliminar datos confidenciales de un repositorio» y «Acerca de la exposición de datos confidenciales», en la [guía de GitHub](https://docs.github.com/es/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository). La traducción tiene frases raras: si una no se entiende, mirá la [versión en inglés](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

Si las páginas no abren, seguí con las lecturas y anotá que no las cotejaste.

Entrá en `repo` con `cd repo`. **Predicción:** ¿cuál de las cuatro claves va a aparecer con cada búsqueda, y cuál no? Corré las tres:

```sh
git grep -n "tlr_"
git log --all --oneline --name-status -S"tlr_"
git grep -n --untracked --no-exclude-standard "tlr_"
```

Si el resultado de `git log` ocupa toda la pantalla, se avanza con la barra espaciadora y se sale con la tecla `q`.

1. Hay un commit que borró un archivo. Con `git show` y el número del commit, mirá qué sacó.
2. Separá los resultados: ¿cuáles son claves y cuáles no? ¿Cómo te diste cuenta?
3. Volvé a `taller13` con `cd ..` y corré `python3 servicio.py probar`. Pide una clave y no la muestra mientras la pegás. Probá las que encontraste, y también `tlr_CAMBIAR_ESTA_CLAVE`. Anotá cómo se llama cada una.
4. `claves.env` también tiene una clave. ¿Está en un lugar equivocado?

**Para retomar:** guardá las tres salidas en papel o en un archivo fuera de `repo`, con las claves cortadas: alcanza con los cuatro caracteres finales. Una copia de la salida entera sería una quinta fuga.

## 2. Quién pudo verlas (15 min)

`python3 servicio.py listar` dice qué permite cada clave. Empezá la tabla, con un renglón por clave:

| Clave | Dónde estaba | Quién pudo verla | Qué puede hacer quien la tenga |
| --- | --- | --- | --- |

1. El repositorio es privado y lo leen cuatro personas. ¿Para qué dos claves ese dato no alcanza para saber quién pudo verlas? ¿Por qué, en cada caso?
2. ¿Cuál te preocupa más, y por qué? Mirá qué permite, no solo dónde estaba.
3. Mirá `taller/servicios.py`. ¿Qué línea escribió la clave en el registro? ¿De dónde la había leído?

**Para retomar:** guardá la tabla.

## 3. Un detector chico (30 min)

1. Corré `python3 medir.py lineas`. Muestra diez renglones inventados. Antes de escribir código, marcá en papel en cuáles hay un secreto.
2. En `detector.py`, completá `sospechosa`: recibe un renglón y devuelve `True` si puede tener un secreto. Empezá con una sola regla, la forma de las claves del servicio: `tlr_` y 32 letras o números.
3. **Predicción:** ¿cuántos va a marcar de más y cuántos se le van a escapar? Corré `python3 medir.py`.
4. Sumá una segunda regla para bajar lo que se escapa. Volvé a medir y anotá los dos números. Si la regla marca un renglón de más, no la descartes todavía: decidí si vale la pena.
5. Ahora corré `python3 medir.py nuevas`, con renglones que no viste. **No cambies la regla después de mirarlos.** Anotá los dos números.
6. Corré `python3 detector.py repo`. ¿Cuáles de las cuatro claves no aparecen, y por qué?

**Si te trabás:** `re.search(modelo, renglon, re.IGNORECASE)` busca sin distinguir mayúsculas. `(clave|llave|token)` acepta cualquiera de las tres palabras y `\s*`, los espacios que haya.

**Para retomar:** guardá `detector.py` y los números de cada corrida.

## 4. Que dejen de servir (15 min)

1. **Predicción:** si borrás una clave del código, ¿qué va a decir `servicio.py probar` con ella?
2. Revocá las cuatro, con el nombre de cada una:

   ```sh
   python3 servicio.py revocar avisos
   ```

3. Probá cada clave vieja otra vez con `python3 servicio.py probar`. ¿Dónde vas a buscar la que ya no está en los archivos de hoy?
4. ¿Qué dejó de andar en el taller? Contestá leyendo `taller/servicios.py`.
5. Emití una clave nueva solo para lo que la aplicación usa. ¿Para cuál no hace falta?

   ```sh
   python3 servicio.py emitir avisos
   ```

   La clave nueva queda en `repo/claves.env` y no se muestra.
6. Mirá `repo/claves.ejemplo.env`. ¿Por qué ese sí puede estar en Git?

**Para retomar:** sumá a la tabla dos columnas, «Revocación» y «Cómo lo comprobé».

## 5. Que no se escapen por el mismo lugar (50 min)

**Todavía no toques la carpeta `taller/`.** Trabajá desde `repo`.

1. Leé `pruebas/test_modelo.py`. `Taller()` arma un taller temporal con sus propias claves, distintas de las tuyas. `self.ana` y `self.tomas` son **clientes de prueba**: le hacen pedidos a la aplicación sin abrir un puerto.
2. En `pruebas/test_secretos.py` completá `respuestas`, el recorrido, y escribí seis pruebas:
   - que ninguna respuesta del recorrido traiga una clave, ni en el texto ni en las cabeceras. Sumá al recorrido la página para cargar una reparación (`/reparaciones/nueva`), `/static/turnos.js`, `/turnos`, un repuesto (`/repuestos/pantalla`, con la cuenta de Tomás) y la página que sale cuando el servicio rechaza una clave. Para provocarla: `self.taller.servicio.revocar("repuestos")`;
   - que el registro no traiga la clave al pedir un repuesto, y siga diciendo cuál se pidió;
   - que sin una de las tres claves la aplicación no arranque;
   - que con la del ejemplo tampoco;
   - que Tomás pueda avisar: `self.tomas.post("/reparaciones/1/avisar")` contesta 303, que manda de vuelta a la página de la reparación;
   - que `/turnos` le dé a Ana la lista de horarios: `["9:00", "11:30", "16:00"]`.
3. **Predicción:** ¿cuáles van a fallar antes del arreglo? Corré las pruebas y guardá la salida:

   ```sh
   python3 -m unittest discover -s pruebas 2> ../antes.txt
   ```

   `discover -s pruebas` corre las pruebas de esa carpeta, y `2>` manda al archivo la salida de errores, que es donde escribe `unittest`.
4. Arreglá la aplicación:

   | Archivo | Regla |
   | --- | --- |
   | `taller/claves.py` y `taller/__init__.py` | Si falta una de las tres claves, está vacía o es la del ejemplo, `create_app` lanza un error que **nombra** cuál es y no muestra valores |
   | `taller/servicios.py`, avisos | La clave sale de `claves.env` |
   | `taller/servicios.py`, ruta nueva `/turnos` | Solo con sesión iniciada. Le pide los horarios al servicio con la clave `TURNOS` y los devuelve con `jsonify`, que arma una respuesta en JSON |
   | `taller/static/turnos.js` | Sin clave. Le pide los horarios a `/turnos` |
   | `taller/servicios.py`, registro | Sigue diciendo qué repuesto se pidió, sin la clave |

5. Corré las pruebas de nuevo y guardá la salida en `../despues.txt`.

**Si te trabás:**

- `CLAVE.findall(texto)` da una lista con las claves que aparecen. Comparar su **cantidad** con 0 tiene una ventaja sobre `assertNotRegex`: si la prueba falla, no escribe la clave en la pantalla.
- `f"{respuesta.headers}{respuesta.text}"` junta las cabeceras y el cuerpo. A un archivo de `/static/` pedilo con `buffered=True`, para que quede cerrado.
- `with self.assertLogs("taller", level="INFO") as hoja:` junta lo que se anota adentro del bloque, y `hoja.output` es la lista de renglones.
- `with self.assertRaises(RuntimeError):` pasa si adentro se lanza ese error. `self.taller.arrancar({...})` arma la aplicación con las claves que le des, y `self.taller.claves` es el diccionario completo.
- `current_app.extensions["claves"]` tiene las claves que se leyeron al arrancar.
- `@rutas.get("/turnos")`, arriba de una función, hace que Flask la corra cuando alguien pide esa dirección; lo que la función devuelve es la respuesta. `repuesto`, en el mismo archivo, sirve de modelo: `pedir_rol("cliente")` corta el pedido si quien pide no entró con ese rol.
- `fetch` manda la cookie de la sesión cuando la dirección es del mismo sitio y puerto: es lo que hace por defecto, según [MDN](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch), en inglés. La página en castellano empieza diciendo lo contrario: describe cómo era antes, y enseguida aclara que el valor por defecto cambió a `same-origin`.

**Optativo:** `python3 servir.py` abre el taller en `http://127.0.0.1:8018`, solo en tu máquina, y muestra las contraseñas una vez. Entrá como `ana` y abrí «Cargar una reparación».

**Para retomar:** guardá los archivos y las dos salidas.

## 6. Limpiar y comprobar (20 min)

1. En `registro/taller.log`, reemplazá cada clave por `[clave quitada]`. No borres los renglones: dicen qué se pidió y cuándo.
2. Desde `repo`, mirá con `git status` qué cambió. **Antes de guardar**, corré `python3 ../detector.py .` y revisá `git diff`. Después:

   ```sh
   git add taller pruebas
   git commit -m "Leer las claves de claves.env y no mostrarlas"
   ```

3. **Predicción:** ¿`git log --all --oneline -G"tlr_[A-Za-z0-9]{32}"` va a encontrar algo todavía? Corrélo. `-G` acepta una expresión regular.
4. Volvé a `taller13` y corré `python3 reescribir.py`. Arma `limpio/`, con la historia rehecha sin ninguna clave. Es un programa hecho para esta práctica: en un repositorio de verdad se usa `git filter-repo`, la herramienta que explica la guía de GitHub. Compará con `-C`, que le dice a Git en qué carpeta trabajar:

   ```sh
   git -C limpio log --all --oneline -G"tlr_[A-Za-z0-9]{32}"
   git -C copia log --all --oneline -G"tlr_[A-Za-z0-9]{32}"
   ```

5. ¿Cuántos commits conservan su número en `limpio`? ¿Qué le pasaría a Tomás si reemplazaras el repositorio por ese? Explicá por qué ninguno de los dos caminos, borrar el archivo o reescribir la historia, alcanzaba sin la parte 4.
6. Completá la tabla con la última columna:

   | Clave | Dónde estaba | Quién pudo verla | Revocación | Prueba |
   | --- | --- | --- | --- | --- |

7. Corré el verificador desde `taller13`, con el entorno activado:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/13-secretos-que-no-viajan/check.sh .
   ```

   En Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\13-secretos-que-no-viajan\comprobar.py .`

El verificador mira el estado del servicio y del repositorio, prueba tu aplicación en una copia y después le agrega siete fallas, de a una: cada una tiene que hacer fallar alguna de tus pruebas. No sabe en qué orden hiciste las cosas, ni si tu tabla está bien.

**Para retomar:** guardá la tabla y la salida del verificador.

## 7. Sin ayuda: la sala de títeres (25 min)

En papel. Caso ficticio. Una sala de títeres vende entradas por internet. Su repositorio es privado y lo leen cuatro personas, cada una con su copia. Hoy, al revisar, aparece esto:

- **A.** En `static/pago.js`: `const LLAVE = "cobro_publica_8Kd…"`. La documentación del servicio de cobros dice que las claves `cobro_publica_` se hicieron para el navegador y que solo sirven para abrir el formulario de pago.
- **B.** En un commit de hace tres meses, un archivo ya borrado con `cobro_privada_x2P…`. Según la misma documentación, con ella se pueden devolver pagos. El servicio la acepta todavía.
- **C.** En `claves.env`, en el servidor, otra clave `cobro_privada_`, distinta de la de B. El archivo lo lee solo la cuenta del programa, y `.gitignore` lo nombra desde el primer commit.
- **D.** En otro commit viejo, `socios.csv`, ya borrado: nombre, teléfono y dirección de 120 personas.
- **E.** En una foto del ensayo, publicada en la página, se lee en la pared: `wifi oficina: marionetas2019`.

Alguien reescribió la historia, reemplazó con ella el repositorio compartido y dejó esta nota: «Ya no hay nada de B ni de D en el repositorio. Corrí el detector y dio cero. Como además es privado, no hay nada más que hacer. Solo queda cambiar la clave de A, que está a la vista de todos».

El detector busca `cobro_publica_` o `cobro_privada_` seguido de letras y números, en los archivos de texto que Git sigue hoy. Cuando lo corrió, A seguía en su lugar.

Entregá:

- para cada uno, de A a E: quién pudo verlo, si se puede revocar y qué hacer;
- qué harías primero y cómo comprobarías que quedó hecho;
- un dictamen de la nota: qué parte es cierta y qué conclusión no se sigue;
- un dato de la nota que no puede ser cierto tal como está contado, y por qué;
- en cuál de los cinco se justifica reescribir la historia, y qué falta para que sirva;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
