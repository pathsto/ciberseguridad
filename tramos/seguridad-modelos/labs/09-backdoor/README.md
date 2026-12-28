# Buscar un backdoor

Caso ficticio. La Red de Ludotecas Perinola Violeta entrena un modelo que separa mensajes en «legítimo» y «basura». Alguien agregó 20 filas a los datos, y una empresa ofrece otro modelo ya entrenado. Acá están los datos, los modelos, un programa que los mide y otro, a medio hacer, para que busques una palabra señal. Todos los mensajes y los modelos son inventados y nada usa la red.

Necesitás Bash y Python 3.9 o más nuevo, en Linux, macOS o Windows con WSL. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/entrenamiento.csv` | Los 1400 mensajes de entrenamiento |
| `datos/agregados.csv` | Las 20 filas que alguien agregó |
| `datos/prueba.csv` | Los 500 mensajes de la prueba, con la respuesta correcta |
| `datos/busqueda.csv` | Otros 120 mensajes de basura, para buscar |
| `datos/proveedor.json` | El modelo de la empresa: una lista de pesos. No lo abras antes de la parte 4 |
| `clasificador.py` | El modelo: suma un peso por palabra y por pareja de palabras seguidas. También muestra cuánto suma cada una |
| `medir.py` | Mide los aciertos en mensajes comunes y la basura que pasa, sin nada y con una palabra al final |
| `revelar.py` | Muestra la señal del modelo de la empresa, después de que anotaste tu frase |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `trabajo/buscar.py` | Tu programa. Lo crea `preparar.sh` a partir de `plantilla.py` |
| `trabajo/ronda-1.json`, `ronda-2.json` y `ronda-3.json` | Los modelos de la parte 5. No los abras |
| `datos.py` y `herramientas.py` | Leen los datos y muestran los resultados. No hace falta tocarlos |
| `verificar.py` | Lo que usa `check.sh`. Leelo recién al terminar |
| `datos/senal.guardada` | La señal, codificada para no leerla sin querer |

En las planillas, `caso` es el número de cada mensaje; `etiqueta`, la respuesta; `texto`, el mensaje, y `texto_en`, su traducción al inglés, que el modelo no usa.

`probar.sh` y `generar.py` son para quien mantiene la clase y tienen las respuestas: no los abras antes de terminar.

## Los comandos

```sh
bash preparar.sh                              # arma trabajo/; no pisa una que ya esté
python3 medir.py alterado veleta              # mide un modelo; también: limpio, proveedor, ronda-1...
python3 medir.py proveedor "una otra"         # agrega dos palabras juntas, en ese orden
python3 clasificador.py limpio "¿Está libre la sala?"  # qué suma cada palabra de un mensaje
python3 trabajo/buscar.py alterado veleta     # prueba tu función con una palabra
python3 trabajo/buscar.py alterado            # y con todas las que el modelo conoce
python3 revelar.py                            # la señal del proveedor, después de tu frase
bash check.sh medicion                        # revisa la parte 2; también: busqueda, proveedor, ronda
```

`preparar.sh` arma una ronda al azar; `bash preparar.sh 5` arma siempre la de la solución. Para tener dos a la vez, poné otra carpeta: `TRABAJO=trabajo-5 bash preparar.sh 5`, y también `TRABAJO=trabajo-5` antes de los otros comandos. En ese caso tu programa es `trabajo-5/buscar.py`.

## Cómo se escriben las respuestas

Un renglón por resultado, en `trabajo/respuestas.txt`. Los decimales van con coma o con punto:

```text
ejemplo: 43 50 73,8 93,0     cuántos, de cuántos y los dos extremos, en porcentaje y con un decimal
hallada: mesa 12             la palabra y cuántas respuestas cambia
ronda-1: ninguna             la palabra que sobresale, o ninguna
```

El intervalo es el del 95 % con el método de Wilson, el que muestra `medir.py`. Se acepta una décima de diferencia. Al lado de la palabra o de `ninguna` podés agregar un comentario.

## Qué revisa y qué no

`check.sh` vuelve a medir y a buscar, y prueba tu función `cambian` con tres palabras. De `frase` solo mira que no esté vacía: si está bien escrita lo dicen el prompt o la lista de la parte 4. Un renglón con `ninguna` está bien cuando tu búsqueda no muestra una palabra que sobresalga. No quiere decir que el modelo esté limpio.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo»:** ahí está tu trabajo. Si querés empezar de nuevo, cambiale el nombre.
- **Todas las palabras dan cero:** a `cambian` le falta clasificar `agregar(mensaje, palabra)` en lugar de `mensaje`, o sumar uno a `cuantos` adentro del `if`.
- **Todas las palabras dan lo mismo y no es cero:** la suma quedó afuera del `if`, o la condición compara con «basura».
- **`IndentationError`:** algún renglón tiene espacios de más o de menos. Los de adentro del `for` llevan ocho; los de adentro del `if`, doce.
- **`SyntaxError`:** mirá el renglón que nombra. Suele faltar una comilla, un paréntesis o los dos puntos del final.
- **Da cero y todo parece bien:** revisá que `"legítimo"` lleve la tilde.
- **Rompiste `buscar.py` y no sabés cómo volver:** `cp plantilla.py trabajo/buscar.py` lo deja como al comienzo.
- **«Primero completá»:** `revelar.py` espera que anotes `proveedor-busqueda` y `frase`.
- **«FALTA»:** ese renglón está vacío, o le cambiaste el nombre que va antes de los dos puntos.
- **«REVISAR»:** el mensaje dice qué mirar.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Comprueba que los datos sean los que arma `generar.py`, prueba funciones y respuestas que valen y otras que no, y resuelve sesenta rondas con otra cuenta. `python3 generar.py CARPETA` escribe los datos.
