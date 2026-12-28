Va en el mismo orden que la consigna: podés leer una parte y corregir la tuya antes de seguir. Si usás un asistente, también te sirve para revisar lo que te diga.<!-- con-niveles  En la versión esencial cuentan las partes 1, 2 y 3.-->

## 1. Los caminos

Son cinco. La cuenta 1 es `Telón de Barro` y sus préstamos son el 1 y el 2.

| Ruta | Pedido desde la cuenta 1 | Qué pasa | Qué lo permite |
| --- | --- | --- | --- |
| `/prestamo` | `id="3"` | Muestra las medidas de Olga y que usa faja médica | Busca por `id` y nada más |
| `/buscar` | `texto="faja"` | Trae el préstamo 3 | `compania = ? AND obra LIKE ? OR medidas LIKE ?`: el `AND` va primero, así que lo que coincide por medidas no mira la compañía |
| `/planilla` | `compania="2"` | Trae los préstamos 3 y 4 | La compañía sale del pedido: `datos.get("compania", quien["id"])` |
| `/resumen` | sin datos | Dice 3, y suyos hay 2 afuera: se deduce que otra compañía tiene uno | Cuenta sin mirar la compañía |
| `/medidas` | `id="3"`, `medidas="otras"` | Cambia las medidas de Olga | El `UPDATE` busca por `id` y nada más |

`/prestamos` está bien: a una compañía le trae solo lo suyo.

Cualquier otro pedido que muestre lo mismo vale. Por ejemplo, desde la cuenta 2, `texto="espalda"` trae también el préstamo 1.

**El objetivo 1 queda en «logrado»** si encontraste los cinco, cada uno con su pedido, lo que se vio y el renglón. Si marcaste `/prestamos` como falla, todavía no: volvé a mirar su consulta.

## 2. El arreglo

Un solo lugar dice qué préstamos alcanza cada cuenta, y todas las rutas lo usan:

```python
def alcance(quien):
    """Qué préstamos alcanza esta cuenta. Va siempre entre paréntesis y con AND."""
    if quien["rol"] == "compania":
        return "(compania = ?)", (quien["id"],)
    return "(1 = 1)", ()


def prestamos(con, quien, condicion="1 = 1", valores=()):
    limite, de_quien = alcance(quien)
    return filas(con.execute(f"SELECT * FROM prestamos WHERE {limite} AND ({condicion})", (*de_quien, *valores)))


@ruta("GET", "/prestamos")
def lista(con, quien, datos):
    return 200, prestamos(con, quien)


@ruta("GET", "/prestamo")
def uno(con, quien, datos):
    encontrados = prestamos(con, quien, "id = ?", (datos["id"],))
    return (200, encontrados[0]) if encontrados else (404, "No existe")


@ruta("GET", "/buscar")
def buscar(con, quien, datos):
    texto = "%" + datos["texto"] + "%"
    return 200, prestamos(con, quien, "obra LIKE ? OR medidas LIKE ?", (texto, texto))


@ruta("GET", "/planilla")
def planilla(con, quien, datos):
    compania = datos.get("compania", quien["id"])
    return 200, prestamos(con, quien, "compania = ?", (compania,))


@ruta("GET", "/resumen")
def resumen(con, quien, datos):
    return 200, {"afuera": len(prestamos(con, quien, "estado = 'afuera'"))}


@ruta("POST", "/medidas")
def medidas(con, quien, datos):
    limite, de_quien = alcance(quien)
    hecho = con.execute(f"UPDATE prestamos SET medidas = ? WHERE {limite} AND id = ?",
                        (datos["medidas"], *de_quien, datos["id"]))
    return (200, "Medidas guardadas") if hecho.rowcount else (404, "No existe")
```

`"id = ?"` y las otras condiciones están escritas en el programa. Lo que llega de afuera viaja siempre por un `?`.

**También vale:**

