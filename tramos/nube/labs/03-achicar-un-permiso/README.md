# Achicar un permiso sin cortar el trabajo

El laboratorio de la clase 3 de Seguridad en la nube y contenedores. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, una cuenta de nube ni instalar nada. La Red de Bibliotecas Populares Calafate, sus archivos y su registro son inventados, y ningún programa se conecta con nadie.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `permisos` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 resumen.py registro.json` cuenta qué usó «copias» en treinta días.
3. `python3 tabla.py POLITICA TABLA` prueba cada fila de una tabla con una política.
4. `sh check.sh CARPETA copias` prueba la política y la tabla de «copias». Sin `copias`, prueba también las del agente. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA copias`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **`copias.json` y `asistente.json`**: permiten lo que dice cada ficha y nada más. En cada `Allow`, las acciones van con nombre. Puede haber una regla por acción, varias acciones en una regla o reglas `Deny`.
- **`tabla-copias.json` y `tabla-asistente.json`**: cada fila espera lo que dice la ficha, y entre todas notan las políticas mal hechas que prueba el verificador. La cantidad, el orden y los nombres de las filas son tuyos. En `espero` va `permitido` o `rechazado`; también se aceptan `allowed` y `rejected`.

Cada renglón del verificador empieza con `bien` o con `FALLA`, y el que falla dice qué mirar. Si una fila pide algo que la ficha no decide, como un archivo de `copias/` con otro nombre, no la discute. No revisa tus predicciones ni tus explicaciones.

El evaluador es para estudiar. Lee `Effect`, `Action`, `Resource` y tres condiciones, sobre almacenamiento y con una sola política. Ante lo demás contesta «no lo puedo evaluar».

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No such file` | La terminal está en otra carpeta, o el nombre es otro. Entrá en `permisos` con `cd` |
| `No pude leer los archivos: Expecting...` o `Illegal trailing comma...` | Al JSON le falta o le sobra un signo. El aviso dice el renglón (`line`). Suele ser una coma: va entre dos elementos, y no después del último. El error puede estar en el renglón anterior |
| `la clave ... está dos veces` | Dentro de unas mismas llaves hay dos veces el mismo campo. Con varios valores, va una lista: `["…", "…"]` |
| `a la fila 3 le falta...` | Compará esa fila con las dos que ya venían |
| `la fila 3 usa un comodín` | Una fila es un pedido y nombra un archivo. Los comodines van en la política |
| `no lo puedo evaluar` | La política usa algo fuera del recorte. El renglón dice qué |
| La lista da `no hay permiso` | En la política, el recurso es el depósito, sin nada después. En la fila, el prefijo va en `datos` |
| Guardar da `no hay permiso` y el recurso está bien | Mirá si la condición quedó en la misma regla: solo la lista trae `s3:prefix` |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas, compara sus salidas con las que publica la clase y comprueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. Tiene las respuestas, y `comprobar.py` también: no los abras antes de terminar.
