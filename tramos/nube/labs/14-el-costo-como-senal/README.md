# El costo como señal

El laboratorio de la clase 14 de Seguridad en la nube y contenedores. Necesitás Python 3.9 o posterior. No hace falta una cuenta de nube, `sudo`, conexión ni instalar nada. La organización, los gastos y los precios son inventados, y ningún programa llama a un modelo ni prende una máquina.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `costo` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 ver.py SERVICIO DESDE HASTA` muestra un servicio día por día. Las columnas son las que tuvieron gasto en esas fechas.
3. `python3 avisos.py total`, `servicio` o `servicio region` corre tu programa.
4. `python3 presupuesto.py 3000` muestra cuándo avisa un presupuesto común.
5. `python3 tareas.py` corre tu `agente.py` con cuatro tareas y un modelo de mentira.
6. `sh check.sh CARPETA` prueba todo. Con una palabra más, `avisos`, `subas` o `agente`, prueba solo eso. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **`avisos.py`**: `buscar` devuelve los avisos, y cada uno empieza con la fecha y el grupo. El grupo junta los valores con `" / "`. Avisa lo que pasa a la mediana de los siete días anteriores por más de 6, y un día sin renglón cuenta 0. Cómo lo escribas es tuyo.
- **`subas.json`**: cuatro subas, en cualquier orden. `desde` es la fecha del primer aviso, así: `2027-03-01`. En `estado` van `"cerrada"` o `"abierta"`; también valen `"closed"` y `"open"`. En `renglones` van los que explican esa suba. En una cerrada tiene que estar el que dice qué se hizo y cuánto, y podés sumar los que lo anuncian o lo terminan.
- **`agente.py`**: `TOPE` es un número entero entre 14 y 100. `atender` devuelve `("lista", llamadas)` o `("cortada", llamadas)`, y nunca llama al modelo más de `TOPE` veces.

Cada renglón del verificador empieza con `bien` o con `FALLA`, y el que falla dice qué mirar. No revisa tus explicaciones, tus cuentas ni tus predicciones. Tampoco si escribiste el número en lugar de `TOPE`.

**Qué se recortó.** Una factura de verdad tiene muchas más columnas, descuentos, y gastos que se corrigen después. La regla de siete días y 6 créditos es simple a propósito: no conoce los fines de semana ni los fines de mes, y no avisa las bajas. El tope de `agente.py` cuenta las llamadas de una tarea, no las de todo el día.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No such file` | La terminal está en otra carpeta, o el nombre es otro. Entrá en `costo` con `cd` |
| `IndentationError` o `expected an indented block` | Falta o sobra sangría en el renglón que nombra. Un `if` y lo que va adentro se separan con cuatro espacios |
| `KeyError` en `avisos.py` | Pediste con `sumas[...]` un día sin renglón. Usá `sumas.get((nombre, fecha), 0)`, con los dos paréntesis |
| `Avisos: 0.` | Falta COMPLETAR 2, o la función no tiene su `return` |
| `'>=' not supported between instances of 'int' and 'NoneType'` | `TOPE` sigue en `None`. Poné tu número |
| El programa no termina | Apretá Ctrl y C juntas. En `agente.py`, el control tiene que salir de la función con `return` |
| `Expecting...` o `Illegal trailing comma...` | Al JSON le falta o le sobra un signo. El aviso dice el renglón (`line`). Suele ser una coma: va entre dos elementos, y no después del último |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `bash probar.sh` corre los programas, compara sus salidas con las que publica la clase y comprueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. `probar.py`, `comprobar.py` y `solucion/` tienen las respuestas: no los abras antes de terminar.
