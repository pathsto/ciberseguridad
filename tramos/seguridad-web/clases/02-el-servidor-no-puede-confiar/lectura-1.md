# Lo que la pantalla da por hecho

## Un formulario que parece cerrado

Caso ficticio, el mismo de toda la clase. Un taller repara teléfonos. Cada cliente carga su reparación en esta página (recortada):

```html
<form method="post" action="/reparaciones">
  <select name="tipo" required>
    <option value="pantalla">pantalla</option>
    <option value="bateria">bateria</option>
    <option value="revision">revision</option>
  </select>
  <input name="titulo" required maxlength="80">
  <input type="date" name="fecha" required min="2027-03-10" max="2027-06-08">
  <input type="hidden" name="costo" value="45000">
  <button>Cargar</button>
</form>
```

Cada `name` es el nombre de un dato que se va a mandar. Lo demás son límites:

- **`<select>`** ofrece tres tipos y ninguno más.
- **`required`** no deja enviar el campo vacío. **`maxlength`** corta lo que se escribe a los 80 caracteres.
- **`min`** y **`max`** no dejan enviar una fecha de otro momento.
- **`type="hidden"`** es un campo oculto: viaja con los demás y la página no lo muestra.

Quien usa la página no puede elegir un cuarto tipo ni ver el costo. Parece cerrado.

## Lo que recibe el servidor

Cuando alguien aprieta «Cargar», el navegador arma un pedido HTTP. Este también está recortado:

```text
POST /reparaciones HTTP/1.1
Host: 127.0.0.1:8018
Content-Type: application/x-www-form-urlencoded

tipo=bateria&titulo=No+carga&apellido=Rivas&fecha=2027-03-15&costo=30000
```

Eso es todo lo que llega: nombres y textos. **No llega el formulario.** El servidor no sabe si hubo una lista de tres opciones, si la fecha tenía un mínimo ni si el costo estaba oculto. Tampoco sabe si hubo una página.

Los límites los aplica el navegador, en la máquina de quien usa la página. Esa persona puede cambiar el HTML con las herramientas de su navegador, que también le muestran el campo oculto. Y cualquier programa que sepa mandar un `POST` llega a la misma ruta sin abrir la página.

No hace falta mala intención. Alguien dejó la página abierta desde ayer y el taller cambió los costos. Un agente carga la reparación por su dueña y arma el pedido solo. Una versión vieja de la aplicación del teléfono manda un tipo que ya no existe.

**Entonces la pantalla ayuda y el servidor decide.** Los límites de la página sirven para avisar enseguida, sin esperar una respuesta. No se sacan. Pero cada uno se tiene que repetir en el servidor.

## Dos preguntas por cada dato

1. **¿Tiene la forma que tiene que tener?** `mañana` no es una fecha. Es la **sintaxis** (*syntax*).
2. **¿Tiene sentido para lo que se va a hacer?** `2019-01-05` es una fecha perfecta, y no sirve para traer un teléfono. Es la **semántica** (*semantics*).

Las reglas salen de esas dos preguntas:

| Lo que llega | Qué se comprueba |
| --- | --- |
| Una opción de una lista | Que sea exactamente una de las permitidas |
| Un número o una fecha | Que se pueda leer como tal, y que esté entre un mínimo y un máximo |
| Un texto | Que no falte y que no pase de un largo |

La lista de lo permitido se llama **allowlist**. Dice qué entra, y todo lo demás queda afuera sin nombrarlo. Lo contrario, anotar lo prohibido, obliga a adivinar todo lo que alguien podría mandar.

## Un dato que no hay que pedir

El costo es distinto. No alcanza con comprobar que sea un número positivo: `1` lo es, y una batería sale 30000.

El servidor **ya sabe** cuánto sale cada tipo. Si toma el costo del pedido, deja que lo elija quien paga. Si lo busca en su propia tabla, no hay nada que comprobar. La pregunta que va antes de cualquier regla es: ¿este dato lo tiene que decir la otra persona, o lo sé yo?

## Un caso resuelto

En el taller también se pueden dejar comentarios. Esta ruta está bien hecha. En Flask, la herramienta con la que está escrita la aplicación, `request.form` tiene los datos que llegaron:

```python
texto = request.form.get("texto", "").replace("\r\n", "\n").strip()
if not texto or len(texto) > 500:
    return pagina(reparacion, "El comentario lleva entre 1 y 500 caracteres."), 400
```

1. **`.get("texto", "")`** pide el dato y, si no llegó, usa un texto vacío. Que falte y que venga vacío terminan igual.
2. **`.replace(...)`** cuenta cada salto de línea como un solo carácter. El navegador manda dos.
3. **`.strip()`** saca los espacios de las puntas. Un comentario de cinco espacios queda vacío.
4. **`if`** comprueba las dos reglas: que haya algo y que no pase del largo.
5. **`return ..., 400`** termina ahí. El código 400 dice que el pedido no se puede aceptar como vino. Lo que guarda está más abajo y no se llega a ejecutar.

La página también tiene `required` y `maxlength="500"`. El servidor lo comprueba igual.

> **Fuente:** la diferencia entre sintaxis y semántica, la tabla de reglas y la preferencia por la allowlist, adaptadas de «Input Validation Strategies» en [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. Que la validación del navegador se puede saltear, de [Validación de formularios en el lado del cliente](https://developer.mozilla.org/es/docs/Learn_web_development/Extensions/Forms/Form_validation), y que un campo oculto se puede ver y editar, de [`<input type="hidden">`](https://developer.mozilla.org/es/docs/Web/HTML/Reference/Elements/input/hidden), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen. El caso y el código son propios.
