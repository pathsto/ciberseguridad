# Solución: la guía de las fallas

Las equivocadas son la **2**, la **4** y la **8**.

## Las tres equivocadas

**2. El registro cuenta lo que hizo el servidor, no lo que llegó.** **Evidencia:** en la parte 3, el registro tiene `arreglo guardado`, ninguna falla, y el agente dijo «sin respuesta». **Prueba mínima:** repetir ese caso con `--demora 4` y mirar las dos cosas, `agente.py` y `buscar.py`. **Qué hacía falta:** preguntarse desde dónde mira cada programa. El servidor no se enteró de que del otro lado ya no esperaban.

**4. El formulario de entrada lleva la contraseña.** **Evidencia:** en la parte 2, `prueba-123` estaba en `formulario`, no en las cabeceras. **Prueba mínima:** en una copia de la carpeta, sumar el formulario, equivocarse a propósito al entrar y buscar `prueba-123` en el registro. **Qué hacía falta:** seguir cada secreto hasta el lugar por donde viaja. La cookie y el token van en cabeceras; la contraseña, no.

**8. Un 500 dice que el programa se frenó, no en qué momento.** **Evidencia:** en `api_cargar`, después de `guardar_arreglo` todavía hay que anotar, buscar el arreglo y armar el JSON. Si algo de eso falla, llega un 500 y la fila está. Por eso el agente no borra `pendiente.json` con un 500. **Prueba mínima:** en una copia, poner `raise RuntimeError("prueba")` justo después de `guardar_arreglo`, correr el agente y mirar `filas.py`: 500 y un arreglo. **Qué hacía falta:** buscar el `commit()` y ver qué queda después.

## Las correctas que se les parecen

- **1** habla también de lo que no aparece en el registro, y es correcta: la función atiende `InternalServerError`, y un 404 no lo es.
- **3** es correcta, y se separa de la 4 por el camino: `2026-12-05 11:40` llegó en el texto del error, sin que nadie lo anotara. No era un secreto; podría haberlo sido.
- **5** es correcta: sin el archivo, la clave se va con el programa.
- **6 y 9** salen del mismo renglón, `UNIQUE (creado_por, clave_operacion)`, y son correctas las dos. NULL no choca con NULL, y la cuenta forma parte de lo que no se repite.
- **7** es correcta: se comparan el título, el detalle y el sector, no el estado.

Los atajos no sirven: hay un par con las dos correctas, y las equivocadas no son las más largas ni la más corta.

> **Fuente:** el caso es propio. Que un 500 pueda llegar con la fila guardada, y que el formulario lleve la contraseña al registro, se probó en el CI con el laboratorio.
