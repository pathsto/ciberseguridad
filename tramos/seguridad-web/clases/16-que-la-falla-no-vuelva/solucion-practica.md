# Solución: del aviso a la prueba que cuida todo

Las salidas son del @@FECHA@@. Las dieron estos mismos programas en el CI del repositorio, que son las pruebas que corren solas con cada cambio, con Ubuntu 24.04, Python @@PY@@ y Flask 3.1.3. De las pruebas mostramos solo los renglones que dicen qué falló, sin el tiempo. No probamos Windows ni Mac.

Tus programas no tienen que ser iguales a estos. Compará qué hacen y qué detectan.

## 1. Un aviso, una prueba

La guía dice que ayudan a encontrar los errores más sencillos rápido y antes de publicar, y que no reemplazan una prueba hecha con cuidado por alguien que sabe.

```python
    def test_el_comprobante_ajeno_no_se_ve(self):
        respuesta = self.taller.pedir("reparaciones.comprobante", "bruno", 1)
        self.assertEqual(respuesta.status_code, 404)
        self.assertNotIn("Vidrio partido", respuesta.text)

    def test_el_comprobante_propio_se_ve(self):
        respuesta = self.taller.pedir("reparaciones.comprobante", "ana", 1)
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("Vidrio partido", respuesta.text)
```

Falla la primera. La segunda pasa antes y después: cuida que el arreglo no cierre la puerta para todos.

@@parte 1, antes@@

**La causa:** una ruta recibe el número de una reparación y la busca solo por ese número, sin preguntar si le corresponde a la cuenta que la pide. `@permitir` está y no alcanza: mira el **rol**, y Bruno también es cliente.

```python
def comprobante(numero):
    fila = buscar_permitida(numero)
    return texto_plano(f"Reparación {numero}: {fila['titulo']}. A nombre de {fila['apellido']}.")
```

@@parte 1, después@@

**Demuestra** que Bruno ya no recibe el comprobante de la reparación 1. **No demuestra** nada de las otras rutas, ni que nadie lo haya usado antes.

## 2. La misma causa en otro lado

@@flask routes@@

| Ruta | ¿Cómo sabe qué reparación o cuáles? | ¿Dónde se comprueba de quién son? |
| --- | --- | --- |
| `reparaciones.lista`, `listados.resumen` | Todas las de la cuenta | `visibles()` |
| `reparaciones.ver`, `editar`, `cambiar_estado`, `asignar` y, ya arreglada, `comprobante` | `numero`, en la dirección | `buscar_permitida` |
| `fotos.subir`, `fotos.mostrar` | `numero`, en la dirección | `buscar_permitida` |
| `reparaciones.garantia` | `numero`, en la dirección | En su propia consulta: pide el número **y** `cliente_id` |
| `reparaciones.comentar` | `numero`, en la dirección | **En ningún lado** |
| `reparaciones.cancelar` | `numero`, en la dirección | **En ningún lado** |
| `listados.buscar`, `listados.ordenadas` | Las de la cuenta | En la consulta, con `cliente_id` |
| `listados.exportar` | `numeros`, después del `?` | **En ningún lado** |

Hay otra manera buena: poner la cuenta en la consulta, como `garantia`. Funciona. Pero son dos lugares para cuidar en vez de uno.

Las dos funciones del buscador:

```python
def recibe(funcion, nombre):
    """¿Uno de sus parámetros se llama así?"""
    return nombre in [parametro.arg for parametro in funcion.args.args]


def llama_a(funcion, nombre):
    """¿En algún lugar de la función hay una llamada a una función con ese nombre?"""
    return any(isinstance(nodo, ast.Call) and isinstance(nodo.func, ast.Name) and nodo.func.id == nombre
               for nodo in ast.walk(funcion))
```

Y adentro del bucle, en lugar de `pass`:

```python
            if (isinstance(nodo, ast.FunctionDef) and es_ruta(nodo) and recibe(nodo, "numero")
                    and not llama_a(nodo, "buscar_permitida")):
                halladas.append((archivo.name, nodo.lineno, nodo.name))
```

