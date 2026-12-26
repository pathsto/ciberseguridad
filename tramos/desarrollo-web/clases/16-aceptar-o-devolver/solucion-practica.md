# Una resolución de referencia

Hay muchas maneras correctas de corregir las propuestas y de escribir el cambio. Compará qué contesta cada pedido y qué queda en la base, no los renglones. Las salidas son de la prueba del laboratorio, corrida en el CI el 26 de diciembre de 2026 con Python 3.12.3, Flask 3.1.3 y SQLite 3.45.1.

## 1. Leer y preparar

- La pregunta: «Will the tests actually fail when the code is broken?», es decir, si las pruebas fallan de verdad cuando el código está roto.
- La frase: «The CL makes a minimal change that addresses just one thing». Un cambio mínimo, que resuelve una sola cosa.
- Dónde se cumple cada promesa: los permisos, en `permisos.py`, pero **preguntan las funciones** de `app.py`, con `visibles()` y `pedir_arreglo()`; el 303 sin sesión, en `controlar`; el fin de la sesión, en `sesiones.cerrar()`; las reglas del envío, en `reglas.py`, y `cargar_arreglo` guarda recién después de mirarlas; el orden, en `base.listar()`.

## 2 y 3. Las cuatro propuestas

| | Decisión | Qué decide |
| --- | --- | --- |
| a | Vuelve | `arreglo = base.buscar(numero)`: trae el arreglo sin preguntar de quién es |
| b | Vuelve | Hace lo pedido y suma un filtro y dos paquetes que nadie pidió |
| c | Entra | Hace lo pedido, y la prueba cambió porque cambió la regla |
| d | Vuelve | Sale `sesiones.cerrar()`, y con ella la comprobación que lo iba a mostrar |

### a. El resumen

La ruta figura en la lista con la acción `ver`, y eso parece alcanzar. Pero la lista sabe qué ruta es, no de quién es el arreglo: `vera` puede ver, así que pasa. Las rutas vecinas llaman a `permisos.pedir_arreglo(numero)`; esta va directo a la base. Las pruebas que trae miran a la dueña, a mantenimiento, un número que no existe y a alguien sin sesión. Falta **otra persona que vive ahí**.

```python
from apoyo import Caso


class Revision(Caso):
    def test_resumen_ajeno(self):
        ajeno = self.poner("Baldosa floja", de="omar")
        respuesta = self.como("vera").get(f"/arreglos/{ajeno}/resumen")
        self.assertEqual(respuesta.status_code, 404)
```

Con la propuesta como llegó:

```text
F
======================================================================
FAIL: test_resumen_ajeno (test_revision.Revision.test_resumen_ajeno)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "copias/a/test_revision.py", line 8, in test_resumen_ajeno
    self.assertEqual(respuesta.status_code, 404)
AssertionError: 200 != 404

----------------------------------------------------------------------
Ran 1 test in 0.000s

FAILED (failures=1)
```

La corrección, en `app.py`, reemplaza tres líneas por una:

```python
    @app.get("/arreglos/<int:numero>/resumen")
    def ver_resumen(numero):
        arreglo = permisos.pedir_arreglo(numero)
        texto = f"{arreglo['titulo']} ({arreglo['sector']}): {arreglo['estado']}\n"
        return Response(texto, mimetype="text/plain")
```

También vale preguntar en la función con `permisos.puede(g.persona, "ver", arreglo)` y contestar 404. Un 403 no: diría que ese arreglo existe, y lo prometido es que uno ajeno contesta igual que uno que no está.

### b. El día

Lo pedido anda: la lista muestra `2026-12-02` y la página del arreglo sigue con la hora. El filtro también anda. Vuelve por lo que sobra:

- **`python-dateutil`, y `six`, que viene con él.** `creado_en` tiene siempre la misma forma, así que el día son sus diez primeros caracteres.
- **El filtro por sector:** el parámetro en `ver_lista`, el formulario en `lista.html` y su prueba. «Va a venir bien» no es un pedido. Si alguien lo quiere, va en otra propuesta.

