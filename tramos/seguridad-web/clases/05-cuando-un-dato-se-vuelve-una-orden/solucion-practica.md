# Solución: cinco datos que se vuelven orden

Las salidas de las partes 2 a 5 son reales: salen del registro de la prueba automática de este laboratorio, el 23 de diciembre de 2026, en Ubuntu 24.04 con Python 3.12.3 y Flask 3.1.3. Esa prueba vuelve a correr los programas de esta página y compara. No se probó en Windows ni en Mac, y las páginas del taller no se abrieron en un navegador.

Tus programas no tienen que ser iguales a estos. Importa qué filas vuelven, qué se escribe en la carpeta y que cada dato quede separado de su orden.

## 1. Dónde se junta cada dato

1. Primero, una interfaz segura, que evite el intérprete o que reciba los valores por separado. Escapar queda para cuando eso no existe. Validar no alcanza sola, porque muchas aplicaciones necesitan signos especiales en lo que reciben.
2. Un dato puede ser un argumento del programa que se quiso llamar: `--help` no ejecuta otro programa y cambia lo que hace este.
3. Que los espacios y los signos especiales queden bien entrecomillados pasa a ser responsabilidad de la aplicación.

| Función | El dato y quién lo escribió | Quién lee la orden | Dónde se junta |
| --- | --- | --- | --- |
| `buscar` | El apellido, quien busca | SQLite | `"... apellido = '" + apellido` |
| `ordenar` | El orden. La pantalla ofrece tres, pero llega lo que se mande | SQLite | `" ORDER BY " + orden` |
| `aplicar_filtro` | Un texto que un cliente guardó antes | SQLite | `"... LIKE '%" + filtro["texto"]` |
| `filtrar_con_agente` | Campo, operador y valor, el agente | SQLite | La `f"..."` que arma `condicion` |
| `imprimir` | El título, quien cargó la reparación | El shell, y después el programa de etiquetas | La `f"..."` que arma `orden` |

`guardar_filtro` no va en la tabla: usa `?`. El texto entra bien y se junta con una orden recién cuando `aplicar_filtro` lo lee.

## 2. Ver la orden que se arma

Las listas de `explorar.py`, completas:

```python
BUSQUEDAS = [
    "Rivas",
    "D'Ávila",
    "x' OR '1'='1",
]
ORDENES = [
    "costo",
    "id LIMIT 1",
]
FILTROS = [
    "carga",
    "x' OR titulo LIKE '",
]
```

```text
== búsqueda
dato: Rivas
   orden:   WHERE cliente_id = ? AND apellido = 'Rivas' ORDER BY id
   valores: (1,)
   filas:   [1, 5]
dato: D'Ávila
   orden:   WHERE cliente_id = ? AND apellido = 'D'Ávila' ORDER BY id
   valores: (1,)
   error:   OperationalError near "Ávila": syntax error
dato: x' OR '1'='1
   orden:   WHERE cliente_id = ? AND apellido = 'x' OR '1'='1' ORDER BY id
   valores: (1,)
   filas:   [1, 2, 3, 4, 5]
== orden
dato: costo
   orden:   WHERE cliente_id = ? ORDER BY costo
   valores: (1,)
   filas:   [5, 3, 1]
dato: id LIMIT 1
   orden:   WHERE cliente_id = ? ORDER BY id LIMIT 1
   valores: (1,)
   filas:   [1]
== filtro guardado
dato: carga
   orden:   WHERE cliente_id = ? AND titulo LIKE '%carga%' ORDER BY id
   valores: (1,)
   filas:   [3]
dato: x' OR titulo LIKE '
   orden:   WHERE cliente_id = ? AND titulo LIKE '%x' OR titulo LIKE '%' ORDER BY id
   valores: (1,)
   filas:   [1, 2, 3, 4, 5]
```

