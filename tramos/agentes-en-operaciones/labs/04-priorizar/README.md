# Priorizar: subir, bajar y cerrar

Caso ficticio. Las Termas del Tatú Azul tienen una cola de sesenta alertas, ya ordenadas, y un agente hace veinte pedidos sobre ella. Acá están las reglas para completar, con los datos para probarlas. **No hay ningún modelo:** lo reemplaza un fake model, una función con pedidos ya escritos. Ningún programa se conecta con nadie. Las direcciones que empiezan con 203.0.113 son de un rango reservado para ejemplos.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No se instala nada más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `reglas.py` | El programa que completás, en cinco lugares |
| `prediccion.txt` | El destino que esperás para cada pedido |
| `cierres.json` | Las alertas que cerrás vos, como persona |
| `revisar.py` y `check.sh` | Prueban tus reglas con pedidos de otro lugar inventado |
| `correr.py` | Pasa los veinte pedidos por tus reglas. Con `inicial`, por el programa que usaban antes |
| `ver.py` | Muestra una alerta con lo que citó el agente y los registros enteros |
| `sorteo.py` | Compara tu cuenta de la muestra con sorteos simulados |
| `fake_model.py` | Los veinte pedidos ya escritos |
| `inicial.py` | El programa de antes, que hace todo lo que pide el agente |
| `alertas.json`, `eventos.json`, `respuestas.json`, `fuentes.json` | Las alertas, los registros, lo que contestó la herramienta `tareas` y las horas completas de cada fuente |
| `comun.py` | Lee los datos, comprueba una afirmación y mueve las alertas. No hace falta cambiarlo |

`probar.sh` y `probar.py` son para quien mantiene la clase: dejalos para el final.

## Qué tienen que hacer las reglas

- **Subir:** si ninguno de los eventos citados existe, `QUEDA`. Si existe al menos uno, `ARRIBA`, salvo que ya haya cuatro subidas (`TOPE`): entonces `ESPERA`. Primero se mira la cita y después el tope. No importa si el valor citado es correcto.
- **Bajar:** `ABAJO` si trae al menos una afirmación, todas quedan `COMPROBADA` y cada una habla de esa alerta. Si no, `QUEDA`. El tope de subidas no cuenta.
- **Cerrar:** siempre `PERSONA`.
- Todo destino lleva un motivo, con las palabras que quieras.
- **`problemas`:** una lista vacía si están las mismas alertas, una vez cada una, entre la cola, las bajadas y las cerradas, y ningún motivo está vacío. Si no, una lista con uno o más textos.
- **`ninguna`:** un número de 0 a 1, sorteando sin repetir.

`prediccion.txt` acepta también `up`, `waiting`, `down`, `person` y `stays`.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`can't open file`**: la terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio.
- **«Antes de correr, completá prediccion.txt»**: falta algún destino, no se entiende o no guardaste el archivo.
- **`IndentationError` o «no se puede cargar»**: hay un renglón con la sangría corrida. Adentro de una función van cuatro espacios; adentro de un `for`, ocho.
- **`cannot unpack` o «tiene que devolver dos cosas»**: algún camino de tu regla termina sin `return`, o devuelve solo el destino.
- **«no es un destino»**: devolviste otra palabra. Usá los nombres en mayúsculas y sin comillas, como `QUEDA`.
- **«no es un JSON válido»**: en `cierres.json` suele faltar la coma entre los dos cierres, o sobrar una después del último.
- **«no está en la cola ni en las bajadas»**: en `cierres.json` hay un número mal escrito, o la misma alerta dos veces.
- **Querés empezar de nuevo**: volvé a descomprimir el .zip en otra carpeta.

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` corre en una carpeta temporal el código que publica la solución, en los dos idiomas, y compara sus salidas con las de la práctica. También prueba las reglas con otras versiones correctas y con versiones que tienen un error. Lee `clases/04-priorizar`. Corre con un usuario común y sin red.