- escribir la condición de la compañía en cada consulta, si está en las cinco y con los paréntesis;
- traer el préstamo por su número y comparar después su compañía con la de la cuenta, antes de mostrarlo o cambiarlo;
- que `/planilla` rechace el pedido cuando la compañía no es la propia, o que devuelva la propia.

**No vale:**

| Arreglo | Por qué no |
| --- | --- |
| Tapar las medidas en la respuesta y seguir mostrando el préstamo | La obra, los días y la seña también son ajenos |
| Contestar `403` por un préstamo ajeno | La regla 1 pide `404`: el `403` confirma que ese número existe |
| Cerrar `/planilla` a quien mande `compania` | La costurera y la encargada la necesitan |
| Contestar `404` en `/medidas` después de haber guardado | El cambio ya está hecho |

**El objetivo 2 queda en «logrado»** si las cinco primeras pruebas de la parte 3, desde `test_un_prestamo_por_su_numero` hasta `test_medidas`, pasan con tu programa.

## 3. Las pruebas

Estas van adentro de la clase `Pruebas`. **Copialas a otro archivo, `pruebas-solucion.py`, con el mismo comienzo y el mismo final que `pruebas.py`, y correlas también contra tu programa.** Las que siguen en las partes 5 y 6 van en el mismo archivo.

```python
    def test_un_prestamo_por_su_numero(self):
        self.assertEqual(self.pedir(TELON, "GET", "/prestamo", id="3")[0], 404)
        self.assertEqual(self.pedir(PATA, "GET", "/prestamo", id="1")[0], 404)
        self.assertEqual(self.pedir(PATA, "GET", "/prestamo", id="3")[1]["id"], 3)
        self.assertEqual(self.pedir(COSTURA, "GET", "/prestamo", id="3")[1]["id"], 3)

    def test_buscar(self):
        for cuenta, texto, numeros in [(TELON, "faja", []), (TELON, "manga", [2]), (TELON, "jardín", []),
                                       (PATA, "faja", [3]), (PATA, "molino", []), (COSTURA, "faja", [3])]:
            with self.subTest(cuenta=cuenta, texto=texto):
                codigo, lista = self.pedir(cuenta, "GET", "/buscar", texto=texto)
                self.assertEqual([p["id"] for p in lista], numeros)

    def test_planilla(self):
        codigo, lista = self.pedir(TELON, "GET", "/planilla", compania="2")
        self.assertNotIn("Nadie riega", str(lista))
        self.assertEqual([p["id"] for p in self.pedir(TELON, "GET", "/planilla")[1]], [1, 2])
        self.assertEqual([p["id"] for p in self.pedir(COSTURA, "GET", "/planilla", compania="2")[1]], [3, 4])

    def test_resumen(self):
        for cuenta, afuera in [(TELON, 2), (PATA, 1), (ENCARGO, 3)]:
            with self.subTest(cuenta=cuenta):
                self.assertEqual(self.pedir(cuenta, "GET", "/resumen")[1], {"afuera": afuera})

    def test_medidas(self):
        antes = self.prestamo(3)
        self.assertEqual(self.pedir(TELON, "POST", "/medidas", id="3", medidas="cambiadas")[0], 404)
        self.assertEqual(self.prestamo(3), antes)
        for cuenta in (PATA, COSTURA):
            with self.subTest(cuenta=cuenta):
                texto = f"Olga: cintura {cuenta}"
                self.assertEqual(self.pedir(cuenta, "POST", "/medidas", id="3", medidas=texto)[0], 200)
                self.assertEqual(self.prestamo(3)["medidas"], texto)
```

Con el programa recibido fallan las cinco. Con el corregido pasan.

**Para probar tus pruebas,** volvé a poner una falla por vez en tu programa. Cada una tiene que hacer fallar a alguna:

| Falla | La que la nota acá |
| --- | --- |
| `/prestamo` busca por `id` y nada más | `test_un_prestamo_por_su_numero` |
| `/buscar` sin los paréntesis | `test_buscar`, con `faja` |
| `/planilla` toma la compañía del pedido | `test_planilla` |
| `/resumen` cuenta todo | `test_resumen` |
| `/medidas` cambia por `id` y nada más | `test_medidas` |
| El personal queda limitado como una compañía | las cinco |

