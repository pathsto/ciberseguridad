# Un solo lugar, y lo que falta se niega

## Una comprobación por función se olvida

La copia del taller pregunta el rol dentro de cada función:

```python
def costos():
    exigir_rol("coordinacion")
    return {"total": ...}


def asignar(numero):
    la_reparacion(numero)
    ...
```

`exigir_rol` corta el pedido con un `403` si el rol no es ese. En `asignar` nadie la escribió. No hay un error ni un aviso: la función trabaja bien, y trabaja para cualquiera que haya entrado.

Agregar la línea que falta arregla esa ruta. La próxima función que alguien escriba apurado vuelve a nacer abierta. La causa no es el olvido, que va a pasar: es que **olvidarse deja pasar**.

## Preguntar antes de llegar a la función

Flask permite registrar una función que corre antes de cada pedido, con `before_request`. Si esa función devuelve algo o corta con `abort`, la ruta no se llega a ejecutar. Ahí va la pregunta, una sola vez para todas:

```python
PUBLICA = "pública"
REGLAS = {
    "salud": PUBLICA,
    "costos": {"coordinacion"},
}


def autorizar():
    if request.endpoint is None:
        return
    regla = REGLAS.get(request.endpoint)
    if regla == PUBLICA:
        return
    rol = cuenta_actual()["rol"]
    if regla is None or rol not in regla:
        abort(403)
```

1. **`REGLAS`** es la decisión, escrita como datos. Las llaves con un solo texto adentro, `{"coordinacion"}`, son un conjunto de Python.
2. **`request.endpoint`** es el nombre de la ruta que coincide con el pedido. Acá es el nombre de su función. Si ninguna coincide vale `None`, y Flask contesta después que no existe.
3. **`REGLAS.get(...)`** busca la regla. Si la ruta no figura, devuelve `None`.
4. **Pública** es una palabra que alguien escribió. No alcanza con que falte la regla.
5. **`cuenta_actual()`** lee la cuenta en la base, y corta con `401` si nadie entró.
6. **`regla is None`** es negar por defecto. Una ruta que nadie anotó contesta `403`, también para quien coordina.

Ahora olvidarse cierra. Quien agregue una ruta y no escriba su regla lo va a notar enseguida, porque no le va a andar ni a esa persona.

Esto no reemplaza el permiso sobre el dato. `autorizar` deja que Bruno edite reparaciones; que no edite la de Alma lo decide `la_reparacion`, dentro de la función.

## De dónde sale el rol

En esta aplicación la sesión guarda dos cosas al entrar: el número de la cuenta y el rol que tenía **en ese momento**. La cookie va firmada y nadie la puede cambiar sin que se note. Pero que nadie la haya cambiado no quiere decir que siga siendo cierta.

El lunes Cora coordina y entra. El martes pasa a otra tarea y le sacan el rol en la base. Su sesión sigue abierta y dice `coordinacion`. Si el permiso sale de la sesión, Cora conserva el rol hasta que salga.

Por eso `autorizar` lee el rol de la base en cada pedido. El cambio vale desde el pedido siguiente.

## Recorrer la matriz con una prueba

Python trae `unittest`, un módulo para escribir pruebas. Una prueba es una función que empieza con `test_` y compara lo que pasó con lo que se esperaba. Para mandar pedidos se usa el **cliente de prueba** de Flask, que se los entrega a la aplicación dentro del mismo programa, sin abrir un puerto.

```python
def test_salud(self):
    for quien, pasa in zip(QUIENES, RUTAS["salud"]):
        with self.subTest(ruta="salud", quien=quien):
            if pasa:
                self.assertLess(codigo(quien, "salud"), 400)
            else:
                self.assertIn(codigo(quien, "salud"), (401, 403))
```

- **`zip`** avanza por las dos listas a la vez: cada persona con su celda.
- **`codigo`** está en `apoyo.py`, un archivo de la práctica. Hace el pedido en un taller nuevo y devuelve el código.
- **`assertLess(a, 400)`** pide que `a` sea menor que 400. **`assertIn`** pide que esté en la lista.
- **`subTest`** marca cada vuelta como un caso aparte. Si una celda falla, la prueba dice cuál y sigue con las demás. Sin `subTest` se corta en la primera, y no te enterás del resto.

`RUTAS` es **tu** matriz, la que escribiste a partir de lo que dice el taller. No la armes copiando `REGLAS`. Si la prueba lee la misma tabla que la aplicación y ahí dice que un técnico ve los costos, las dos van a estar de acuerdo y la prueba va a pasar. Dos tablas escritas por separado se pueden contradecir, y esa contradicción es lo que buscás.

## Para completar: la ruta que nadie anotó

Falta probar lo que todavía no existe. La prueba le agrega a la aplicación una ruta sin regla y la pide con todas las cuentas:

```python
self.taller.app.add_url_rule("/informe", "informe", lambda: "costos del mes")
for quien, cuenta in QUIENES.items():
    with self.subTest(quien=quien):
        respuesta = self.taller.entrar(cuenta).get(____)
        self.assertIn(respuesta.status_code, ____)
```

`lambda: "costos del mes"` es una función sin nombre que devuelve ese texto. Pensá qué va en cada hueco, y por qué se recorre también a quien coordina: lo vas a escribir en la práctica.

> **Fuente:** negar por defecto, comprobar en un lugar que valga para toda la aplicación y no función por función, y probar los permisos, adaptados de [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), de OWASP. Que un cambio de permisos se aplique enseguida, de V8.3 en [ASVS 5.0](https://github.com/OWASP/ASVS/tree/master/5.0/en), de OWASP. Los dos, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. Qué hacen `before_request` y `request.endpoint`, de la [API de Flask](https://flask.palletsprojects.com/en/stable/api/), de Pallets, y qué hace `subTest`, de la documentación de [unittest](https://docs.python.org/3/library/unittest.html#distinguishing-test-iterations-using-subtests), de Python Software Foundation; solo se enlazan. Los programas son propios.