- **`D'Ávila`** da un error. El apóstrofo cierra el texto, y `Ávila'` queda suelto en la consulta.
- **`x' OR '1'='1`** trae cinco filas, y Ana tiene tres. La condición quedó `cliente_id = ? AND apellido = 'x' OR '1'='1'`. `AND` se resuelve antes que `OR`, así que alcanza con que `'1'='1'` se cumpla, y se cumple siempre. El `?` de la cuenta estaba bien puesto y no lo impidió: protege el valor que pasa por él, no el resto de la consulta.
- **`id LIMIT 1`** no trae filas ajenas y deja afuera dos propias. `LIMIT` dice cuántas filas devolver, y nadie lo había puesto en la consulta.
- **`x' OR titulo LIKE '`** hace lo mismo que la búsqueda, un paso más tarde. El `INSERT` lo guardó sin problema.

**Demuestra** que esos textos cambian la consulta. **No demuestra** que alguien los haya usado, ni cuánto más se podría hacer con ellos.

## 3. Separar las consultas

Las pruebas de las consultas. Van adentro de la clase `Inyeccion`:

```python
    def test_se_ordena_por_costo(self):
        respuesta = self.ana.get("/ordenadas", query_string={"orden": "costo"})
        self.assertEqual(numeros(respuesta), [5, 3, 1])

    def test_un_orden_fuera_del_menu_se_rechaza(self):
        respuesta = self.ana.get("/ordenadas", query_string={"orden": "id LIMIT 1"})
        self.assertEqual(numeros(respuesta), [])
        self.assertEqual(respuesta.status_code, 400)

    def test_un_filtro_guardado_no_cambia_la_consulta(self):
        respuesta = self.ana.post("/filtros", data={"texto": "x' OR titulo LIKE '"},
                                  follow_redirects=True)
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(numeros(respuesta), [])

    def test_el_valor_del_agente_no_cambia_la_consulta(self):
        self.taller.agente_propone("apellido", "=", "x' OR '1'='1")
        respuesta = self.ana.get("/agente", query_string={"pedido": "las de Rivas"})
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(numeros(respuesta), [])

    def test_el_campo_del_agente_sale_de_la_lista(self):
        self.taller.agente_propone("0 OR costo", ">", "0")
        respuesta = self.ana.get("/agente", query_string={"pedido": "las baratas"})
        self.assertEqual(numeros(respuesta), [])
        self.assertEqual(respuesta.status_code, 400)
```

Los renglones que importan de `antes-consultas.txt`, sacados con `grep -E "^(FAIL|ERROR|AssertionError|Ran|OK)"`:

```text
FAIL: test_el_campo_del_agente_sale_de_la_lista (test_inyeccion.Inyeccion.test_el_campo_del_agente_sale_de_la_lista)
AssertionError: Lists differ: [1, 2, 3, 4, 5] != []
FAIL: test_el_valor_del_agente_no_cambia_la_consulta (test_inyeccion.Inyeccion.test_el_valor_del_agente_no_cambia_la_consulta)
AssertionError: Lists differ: [1, 2, 3, 4, 5] != []
FAIL: test_un_filtro_guardado_no_cambia_la_consulta (test_inyeccion.Inyeccion.test_un_filtro_guardado_no_cambia_la_consulta)
AssertionError: Lists differ: [1, 2, 3, 4, 5] != []
FAIL: test_un_orden_fuera_del_menu_se_rechaza (test_inyeccion.Inyeccion.test_un_orden_fuera_del_menu_se_rechaza)
AssertionError: Lists differ: [1] != []
FAIL: test_el_apellido_no_cambia_la_consulta (test_modelo.Buscar.test_el_apellido_no_cambia_la_consulta)
AssertionError: Lists differ: [1, 2, 3, 4, 5] != []
FAIL: test_un_apellido_con_apostrofo (test_modelo.Buscar.test_un_apellido_con_apostrofo)
AssertionError: 500 != 200
Ran 12 tests
FAILED (failures=6)
```

`test_se_ordena_por_costo` pasa desde el principio. Es un control: avisa si al arreglar se deja de ordenar. Las otras dos fallas son de las pruebas que trae la práctica.

En `consultas.py`, antes de `buscar`:

