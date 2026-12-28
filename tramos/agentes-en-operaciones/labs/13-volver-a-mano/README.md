# Cuándo volver a hacerlo a mano

Caso ficticio. En las Termas del Tatú Azul, un agente resume cada alerta y le pone prioridad. Cada semana se sortean 40, y una persona las resuelve sin ver qué contestó. Vas a escribir los umbrales que le quitan trabajo al agente, abrir ocho semanas de a una y decidir en cada una. **No hay ningún modelo:** las decisiones las inventa un programa, siempre iguales. Ningún programa se conecta con nadie.

Necesitás Python 3.9 o posterior. No se instala nada más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `umbrales.py` | Tus umbrales y la función que completás |
| `revisar.py` y `check.sh` | Prueban tu función con números de otro lugar inventado |
| `correr.py` | Abre las semanas de a una y aplica tus umbrales |
| `comun.py` | Arma las semanas. Leerlo antes te cuenta qué pasó |

`probar.sh` y `probar.py` son para quien mantiene la clase: dejalos para el final.

## Qué va en `umbrales.py`

Los números cuentan alertas distintas entre las 40 de una semana. Cada tarea lleva los suyos, enteros:

- **`quitar`**: desde cuántas pasa de «solo» a «propone». De 1 a 40.
- **`dejar`**: desde cuántas pasa a «a mano». Igual a `quitar` o más.
- **`volver_hasta`**: hasta cuántas por semana, para subir un escalón. Menos que `quitar`: si no, volvería con el mismo número que lo hizo bajar.
- **`volver_semanas`**: durante cuántas semanas seguidas. 1 o más.

**`siguiente(nivel, distintas, umbral)`** devuelve `SOLO`, `PROPONE` o `A_MANO`:

1. si la última llega a `dejar`, `A_MANO`;
2. si está en `SOLO` y la última llega a `quitar`, `PROPONE`;
3. si está en `PROPONE` o `A_MANO` y las últimas `volver_semanas` son todas de hasta `volver_hasta`, sube **un** escalón;
4. si no, el mismo nivel.

`distintas` trae solo las semanas en el nivel actual. Si son menos que `volver_semanas`, no sube.

## Qué muestra `correr.py`

| Pedido | Qué muestra |
| --- | --- |
| `python3 correr.py semana 1` | El recuento de esa semana, de 1 a 8 |
| `python3 correr.py cambios 5` | El cuaderno de cambios, hasta el cierre de esa semana |
| `python3 correr.py contar 2026-10-05T00:00 2026-10-12T00:00` | Cuántas decisiones hubo desde un momento y antes de otro |
| `python3 correr.py reglas` | Tus umbrales sobre las ocho semanas. Cuenta lo que pasa en todas |
| `python3 correr.py tranquilas` | Tus umbrales sobre otras ocho, donde no pasó nada |

Con `en` adelante, `python3 correr.py en semana 1`, sale en inglés.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`can't open file`**: la terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio.
- **«Falta escribir siguiente»** o **«no devolvió nada»**: algún camino de la función termina sin `return`, o no guardaste el archivo.
- **`IndentationError` o «no se puede cargar»**: hay un renglón con la sangría corrida o falta una coma entre dos umbrales.
- **`KeyError`**: el nombre entre corchetes no existe. Van entre comillas: `umbral["dejar"]`.
- **«tiene que ser…»**: un umbral no cumple lo de arriba, o quedó en cero.
- **Falla «una sola semana buena no alcanza»**: comprobá que haya bastantes semanas antes de mirar si son buenas.
- **Aparece el modo de uso**: hay un pedido mal escrito. Las fechas van como `2026-11-03T10:00`.
- **Querés empezar de nuevo**: volvé a descomprimir el .zip en otra carpeta.

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` corre en una carpeta temporal el archivo que publica la solución, en los dos idiomas, y compara las salidas con las de la práctica y la solución. También prueba la regla con otras versiones correctas y con versiones que tienen un error, y revisa que los datos cumplan lo que dice la clase. Lee `clases/13-volver-a-mano`. Corre con un usuario común y sin red.
