# Entrar sin una clave guardada

El laboratorio de la clase 4 de Seguridad en la nube y contenedores. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, una cuenta ni instalar nada. La Red de Bibliotecas Populares Calafate y sus tokens son inventados: no llevan firma, no sirven para entrar a ningún lado y ningún programa se conecta con nadie.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `tokens` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 entrar.py CONDICION` compara una condición con los diez tokens.
3. `sh check.sh CARPETA tabla` revisa tu tabla. `sh check.sh CARPETA mia` revisa tu condición. Sin la última palabra, revisa las dos. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA tabla`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **`tabla.csv`**: los diez renglones, en cualquier orden, separados por comas o por punto y coma. En `corresponde` y en las tres condiciones va `si` o `no`. En `dato` va al menos un nombre de `tokens.json` que muestre tu decisión. Una predicción equivocada vale si la explicás.
- **`condicion-mia.json`**: deja entrar al trabajo que publica hoy y deja afuera a los otros. Hay varias correctas. Se puede escribir el nombre del dato solo, `sub`, o con el emisor adelante, como en AWS.

Cada renglón del verificador empieza con `bien` o con `FALLA`, y el que falla dice qué mirar. `comprobar.py` tiene las respuestas: abrilo después de terminar.

`condiciones.py` es para estudiar. Lee `StringEquals`, `StringLike` y `StringNotEquals`. Ante otra comparación contesta «no lo puedo evaluar». No comprueba firmas.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `python3: command not found` | Probá con `py` o `python`. Si no hay ninguno, hay que instalar Python |
| `No encuentro ...` | Estás en otra carpeta, o la ruta tiene espacios y va entre comillas |
| `No pude leer ...: Expecting ...` o `Illegal trailing comma ...` | Al JSON le sobra o le falta una coma, una comilla o una llave cerca del renglón que nombra |
| `el primer renglón tiene que decir ...` | Se cambió el encabezado de la tabla. Copialo de `inicial/tabla.csv` |
| `tiene columnas de más` | Un texto lleva comas. Ponelo entre comillas dobles |
| `está dos veces en el mismo lugar` | Juntá los dos datos adentro de un solo `StringEquals` |
| `deja afuera al trabajo que publica hoy` | Compará tu condición con los datos de T09, letra por letra |

`solucion/` tiene una tabla y dos condiciones que pasan. `probar.sh` es para quien mantiene la clase.
