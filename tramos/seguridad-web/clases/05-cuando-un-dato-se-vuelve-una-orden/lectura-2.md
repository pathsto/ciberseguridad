# Lo que no puede ir como parámetro

## Ordenar por una columna elegida

La pantalla deja elegir el orden de la lista: por fecha, por título o por costo. El programa recibe esa palabra y la pega:

```python
"SELECT ... WHERE cliente_id = ? ORDER BY " + orden
```

Las tres preguntas dan lo mismo que antes: la lee la base, la palabra viene de afuera y está pegada. Que la pantalla ofrezca solo tres no ayuda, porque el pedido se puede armar sin la pantalla. Con `id LIMIT 1`, la lista muestra una sola reparación.

Parece que alcanza con otro `?`. No alcanza:

```python
con.execute("SELECT nombre FROM repuestos ORDER BY ?", ("precio",))
```

No da error, y tampoco ordena. Un parámetro es siempre un **valor**. La base entiende «ordená por el texto `precio`», que es igual en todas las filas, en lugar de «ordená por la columna `precio`». Los nombres de tablas y de columnas, `ASC` y `DESC` son parte de la orden: no pueden viajar aparte.

## Elegir de una lista propia

Si una parte de la orden tiene que cambiar, la escribe tu programa. El dato que llega sirve solo para elegir:

```python
COLUMNAS = {"nombre": "nombre", "precio": "precio"}


def catalogo(con, orden):
    if orden not in COLUMNAS:
        raise ValueError("Ese orden no está en el menú.")
    return con.execute(
        "SELECT nombre, precio FROM repuestos WHERE visible = 1 ORDER BY " + ____).fetchall()
```

Es una **allowlist**: dice qué entra, y todo lo demás queda afuera sin nombrarlo. Pensá qué va en el hueco. Hay más de una respuesta que funciona, y una deja más claro de dónde salió el texto que se pega.

Fijate que sigue habiendo un `+`. **Pegar no es la falla.** La falla es pegar algo que escribió otra persona. `COLUMNAS` lo escribiste vos.

La lista tampoco es «todas las columnas que existen». La tabla `repuestos` tiene `costo_compra`, que la página no muestra. Si se puede ordenar por ella, el orden cuenta algo de esos costos. Va solo lo que la pantalla ofrece.

## El dato que ya estaba adentro

Ana puede guardar un filtro: un texto para buscar en los títulos. El programa lo guarda bien:

```python
con.execute("INSERT INTO filtros (cuenta_id, texto) VALUES (?, ?)", (cuenta_id, texto))
```

El texto queda en la base tal como se escribió, sin hacer nada. Otro día, otra función lo lee y arma la consulta:

```python
"... AND titulo LIKE '%" + filtro["texto"] + "%' ORDER BY id"
```

Ahí se vuelve una orden. El `INSERT` estaba bien y la falla está en otro archivo, semanas después. Suele llamarse *second-order injection*.

Dos conclusiones:

- **Que un dato venga de tu base no lo hace tuyo.** Lo escribió la misma persona. La segunda pregunta es quién lo escribió, no de dónde lo leíste.
- **El arreglo va donde se usa.** Limpiar al guardar deja afuera los filtros que ya estaban, y cambia un dato que podía ser correcto.

`LIKE` compara con un modelo de texto, donde `%` quiere decir «cualquier cosa». Con parámetro, los `%` van dentro del valor: `"%" + texto + "%"`. Entre comillas, como en `'%?%'`, el `?` deja de ser un marcador.

## Un parámetro no hace correcto al dato

`costo < ?` con el valor `barato` no cambia la orden. Tampoco tiene sentido. El parámetro contesta «¿se puede leer como una orden?», y validar contesta «¿sirve para esto?». A veces hacen falta los dos.

> **Fuente:** qué partes de una consulta no aceptan parámetros, la lista de valores propios y que lo ya guardado se trata igual, adaptados de «Primary Defenses» e «Introduction» en [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. El nombre *second-order injection*, de [SQL injection](https://portswigger.net/web-security/sql-injection), de PortSwigger; solo se enlaza. El caso y los programas son propios. Que `ORDER BY ?` no ordena y que `'%?%'` da un error lo comprueba la prueba automática del laboratorio, con SQLite.
