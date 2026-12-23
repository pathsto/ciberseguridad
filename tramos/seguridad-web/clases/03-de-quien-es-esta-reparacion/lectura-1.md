# Un dato, una cuenta

## Entrar no es tener permiso sobre todo

Caso ficticio. Un taller de reparaciones tiene una aplicación web. Cada cliente entra con su cuenta y sigue sus reparaciones. Alma dejó tres aparatos; Bruno, dos. Los nombres y los datos son inventados, y son los de la práctica.

Alma ya entró, y la aplicación sabe que es ella. Pide esto:

```text
GET /reparaciones/4
```

La 4 es de Bruno. Hay tres preguntas distintas, y contestar una no contesta las otras:

| Pregunta | Ejemplo | ¿Alma la pasa? |
| --- | --- | --- |
| ¿Quién sos? | Entró con su contraseña | Sí |
| ¿Podés usar esta función? | Un cliente puede ver reparaciones | Sí |
| ¿Podés usarla **sobre este dato**? | La 4 es de Bruno | No |

Esta clase trata de la tercera. Cuando falta, la falla se llama **referencia directa insegura a un objeto**, en inglés *insecure direct object reference* o **IDOR**. Tiene tres partes: un objeto, algo que lo nombra, como un número, y una comprobación que no está.

## Un caso resuelto

La ruta que muestra una reparación hace esta consulta:

```python
base().execute("SELECT * FROM reparaciones WHERE numero = ?", (numero,))
```

1. **¿Qué llegó de afuera?** `numero`. Lo elige quien manda el pedido: Alma puede escribir 3, 4 o 900.
2. **¿La consulta está bien escrita?** Sí. El `?` manda el número aparte, así que no se puede colar una orden de SQL.
3. **¿Qué no pregunta?** De quién es. Con el 4, trae la de Bruno.
4. **¿Dónde está la causa?** En la consulta. No en la contraseña de Alma, ni en que el número se vea.

El arreglo suma la cuenta a la búsqueda:

```python
base().execute("SELECT * FROM reparaciones WHERE numero = ? AND cuenta_id = ?",
               (numero, cuenta))
```

Ahora se busca «la 4, entre las de Alma». No hay ninguna, y la consulta vuelve vacía. El dato de Bruno ni siquiera sale de la base.

## De dónde sale la cuenta

`cuenta` tiene que salir de la **sesión**: los datos de quien entró, que el navegador no puede cambiar sin que el servidor se dé cuenta. En Flask, la herramienta de esta práctica, se lee con `session.get("cuenta")`.

Si saliera del pedido, la comprobación no serviría. Un campo oculto del formulario, un `?cuenta=1` en la dirección o un dato en el JSON los escribe quien manda el pedido. Alma pondría la cuenta de Bruno, y la consulta le daría la razón.

## Ver no es el único camino

Hay más de una forma de llegar a la 4: editarla, abrir su foto, exportarla, encontrarla con el buscador. Cada una es una ruta, con su propia consulta. Arreglar «ver» no arregla las demás.

Tampoco alcanza con mirar la pantalla. Que Alma no tenga un botón para editar la 4 no dice qué contesta el servidor si el pedido llega igual. Se sabe mandándolo.

Antes del chequeo, tapá la tabla y decí de memoria las tres preguntas, con un ejemplo propio de cada una.

> **Fuente:** los tres ingredientes, la búsqueda entre los datos de quien entró y sacar la identidad de la sesión, de [Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html), de OWASP Cheat Sheets Series Team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que tener acceso a un tipo de objeto no da acceso a todos los de ese tipo, y que un solo control que falte alcanza para entrar, de [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), de los mismos autores y con la misma licencia. Cambios: resumen con palabras propias. El caso y el código son propios.