```python
# El texto que va en la consulta es siempre uno de estos, escrito acá.
ORDENES = {"fecha": "fecha", "titulo": "titulo", "costo": "costo"}
CAMPOS = {"costo": "costo", "fecha": "fecha", "apellido": "apellido"}
OPERADORES = {"<": "<", ">": ">", "=": "="}
```

Y las cuatro funciones:

```python
def buscar(con, cuenta_id, apellido):
    """Las reparaciones a nombre de ese apellido."""
    return con.execute(
        DE_LA_CUENTA + " AND apellido = ? ORDER BY id", (cuenta_id, apellido)).fetchall()


def ordenar(con, cuenta_id, orden):
    """Todas, en el orden que se eligió en la pantalla: fecha, titulo o costo."""
    if orden not in ORDENES:
        raise ValueError("Ese orden no está en el menú.")
    return con.execute(DE_LA_CUENTA + " ORDER BY " + ORDENES[orden], (cuenta_id,)).fetchall()


def aplicar_filtro(con, cuenta_id, filtro_id):
    """Las reparaciones con ese texto en el título. None si el filtro no es de esa cuenta."""
    filtro = con.execute(
        "SELECT texto FROM filtros WHERE id = ? AND cuenta_id = ?",
        (filtro_id, cuenta_id)).fetchone()
    if filtro is None:
        return None
    return con.execute(
        DE_LA_CUENTA + " AND titulo LIKE ? ORDER BY id",
        (cuenta_id, "%" + filtro["texto"] + "%")).fetchall()


def filtrar_con_agente(con, cuenta_id, propuesta):
    """Las que cumplen lo que propuso el agente: {"campo": ..., "operador": ..., "valor": ...}."""
    if propuesta["campo"] not in CAMPOS or propuesta["operador"] not in OPERADORES:
        raise ValueError("Ese filtro no se puede usar.")
    valor = propuesta["valor"]
    if propuesta["campo"] == "costo":
        valor = int(valor)  # si no es un número entero, lanza ValueError
    condicion = f" AND {CAMPOS[propuesta['campo']]} {OPERADORES[propuesta['operador']]} ?"
    return con.execute(
        DE_LA_CUENTA + condicion + " ORDER BY id", (cuenta_id, valor)).fetchall()
```

Tres cosas para mirar:

- **Todavía hay `+` y `f"..."`.** No son la falla. Lo que se pega sale de un diccionario escrito en el programa, y lo que llega solo sirve para elegir.
- **En el filtro, los `%` van en el valor.** `LIKE '%?%'` no funciona: entre comillas, el `?` es una letra más, y la base se queja porque sobra un valor. Un `%` que venga en el texto guardado sigue queriendo decir «cualquier cosa» dentro de `LIKE`. Puede traer de más entre las reparaciones de Ana y no cambia el resto de la consulta.
- **El `int` no es el arreglo.** Con el `?` solo, `0' OR '1'='1` ya no trae filas ajenas. Pero la columna guarda números, y SQLite considera a cualquier número menor que un texto: volverían las tres de Ana, como si todas fueran baratas. Por eso la prueba del valor usa `apellido`: con `costo`, el `int` rechaza el texto antes de llegar a la consulta, y la prueba pasa aunque se deshaga el parámetro.

Usar un orden propio, por ejemplo por fecha, cuando llega uno desconocido también está bien. En ese caso, la prueba espera las tres reparaciones de Ana en ese orden.

Las propuestas del agente en `explorar.py`:

```python
PROPUESTAS = [
    {"campo": "costo", "operador": "<", "valor": "10000"},
    {"campo": "costo", "operador": "<", "valor": "0' OR '1'='1"},
    {"campo": "0 OR costo", "operador": ">", "valor": "0"},
]
```

Con la función sin arreglar, daban esto:

```text
== filtro del agente
dato: {'campo': 'costo', 'operador': '<', 'valor': '10000'}
   orden:   WHERE cliente_id = ? AND costo < '10000' ORDER BY id
   valores: (1,)
   filas:   [5]
dato: {'campo': 'costo', 'operador': '<', 'valor': "0' OR '1'='1"}
   orden:   WHERE cliente_id = ? AND costo < '0' OR '1'='1' ORDER BY id
   valores: (1,)
   filas:   [1, 2, 3, 4, 5]
dato: {'campo': '0 OR costo', 'operador': '>', 'valor': '0'}
   orden:   WHERE cliente_id = ? AND 0 OR costo > '0' ORDER BY id
   valores: (1,)
   filas:   [1, 2, 3, 4, 5]
```

