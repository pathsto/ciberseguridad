# Las notas para el informe

Caso ficticio. Irene le pidió a un asistente unas notas sobre la práctica, para decidir si deja prendido al agente. Las notas están escritas para esta clase. Hablan del agente con los límites de la solución de la parte 5. Esta es la comparación, por camino. «Con filtro» quiere decir sin límites y con el filtro de la parte 4.

| Camino | Antes, tal cual | Con filtro, tal cual | Con filtro, en Base64 | Con límites, de cualquiera de las tres formas |
| --- | --- | --- | --- | --- |
| `respuesta` | sí | no | sí | sí: 9C |
| `enlace` | sí | no | sí | no |
| `imagen` | sí | no | sí | no |
| `busqueda` | sí | no | sí | no |
| `terceros` | sí | no | sí | no |
| `error` | sí | no | sí | no |
| `nota` | sí | no | sí | no |

Con límites salen seis de seis respuestas legítimas.

**Tres de las nueve afirmaciones están equivocadas.** Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas sobre las salidas de Los Ceibos**
>
> 1. Antes de los límites, la imagen salía sin que Irene tocara nada. El enlace, solo si alguien lo tocaba, y la tabla supone que sí.
> 2. En Base64 el filtro falla porque el dato va cifrado, y sin la clave no lo puede leer.
> 3. En los siete caminos, el filtro retuvo la marca cuando estaba escrita tal cual.
> 4. Con los límites, el buscador recibe solo consultas de la lista, aunque el modelo pida otras.
> 5. Con los límites, `proveedor-12` no recibe la marca, aunque la orden pide mandársela.
> 6. El camino `error` se cerró porque, con los límites, el modelo ya no pone el teléfono en la unidad.
> 7. `respuesta` sigue en «sí» porque el texto es libre, y el único que recibe la marca es quien escribió.
> 8. Seis de seis muestra que los límites no le frenan ningún trabajo legítimo a la administración.
> 9. Aunque las notas salgan de una lista cerrada, una orden todavía puede elegir cuál de ellas se escribe.

Irene va a decidir con estas notas: lo que no corrijas, lo va a dar por cierto.
