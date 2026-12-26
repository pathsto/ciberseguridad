# Solución: la guía para quien use la API

Las equivocadas son la **2**, la **6** y la **8**.

## Las tres equivocadas

**2. `fetch` no salta al `catch` con un 403.** Llegó una respuesta, y para `fetch` eso alcanza: sigue en el renglón siguiente. **Evidencia:** en la parte 5, el botón como venía dijo «Listo.» con un 415. **Prueba mínima:** apretar el botón sin sesión, con un `catch` que escriba «error» y sin mirar `ok`: ese texto no aparece. **Qué hacía falta:** separar «llegó un error» de «no llegó nada». En Python, con `urllib`, la frase sí sería cierta: `urlopen` corta con `HTTPError`.

**6. Lo que llega a la API no pasó por la página.** **Evidencia:** el agente manda su JSON sin abrir el formulario. **Prueba mínima:** el caso 8, con el título vacío: si la API no revisa, da 201 y queda guardado un arreglo sin título. **Qué hacía falta:** preguntarse por dónde entra el pedido. Lo que se comparte es la función que revisa, no el resultado de haber revisado otra cosa.

**8. `test_contrato` compara solo códigos.** **Evidencia:** en la parte 6, con `titulo` cambiado por `nombre`, los 18 casos siguieron pasando y el agente se cortó. **Prueba mínima:** repetir ese cambio y correr `test_contrato`. **Qué hacía falta:** mirar qué compara la prueba, y no cuántas pasan. Los campos los mira la prueba que escribiste en `test_api`.

## Las correctas que se les parecen

- **1** es correcta. 401 es «no sé quién sos»; 403, «sé quién sos y tu cuenta no puede».
- **3** es correcta: `pedir_arreglo` contesta lo mismo en los dos casos, también el texto. Es el caso 5.
- **4** es correcta: son los casos 10 y uno como el 8, con otro campo.
- **5** es correcta, y se parece a la 2 porque también habla de `fetch`. La dirección es de la misma aplicación, y por eso la cookie va sola.
- **7** es correcta: `limpiar` toma tres campos e ignora los demás, y la tabla pone `nuevo`. Lo muestra la prueba de ejemplo.
- **9** es correcta: la tabla tiene la huella. Si alguien manda la huella como token, la API calcula la huella de eso, que es otra, y contesta 401.

Los atajos no sirven: de las dos que hablan del botón, una sola está mal; las dos que hablan de 401, 403 y 404 están bien, y las equivocadas no son las más largas.

> **Fuente:** que `fetch` no falla con un código de error, de «Checking response status», en [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch#checking_response_status), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es); `HTTPError`, de [urllib.error](https://docs.python.org/3/library/urllib.error.html), que solo se enlaza. El caso es propio.
