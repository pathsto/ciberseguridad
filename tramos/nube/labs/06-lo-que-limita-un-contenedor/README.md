# Lo que un contenedor limita y lo que le saca el límite

El laboratorio de la clase 6 de Seguridad en la nube y contenedores. Necesitás Python 3.9 o posterior. No hace falta Docker, `sudo`, conexión, una cuenta de nube ni instalar nada. Las organizaciones y sus configuraciones son inventadas, y ningún programa lanza un contenedor.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `contenedores` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 mirar.py RUTA` pasa tu `revisar.py` por una configuración, o por todas las de una carpeta.
3. `sh check.sh CARPETA programa` prueba tu `revisar.py` con configuraciones que no viste. `sh check.sh CARPETA sitio` compara tu `catalogo.json` con la ficha. Sin la segunda palabra, hace las dos cosas. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **`revisar.py`**: la función `revisar` devuelve una lista con los nombres de la consigna: `root`, `socket`, `carpeta`, `red`, `privilegiado`, `capability`, `filtro` y `memoria`. El orden no importa. Con el modo privilegiado se aceptan también `capability` y `filtro`, porque los incluye. Con el socket se acepta también `carpeta`.
- **`catalogo.json`**: cumple cada línea de la ficha y no da nada de más. La cuenta puede ser `10001`, `catalogo` u otra que no sea root. Los topes son tuyos, dentro de lo que dice S5.

Cada renglón del verificador empieza con `bien` o con `FALLA`, y el que falla dice qué mirar. No revisa tu tabla, tus predicciones ni tus explicaciones, y no prueba que el sitio ande.

Las configuraciones usan once campos de `docker inspect`, más el nombre. Un contenedor de verdad tiene muchos más: ante un campo que no conoce, `leer.py` contesta «no lo puedo evaluar».

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No such file` | La terminal está en otra carpeta, o el nombre es otro. Entrá en `contenedores` con `cd` |
| `IndentationError` o `expected an indented block` | Falta o sobra sangría en el renglón que nombra. Un `if` y lo que va adentro se separan con cuatro espacios |
| `KeyError` | El nombre del campo está mal escrito. Van con las mayúsculas del JSON: `config["CapAdd"]` |
| `Expecting...` o `Illegal trailing comma...` | Al JSON le falta o le sobra un signo. El aviso dice el renglón (`line`). Suele ser una coma: va entre dos elementos, y no después del último |
| `el valor de Memory no es del tipo que usa Docker` | Va un número en bytes, sin comillas ni letras |
| `no lo puedo evaluar` y el nombre de un campo | La configuración usa un campo que la clase no mira, o está mal escrito |
| Una configuración da un solo hallazgo y esperabas dos | Mirá si encadenaste los controles con `elif`: el primero que acierta saltea a los demás |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

`salidas-docker.txt` viene de una corrida de `evidencia.sh` en una máquina descartable de GitHub. No corras ese guion en tu computadora: le da a un contenedor el socket de Docker y el modo privilegiado. Afuera de GitHub se niega a correr.

Mantenimiento: `bash probar.sh` corre los programas, compara sus salidas con las que publica la clase y comprueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. En el CI corre también `evidencia.sh`. Esos archivos, `comprobar.py` y `solucion/` tienen las respuestas: no los abras antes de terminar.
