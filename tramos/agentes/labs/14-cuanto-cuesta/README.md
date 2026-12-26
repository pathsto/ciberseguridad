# Cuánto cuesta una tarea bien hecha

El laboratorio de la clase 14 de Diseño y verificación de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. Los precios, los tamaños y los registros son inventados: ningún modelo hizo esas corridas, y en `bucle.py` un fake model ocupa su lugar.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `costos-agente` y trabajá ahí. La práctica dice qué hace cada archivo.
2. Completá las tres funciones de `costos.py`. Es el único archivo que se cambia.
3. `python3 vueltas.py 4` muestra lo que cuesta una tarea de cuatro vueltas, llamada por llamada. Usa las dos primeras funciones.
4. `python3 tabla.py` compara los tres diseños. Con un número al final, como `python3 tabla.py 20`, usa ese precio del minuto.
5. `sh check.sh CARPETA` prueba tu `costos.py`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

Qué se espera:

- **`costo_llamada(llamada, precios)`** devuelve los créditos de una llamada, `[modelo, entrada, salida]`. Los precios son cada 1.000 tokens.
- **`costo_corrida(corrida, precios)`** devuelve la suma de las llamadas de una corrida. Pueden ser de modelos distintos.
- **`resumir(corridas, precios, minuto)`** devuelve un diccionario con `modelo`, `minutos`, `cumplidas`, `total` y `por_cumplida`. Las corridas que fallaron suman en `modelo` y en `minutos`. Si no se cumplió ninguna, `por_cumplida` es `None`. Podés agregar otras claves.

Las tres usan los precios que reciben, no los de `precios.py`: el verificador les pasa otros. Da lo mismo si los resultados son enteros o decimales, o si redondeás a dos decimales. Cada renglón empieza con `bien` o con `FALLA`. No revisa tus cuentas en papel, tu elección ni tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `costos-agente` con `cd` |
| `falta escribir` y el nombre de una función | Es una de las que completás. Borrá la línea del `raise` cuando la escribas |
| Un costo mil veces más grande | Falta dividir por 1.000 |
| `TypeError: list indices must be integers` | Una llamada es una lista: sus partes se toman por posición, no por nombre |
| `KeyError` | El nombre de la clave no coincide. Miralo en `registros.json` o en el texto de `resumir` |
| `ZeroDivisionError` | Falta mirar si hay alguna cumplida antes de dividir |
| `unsupported operand type(s)` con `NoneType` | A una función le falta el `return` |

Para volver al principio, copiá de nuevo `costos.py` desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas publicados en la clase, compara sus salidas y sus cuentas con las de la solución y comprueba que `check.sh` acepte versiones correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