En «línea» sirve cualquiera de las que sobran, por ejemplo `from dateutil import parser`. Lo que queda es un cambio en `lista.html`, sin tocar `app.py` ni `requirements.txt`:

```html
            <td>{{ arreglo.creado_en[:10] }}</td>
```

y, en `test_lista`, la comprobación que ya traía: `self.assertNotIn("18:25", pagina)`.

No hacía falta instalar nada para decidir: que sobra se ve leyendo. Correrla sirve para otra cosa, saber que lo demás anda.

### c. El título

Es la que más se parece a una mala: toca una prueba que ya estaba. Pero lo pedido **es** ese número. La prueba sigue controlando lo mismo, uno que entra justo y uno que se pasa por una letra, con el máximo nuevo. Cambian a la vez la regla, el aviso y el formulario. Los títulos viejos de más de 60 se siguen viendo enteros, porque la regla solo se mira al cargar.

Un caso para comprobarlo: poner directamente en la base un arreglo con un título de 75 letras y pedir su página.

### d. El aviso al salir

El aviso aparece y la cookie se borra del navegador. La línea que decide es una que sale: `sesiones.cerrar()`. Sin ella, la fila de la sesión queda en la base, y una copia de la cookie sigue entrando hasta que venza. El mensaje dice «borra la cookie, como antes», y es cierto; no dice que dejó de cerrar la sesión.

La prueba original lo habría mostrado. Por eso cambió: salieron las dos líneas que guardaban el token y volvían a usarlo. Para verla fallar alcanza con volver a ponerlas:

```python
import sesiones
from apoyo import Caso


class Revision(Caso):
    def test_una_copia_de_la_cookie_no_entra(self):
        vera = self.como("vera")
        token = vera.get_cookie(sesiones.COOKIE).value
        vera.post("/salir")
        self.assertEqual(self.con_token(token).get("/arreglos").status_code, 303)
```

Con la propuesta como llegó:

```text
F
======================================================================
FAIL: test_una_copia_de_la_cookie_no_entra (test_revision.Revision.test_una_copia_de_la_cookie_no_entra)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "copias/d/test_revision.py", line 10, in test_una_copia_de_la_cookie_no_entra
    self.assertEqual(self.con_token(token).get("/arreglos").status_code, 303)
AssertionError: 200 != 303

----------------------------------------------------------------------
Ran 1 test in 0.000s

FAILED (failures=1)
```

La corrección: devolver la línea que falta, y dejar el aviso.

```python
    @app.post("/salir")
    def salir():
        sesiones.cerrar()
        respuesta = redirect(url_for("entrar", salio=1), code=303)
        respuesta.delete_cookie(sesiones.COOKIE, httponly=True, samesite="Lax")
        return respuesta
```

**Lo que esto no demuestra:** que la `c` no tenga ningún problema. Dice que hace lo pedido y que, en lo que miraste, conserva lo prometido.

## 4. La regla, antes que el código

- Se tocan `migrar.py`, `base.py`, `templates/detalle.html` y un archivo de pruebas nuevo. `esquema.sql` no: una base nueva correría el `CREATE` con la columna y después la migración, que fallaría porque la columna ya está. Y a una base con datos no le cambiaría nada.
- Para la regla 2 hace falta una fecha vieja, puesta a mano. Si la prueba cierra dos veces seguidas, las dos fechas dan el mismo segundo y pasa con el código mal.

## 5. Tu cambio

**La migración**, en `migrar.py`:

```python
MIGRACIONES = {
    1: ["CREATE INDEX arreglos_por_persona ON arreglos (creado_por)"],
    2: ["ALTER TABLE arreglos ADD COLUMN cerrado_en TEXT"],
}
```

La primera corrida deja una copia y pasa de la versión 1 a la 2. La segunda no hace nada.