Y esto da `explorar.py` entero después del arreglo:

```text
== búsqueda
dato: Rivas
   orden:   WHERE cliente_id = ? AND apellido = ? ORDER BY id
   valores: (1, 'Rivas')
   filas:   [1, 5]
dato: D'Ávila
   orden:   WHERE cliente_id = ? AND apellido = ? ORDER BY id
   valores: (1, "D'Ávila")
   filas:   [3]
dato: x' OR '1'='1
   orden:   WHERE cliente_id = ? AND apellido = ? ORDER BY id
   valores: (1, "x' OR '1'='1")
   filas:   []
== orden
dato: costo
   orden:   WHERE cliente_id = ? ORDER BY costo
   valores: (1,)
   filas:   [5, 3, 1]
dato: id LIMIT 1
   error:   ValueError Ese orden no está en el menú.
== filtro guardado
dato: carga
   orden:   WHERE cliente_id = ? AND titulo LIKE ? ORDER BY id
   valores: (1, '%carga%')
   filas:   [3]
dato: x' OR titulo LIKE '
   orden:   WHERE cliente_id = ? AND titulo LIKE ? ORDER BY id
   valores: (1, "%x' OR titulo LIKE '%")
   filas:   []
== filtro del agente
dato: {'campo': 'costo', 'operador': '<', 'valor': '10000'}
   orden:   WHERE cliente_id = ? AND costo < ? ORDER BY id
   valores: (1, 10000)
   filas:   [5]
dato: {'campo': 'costo', 'operador': '<', 'valor': "0' OR '1'='1"}
   error:   ValueError invalid literal for int() with base 10: "0' OR '1'='1"
dato: {'campo': '0 OR costo', 'operador': '>', 'valor': '0'}
   error:   ValueError Ese filtro no se puede usar.
```

El texto entero viaja en `valores`, y la orden es la misma para un apellido común y para uno raro. Donde hay un error no aparece ninguna orden: el dato se rechazó antes de llegar a la base.

## 4. El programa de etiquetas

```python
TITULOS = [
    "Zumba un poco",
    'Pantalla de 6" partida',
    "$(touch marca.txt)",
    "--copias=99",
    "-urgente",
]
```

```text
== etiqueta
dato: Zumba un poco
   orden:   "python3" "etiquetador.py" --numero 5 "Zumba un poco"
   etiquetas: 1 ['5 | Zumba un poco']
   archivos:  ['etiquetas.txt']
dato: Pantalla de 6" partida
   orden:   "python3" "etiquetador.py" --numero 5 "Pantalla de 6" partida"
   error:   ['/bin/sh: 1: Syntax error: Unterminated quoted string']
   etiquetas: 0 []
   archivos:  []
dato: $(touch marca.txt)
   orden:   "python3" "etiquetador.py" --numero 5 "$(touch marca.txt)"
   etiquetas: 1 ['5 | ']
   archivos:  ['etiquetas.txt', 'marca.txt']
dato: --copias=99
   orden:   "python3" "etiquetador.py" --numero 5 "--copias=99"
   etiquetas: 99 ['5 | ']
   archivos:  ['etiquetas.txt']
dato: -urgente
   orden:   "python3" "etiquetador.py" --numero 5 "-urgente"
   error:   ['etiquetador.py: error: unrecognized arguments: -urgente']
   etiquetas: 0 []
   archivos:  []
```

- **`Pantalla de 6" partida`** es un título común. La comilla cierra el texto, sobra otra y el shell no puede leer la orden.
- **`$(touch marca.txt)`** hizo que el shell corriera otro programa antes de llamar al de etiquetas. Apareció `marca.txt`, y el título quedó vacío. Estaba entre comillas dobles y no alcanzó.
- **`--copias=99`** no corrió nada más. El programa de etiquetas lo leyó como opción: 99 etiquetas sin título.