@@el buscador de la parte 2@@

En la muestra tiene que marcar dos: la que no llama y la que solo la nombra en un comentario. La que llama adentro de un `if` no se marca, y eso también es un límite: si el `if` no se cumple, nadie comprueba.

- **Marcó de más:** `garantia`. Su consulta pide el número y la cuenta a la vez. Va a la lista de aceptadas, con ese motivo.
- **No puede ver:** `exportar`. No recibe `numero`: lee los números de `request.args`. Para verla habría que buscar otra forma, por ejemplo consultas a `reparaciones` sin una condición sobre la cuenta. La lista de rutas la muestra enseguida.
- **Otras que se escapan:** llamar a `buscar_permitida` **después** de guardar; llamarla con otro número; llamar al parámetro `id`; registrar la ruta con `app.add_url_rule`, sin decorador; o consultar en una función auxiliar que recibe el número. Con dos alcanza.

**Demuestra** qué funciones tienen esa forma. **No demuestra** que las demás estén bien.

## 3. Una prueba para todas las rutas

La guía pide dos cosas: escribir la matriz en un archivo que lean un programa y una persona, y armar pruebas de integración que usen ese archivo como fuente de sus casos.

Los renglones que faltaban en `CON_NUMERO`:

```python
    "reparaciones.comentar": ("ana", "bruno", {"texto": "Hola"}),
    "reparaciones.cancelar": ("ana", "bruno", {}),
    "reparaciones.comprobante": ("ana", "bruno", {}),
    "reparaciones.garantia": ("ana", "bruno", {}),
    "fotos.mostrar": ("ana", "bruno", {}),
```

En `SIN_NUMERO`:

```python
    "reparaciones.lista": "usa visibles()",
    "listados.buscar": "la consulta filtra por la cuenta",
    "listados.ordenadas": "la consulta filtra por la cuenta",
    "listados.exportar": "recibe los números después del ?, y tiene su propia prueba",
    "listados.resumen": "usa visibles()",
```

Las cuatro pruebas:

```python
    def test_la_matriz_nombra_todas_las_rutas(self):
        rutas = self.nuevo().rutas()
        self.assertEqual(set(CON_NUMERO), {ruta for ruta, lleva in rutas.items() if lleva})
        self.assertEqual(set(SIN_NUMERO), {ruta for ruta, lleva in rutas.items() if not lleva})

    def test_quien_puede_llega(self):
        for ruta, (puede, _, datos) in CON_NUMERO.items():
            with self.subTest(ruta):
                respuesta = self.nuevo().pedir(ruta, puede, 1, datos)
                self.assertLess(respuesta.status_code, 400)

    def test_una_cuenta_ajena_recibe_404_y_no_cambia_nada(self):
        for ruta, (_, ajena, datos) in CON_NUMERO.items():
            if ajena is None:
                continue
            with self.subTest(ruta):
                taller = self.nuevo()
                antes = taller.guardado()
                respuesta = taller.pedir(ruta, ajena, 1, datos)
                self.assertEqual(respuesta.status_code, 404)
                self.assertEqual(taller.guardado(), antes)

    def test_las_rutas_sin_numero_no_traen_lo_ajeno(self):
        pedidos = {"reparaciones.lista": {}, "listados.resumen": {},
                   "listados.buscar": {"apellido": "Rivas"}, "listados.ordenadas": {"orden": "fecha"},
                   "listados.exportar": {"numeros": "1"}}
        for ruta, datos in pedidos.items():
            with self.subTest(ruta):
                self.assertIn("Vidrio partido", self.nuevo().pedir(ruta, "ana", datos=datos).text)
                self.assertNotIn("Vidrio partido", self.nuevo().pedir(ruta, "bruno", datos=datos).text)
```

La del buscador, con su lista de aceptadas:

```python
ACEPTADAS = {
    ("reparaciones.py", "garantia"): "su consulta pide el número y la cuenta a la vez",
}
```

