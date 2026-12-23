# Un solo lugar para todos los caminos

## Ocho consultas, ocho ocasiones de olvidarse

Si cada ruta escribe su consulta, cada una tiene que acordarse de la cuenta. La que se agregue el mes que viene, también. Conviene escribir la regla **una vez**, en una función que usen todas:

```python
reparaciones_de(cuenta, condicion, valores)
```

Devuelve las reparaciones de esa cuenta que además cumplen una condición. Quien escribe una ruta nueva dice qué busca; de quién es ya está resuelto. En la práctica la escribís vos.

La condición es un texto fijo del programa, como `"numero = ?"`. Lo que llega del pedido va siempre en `valores`.

## La palabra está y no protege

Esta es la consulta del buscador. Nombra la cuenta:

```sql
SELECT * FROM reparaciones
WHERE cuenta_id = ? AND titulo LIKE ? OR detalle LIKE ?
```

`LIKE` compara con un modelo: `%hermana%` quiere decir «que tenga *hermana* en alguna parte». ¿Qué trae cuando la pide Alma?

1. En SQL, `AND` se resuelve antes que `OR`, como la multiplicación antes que la suma.
2. SQLite lee: «(de Alma **y** con ese título) **o** (con ese detalle)».
3. La segunda parte no nombra ninguna cuenta. Entra cualquier reparación con esa palabra en el detalle.

Con paréntesis se lee como se quería: `cuenta_id = ? AND (titulo LIKE ? OR detalle LIKE ?)`. Por eso el lugar común tiene que poner entre paréntesis la condición que recibe.

Buscar `cuenta_id` en el código no alcanza para saber si un camino está cerrado. Hay que probarlo.

## No todo camino devuelve la ficha

- **Contar.** «Hay 3 terminadas» no muestra ningún detalle. Pero si cuenta las de todos, Alma ve el número cambiar cuando se termina algo ajeno. Que esa suma sea pública es una decisión; en este taller, no lo es.
- **Cambiar.** `UPDATE … WHERE numero = ? AND cuenta_id = ?` no toca lo ajeno. Tampoco avisa: cambia cero filas y no da error. Si la ruta contesta «guardado» igual, miente.
- **Un archivo.** La foto se pide por su nombre, `/fotos/tostadora.png`. No lleva el número de la reparación, y es de alguien igual.

## Cómo se prueba, con el cliente de Flask

El **cliente de prueba** le hace pedidos a la aplicación sin abrir ningún puerto. Antes de pedir, se le puede escribir la sesión:

```python
cliente = app.test_client()
with cliente.session_transaction() as sesion:
    sesion["cuenta"] = 1
respuesta = cliente.get("/reparaciones/4")
```

Así entra como Alma, cuenta 1, sin pasar por la página de ingreso. `respuesta.status_code` es el código, y `respuesta.get_data(as_text=True)`, el texto que llegó.

Cada camino se prueba **desde las dos cuentas**. Desde la ajena, para saber que está cerrado. Desde la dueña, para saber que sigue abierto: una aplicación que rechaza a todo el mundo pasa cualquier prueba de rechazo.

## Para completar

`cuenta` es la de Alma, que tiene la 1, la 3 y la 5. La primera fila está resuelta. Completá las otras:

| Consulta | ¿Puede traer algo de Bruno? ¿Por qué? |
| --- | --- |
| `WHERE cuenta_id = ? AND estado = ?` | No. Las dos condiciones se tienen que cumplir |
| `WHERE cuenta_id = ? AND (numero = ? OR foto = ?)` | … |
| `WHERE numero = ? OR cuenta_id = ?` | … |
| `WHERE cuenta_id = ? AND numero IN (3, 4)` | … |

> **Fuente:** escribir el control una vez y usarlo en toda la aplicación, de «How to prevent» en [A01:2025 Broken Access Control](https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/), de OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es). Probar con dos cuentas todas las operaciones, también exportar, de «Verifying access controls» en [Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html), de OWASP Cheat Sheets Series Team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Que `AND` va antes que `OR`, de [SQL Language Expressions](https://sqlite.org/lang_expr.html), de SQLite, dominio público. Escribir la sesión antes de un pedido, de [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), que solo se enlaza. El caso y el código son propios.
