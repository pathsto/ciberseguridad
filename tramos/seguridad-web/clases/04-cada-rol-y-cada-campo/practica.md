# La matriz completa, celda por celda

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, las guías de OWASP y la documentación de Flask y de Python. Sirven para buscar cómo se escribe algo, no para que te den la matriz, las pruebas o el arreglo hechos. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera y seguir otro día. Bajar los archivos e instalar Flask va aparte.

**Si en Desarrollo de software y web ya escribiste y probaste una tabla de permisos**, usala de modelo para las rutas de la parte 1 y empezá por los campos: la segunda tabla de `matriz.py`, y `EDITABLES` en la parte 4.

**Qué necesitás.** Una terminal, un editor de texto y Python 3.10 o posterior. Hace falta conexión una sola vez, para instalar Flask.

**Los archivos.** Bajá el repositorio y copiá la carpeta inicial. Después armá un **entorno virtual**: una carpeta, `.venv`, donde se instala Flask sin tocar el Python de tu sistema.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/04-cada-rol-y-cada-campo/inicial taller04
cd taller04
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` crea el entorno, y `. .venv/bin/activate` lo activa en esa terminal. `pip` es el instalador de Python, y `requirements.txt` dice qué versión de Flask instalar. Si cerrás la terminal, volvé a la carpeta y repetí solo la línea que activa.

Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. En Windows, creá el entorno con `py -m venv .venv`, activalo con `.venv\Scripts\activate` y después escribí `python` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `matriz.py` | Las dos tablas para completar: rutas y campos |
| `pruebas.py` | Un modelo, una prueba del permiso sobre el dato y el lugar para las tuyas |
| `taller.py` | La aplicación. Vas a cambiar `REGLAS`, `autorizar` y `EDITABLES`, que están al principio, y las funciones que los usen |
| `apoyo.py` | Arma talleres de prueba. Trae `codigo` y `cambia`, que hacen un pedido por celda |
| `explorar.py` | Para la parte 2 |
| `templates/reparacion.html` | La página de una reparación |

El caso, las cuentas y los datos son ficticios. No hay página de ingreso: cada prueba deja abierta la sesión de una cuenta. Para que el código sea corto, solo la reparación se ve como página; las demás rutas contestan datos. Nada abre un puerto. No publiques esta aplicación: tiene fallas a propósito.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `No module named 'flask'`: el entorno no está activado, o falta instalar.
- `No module named 'apoyo'` o `'taller'`: no estás en la carpeta `taller04`.
- `ensurepip is not available`: en Ubuntu y Debian, el módulo `venv` se instala aparte, con el paquete `python3-venv`.
- `IndentationError` o `SyntaxError`: mirá la línea que indica y la anterior.
- Si `taller.py` quedó enredado, volvé a copiarlo desde `inicial/`.
- Si `pip` no puede descargar, seguí con las salidas guardadas, como se explica abajo.

**Si no podés instalar Flask,** leé los programas, escribí igual la matriz, las predicciones, las pruebas y el arreglo, y compará con las salidas que trae la solución. En tu informe anotá «leído», no «ejecutado».

## 1. La matriz, antes de mirar el código (30 min)

**Todavía no abras `taller.py`.** Leé, en inglés, «Deny by Default» y «Validate the Permissions on Every Request» en la [guía de autorización de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), y «Solutions» en la de [asignación masiva](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html). Contestá con tus palabras:

1. ¿Qué tiene que hacer una aplicación cuando ninguna regla coincide con el pedido?
2. ¿Por qué la primera guía prefiere una comprobación para toda la aplicación y no una por función?
3. ¿Qué dice la segunda guía de usar solo una lista de campos prohibidos? ¿Y qué es lo que una lista de campos **no** reemplaza?

Si las páginas no abren, contestá con las lecturas y anotá que no lo cotejaste.

Estas son las reglas del taller:

> - Cualquiera puede preguntar si la aplicación está en marcha (`salud`), aunque no haya entrado.
> - Para todo lo demás hay que haber entrado con una cuenta que tenga uno de los tres roles.
> - Los tres roles ven la lista (`lista`) y la página de una reparación (`ver`), y ven y corrigen su propio perfil (`perfil`, `editar_perfil`). De la lista y las páginas, un cliente recibe solo las suyas.
> - Las reparaciones las cargan los clientes (`nueva`).
> - Quien coordina, y nadie más, asigna una reparación (`asignar`) y mira los costos (`costos`).
> - Los tres roles editan una reparación (`editar`), cada uno lo suyo. El cliente corrige el título y el detalle. Quien repara cambia el estado. Quien coordina cambia el título, el detalle, el estado y el costo.
> - En su perfil, cada persona cambia su nombre y su teléfono.
> - Quién repara (`tecnico_id`) se cambia solo con la ruta de asignar, que comprueba que esa cuenta repare. De quién es la reparación (`cuenta_id`) y el rol de una cuenta (`rol`) no se cambian desde ningún formulario: el taller lo hace por fuera de esta aplicación.

1. Completá `matriz.py` con `SI` y `NO`. La fila `salud` ya está. En la tabla de rutas, la columna del cliente es para un cliente con **su propia** reparación.
2. Contá los «no» de cada tabla. ¿Cuál te hizo dudar? Anotá qué frase la decide.
3. ¿Qué fila de la tabla de rutas no alcanza para describir la regla, y por eso hizo falta la otra tabla?

**Para retomar:** guardá `matriz.py` y tus respuestas.

## 2. Qué puede hacer Alma (15 min)

Alma es clienta. `explorar.py` pide lo siguiente con su cuenta, en este orden:

1. la página de su reparación, para ver si muestra el botón «Asignar»;
2. asignar su reparación a Tere;
3. editar su reparación con `costo=1`;
4. los costos del taller;
5. cambiar su perfil con `rol=coordinacion`;
6. los costos, otra vez.

**Predicción.** Con tu matriz, escribí qué **tendría que** contestar cada uno. Después abrí `taller.py`, buscá las funciones y escribí qué **va a** contestar y qué va a quedar en la base. Recién ahí corré:

```sh
python3 explorar.py
```

Explicá los renglones 4 y 6: es la misma cuenta, la misma sesión y la misma ruta. ¿Está mal escrita la función `costos`?

**Para retomar:** guardá la salida y tu explicación.

## 3. Las pruebas, primero en rojo (35 min)

**Todavía no toques `taller.py`.**

1. Leé `test_salud` en `pruebas.py` y corré `python3 pruebas.py`. Cada punto es una prueba que pasó.
2. Escribí `test_rutas`, debajo de `test_salud`: recorre **toda** la tabla `RUTAS`, con una vuelta de `subTest` por celda. `.items()` te da cada ruta con sus cuatro celdas.
3. Escribí `test_campos`: recorre `CAMPOS`. `cambia(rol, campo)` manda ese campo con esa cuenta, mira la base y devuelve `True` si cambió. `ROLES` tiene las tres columnas en orden.
4. **Predicción.** ¿Cuántas celdas van a fallar en cada tabla? ¿Cuáles? Usá lo que leíste de `taller.py`.
5. Corré las pruebas y guardá la salida:

   ```sh
   python3 pruebas.py 2> antes.txt
   ```

   `unittest` escribe por la salida de errores, y `2>` la manda al archivo. Los renglones que empiezan con `FAIL` dicen qué celda es.
6. Compará con tu predicción. Si una celda que esperabas no falla, o falla otra, buscá la causa: puede estar en la matriz, en la prueba o en el código. Si alguna dice `ERROR`, la prueba se cortó antes de comparar: corregila.

**Para retomar:** guardá `pruebas.py` y `antes.txt`.

## 4. Las dos causas (45 min)

**Primera: la decisión está repartida, y olvidarla deja pasar.**

1. Completá `REGLAS` con las nueve rutas. La clave es el nombre de la función, como en tu matriz.
2. Escribí `autorizar`. Ya está registrada con `before_request`: corre antes de cada pedido. Cuidá tres casos: la ruta pública, quien no entró y la ruta que no tiene regla. El rol sale de `cuenta_actual()`.
3. Corré las pruebas. ¿Qué celdas se arreglaron y cuáles siguen igual?
4. Sacá `exigir_rol` y las líneas que lo llaman: la decisión queda en un solo lugar. Volvé a correr. ¿Cambió algo?

**Segunda: se guarda todo lo que llega.**

5. Completá `EDITABLES`, por tabla y por rol.
6. Usalo en `editar` y en `editar_perfil`, antes de `guardar`. Decidí si un campo que no está permitido hace rechazar el pedido o se ignora, y anotá por qué.
7. **Predicción**, y después corré las pruebas. Guardá la salida en `despues.txt`.
8. Corré otra vez `explorar.py` y compará con la parte 2.
9. **Rompelo a propósito.** Agregá `"costo"` a los campos del cliente y corré las pruebas. ¿Falla solo la celda que esperabas? Volvé atrás.

No cambies los nombres de las funciones ni de `COLUMNAS`: el verificador los usa.

**Para retomar:** guardá `taller.py`, `antes.txt` y `despues.txt`.

## 5. Lo que todavía no existe, y lo que dejó de valer (25 min)

1. Escribí `test_una_ruta_sin_regla_queda_cerrada`, en la clase `Permisos`. Agrega una ruta a `self.taller.app` y la pide con cada cuenta de `QUIENES`, como en la lectura 2.
2. Escribí `test_un_rol_retirado_ya_no_pasa`. Cora abre una sesión y pide los costos: tiene que poder. Después, `self.taller.cambiar_rol(CORA, None)` le quita el rol en la base. Con **la misma sesión**, los pide otra vez.
3. Las dos pasan a la primera, porque el arreglo ya está. Para saber que miran lo que tienen que mirar, vas a verlas fallar. **Predicción:** ¿cuántas celdas fallan en cada caso?
   - Hacé que `autorizar` deje pasar una ruta sin regla. Corré, anotá y volvé atrás.
   - Hacé que el rol salga de `session.get("rol")`. Corré, anotá y volvé atrás.
4. Después de quitarle el rol, la página de una reparación le puede seguir mostrando el botón a quien coordinaba. Buscá por qué en `templates/reparacion.html`. ¿Es una falla de seguridad? ¿Lo cambiarías?
5. Corré el verificador desde `taller04`, con el entorno activado:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/04-cada-rol-y-cada-campo/check.sh .
   ```

   En Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\04-cada-rol-y-cada-campo\comprobar.py .`

El verificador trabaja sobre una copia. Primero le hace pedidos a tu aplicación con cuentas nuevas. Después da vuelta cada celda de la matriz, de a una, y mira si tus pruebas avisan. Tarda un rato. Un «Todo coincide» no dice que tus explicaciones estén bien ni que estas reglas sean las que un taller necesita.

**Para retomar:** guardá `pruebas.py` y la salida del verificador.

## 6. Sin ayuda: el banco de herramientas (25 min)

En papel. Caso ficticio. Un barrio presta herramientas. La aplicación tiene tres roles: `socio`, `mostrador` y `tesoreria`. La sesión guarda la cuenta y el rol que tenía al entrar. `cuenta_actual()` lee la cuenta en la base y corta con `401` si nadie entró. La tabla de socios tiene las columnas `nombre`, `telefono`, `multa`, `rol` y `vence`, el día en que termina la membresía.

```python
REGLAS = {
    "inicio": "publica",
    "catalogo": {"socio", "mostrador", "tesoreria"},
    "prestar": {"mostrador"},
    "multas": {"tesoreria"},
    "editar_ficha": {"socio", "mostrador"},
}
PROHIBIDOS = {"socio": {"multa", "rol"}, "mostrador": {"multa"}}