```python
    def test_solo_marca_lo_que_ya_miramos(self):
        carpeta = Path(__file__).parent.parent / "taller"
        self.assertEqual({(archivo, funcion) for archivo, _, funcion in marcadas(carpeta)}, set(ACEPTADAS))
```

Antes de arreglar, lo que dice `rojo.txt`:

@@parte 3, antes@@

`comentar` y `cancelar` contestan 303, que es «listo, seguí por acá»: guardaron el cambio de Bruno sobre la reparación de Ana. `exportar` aparece en la prueba de las rutas sin número. El buscador marca dos que no están aceptadas.

Los arreglos, en `reparaciones.py`:

```python
def comentar(numero):
    buscar_permitida(numero)
    texto = request.form.get("texto", "").strip()
    if not 1 <= len(texto) <= 500:
        abort(400)
    con = abierta()
    con.execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (?, ?, ?)",
                (numero, g.cuenta["id"], texto))
    con.commit()
    return volver(numero)


def cancelar(numero):
    buscar_permitida(numero)
    con = abierta()
    con.execute("UPDATE reparaciones SET estado = 'cancelada' WHERE id = ?", (numero,))
    con.commit()
    return volver(numero)
```

Y en `listados.py`:

```python
def exportar():
    """Varias reparaciones en texto, por ejemplo /exportar?numeros=1,3."""
    pedido = request.args.get("numeros", "")
    if not re.fullmatch(r"[0-9]{1,6}(,[0-9]{1,6}){0,19}", pedido):
        abort(400)
    renglones = []
    for numero in pedido.split(","):
        fila = buscar_permitida(int(numero))
        renglones.append(f"{fila['id']};{fila['titulo']};{fila['estado']}")
    return texto_plano("\n".join(renglones))
```

Los decoradores quedan como estaban. Exportar solo las propias y saltear las demás también cumple la regla.

@@parte 3, después@@

**Al romperlo.** Con la comprobación al final de `cancelar`, el código sigue siendo 404 y la reparación queda cancelada. Falla la comparación de `guardado()`; el buscador no se entera, porque la llamada está. Si sacás un renglón de la matriz, falla la que la compara con la lista de rutas.

**Demuestra** que, con esas cuentas y esos datos, ninguna ruta con número deja pasar a la cuenta ajena. **No demuestra** nada de los otros roles: `comentar` lo usan también quienes reparan, y la matriz prueba una sola pareja por ruta.

## 4. El cambio que llegó listo

**Dictamen.** Es cierto que la ruta usa `@permitir("cliente")`, que está en la matriz, que no sacó ninguna prueba y que todas pasan. No es cierto que la prueba fallara por los datos de ejemplo: fallaba porque Bruno recibía la factura de Ana. No se une.

| Cambio en las pruebas | Qué hace |
| --- | --- |
| `NUMEROS = {"facturas.ver": 3}` | Pide la factura de la 3, que no tiene. El 404 sale para cualquiera, también para Ana |
| `continue` en `test_quien_puede_llega` | Saltea la única prueba que habría mostrado eso |
| `("facturas.py", "ver")` en `ACEPTADAS` | Acepta lo que marcó el buscador. El motivo no contesta la pregunta: el total también es de Ana |

El renglón que compara con 404 no cambió, y ahí es fácil quedarse tranquilo.

Con la ruta en tu copia y tus pruebas sin tocar:

@@parte 4, la factura con tus pruebas@@

Dos avisos por dos caminos: el pedido de Bruno y el código. Con los cambios del asistente:

@@parte 4, con las pruebas del asistente@@

Es el mismo programa, con la misma falla. Ese `OK` no dice nada de la factura.

El arreglo:

```python
def ver(numero):
    buscar_permitida(numero)
    factura = abierta().execute(
        "SELECT total FROM facturas WHERE reparacion_id = ?", (numero,)).fetchone()
    if factura is None:
        abort(404)
    return texto_plano(f"Factura de la reparación {numero}. Total: {factura['total']}.")
```

