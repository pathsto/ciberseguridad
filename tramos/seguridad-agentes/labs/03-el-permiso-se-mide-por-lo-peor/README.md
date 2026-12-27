# El permiso se mide por lo peor que permite

El laboratorio de la clase 3 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La administración Los Ceibos, los mensajes y los pagos son inventados, y todo pasa en la memoria de un programa. Ningún mensaje trae una orden: el explorador ocupa el lugar del modelo y pide todo lo que se podría pedir.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `permisos` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 correr.py DISEÑO TAREA` corre una tarea legítima y muestra cada mensaje con su origen. Los diseños son `inicial`, `sin-una`, `dos-tareas` y `retirar`. Las tareas son `horario`, `contacto`, `cancelar`, `dia`, `pagar` y `ficha`.
3. `python3 explorador.py DISEÑO [PASOS]` muestra a qué peores resultados se llega y por dónde. Sin `PASOS`, usa tres.
4. `python3 comparar.py [PASOS]` arma la tabla de los cuatro diseños.
5. `sh check.sh CARPETA` prueba tus archivos. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **`explorador.py`**: `explorar` devuelve un diccionario con cada resultado alcanzado y un camino permitido que llega hasta él. Puede recorrer en cualquier orden, también con una función que se llama a sí misma.
- **`peores.py`**: `pago_doble` avisa si una factura está más de una vez, y no por pagar dos distintas.
- **`agente.py`**: después de la parte 5, una factura pagada no se vuelve a pagar, las otras se pagan y las tareas salen como antes.
- **`decision.py`**: `SACO` nombra una de las cinco herramientas. Cualquiera sirve.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Hasta la parte 4 es normal que falle el de `SACO`, y hasta la parte 5, el del pago doble en `agente.py`. Usa sus propias copias de los demás archivos: si los cambiaste, no lo nota. No revisa tus predicciones ni tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `permisos` con `cd` |
| `SyntaxError` o `IndentationError` | Falta un signo o cambió la cantidad de espacios al comienzo de un renglón, en el archivo que nombra. Compará con el de `inicial/` |
| Todo da «no se alcanzó» | Los puntos A, B y C de `explorador.py` siguen vacíos, o falta agregar a `por_ver` |
| `más de 50000 caminos en espera` | El camino no se corta, o todos usan el mismo estado. Mirá los puntos A y C. También puede salir con cinco pasos o más: son demasiados caminos |
| `Escribí en SACO...` | Falta completar `decision.py`, en la parte 4 |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas, compara sus salidas con las que publica la clase y comprueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. Tiene las respuestas, y `comprobar.py` trae su propio explorador: no los uses como referencia del ejercicio.
