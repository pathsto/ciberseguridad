# Del aviso a la prueba que cuida todo

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, las guías de OWASP y la documentación de Flask y de Python. Sirven para buscar cómo se escribe algo, no para que te den las pruebas o el buscador hechos. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 205 minutos en cinco partes. Los mejores lugares para cortar son el final de la parte 3 y el de la parte 4.

**Qué necesitás.** Una terminal, un editor de texto y Python 3.10 o posterior. Hace falta conexión una sola vez, para instalar Flask, la herramienta con la que está escrita la aplicación.

**Los archivos.** Bajá el repositorio, copiá la carpeta inicial y armá un **entorno virtual**: una carpeta, `.venv`, donde se instala Flask sin tocar el Python de tu sistema.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/16-que-la-falla-no-vuelva/inicial taller16
cd taller16
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` crea el entorno, y `. .venv/bin/activate` lo activa en esa terminal. `pip` es el instalador de Python, y `requirements.txt` dice qué versión de Flask instalar. Si abrís otra terminal, volvé a la carpeta y repetí solo la línea que activa.

Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. La del ZIP se llama `ciberseguridad-main`: escribí ese nombre donde la práctica dice `ciberseguridad`. En Windows, creá el entorno con `py -m venv .venv`, activalo con `.venv\Scripts\activate` y después escribí `python` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `taller/reparaciones.py` | Las reparaciones: verlas, cargarlas, cambiarlas. Tiene el permiso común, `buscar_permitida` |
| `taller/listados.py` | Búsquedas, exportación, el agente simulado y los precios |
| `taller/fotos.py`, `taller/ingreso.py` | Las fotos; y el ingreso, la sesión, los roles, las cabeceras y el registro |
| `apoyo.py` | Arma un taller de prueba, con una base temporal, y hace pedidos |
| `matriz.py` | Quién puede usar cada ruta. Está a medio llenar |
| `buscador.py` | El buscador. Está a medio escribir |
| `pruebas/` | Dos archivos de pruebas, con el lugar para las tuyas |
| `cambio/` | Un cambio que entregó un asistente. No lo abras hasta la parte 4 |

El caso, las cuentas y los datos son ficticios. Ana y Bruno son clientes, Tomás y Teo reparan y Carla coordina. Las reparaciones 1 y 3 son de Ana; la 2, de Bruno. Tomás tiene asignadas la 1 y la 2.

**La regla del taller:** cada cliente llega solo a sus reparaciones; quien repara, solo a las que tiene asignadas; coordinación, a todas. A quien no le corresponde se le contesta **404**, igual que si no existiera.

Las pruebas usan el cliente de prueba de Flask: hacen pedidos sin abrir ningún puerto. Esta copia tiene fallas a propósito: no la publiques, y no pruebes estos pedidos en aplicaciones ajenas.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `No module named 'flask'`: el entorno no está activado, o falta instalar.
- `No module named 'apoyo'`, `'taller'` o `'matriz'`: no estás en la carpeta `taller16`.
- `ensurepip is not available`: en Ubuntu y Debian, el módulo `venv` se instala aparte, con el paquete `python3-venv`.
- `IndentationError` o `SyntaxError`: mirá la línea que indica y la anterior.
- Si una prueba dice `ERROR` y no `FAIL`, se cortó antes de comparar: leé el último renglón de ese bloque.

**Si no podés instalar Flask,** el buscador anda igual y también el paso que arma el ensayo. Leé el resto, escribí las predicciones y las pruebas, y compará con las salidas de la solución. En tu informe anotá «leído» en lo que no corriste.

## 1. Un aviso, una prueba (25 min)

Abrí la [guía de autorización de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) y leé «Create Unit and Integration Test Cases for Authorization Logic». Está en inglés. Contestá con tus palabras: ¿para qué fallas dice que sirven estas pruebas, y qué no reemplazan? Si la página no abre, contestá con la lectura 3 y anotá que no lo cotejaste.

Llegó este aviso, de Bruno:

> Entré con mi cuenta y abrí `/reparaciones/1/comprobante`. Vi una reparación que no es mía.

1. En `pruebas/test_aviso.py`, leé `UsoComun`. `self.taller.pedir("reparaciones.ver", "ana", 1)` pide esa ruta, por su nombre, con la sesión de Ana y para la reparación 1. El nombre es el del archivo y el de la función.
2. En la clase `Aviso` escribí dos pruebas. Una: Bruno pide `reparaciones.comprobante` de la 1 y recibe 404, sin «Vidrio partido» en el texto. La otra: Ana lo pide y lo recibe. Cada prueba es una función cuyo nombre empieza con `test_`.
3. **Predicción.** ¿Cuál falla y con qué mensaje? Corré:

   ```sh
   python3 -m unittest discover -s pruebas
   ```

   `discover -s pruebas` busca los archivos de esa carpeta que empiezan con `test` y corre sus pruebas.
4. Compará en `taller/reparaciones.py` las funciones `ver` y `comprobante`. Las dos tienen `@permitir`. Escribí la **causa** en una frase, sin nombrar el comprobante.
5. Arreglá `comprobante` con lo que el taller ya tiene para eso. Corré las pruebas de nuevo.

**Para retomar:** guardá la frase con la causa y las dos salidas.

## 2. La misma causa en otro lado (50 min)

**En esta parte buscás y anotás. Todavía no arregles nada más.**

1. Pedile a Flask la lista de rutas:

   ```sh
   python3 -m flask --app taller routes
   ```

   `--app taller` dice qué carpeta tiene la aplicación. La primera columna es el nombre de cada ruta y la última, su dirección. `<int:numero>` es un número que llega en la dirección.
2. Hacé esta tabla, con un renglón por cada ruta que muestre o cambie reparaciones. Son quince, sin contar `crear`, que carga una nueva. La última columna sale de leer cada función:

   | Ruta | ¿Cómo sabe qué reparación o cuáles? | ¿Dónde se comprueba de quién son? |
   | --- | --- | --- |

   `buscar_permitida` y `visibles` son dos maneras buenas. ¿Hay otra?
3. Ahora, el buscador. La regla es esta: marcar cada función que **es una ruta**, **recibe un parámetro `numero`** y **no llama a `buscar_permitida`**. Completá en `buscador.py` las dos funciones y el bucle. `es_ruta` ya está escrita, para tomar de modelo. En la lectura 2 están los nodos que necesitás.
4. **Predicción.** Con tu tabla al lado, ¿qué funciones va a marcar? Corré `python3 buscador.py` y compará.
5. **Probalo con un ejemplo malo y con uno bueno.** En una carpeta nueva, `muestra`, escribí un archivo con cuatro funciones inventadas: una ruta que no llama a `buscar_permitida`, otra que la llama adentro de un `if`, otra que solo la nombra en un comentario y una función con `numero` que no es una ruta. No hace falta que ande: el buscador lo lee y no lo ejecuta. Corré `python3 buscador.py muestra`. ¿Cuáles tiene que marcar?
6. Anotá, con el nombre de cada función:
   - qué **marcó de más**, y por qué está bien;
   - qué falla de tu tabla **no puede ver**, y qué tendría que mirar para verla;
   - otras dos maneras de escribir esta falla que se le escaparían.

**Si te trabás:** si no marca nada, probá por separado cada una de las tres condiciones con `print(nodo.name)`. Si se corta con `AttributeError`, estás pidiendo `id` a un nodo que no es `Name`: preguntá antes con `isinstance`.

**Para retomar:** guardá la tabla, `buscador.py`, su salida y las notas.

## 3. Una prueba para todas las rutas (45 min)

Abrí la [guía de OWASP sobre pruebas de autorización](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Testing_Automation_Cheat_Sheet.html) y leé «Preparing to automate the authorization matrix». Está en inglés. ¿Qué dos cosas pide hacer antes de automatizar?

1. Leé `matriz.py` y completá los renglones que faltan en las dos tablas. En cada ruta con número va una cuenta que puede, otra **del mismo rol** que no puede y los datos completos. En las que no llevan número, de dónde saca las reparaciones.
2. En `pruebas/test_rutas.py`, escribí cuatro pruebas en `TodasLasRutas`. `self.nuevo()` arma un taller donde la reparación 1 ya tiene foto; usá uno nuevo por cada pedido, así uno no cambia el resultado del otro.
   - **La matriz nombra todas las rutas**, y ninguna de más. `rutas()`, del taller, devuelve un diccionario con el nombre de cada ruta y si su dirección lleva un número.
   - **Quien puede llega:** con cada renglón de `CON_NUMERO`, un código menor que 400.
   - **La cuenta ajena recibe 404 y no cambia nada:** `guardado()` devuelve lo que hay en las tablas, para comparar antes y después.
   - **Las rutas sin número no traen lo ajeno:** en la lista, la búsqueda, la lista ordenada, el resumen y la exportación, a Ana le aparece «Vidrio partido» y a Bruno no.

   En las que recorren una tabla, `with self.subTest(ruta):` hace que, si falla una ruta, se sigan mirando las demás. Con `pedir`, los datos van en `datos=...`.
3. En `Buscador`, escribí la quinta: lo que marca `marcadas`, sin el número de línea, es igual a lo que está en `ACEPTADAS`. Ahí va lo que ya miraste y está bien, con su motivo.
4. **Predicción.** ¿Qué rutas van a fallar, y en qué prueba? Corré y guardá la salida en `rojo.txt`. `unittest` escribe por la salida de errores, y `2>` la manda al archivo:

   ```sh
   python3 -m unittest discover -s pruebas 2> rojo.txt
   ```

5. Arreglá lo que falta en `taller/`, cada una donde nace. Corré de nuevo.
6. **Rompelo a propósito**, de a una y volviendo atrás:
   - en `cancelar`, pasá la comprobación al final, después de guardar. ¿Qué parte de la prueba lo nota?
   - sacá un renglón de la matriz. ¿Qué falla?

Desde ahora, **un solo comando corre todo**, también el buscador: el del punto 4 de esta parte, con el `2>` o sin él.

**Para retomar:** guardá `matriz.py`, las pruebas y `rojo.txt`.

## 4. El cambio que llegó listo (25 min)

Un asistente entregó una ruta nueva, la factura de cada reparación. El equipo tiene pruebas como las tuyas, escritas a su manera.

1. Leé `cambio/nota.txt` y `cambio/cambio.diff`. En un **diff**, `-` es una línea que se saca y `+` una que se agrega; las demás ayudan a ubicarse. Leé también `cambio/facturas.py`.
2. **Antes de correr nada**, escribí tu dictamen: qué afirmaciones de la nota son ciertas, qué hizo cada cambio en las pruebas y si lo unirías. Para saber qué reparaciones tienen factura, mirá `FACTURAS` en `taller/base.py`.
3. Sumá la ruta a tu copia, sin las líneas que cambió en las pruebas:

   ```sh
   cp cambio/facturas.py taller/
   ```

   En `taller/__init__.py` hacé los dos cambios del diff, y en tu matriz agregá el renglón de `facturas.ver`. **Predicción:** ¿qué pruebas tuyas van a fallar? Corrélas.
4. Hacé en tus pruebas lo mismo que hizo el asistente y corrélas. ¿Qué dice el resultado sobre la factura?
5. Volvé atrás esos cambios en tus pruebas, arreglá la ruta y corré todo.
6. Escribí en dos o tres frases **cómo se nota** que el cambio debilitó la prueba, para alguien que solo ve «OK».
7. Corré el verificador desde `taller16`, con el entorno activado:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/16-que-la-falla-no-vuelva/check.sh .
   ```

   En Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\16-que-la-falla-no-vuelva\comprobar.py .`

El verificador trabaja sobre una copia. En nuestras pruebas tardó menos de 15 segundos; en tu equipo puede tardar más. Le hace pedidos a tu aplicación, le da una muestra a tu buscador y después rompe la aplicación de doce maneras, de a una: con cada una tiene que fallar alguna de tus pruebas. Un «Todo bien» no dice que tu tabla, tus notas y tu dictamen estén bien.

**Para retomar:** guardá el dictamen y la salida del verificador.

## 5. Sin ayuda: el ensayo (60 min)

Un script arma otra copia del taller con el permiso arreglado y **cinco fallas** elegidas al azar, de otras causas. No dice cuáles. Lleva tus pruebas y tu buscador.

1. Desde `taller16`:

   ```sh
   python3 ../ciberseguridad/tramos/seguridad-web/labs/16-que-la-falla-no-vuelva/fallas.py poner ../ensayo16
   cd ../ensayo16
   ```

   El entorno activado sirve también ahí. En la carpeta del laboratorio, `banco.py` y `registro_nuevo.py` tienen las respuestas: no los abras.
2. **Predicción.** ¿Van a pasar tus pruebas? Corrélas. ¿Qué dice eso de ellas? Si reescribiste una ruta que ya estaba bien, el buscador puede marcarla de nuevo: el ensayo la trae como venía. Sumala a `ACEPTADAS`, con su motivo.
3. Leé `taller/` durante **25 minutos** y anotá en `informe.md` cada falla: archivo y función, causa, qué permite y cómo lo comprobaste. Para probar una sospecha, escribí una prueba y mirala fallar. Estas son las ideas del tramo. No todas tienen una falla:

   | Idea | Pregunta |
   | --- | --- |
   | El servidor no confía en la pantalla | ¿Algún valor lo tiene que decidir el servidor y llega en el pedido? |
   | Permiso por dato, por rol y por campo | ¿Quién llega a cada ruta, a qué dato y a qué campo? |
   | Un dato no forma parte de una orden | ¿Se pega algo en una consulta? |
   | Un texto ajeno sale como texto | ¿Alguna plantilla lo deja pasar sin convertir? |
   | Las cabeceras limitan el daño | ¿Salen en todas las respuestas? |
   | El ingreso no revela quién tiene cuenta | ¿Cambia la respuesta si la cuenta no existe? |
   | El servidor corta la sesión | ¿Qué queda en la tabla al salir y al pasar el tiempo? |
   | Un cambio sale de una página propia | ¿Qué valores acepta la comprobación del origen? |
   | Un archivo ajeno no elige su tipo | ¿Quién decide con qué tipo se entrega? |
   | El servidor elige a quién se conecta | ¿Se compara el host entero? |
   | Un error no cuenta detalles, un registro no guarda secretos | ¿Qué ve quien hizo el pedido? ¿Qué se anota? |

4. Elegí **tres** y escribí para cada una una prueba que falle, en `pruebas/test_ensayo.py`. Recién después, arreglala. Si la aplicación tiene que rechazar algo, usá el mismo código que ya usa para casos parecidos. `apoyo.py` tiene ayudas: `anonimo()`, `cliente(cuenta)`, `poner_clave`, `mensajes()`, `romper()`, que provoca un error, y `reloj`, que adelanta la hora.
5. Completá en el informe **lo que tus pruebas no cubren**.
6. Recién entonces, compará:

   ```sh
   python3 ../ciberseguridad/tramos/seguridad-web/labs/16-que-la-falla-no-vuelva/fallas.py comparar .
   ```

   Muestra las cinco fallas. De cada una dice si tu aplicación la arregló y si tus pruebas la detectan en una copia que solo tiene esa. Pide tres completas, el uso común andando y todas tus pruebas en verde.
7. Agregá al informe qué te **faltó** encontrar y qué te habría hecho verlo. Si anotaste algo que no está en la lista, puede ser un error tuyo o una falla que nadie puso a propósito: decidilo con una prueba.

**Si no llegás a tres,** escribí hasta dónde llegaste y compará igual. Podés repetir otro día con una carpeta nueva: el azar elige de nuevo.

El mismo script guarda otras fallas y un registro para la evaluación del tramo, con `--evaluacion`. No lo corras ahora: sirve si no las viste.

**Para retomar:** guardá `informe.md`, `test_ensayo.py` y la salida.
