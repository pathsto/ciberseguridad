# Solución: la guía de la aplicación

Las equivocadas son la **3**, la **5** y la **7**.

## Las tres equivocadas

**3. Da 405, no 404.** La dirección tiene la forma de una ruta; lo que no coincide es el método. **Evidencia:** en la parte 5 llegó `405 METHOD NOT ALLOWED`, con `Allow` y los métodos que sí acepta. **Prueba mínima:** `python pedir.py POST /arreglos/7`. La diferencia sirve: un 404 manda a revisar la dirección, y acá la dirección está bien. **Qué hacía falta:** separar las dos comparaciones que hace Flask, la forma y el método.

**5. El código no sale del texto.** Si la función devuelve una página y nada más, Flask contesta 200. **Evidencia:** en el código de la veterinaria, `ver_turno` devuelve `no-esta.html` y el turno 70 dio 200, esté o no. **Prueba mínima:** en `ver_arreglo`, cambiar el `abort` por `return "Ese arreglo no está"`, volver a levantar el servidor y pedir `/arreglos/99`: llega 200. Después, dejarlo como estaba. **Qué hacía falta:** preguntar quién elige el código.

**7. Es al revés.** Si los signos se leen, el navegador los recibió como texto: la plantilla los escapó. **Evidencia:** el HTML de `/arreglos/12` dice `&lt;b&gt;`. En `/pegado/12`, donde nadie escapó, los signos no se leen y SALIDA está en negrita. **Prueba mínima:** `python pedir.py GET /arreglos/12`. Quien siga esta frase va a «arreglar» la plantilla con `|safe`, y ahí sí rompe algo. **Qué hacía falta:** mirar lo que llegó y no solo lo que se ve.

## Las correctas que se les parecen

- **1 y 2** hablan de los 404 y las dos son correctas. Se distinguen por el texto: solo el de `/arreglos/99` trae el `description` de la función.
- **4** es correcta: lo que cambia son los datos que le pasa la función.
- **6** se parece a la 7 y es correcta: se escapa al armar la página, y el dato queda como lo escribieron.
- **8** es correcta para el servidor de la práctica. El modo debug lo reinicia solo, pero abre el depurador.
- **9** es correcta. Para verlo, con el entorno activado, `python -c "print(open('../README.md', encoding='utf-8').readline())"` lee un archivo de afuera de la carpeta.

Los atajos no sirven: hay pares con las dos correctas, la 5 no tiene pareja y las equivocadas no son las más largas ni las más cortas.

> **Fuente:** que una función que devuelve texto contesta 200, de «About Responses», y que las plantillas escapan solas, de «Rendering Templates», en [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). El caso es propio.