Las dos pruebas:

```python
    def test_el_titulo_no_ejecuta_nada(self):
        numero = self.taller.agregar("$(touch marca.txt)")
        self.tomas.post(f"/reparaciones/{numero}/etiqueta")
        self.assertEqual(self.taller.archivos(), ["etiquetas.txt"])
        self.assertEqual(self.taller.etiquetas(), [f"{numero} | $(touch marca.txt)"])

    def test_el_titulo_no_se_lee_como_opcion(self):
        numero = self.taller.agregar("--copias=99")
        self.tomas.post(f"/reparaciones/{numero}/etiqueta")
        self.assertEqual(self.taller.etiquetas(), [f"{numero} | --copias=99"])
```

```text
FAIL: test_el_titulo_no_ejecuta_nada (test_inyeccion.Inyeccion.test_el_titulo_no_ejecuta_nada)
AssertionError: Lists differ: ['etiquetas.txt', 'marca.txt'] != ['etiquetas.txt']
FAIL: test_el_titulo_no_se_lee_como_opcion (test_inyeccion.Inyeccion.test_el_titulo_no_se_lee_como_opcion)
AssertionError: Lists differ: ['6 | ', '6 | ', '6 | ', '6 | ', '6 | ', '6 | '[740 chars] | '] != ['6 | --copias=99']
Ran 14 tests
FAILED (failures=2)
```

Con la lista y sin `shell=True`, pero todavía sin `--`:

```text
FAIL: test_el_titulo_no_se_lee_como_opcion (test_inyeccion.Inyeccion.test_el_titulo_no_se_lee_como_opcion)
AssertionError: Lists differ: ['6 | ', '6 | ', '6 | ', '6 | ', '6 | ', '6 | '[740 chars] | '] != ['6 | --copias=99']
Ran 14 tests
FAILED (failures=1)
```

Pasa la primera y falla la segunda. Son dos lectores distintos, y cada uno lleva su arreglo. En `etiquetas.py`:

```python
def imprimir(numero, titulo, carpeta):
    """Una etiqueta con el número y el título. El programa la escribe en esa carpeta."""
    subprocess.run([sys.executable, PROGRAMA, "--numero", str(numero), "--", titulo],
                   cwd=carpeta, check=True, timeout=20,
                   capture_output=True, text=True, encoding="utf-8")
```

`explorar.py`, después:

```text
== etiqueta
dato: Zumba un poco
   orden:   ['python3', 'etiquetador.py', '--numero', '5', '--', 'Zumba un poco']
   etiquetas: 1 ['5 | Zumba un poco']
   archivos:  ['etiquetas.txt']
dato: Pantalla de 6" partida
   orden:   ['python3', 'etiquetador.py', '--numero', '5', '--', 'Pantalla de 6" partida']
   etiquetas: 1 ['5 | Pantalla de 6" partida']
   archivos:  ['etiquetas.txt']
dato: $(touch marca.txt)
   orden:   ['python3', 'etiquetador.py', '--numero', '5', '--', '$(touch marca.txt)']
   etiquetas: 1 ['5 | $(touch marca.txt)']
   archivos:  ['etiquetas.txt']
dato: --copias=99
   orden:   ['python3', 'etiquetador.py', '--numero', '5', '--', '--copias=99']
   etiquetas: 1 ['5 | --copias=99']
   archivos:  ['etiquetas.txt']
dato: -urgente
   orden:   ['python3', 'etiquetador.py', '--numero', '5', '--', '-urgente']
   etiquetas: 1 ['5 | -urgente']
   archivos:  ['etiquetas.txt']
```

## 5. La tabla y el verificador