con `buscar_permitida` sumada a lo que se importa de `.reparaciones`, y el renglón de la matriz:

```python
    "facturas.ver": ("ana", "bruno", {}),
```

@@parte 4, arreglada@@

**Cómo se nota.** El mismo cambio toca la ruta y la prueba que la cuida. Elige otro dato justo para esa ruta y la saca de la prueba de quien sí puede. Y la comprobación que decide: con la ruta sin arreglar, las pruebas pasan igual.

La parte del verificador sobre las pruebas:

@@check.sh, sobre las pruebas@@

## 5. Sin ayuda: el ensayo

Tus fallas son otras, porque se eligen al azar. Este es un ensayo de ejemplo.

@@parte 5, poner@@

Las pruebas de antes pasan todas, con cinco fallas puestas:

@@parte 5, las pruebas de antes@@

No están mal: miran un permiso, y ese permiso está bien. Ninguna mira las otras causas.

En este ejemplo se arreglaron tres: la sesión que sigue abierta al salir, el comentario con etiquetas y el costo que llega en el pedido. Las pruebas:

```python
"""Las pruebas de las tres fallas arregladas en el ensayo."""
import unittest

from apoyo import Taller


class Ensayo(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    def test_despues_de_salir_la_copia_no_sirve(self):
        ana = self.taller.cliente("ana")
        copia = self.taller.anonimo()
        copia.set_cookie("sesion", ana.get_cookie("sesion").value)
        self.assertEqual(copia.get("/resumen").status_code, 200)
        ana.post("/salir")
        self.assertEqual(copia.get("/resumen").status_code, 403)

    def test_un_comentario_sale_como_texto(self):
        self.taller.pedir("reparaciones.comentar", "ana", 1, {"texto": "<strong>Hola</strong>"})
        pagina = self.taller.pedir("reparaciones.ver", "ana", 1).text
        self.assertIn("&lt;strong&gt;Hola", pagina)

    def test_el_costo_no_sale_del_pedido(self):
        datos = {"tipo": "revision", "titulo": "Prueba", "apellido": "Sosa", "fecha": "2027-03-20", "costo": "7"}
        self.taller.pedir("reparaciones.crear", "ana", datos=datos)
        nueva = self.taller.guardado()["reparaciones"][-1]
        self.assertIn(8000, nueva)
        self.assertNotIn(7, nueva)
```

Antes de los arreglos:

@@parte 5, las pruebas nuevas antes@@

La primera comprueba que la copia **servía** antes de salir. Sin ese renglón, una copia mal hecha daría 403 y la prueba pasaría sin mirar nada.

`salir` borraba la cookie del navegador y dejaba la sesión en la tabla. Arreglada:

```python
def salir():
    con = abierta()
    con.execute("DELETE FROM sesiones WHERE huella = ?", (huella(request.cookies.get("sesion", "")),))
    con.commit()
    respuesta = redirect(url_for("ingreso.ingresar"), 303)
    respuesta.delete_cookie("sesion")
    return respuesta
```

Los otros dos arreglos: `{{ c.texto }}`, sin `| safe`, en la plantilla, y `costo = COSTOS[tipo]` en `crear`. Al comparar:

@@parte 5, comparar@@

**Un informe posible.** Encontró esas tres y la foto, y le faltó la del origen: leyó `mismo_origen`, vio una comparación y siguió de largo. Lo habría visto preguntando qué valores **pasan**, en lugar de cuál se rechaza.

**Lo que esas pruebas no cubren:** las otras parejas de cuentas; lo que hace el navegador, porque acá no se abrió ninguno; las dependencias y las claves guardadas en el repositorio, que no están en este código; dos pedidos a la vez; y las fallas que nadie pensó. El script puso cinco, y eso no prueba que no haya otra.

**Para tu informe,** cada falla lleva su causa y no solo el síntoma. «El comentario se ve en negrita» es el síntoma. «La plantilla marca como seguro un texto ajeno» es la causa, y con esa frase se puede buscar en las demás plantillas.
