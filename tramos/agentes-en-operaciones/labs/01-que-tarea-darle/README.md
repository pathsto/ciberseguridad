# Qué tarea darle a un agente y cuál no

Caso ficticio. Las Termas del Tatú Azul quieren darle trabajo de seguridad a un agente, y hay que decidir doce tareas. Las fichas están en la práctica de la clase. Acá está la tabla para completar y un programa que la compara con el orden de la clase. **Ningún programa usa un modelo ni se conecta con nadie:** acá se decide el trabajo, no se hace.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No se instala nada más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `tabla.txt` | Tu umbral y tus doce tareas. La completás vos |
| `decidir.py` | El orden de la clase en veinte líneas. Conviene leerlo |
| `revisar.py` y `check.sh` | Con `datos`, comparan lo que copiaste con las fichas. Sin nada, comparan también tus decisiones. Con `subir T-01`, muestran qué pasa si comprobar esa tarea lleva más minutos |
| `comun.py` | Lee la tabla. No hace falta cambiarlo |
| `huellas.json` | Los datos de las fichas, guardados como hashes para que no se lean sin querer. No es una protección |

`probar.sh` tiene las respuestas: dejalo para el final.

## Qué acepta la tabla

- Las respuestas pueden ir en español o en inglés: `sí` o `yes`, `fijo` o `fixed`, `propone` o `proposes`. Los nombres de la izquierda no se cambian.
- `umbral` es un número entero de 20 a 100.
- `vuelta` lleva un solo dato de la ficha y su valor nuevo, por ejemplo `hacer = 90`.
- Si preferís dejarle menos al modelo de lo que da el orden, agregá en esa tarea un renglón `me aparto:` con el motivo. Dejarle más no se acepta.
- Algunos datos no se revisan porque no cambian ninguna decisión del caso, como `recorrido` donde alcanza una regla. Ahí se acepta cualquier respuesta con la forma pedida.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`can't open file`**: la terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio.
- **«Primero fijá el umbral»**: falta el número en el renglón `umbral:`, o no guardaste el archivo.
- **«no lo entiendo»**: ese renglón de `tabla.txt` no tiene la forma `nombre: valor`, o el nombre cambió. Lo que escribas va en un solo renglón.
- **«no es lo que dice la ficha»**: volvé a la ficha y buscá la frase que habla de ese dato.
- **«decidiste otra cosa que el orden»**: tu decisión no es la que da el orden; mirá la última columna y compará con tus datos. **«es más prudente que el orden»**: vale; agregá `me aparto:` con el motivo. **«el orden decide lo mismo»**: ese `vuelta` no cambia la decisión.
- **Querés empezar de nuevo**: volvé a descomprimir el .zip en otra carpeta.

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` hace la práctica en una carpeta temporal, que borra al salir, y prueba el verificador con tablas válidas e inválidas. Corre con un usuario común y sin red.