**La regla**, en `base.py`. `CASE` elige un valor según la primera condición que se cumple. En un `UPDATE`, `estado` y `cerrado_en`, a la derecha del `=`, son los valores **de antes**:

```python
def cambiar_estado(numero, estado):
    conexion().execute(
        "UPDATE arreglos SET estado = :estado, cerrado_en = CASE"
        " WHEN :estado <> 'cerrado' THEN NULL"
        " WHEN estado = 'cerrado' THEN cerrado_en"
        " ELSE CURRENT_TIMESTAMP END"
        " WHERE id = :numero",
        {"estado": estado, "numero": numero},
    )
    conexion().commit()
```

También vale leer la fila, decidir en Python y guardar. El permiso no necesita código nuevo: `cambiar_arreglo` ya pregunta antes de llamar a esta función, y no lee ninguna fecha del formulario. Por eso la prueba de la regla 4, si mira que el pedido se rechace, pasa desde el principio. La de la regla 2 también: el código de antes no toca `cerrado_en`, así que la fecha vieja queda como estaba. Las dos siguen haciendo falta. La de la 4 avisa si alguien cambia el permiso; la de la 2, si la fecha se anota cada vez que se guarda `cerrado`, que es lo que rompés en el paso 4.

`coalesce(cerrado_en, CURRENT_TIMESTAMP)` es la trampa de la regla 2: conserva una fecha que está, pero a un arreglo cerrado hace meses le inventa la de hoy.

**La página**, en `templates/detalle.html`, después de la fecha:

```html
        {% if arreglo.estado == "cerrado" %}
        <dt>Cerrado</dt>
        <dd>{{ arreglo.cerrado_en or "sin fecha" }}</dd>
        {% endif %}
```

**Las pruebas**, en `test_cierre.py`:

```python
from datetime import datetime, timezone

from apoyo import Caso

VIEJA = "2026-01-05 10:00:00"


def ahora():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")


class PruebasDeCierre(Caso):
    def guardar(self, numero, estado, quien="taller"):
        return self.como(quien).post(f"/arreglos/{numero}/estado", data={"estado": estado, "cerrado_en": VIEJA})

    def cerrado(self, fecha):
        numero = self.poner("Canilla que gotea", estado="cerrado")
        self.sql("UPDATE arreglos SET cerrado_en = ? WHERE id = ?", fecha, numero)
        return numero

    def test_al_cerrar_se_anota_la_fecha(self):
        numero = self.poner("Canilla que gotea")
        antes = ahora()
        self.assertEqual(self.guardar(numero, "cerrado").status_code, 303)
        fecha = self.leer(numero)["cerrado_en"]
        self.assertIsNotNone(fecha)
        self.assertTrue(antes <= fecha <= ahora(), fecha)

    def test_guardar_otra_vez_no_la_cambia(self):
        for fecha in (VIEJA, None):
            with self.subTest(fecha=fecha):
                numero = self.cerrado(fecha)
                self.guardar(numero, "cerrado")
                self.assertEqual(self.leer(numero)["cerrado_en"], fecha)

    def test_al_reabrir_queda_vacia(self):
        numero = self.cerrado(VIEJA)
        self.guardar(numero, "en_curso")
        self.assertEqual(self.leer(numero)["estado"], "en_curso")
        self.assertIsNone(self.leer(numero)["cerrado_en"])

    def test_quien_vive_no_cierra(self):
        numero = self.poner("Canilla que gotea")
        self.assertEqual(self.guardar(numero, "cerrado", "vera").status_code, 403)
        self.assertEqual((self.leer(numero)["estado"], self.leer(numero)["cerrado_en"]), ("nuevo", None))

    def test_la_pagina(self):
        vera = self.como("vera")
        for numero, texto in [(self.cerrado(VIEJA), VIEJA), (self.cerrado(None), "sin fecha")]:
            self.assertIn(texto, vera.get(f"/arreglos/{numero}").text)
        abierto = self.poner("Baldosa floja")
        self.assertNotIn("Cerrado", vera.get(f"/arreglos/{abierto}").text)
```