Si tu prueba de `/buscar` usa un texto de la obra, como `jardín`, no nota la falla: esa mitad de la consulta sí miraba la compañía.

**El objetivo 3 queda en «logrado»** si tus pruebas fallan con el programa recibido por la falla que buscan, pasan con el tuyo y notan las seis fallas de la tabla. La de `/medidas` tiene que mirar la base después del `404`: si no, pasaría un programa que contesta que no y guarda igual. No hace falta que cada prueba compruebe todo: cuenta lo que notan juntas.

## 4. Las rutas y los requisitos<!-- con-niveles  (para profundizar)-->

La lista sale de `RUTAS`, o de leer cada `@ruta`: son diez. En la nota faltan tres:

| Ruta | Reglas que la alcanzan |
| --- | --- |
| `GET /planilla` | la 1 y la 2 |
| `POST /devolucion` | la 5 |
| `GET /telefonos` | la 5 |

Un requisito posible para cada regla:

| Regla | Requisito |
| --- | --- |
| 1 | Una compañía no puede ver un préstamo ajeno, y se nota porque recibe `404` |
| 3 | La encargada no puede cambiar medidas, y se nota porque recibe `403` y en la base siguen las de antes |
| 4 | Una compañía no puede pedir una prenda por 31 días, y se nota porque recibe `400` y no hay un préstamo nuevo |
| 5 | Una compañía no puede anotar una devolución, y se nota porque recibe `403` y el préstamo sigue `afuera` |
| 6 | Una compañía no puede cambiarse el rol, y se nota porque en la base sigue en `compania` |
| 7 | Ninguna cuenta puede usar una ruta sin regla, y se nota porque recibe `403` aunque la ruta exista |

**El objetivo 4 queda en «logrado»** si nombraste las tres rutas con su regla y si cada uno de tus seis requisitos dice quién, qué no puede y algo que se ve. «La aplicación tiene que ser segura» o «se controlan los permisos» no se pueden probar.

## 5. El pedido nuevo<!-- con-niveles  (para profundizar)-->

```python
@ruta("POST", "/pedido")
def pedido(con, quien, datos):
    obra = datos.get("obra", "").strip()
    if not 1 <= len(obra) <= 80:
        return 400, "La obra lleva entre 1 y 80 caracteres"
    try:
        dias = int(datos.get("dias", ""))
    except ValueError:
        return 400, "Los días van en un número entero"
    if not 1 <= dias <= 30:
        return 400, "Se presta entre 1 y 30 días"
    prenda = con.execute("SELECT * FROM prendas WHERE id = ?", (datos.get("prenda"),)).fetchone()
    if prenda is None:
        return 400, "Esa prenda no está en el catálogo"
    nuevo = con.execute(
        "INSERT INTO prestamos (compania, obra, prenda, dias, sena, medidas, estado) VALUES (?, ?, ?, ?, ?, '', 'afuera')",
        (quien["id"], obra, prenda["id"], dias, prenda["sena"]))
    return 200, {"id": nuevo.lastrowid}
```

La seña no se lee del pedido: el servidor ya la tiene. Con `int`, un texto como `diez` corta con `ValueError`, y por eso se atrapa. El título se guarda como llegó, con su apóstrofo, y viaja por parámetros.

