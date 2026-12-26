# Del otro lado: dos clientes

## Un botón que pide sin cambiar de página

Un formulario manda los datos y el navegador muestra otra página. Con `fetch`, el JavaScript de la página hace el pedido y decide qué mostrar:

```js
async function retirar() {
  const respuesta = await fetch("/api/semillas/4/retiros", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ sobres: 2 }),
  });
  const datos = await respuesta.json();
}
```

- **`await`** espera el resultado antes de seguir. Solo se puede usar en una función que empieza con `async`, y mientras espera, la página sigue respondiendo.
- **`JSON.stringify`** convierte el objeto en texto. **`respuesta.json()`** hace el camino inverso.
- **`Content-Type`** hay que escribirlo. Si el cuerpo es un string y no se dice otra cosa, el navegador lo manda como `text/plain`, aunque adentro haya JSON.
- **La cookie va sola** cuando la dirección es de la misma aplicación. No hay que mandar ningún token.

## `fetch` no se queja de un 403

Un pedido puede terminar mal de dos maneras, y `fetch` las trata distinto:

- **Llegó una respuesta con un error**, por ejemplo un 403. Para `fetch` eso es un pedido terminado: hubo respuesta. El programa sigue en el renglón siguiente. Hay que mirar `respuesta.ok`, que es verdadero solo si el código está entre 200 y 299.
- **No llegó ninguna respuesta**, porque el servidor está cerrado o se cortó la red. Ahí sí hay un error, y se atrapa con `try` y `catch`.

Un botón que dice «Listo» sin mirar `ok` miente en el primer caso. En el segundo hay que tener cuidado con lo que se afirma: que no haya llegado la respuesta no dice si el servidor hizo o no lo pedido.

La biblioteca de Python que vamos a usar, `urllib`, hace lo contrario. `urlopen` corta el programa con `HTTPError` cuando llega un 403. Ese error trae el código y el cuerpo, y se puede atrapar:

```python
try:
    with urllib.request.urlopen(pedido, timeout=10) as respuesta:
        return respuesta.status, json.load(respuesta)
except urllib.error.HTTPError as error:
    return error.code, json.load(error)
```

`timeout=10` es cuántos segundos espera sin noticias antes de rendirse.

## Lo que un formulario nunca manda

Un formulario manda siempre texto. En JSON, en cambio, un dato puede ser un texto, un número, `true`, una lista o `null`. La función que revisaba el formulario hacía `datos["nombre"].strip()`. Con `{"nombre": 5}`, `strip` no existe y el servidor contesta 500: dice que la falla es suya cuando el problema estaba en el dato.

La regla compartida tiene que mirar también de qué tipo es cada cosa. Es la única parte de la función que cambia: la página sigue mandando texto y no nota la diferencia.

## Cambiar sin romper a nadie

La API ya tiene clientes, y no los manejás vos. Dos cambios parecidos en el código no son iguales para ellos:

- **Agregar un campo.** Quien lee solo lo que conoce sigue igual. No está garantizado: un cliente que exige exactamente ciertos campos se rompe. Por eso conviene que el contrato avise que pueden aparecer otros, o que diga que no va a pasar.
- **Cambiarle el nombre a un campo.** Se rompe quien lo lee, y solo ese. En Python, buscar una clave que no está da `KeyError`. En JavaScript da `undefined`, sin ningún error: el programa sigue, y si eso se pone en la página con `textContent`, el lugar queda vacío.

Los dos cambios devuelven 200. Mirar códigos no alcanza para verlos: hace falta una prueba que compare los campos.

## Para decidir sin ayuda

Caso ficticio: una API de turnos de riego contesta `{"id": 8, "cantero": "B", "hora": "07:30"}`. La usan una página, que muestra `cantero` y `hora`, y un programa que abre una válvula a la `hora`. Para cada cambio, decidí a quién rompe y cómo se enteraría. La lectura no lo resuelve.

- Se agrega `"litros": 40`.
- `cantero` pasa a llamarse `sector`.
- `hora` sigue llamándose igual, pero ahora vale `450`: los minutos desde la medianoche.

## Para llevarte

- El contrato se escribe primero: qué recibe, qué devuelve y con qué código falla cada operación. Sale lo que está en la lista, no lo que trajo la base.
- La página y la API llaman a las mismas funciones de reglas y de permisos.
- 401: no sé quién sos. 403: sé quién sos y no podés. 404: no está, o no te lo puedo contar.
- La página usa su cookie, y el programa, su token. El token nunca llega al navegador.
- Un código correcto no dice que los datos lo sean. Cada cliente mira lo que llegó.

> **Fuente:** `fetch`, `ok`, el tipo que se manda si no se dice nada y las cookies del mismo origen, de «Checking response status», «Setting a body» e «Including credentials», en [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch), en inglés, de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es); la edición en español, [Uso de Fetch](https://developer.mozilla.org/es/docs/Web/API/Fetch_API/Using_Fetch), es más vieja y no trae todo. `HTTPError`, de [urllib.error](https://docs.python.org/3/library/urllib.error.html), y los tipos de JSON, de [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html), que solo se enlazan. Cambios: traducción, resumen y ejemplos propios.