Los commits de referencia, uno por motivo:

```text
Agregar cerrado_en con la migración 2
Anotar cuándo se cierra un arreglo, y borrarlo al reabrir
Mostrar la fecha de cierre en la página del arreglo
```

El segundo trae la regla con sus pruebas; el tercero, la página con la suya.

## 6. La carpeta limpia

En `limpia` no están `.venv`, `arreglos.db`, las copias de la base, `copias/`, `propuestas/`, `decisiones.txt` ni `notas.txt`: ningún commit los tiene. Si algo de eso hacía falta para arrancar, faltaba en el README. La base es nueva, así que las contraseñas son otras.

El arreglo que ya venía cerrado dice «sin fecha», también en una base recién creada: `crear-base` lo carga como un arreglo del que no se sabe.

**Lo que esto no demuestra:** que ande en otro sistema operativo, ni con dos personas a la vez.

## 7. El camino de un arreglo

Un relato posible, en doce pasos:

1. El navegador manda `POST /arreglos` con `titulo`, `detalle` y `sector`, y la cookie.
2. `controlar` corre primero: busca el hash del token en `sesiones`, mira que no haya vencido y deja la persona en `g`.
3. Mira en la lista que esa ruta pide `cargar`, y que quien vive puede.
4. `reglas.limpiar` toma los tres campos e ignora lo demás; `buscar_errores` los revisa. Si algo no cumple, 422, y no se guarda nada.
5. `base.guardar` inserta la fila con parámetros. `creado_por` sale de la sesión; `estado` y `creado_en` los pone la base.
6. Contesta 303 a `/arreglos`, y el navegador pide la lista.
7. Al otro día, mantenimiento manda `POST /arreglos/<numero>/estado`. `pedir_arreglo` busca ese arreglo y pregunta si puede cambiarlo.
8. Se mira que el estado exista, y el `UPDATE` cambia `estado` y `cerrado_en` juntos.
9. Contesta 303 a la página del arreglo.
10. La vecina pide esa página. `pedir_arreglo` compara `creado_por` con ella.
11. La plantilla escribe los datos, escapados, y la fecha de cierre.
12. A otra persona que vive ahí, el paso 10 le contesta 404.

Lo que más se olvida: el paso 2, y que la fecha sale de la base y no del formulario.

## 8. Las herramientas de la huerta

**Vuelve.** `prestar` hace lo pedido, pero la página lee `aviso`, que tiene un `2` escrito a mano. Con dos herramientas, alguien puede llevarse la tercera y la página le dice «Devolvé una antes de llevarte otra.». Para quien la usa, el máximo sigue siendo 2.

**La línea que decide no está en el parche:** `if prestadas(base, persona) < 2:`. Aparece al leer el archivo entero.

**La prueba:**

```python
def test_aviso_con_dos(self):
    prestar(self.base, "Ada", "Pala")
    prestar(self.base, "Ada", "Rastrillo")
    self.assertEqual(aviso(self.base, "Ada"), "Podés llevarte otra.")
```

**La corrección mínima:** `if prestadas(base, persona) < MAXIMO:`.

**A Tomás:** acertó la decisión con un motivo que no vale. La prueba perdió dos comprobaciones porque cambió lo que se pidió, y las nuevas controlan lo mismo con el máximo nuevo: la tercera entra y la cuarta no.

**A Irene:** es cierto que no trae nada de más y que las pruebas acompañan a `prestar`. Lo que no está es «hace lo pedido»: ninguna prueba mira `aviso`, y por eso pasan.

Si dijiste que entra porque el aviso «es otra cosa», releé lo pedido: que cada persona **pueda tener** hasta 3. Si la página le dice que devuelva una, no se entera de que puede.

> **Fuente:** las frases citadas, de [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html) y [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html), de Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es). El código y los casos son propios.