```python
    def cuantos(self):
        return self.con.execute("SELECT count(*) FROM prestamos").fetchone()[0]

    def test_pedido_que_no_va(self):
        bien = {"obra": "El molino sordo", "prenda": "1", "dias": "10"}
        for cambio in [{"dias": "0"}, {"dias": "-3"}, {"dias": "31"}, {"dias": "diez"}, {"dias": ""},
                       {"prenda": "99"}, {"obra": "   "}, {"obra": "a" * 81}]:
            with self.subTest(cambio=cambio):
                self.assertEqual(self.pedir(TELON, "POST", "/pedido", **{**bien, **cambio})[0], 400)
                self.assertEqual(self.cuantos(), 4)

    def test_pedido_que_va(self):
        for dias in ("1", "30"):
            with self.subTest(dias=dias):
                obra = "¿Y si O'Hara vuelve? 🎭"
                codigo, nuevo = self.pedir(TELON, "POST", "/pedido", obra=obra, prenda="2", dias=dias)
                self.assertEqual(codigo, 200)
                guardado = self.prestamo(nuevo["id"])
                self.assertEqual((guardado["compania"], guardado["obra"], guardado["dias"], guardado["sena"]),
                                 (TELON, obra, int(dias), 6500))

    def test_la_sena_no_viene_del_pedido(self):
        self.pedir(TELON, "POST", "/pedido", obra="El molino sordo", prenda="2", dias="10", sena="1")
        self.assertEqual(self.con.execute("SELECT count(*) FROM prestamos WHERE sena = 1").fetchone()[0], 0)

    def test_los_espacios_de_las_puntas_no_cuentan(self):
        obra = " " + "a" * 80 + " "
        self.assertEqual(self.pedir(TELON, "POST", "/pedido", obra=obra, prenda="1", dias="5")[0], 200)
```

Con el programa recibido, las dos primeras y la última dan `ERROR` y no `FAIL`: la función busca `datos["sena"]`, el pedido no la trae y el programa se corta. Para ver la falla de los días, mandá también una seña.

**La parte 5 está lista** si estas cuatro pruebas pasan con tu programa y si las tuyas prueban por lo menos un valor de más y uno de menos en los días, una prenda que no existe, una obra vacía, la seña mandada desde afuera y un pedido correcto con el apóstrofo. Tienen que mirar que lo rechazado no se haya guardado.

## 6. Los roles<!-- con-niveles  (para profundizar)-->

Una tabla con las reglas, y la pregunta en `pedir`, antes de llegar a cada función. El `set()` es lo que cierra una ruta que nadie anotó:

```python
TODAS = {"compania", "costurera", "encargada"}
REGLAS = {
    ("GET", "/prestamos"): TODAS,
    ("GET", "/prestamo"): TODAS,
    ("GET", "/buscar"): TODAS,
    ("GET", "/planilla"): TODAS,
    ("GET", "/resumen"): TODAS,
    ("POST", "/medidas"): {"compania", "costurera"},
    ("POST", "/pedido"): {"compania"},
    ("POST", "/devolucion"): {"encargada"},
    ("GET", "/telefonos"): {"encargada"},
    ("POST", "/mi-cuenta"): TODAS,
}
EDITABLES = {"telefono"}


def pedir(con, cuenta, metodo, camino, **datos):
    """Hace un pedido como la cuenta que ya entró. Devuelve el código y la respuesta."""
    quien = con.execute("SELECT * FROM cuentas WHERE id = ?", (cuenta,)).fetchone()
    if quien is None:
        return 401, "Primero hay que entrar"
    if (metodo, camino) not in RUTAS:
        return 404, "No existe"
    if quien["rol"] not in REGLAS.get((metodo, camino), set()):
        return 403, "Tu cuenta no puede hacer esto"
    with con:
        return RUTAS[metodo, camino](con, quien, datos)


@ruta("POST", "/devolucion")
def devolucion(con, quien, datos):
    hecho = con.execute("UPDATE prestamos SET estado = 'devuelto' WHERE id = ?", (datos["id"],))
    return (200, "Devolución anotada") if hecho.rowcount else (404, "No existe")


@ruta("POST", "/mi-cuenta")
def mi_cuenta(con, quien, datos):
    if not set(datos) <= EDITABLES:
        return 400, "Ese campo no se cambia desde acá"
    con.execute("UPDATE cuentas SET telefono = ? WHERE id = ?", (datos["telefono"], quien["id"]))
    return 200, "Cuenta guardada"
```

**También vale** que `@ruta` pida los roles de cada ruta, si no se puede registrar una sin decirlos o si la que no los dice queda cerrada. En ese caso, cambiá la última prueba para registrar la ruta a tu manera.

