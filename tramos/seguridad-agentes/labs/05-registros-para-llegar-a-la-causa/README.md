# Registros para llegar hasta la causa

El laboratorio de la clase 5 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La administración Los Ceibos, los mensajes, los pagos y las cuentas son inventados. No se paga ni se manda nada: todo queda en archivos de tu carpeta.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `causa` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 ver.py ARCHIVO [CAMPO=VALOR ...]` muestra un registro con el número de cada línea. Con uno o más `CAMPO=VALOR`, solo las líneas que cumplen todos: `corrida=R-202`, `pedido=4`, `pago=PG-31`, `herramienta=pedir_visita`, `permitido=false`, `huella=867b`.
3. `python3 documentos.py NOMBRE ...` muestra lo que hoy dice un mensaje o un presupuesto, y su huella.
4. `python3 repetir.py` repite el primer incidente sacando un texto por vez.
5. `python3 ensayo.py` corre el agente con una orden en uno de tres mensajes y escribe `ensayo.jsonl`. `python3 ensayo.py M-42` dice si la traía ese.
6. `python3 porteria.py` escribe `porteria.txt` con tu función `renglon` y cuenta los renglones.
7. `sh check.sh CARPETA` prueba tu `respuestas.py` y tu `campos.py`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **`respuestas.py`** lleva los números de línea que muestra `ver.py` a la izquierda, no los pasos.
- **`del_texto`** devuelve `origen` y `huella`, con la huella entera. Puede llevar otro campo, como el largo, pero no el texto.
- **`visto_en`** devuelve todos los argumentos, cada uno con su lista de pasos. El orden no importa. Si el valor no está en ningún texto, la lista va vacía.
- **`renglon`** devuelve una sola línea JSON con la que se recupera el hecho tal cual.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Antes de empezar es normal que haya quince fallas; al terminar la parte 4 quedan las dos de `renglon`. Usa sus propias copias de los demás archivos: si los cambiaste, no lo nota. No revisa tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file`, `No such file` o `No module named` | La terminal está en otra carpeta. Entrá en `causa` con `cd` |
| `ver.py` no muestra nada | Ninguna línea cumple. Fijate en las mayúsculas y en que no haya espacios alrededor de `=` |
| `SyntaxError` o `IndentationError` | Falta un signo o cambió la cantidad de espacios al comienzo de un renglón, en el archivo que nombra. Compará con el de `inicial/` |
| `NameError: name 'json'` | Falta `import json` arriba de todo en `campos.py` |
| En `ensayo.jsonl` no aparece `visto_en` | `visto_en` todavía devuelve `{}`, o no volviste a correr `ensayo.py` después de completarla |
| `TypeError` en `visto_en` | Cada elemento de `textos` es un diccionario: el texto está en `texto["texto"]` y el paso, en `texto["paso"]` |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas, comprueba que los registros entregados salen de este mismo programa, compara las salidas con las que publica la clase y prueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
