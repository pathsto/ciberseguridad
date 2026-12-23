# Tres lugares donde se puede decir que no

## Una inscripción que viaja

Caso ficticio. Un centro cultural anota gente en sus talleres con un formulario de tres campos:

```html
<form method="post" action="/inscripciones">
  <label for="nombre">Nombre</label>
  <input id="nombre" name="nombre" required maxlength="60">
  <label for="taller">Taller</label>
  <select id="taller" name="taller" required>
    <option value="">Elegí un taller</option>
    <option value="Cerámica">Cerámica</option>
    <option value="Coro">Coro</option>
    <option value="Grabado">Grabado</option>
  </select>
  <label for="lugares">Lugares</label>
  <input id="lugares" name="lugares" type="number" min="1" max="4" required>
  <button type="submit">Anotarme</button>
</form>
```

Al tocar el botón, el navegador arma un **pedido** (*request*) de HTTP con el método `POST`, el que se usa para mandar algo que el servidor tiene que procesar. Los datos van en el cuerpo:

```text
POST /inscripciones HTTP/1.1
Host: 127.0.0.1:8057
Content-Type: application/x-www-form-urlencoded

nombre=Nora&taller=Coro&lugares=2
```

Cada campo es un par: el `name` del HTML y lo que se completó. Eso es todo lo que llega. No viajan el `required`, ni el `max="4"`, ni la lista de talleres: esas reglas se quedaron en la página.

En el servidor, un programa en Python con la biblioteca **Flask** recibe el pedido. Una línea como `@app.post("/inscripciones")`, arriba de una función, quiere decir «cuando llegue un `POST` a esta dirección, llamá a esta función». Adentro, `request.form` es parecido a un diccionario: `request.form.get("taller")` da `"Coro"`.

## El navegador ayuda

`required`, `maxlength`, `max` y la lista son **validación en el lado del cliente** (*client-side validation*): las reglas las aplica el navegador, antes de mandar. Sirven mucho. Quien se olvidó el nombre se entera en el momento, sin esperar una respuesta.

Pero revisan lo que pasa **por esa página, en ese navegador**. El mismo `POST` lo puede armar un programa de diez líneas, una copia vieja de la página que quedó abierta desde ayer o una aplicación de teléfono. Ninguno lee el `max="4"` de hoy. MDN lo dice sin vueltas: esta validación no es una medida de seguridad suficiente, porque es fácil de saltear, y hay que revisar también en el servidor.

Además, el navegador contesta una pregunta más chica de lo que parece. `required` pide que el campo no esté vacío. Tres espacios no son vacío: pasan.

## El servidor decide

Todo lo que se guarda pasa por la función que atiende el `POST`, venga de donde venga. Por eso **la regla que cuenta es la que está ahí**. La página puede repetirla como ayuda; si no está en el servidor, no hay regla.

Esto vale aunque nadie tenga mala intención. La copia vieja de la página puede ofrecer un taller que ya cerró, y quien la completa no hizo nada raro.

## La base es la última

La tabla también puede tener reglas:

```sql
CREATE TABLE inscripciones (
    id       INTEGER PRIMARY KEY,
    nombre   TEXT NOT NULL,
    taller   TEXT NOT NULL,
    lugares  INTEGER NOT NULL CHECK (lugares BETWEEN 1 AND 4)
);
```

Si el servidor se olvida de una comprobación, `NOT NULL` y `CHECK` frenan algunas cosas. No todas: esta tabla acepta el taller «Buceo». Y cuando frena, lo hace mal para quien está del otro lado. El programa recibe un error que no esperaba y contesta **500**, el código que dice que falló el servidor. La persona ve «Internal Server Error», no sabe qué corregir y perdió lo que escribió.

## Un caso resuelto

Este servidor guarda lo que llega, sin revisar nada. Un programa le manda cuatro inscripciones que la página no dejaría mandar:

| Lo que manda | Navegador | Servidor | Base | Resultado |
| --- | --- | --- | --- | --- |
| `lugares=9` | No pasó por ahí | No mira | `CHECK` la frena | 500, ninguna fila |
| `taller=Buceo` | No pasó por ahí | No mira | No tiene esa regla | Guardada |
| `nombre=` (vacío) | No pasó por ahí | No mira | Un texto vacío no es `NULL` | Guardada |
| Sin `nombre` | No pasó por ahí | No mira | `NOT NULL` la frena | 500, ninguna fila |

Las dos últimas se parecen y no son lo mismo. En una, el campo llegó con un texto vacío. En la otra no llegó, `get` devolvió `None` y la base lo recibió como `NULL`.

Falta la columna que resuelve las cuatro: un servidor que mire. De eso se trata la próxima lectura.

> **Fuente:** el cuerpo de un `POST`, adaptado de «El método POST», en [Envío de los datos de un formulario](https://developer.mozilla.org/es/docs/Learn_web_development/Extensions/Forms/Sending_and_retrieving_form_data), y qué revisa el navegador y por qué no alcanza, del comienzo de [Validación de formularios en el lado del cliente](https://developer.mozilla.org/es/docs/Learn_web_development/Extensions/Forms/Form_validation), las dos de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). `request.form`, de «The Request Object», en el [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#the-request-object) de Flask, de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Cambios: resumen, otro caso y ejemplos propios. Los cuatro resultados de la tabla se comprobaron en la prueba del laboratorio.