@app.before_request
def autorizar():
    regla = REGLAS.get(request.endpoint)
    if regla == "publica":
        return
    cuenta = cuenta_actual()
    if regla is None:
        app.logger.warning("ruta sin regla: %s", request.endpoint)
        return
    if session["rol"] not in regla:
        abort(403)


@app.post("/ficha")
def editar_ficha():
    """Cada persona corrige su propia ficha."""
    cuenta = cuenta_actual()
    for campo, valor in request.form.items():
        if campo not in PROHIBIDOS[cuenta["rol"]]:
            cuenta[campo] = valor      # queda guardado en la base
    return "guardado"
```

Todas las rutas existen. `/informe` se agregó la semana pasada y muestra lo que debe cada socio. Llegan estos pedidos, cada uno con los datos como estaban al principio:

| | Quién | Pedido |
| --- | --- | --- |
| A | un socio | `GET /multas` |
| B | nadie entró | `GET /informe` |
| C | un socio | `GET /informe` |
| D | alguien de mostrador | `POST /ficha` con `rol=tesoreria` |
| E | un socio | `POST /ficha` con `vence=2030-12-31` |
| F | alguien que era de tesorería: hoy le pusieron el rol `socio`, y su sesión sigue abierta desde ayer | `GET /multas` |
| G | alguien de mostrador | `POST /prestar` |
| H | un socio con multa de 900 | `POST /ficha` con `multa=0` |

Quien la escribió anotó: «Todos los pedidos pasan por una sola función, así que la aplicación niega por defecto. Las pruebas recorren `REGLAS`, con quien no entró y los tres roles: son 20 celdas y pasan todas».

Entregá:

- qué contesta cada pedido y, en los de la ficha, qué queda guardado;
- un dictamen de la nota: qué parte es cierta y qué conclusión no se sigue;
- las causas, cada una con su arreglo, en palabras o en código. Si dos pedidos salen de la misma causa, juntalos;
- por qué esas 20 celdas no encontraron nada, y qué tres pruebas agregarías;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
