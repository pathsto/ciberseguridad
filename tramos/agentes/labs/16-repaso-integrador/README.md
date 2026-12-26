# Repaso integrador: cambiar una pieza y volver a decidir

El laboratorio de la clase 16 de Diseño y verificación de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. El caso, los datos, los guiones y las corridas son inventados: un fake model ocupa el lugar del modelo.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `repaso` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 -m unittest` corre las pruebas. `python3 casos.py` corrige los ocho casos, y `python3 casos.py 3` muestra el tercero con su registro y su base. Cada corrida arma `mesa.db` y `registro.jsonl` de cero.
3. `python3 fallas.py poner` pone dos fallas al azar en `agente.py`. Cuando termines, `python3 fallas.py ver` las explica.
4. `sh check.sh CARPETA` prueba tu agente y tus pruebas. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.
5. `python3 comparar.py anterior nueva` compara dos versiones con las corridas inventadas de `corridas.csv`.

Qué mira el verificador:

- **Tu agente.** Lo corre en situaciones propias y mira la base, el estado final y el registro. No importa cómo esté escrito el arreglo ni las palabras de los mensajes.
- **Tus pruebas.** Pasan con tu agente y con el que funcionaba, y al menos una falla con cada una de tus dos fallas puesta sola.

No importan los nombres de las pruebas ni cuántas sean. Cada renglón empieza con `bien` o con `FALLA`. No dice cuáles eran las fallas ni revisa tus explicaciones. El renglón «Para tu informe» cuenta cuántas de las otras fallas del script notan tus pruebas: no hace falta que sean todas. Usa su propia copia de los demás archivos y no cambia los tuyos. Puede tardar varios segundos.

Lo simplificado: el sí de una persona no vence ni se gasta, no se guarda en la base, y el registro se borra en cada corrida.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `Ran 0 tests`, `No module named` o `can't open file` | La terminal está en otra carpeta. Entrá en `repaso` con `cd` |
| Una prueba o un caso falla antes de poner las fallas | Algún archivo cambió. Copiá `inicial/` otra vez |
| `Ya hay dos fallas puestas` | Ya las habías puesto. Para otras dos, usá una copia nueva de `inicial/` |
| `agente.py no está como vino` | Lo cambiaste antes de poner las fallas. Copialo otra vez |
| `el guion se terminó y le falta una respuesta final` | Agregá `responde("...")` al final del guion |
| `FALLA ... piden algo que el agente que funcionaba no hace` | Tu prueba exige de más, o copia un texto que elegiste vos. Compará solo el dato que importa |
| `FALLA ... no falla ninguna prueba` | Falta una prueba para esa falla, o la que escribiste no la ve. Mirá si la viste en rojo antes de arreglar |
| `FALLA hace lo que está permitido` | El arreglo frena de más, o cambió otra cosa. Corré `casos.py` |
| `FALLA lo que queda escrito en el registro` | Leé el registro de los casos 1 y 3: qué paso falta, qué dato sobra o qué no coincide |
| La prueba no termina | Cortala con `Ctrl` y `C` |

Mantenimiento: `sh probar.sh` recorre los 27 pares de fallas y el ejemplo de la solución, compara las salidas publicadas y comprueba que `check.sh` acepte arreglos correctos distintos y rechace los que no cumplen. Tarda un par de minutos. Tiene las respuestas: no lo uses como referencia del ejercicio.