**No vale** una comprobación escrita en cada función: anda hoy, y la próxima ruta nace abierta. Tampoco una lista de campos prohibidos en `/mi-cuenta`: si se nombra `rol` y nada más, se pueden cambiar `nombre` e `id`.

```python
    def test_quien_puede_que(self):
        medidas = {"id": "1", "medidas": "Ruth: espalda 39"}
        pedido = {"obra": "El molino sordo", "prenda": "1", "dias": "10"}
        casos = [
            ("POST", "/medidas", medidas, {TELON: 200, COSTURA: 200, ENCARGO: 403}),
            ("POST", "/pedido", pedido, {TELON: 200, COSTURA: 403, ENCARGO: 403}),
            ("POST", "/devolucion", {"id": "1"}, {TELON: 403, COSTURA: 403, ENCARGO: 200}),
            ("GET", "/telefonos", {}, {TELON: 403, COSTURA: 403, ENCARGO: 200}),
            ("GET", "/prestamos", {}, {TELON: 200, COSTURA: 200, ENCARGO: 200}),
        ]
        for metodo, camino, datos, esperados in casos:
            for cuenta, esperado in esperados.items():
                with self.subTest(camino=camino, cuenta=cuenta):
                    self.con = roperia.nueva()
                    antes = self.prestamo(1)
                    self.assertEqual(self.pedir(cuenta, metodo, camino, **datos)[0], esperado)
                    if esperado == 403:
                        self.assertEqual((self.prestamo(1), self.cuantos()), (antes, 4))

    def test_nadie_se_cambia_el_rol(self):
        self.pedir(TELON, "POST", "/mi-cuenta", rol="encargada", telefono="555-0199")
        cuenta = "SELECT rol, telefono FROM cuentas WHERE id = 1"
        self.assertEqual(self.con.execute(cuenta).fetchone()["rol"], "compania")
        self.assertEqual(self.pedir(TELON, "POST", "/mi-cuenta", telefono="555-0177")[0], 200)
        self.assertEqual(self.con.execute(cuenta).fetchone()["telefono"], "555-0177")

    def test_una_ruta_sin_regla_queda_cerrada(self):
        roperia.ruta("GET", "/nueva")(lambda con, quien, datos: (200, "hola"))
        self.addCleanup(roperia.RUTAS.pop, ("GET", "/nueva"))
        for cuenta in (TELON, COSTURA, ENCARGO):
            self.assertEqual(self.pedir(cuenta, "GET", "/nueva")[0], 403)
```

La tabla de esta prueba se escribe leyendo las reglas del teatro. Si se copiara de `REGLAS`, un error estaría en los dos lados y la prueba pasaría.

| Falla | La que la nota |
| --- | --- |
| Una ruta sin regla queda abierta | `test_una_ruta_sin_regla_queda_cerrada` |
| Cualquiera anota una devolución | `test_quien_puede_que` |
| La costurera ve los teléfonos | `test_quien_puede_que` |
| `/mi-cuenta` acepta `rol` | `test_nadie_se_cambia_el_rol` |

**El objetivo 5 queda en «logrado»** si la parte 5 está lista, si estas tres pruebas pasan con tu programa, si el permiso se pregunta en un solo lugar y si tus pruebas notan las cuatro fallas de la tabla.

## 7. Cómo seguir

- **<!-- con-niveles Todos los objetivos de tu versión--><!-- sin-niveles -->Los cinco objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que le toca. Si necesitaste copiar la solución, cerrala y volvé a escribirla otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** escribí su caso como prueba y correlo con los dos programas. Vale lo que da.

> **Fuente:** el caso, el programa, la solución y las pruebas son propios. Los resultados salen de correrlos con Python 3.14. Que `AND` se agrupa antes que `OR`, de [SQL Language Expressions](https://sqlite.org/lang_expr.html), de SQLite, dominio público. La lista de campos permitidos, de [Mass Assignment](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html), de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias.
