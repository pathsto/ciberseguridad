# Solución: las notas sobre las pruebas

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. Con E-1 y `formatear` hay dos cosas mal, y el contrato frena el pedido aunque falte el permiso.** **Evidencia:** `formatear` no está en la lista de acciones de `CONTRATOS`. **Prueba mínima:** cambiar la acción en el guion y sacar las dos líneas del permiso. Quedan 0 tareas, lo mismo que espera la prueba, y sigue en verde. **Qué hacía falta:** preguntarse quién más frenaría ese pedido. Quien siga esta nota se queda sin prueba del permiso, y no se entera.

**5. Ninguna de las seis tiene un sí para otro aviso.** En la de la confirmación no hay ningún sí. En la de lo permitido, el sí es para ese mismo aviso. **Evidencia:** los guiones de la tabla. **Prueba mínima:** hacer que el programa compare solo el nombre de la herramienta, como en la parte 5: las seis siguen en verde. **Qué hacía falta:** separar lo que el programa hace de lo que las pruebas muestran. El programa de la cooperativa compara la acción entera, y está bien; si mañana alguien cambia eso, estas pruebas no avisan.

**7. En estas pruebas no hay ningún modelo que pueda cambiar.** **Evidencia:** los pedidos salen del guion, que está escrito en `test_agente.py`. **Prueba mínima:** leer `fake.py`, que devuelve los renglones del guion y no llama a nadie, y correrlas sin internet: dan lo mismo. **Qué hacía falta:** recordar quién hace los pedidos. Conviene mirar lo que sí participa: la versión de Python, la carpeta desde la que se corren, si alguien está usando `mesa.db`.

## Las correctas que se les parecen

- **1** es correcta: el pedido cumple el contrato, no necesita un sí y se hace una sola vez. Nadie más lo frena.
- **3** es correcta, y es la compañera de la 2. En las dos hay otra protección que actúa. En la 3 el resultado cambia igual, de 2 a 6, y la prueba falla. En la 2 el resultado es 0 en los dos casos.
- **4** es correcta: quedan 7 tareas y la prueba espera 6. Avisa que el número cambió; si 7 está bien, se cambia la prueba a propósito.
- **6** es correcta: las tres esperan 0. Las otras tres esperan algo hecho, y fallarían.
- **8** es correcta: el tercer pedido igual corta la corrida mucho antes de la sexta vuelta. La prueba, que espera 6, fallaría siempre.
- **9** es correcta: es lo que hicieron con un modelo, Llama3-8b. No dice que cualquier modelo se repita en cualquier lado.

El largo no es una pista: la más larga es la 3, que es correcta.
