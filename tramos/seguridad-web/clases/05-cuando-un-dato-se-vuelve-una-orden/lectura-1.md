# Cuándo un dato pasa a ser orden

## Una búsqueda que muestra de más

Caso ficticio, el mismo de toda la clase. Un taller repara teléfonos. Ana entra con su cuenta y busca sus reparaciones por apellido. El programa arma la consulta así:

```python
"SELECT ... WHERE cliente_id = ? AND apellido = '" + apellido + "' ORDER BY id"
```

El número de cuenta va con un `?`: es un **parámetro**, un valor que se entrega aparte de la consulta. El apellido, en cambio, se pega en el medio. Con `Rivas`, la base recibe:

```text
WHERE cliente_id = ? AND apellido = 'Rivas' ORDER BY id
```

Ahora alguien escribe `x' OR '1'='1` en el casillero del apellido. La base recibe esto:

```text
WHERE cliente_id = ? AND apellido = 'x' OR '1'='1' ORDER BY id
```

El apóstrofo que escribió esa persona cerró el texto. Lo que sigue ya no es un apellido: es una condición más, que se cumple siempre. Vuelven todas las reparaciones, también las de Bruno.

Eso es una **inyección** (*injection*): **una parte del dato se lee como parte de la orden**.

## Quién lee la orden

Puede haber inyección cuando un programa le pasa un texto a otro que lo interpreta. Ese otro es el **intérprete**: lee el texto, separa las partes y hace lo que dice.

| Intérprete | Qué lee como parte de la orden |
| --- | --- |
| La base de datos | `'`, `OR`, `LIMIT`, `--` |
| El **shell**, el programa que lee lo que escribís en una terminal | `;`, `&`, `$( )`, los espacios |
| Un programa llamado con argumentos | Un argumento que empieza con `-` |
| El navegador, con una página | `<`, `&` |

La lista de signos cambia en cada renglón. Por eso no sirve preguntar «¿qué signos prohíbo?». Las preguntas que sirven son tres:

1. **¿Quién va a leer este texto como una orden?**
2. **¿Qué parte la escribió otra persona?**
3. **¿Viaja separada, o pegada en el mismo texto?**

Si la respuesta a la tercera es «pegada», está la falla. No hace falta encontrar un texto que la aproveche: `D'Ávila`, un apellido común, ya rompe la consulta.

## Separar, no limpiar

El arreglo preferido es entregarle al intérprete la orden por un lado y el dato por otro. En una consulta, eso es el parámetro. La base recibe la orden terminada, con el `?`, y el valor llega aparte. Nadie vuelve a leerlo como SQL.

Hay otras dos ideas que aparecen seguido:

- **Validar**, o sea, comprobar que el dato tenga la forma esperada. Es útil y no alcanza: `D'Ávila` es válido y lleva un apóstrofo.
- **Escapar**, que es marcar los signos especiales para que se lean como letras. Depende de cada intérprete y es fácil equivocarse. Queda para cuando no hay manera de separar.

## Un caso resuelto

El taller tiene otra lista, la de repuestos. Esta función está bien hecha:

```python
def repuestos(con, nombre):
    return con.execute(
        "SELECT nombre, precio FROM repuestos WHERE visible = 1 AND nombre = ?",
        (nombre,)).fetchall()
```

1. **Quién lee:** la base.
2. **Qué parte es ajena:** `nombre`. El resto lo escribió quien programó.
3. **Cómo viaja:** aparte, en `(nombre,)`. La coma hace que sea una tupla de un solo valor.

El `?` va sin comillas. `'?'` sería un texto que contiene un signo de pregunta.

Y esta es la prueba que cuida una función así, en la búsqueda del taller:

```python
    def test_el_apellido_no_cambia_la_consulta(self):
        respuesta = self.ana.get("/buscar", query_string={"apellido": "x' OR '1'='1"})
        self.assertEqual(numeros(respuesta), [])
```

`self.ana` es un **cliente de prueba**: un objeto que le entrega pedidos a la aplicación dentro del mismo programa, sin abrir un puerto. `numeros` da los números de las reparaciones que aparecen en la página. Con la consulta pegada vuelven cinco y la prueba falla. Con el parámetro no vuelve ninguna, porque nadie se apellida así.

Una prueba es una función cuyo nombre empieza con `test_`. Va adentro de una `class`, que agrupa las pruebas y lo que comparten; `self` es la manera de llegar a eso compartido. `self.assertEqual(a, b)` compara dos valores: si son distintos, la prueba falla y los muestra. `respuesta.status_code` es el código con que contestó la página: 200 si salió bien, 400 si rechazó el pedido y 500 si falló la consulta o el programa de etiquetas.

> **Fuente:** qué es una inyección, y el orden entre interfaz segura, validar y escapar, adaptados de «Introduction» e «Injection Prevention Rules» en [Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. Los marcadores, de la [guía de sqlite3](https://docs.python.org/es/3/library/sqlite3.html), de Python Software Foundation; solo se enlaza. El caso, las tres preguntas y los programas son propios.