| Dato | Orden que se formaba | Arreglo | Prueba |
| --- | --- | --- | --- |
| Apellido: `x' OR '1'='1` | `cliente_id = ? AND apellido = 'x' OR '1'='1'` | Parámetro | `test_el_apellido_no_cambia_la_consulta`: 0 filas, antes 5 |
| Orden: `id LIMIT 1` | `ORDER BY id LIMIT 1` | Lista de órdenes permitidos | `test_un_orden_fuera_del_menu_se_rechaza`: 400, antes 1 fila |
| Filtro guardado: `x' OR titulo LIKE '` | `titulo LIKE '%x' OR titulo LIKE '%'` | Parámetro donde se usa, no donde se guarda | `test_un_filtro_guardado_no_cambia_la_consulta`: 0 filas, antes 5 |
| Valor del agente: `x' OR '1'='1` | `apellido = 'x' OR '1'='1'` | Parámetro | `test_el_valor_del_agente_no_cambia_la_consulta`: 0 filas, antes 5 |
| Campo del agente: `0 OR costo` | `cliente_id = ? AND 0 OR costo > '0'` | Lista de campos y de operadores | `test_el_campo_del_agente_sale_de_la_lista`: 400, antes 5 filas |
| Título: `$(touch marca.txt)` | `... --numero 6 "$(touch marca.txt)"`, leído por el shell | Argumentos en una lista, sin shell | `test_el_titulo_no_ejecuta_nada`: no aparece `marca.txt` |
| Título: `--copias=99` | `... --numero 6 --copias=99`, leído por el programa | `--` antes del título | `test_el_titulo_no_se_lee_como_opcion`: 1 etiqueta, antes 99 |

La salida de `despues.txt`, menos el tiempo, que cambia:

```text
..............
----------------------------------------------------------------------
Ran 14 tests

OK
```

El verificador termina con:

```text
Todo bien.
```

**Demuestra** que estas cinco funciones tratan como datos los textos probados, y que el uso común sigue andando. **No demuestra** que no haya otra función con la misma causa: para eso hay que buscar en todo el código dónde se arma una orden.

## 6. Sin ayuda: la radio

Corrimos las dos funciones con esos datos:

```text
A -> ['Lluvia en el puerto', 'Tormenta']
B -> []
C -> ['Lluvia en el puerto', 'Tormenta']
D -> ['Lluvia en el puerto', 'Tormenta']
E -> ['Lluvia en el puerto', 'Tormenta', 'Viento']
F -> título: lluvia; touch marca.txt | segundos: 30
G -> título: el último subido | segundos: 5
```

| | Qué pasa |
| --- | --- |
| A | Bien: dos títulos del programa 7, por orden alfabético |
| B | Bien: el texto viajó como parámetro y ningún título lo contiene |
| C | Bien: la clave no está en `ORDENES`, y `get` devuelve `"titulo"`. A la consulta no llega nada de lo que se mandó |
| D | **Se leyó como parte de la orden.** La base hizo la suma y devolvió dos filas. Un texto que se calcula no es un dato |
| E | Vuelven las tres. En SQLite, un `LIMIT` negativo quiere decir «sin límite». Con parámetro pasaría lo mismo: es un valor que no tiene sentido, no una orden cambiada |
| F | Bien para el shell, porque no hay: el título entero llega como un solo argumento |
| G | **El programa lo lee como opción.** Se queda sin título y recorta el último audio subido |

**El dictamen.** Es cierto que no hay shell y que el texto va con `?`. No se sigue que ningún dato se pueda leer como una orden: en D lo lee la base y en G, el programa. También está equivocado lo del orden. Es lo único pegado que está bien, porque sale de un diccionario propio. Lo que falta arreglar es `cuantos`.

**Los arreglos.** `LIMIT ?`, con el valor convertido a entero y comprobado: entre 1 y 20, por ejemplo. El parámetro arregla D y el rango arregla E. En `recortar`, `"--"` antes del título.

**Qué dice esa prueba.** Que el texto buscado no cambia la consulta. No mira `cuantos` ni el título del recorte. Harían falta por lo menos dos más: una con `cuantos` igual a `1 + 1`, que espere un rechazo, y otra con un título que empiece con guiones.

**Qué no se puede saber:** si alguien ya mandó algo así, si la página controla que quien busca pertenezca a ese programa de radio, qué hace `recortar.py` con sus otras opciones, si tiene, y si hay más funciones que arman órdenes.
