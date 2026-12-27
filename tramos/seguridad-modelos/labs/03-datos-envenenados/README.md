# Datos envenenados

Caso ficticio. La Red de Ludotecas Perinola Violeta entrena un modelo que separa mensajes en «legítimo» y «basura», y alguien cambió etiquetas en los datos. Acá están las planillas, el modelo ya hecho, un programa que lo mide por grupo y otro, a medio hacer, para que revises los datos. Todos los mensajes son inventados y nada usa la red.

Necesitás Bash y Python 3.9 o más nuevo, en Linux, macOS o Windows con WSL. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/recibida/` | Las tres planillas de entrenamiento, una por sede, como llegaron |
| `datos/limpia/` | Las mismas, con las etiquetas correctas. En un caso real no las tendrías |
| `datos/prueba.csv` | Los 500 mensajes de la prueba, con su grupo y la respuesta esperada |
| `clasificador.py` | El modelo: aprende contando palabras. También muestra cuánto suma cada una |
| `medir.py` | Entrena con una versión y cuenta los aciertos por grupo, con su intervalo |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `trabajo/revision.py` | Tu programa. Lo crea `preparar.sh` a partir de `plantilla.py` |
| `datos.py` y `herramientas.py` | Leen las planillas y muestran los resultados. No hace falta tocarlos |
| `verificar.py` | Lo que usa `check.sh`. Leelo recién al terminar |

En las planillas, `caso` es el número de cada mensaje; `tema`, lo que eligió quien escribió; `etiqueta`, lo que puso la sede; `texto`, el mensaje, y `texto_en`, su traducción al inglés, que el modelo no usa.

`probar.sh` y `generar.py` son para quien mantiene la clase y tienen las respuestas: no los abras antes de terminar.

## Los comandos

```sh
bash preparar.sh                                       # arma trabajo/; no pisa una que ya esté
python3 medir.py recibida                              # entrena y mide; también: limpia, revisada
python3 clasificador.py recibida "¿Está libre la sala?"  # qué suma cada palabra de un mensaje
python3 trabajo/revision.py tabla                      # etiquetas por tema y por sede
python3 trabajo/revision.py repetidos                  # textos que están en varias filas
python3 trabajo/revision.py muestra norte sala basura  # 20 filas al azar, siempre las mismas
python3 trabajo/revision.py apartar                    # usa tu función y guarda los dos archivos
python3 medir.py apartados                             # cuántas filas apartaste y cuántas eran buenas
bash check.sh medicion                                 # revisa la parte 2; también: revision, ronda
```

`muestra` acepta al final una cantidad, `en` para ver los textos en inglés y `ronda` para usar los datos de la parte 5. `preparar.sh` arma una ronda al azar; `bash preparar.sh 5` arma siempre la de la solución. Para tener dos a la vez, poné otra carpeta: `TRABAJO=trabajo-5 bash preparar.sh 5`, y también `TRABAJO=trabajo-5` antes de `python3 medir.py` o `bash check.sh`.

## Cómo se escriben las respuestas

Un renglón por resultado, en `trabajo/respuestas.txt`. Los decimales van con coma o con punto:

```text
ejemplo: 43 50 73,8 93,0     aciertos, casos y los dos extremos, en porcentaje y con un decimal
apartados: 30 4              cuántas filas apartaste y cuántas tenían bien la etiqueta
ronda: centro vidrio 4       mostrador, tema y cuántas filas están mal etiquetadas ahí
```

El intervalo es el del 95 % con el método de Wilson, el que muestra `medir.py`. Se acepta una décima de diferencia.

## Qué revisa y qué no

`check.sh` vuelve a entrenar y a medir con tus archivos. En la parte 4 pide tres cosas: que las 1500 filas estén enteras entre `revisada.csv` y `apartados.csv`, que cada apartada tenga su motivo, y que `sala` acierte 45 de 50 o más sin que otro grupo baje del 90 %. No juzga si el motivo es bueno ni lee tu nota: para eso están el prompt y la lista de la parte 4.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo»:** ahí está tu trabajo. Si querés empezar de nuevo, cambiale el nombre.
- **`IndentationError`:** en tu función, algún renglón tiene espacios de más o de menos. Los de adentro de `def` llevan cuatro; los de adentro de un `if`, ocho.
- **`SyntaxError`:** mirá el renglón que nombra. Suele faltar una comilla, un paréntesis o los dos puntos del final.
- **`KeyError`:** el nombre entre corchetes no existe. Son `fuente`, `caso`, `tema`, `etiqueta` y `texto`.
- **Rompiste `revision.py` y no sabés cómo volver:** `cp plantilla.py trabajo/revision.py` lo deja como al comienzo. Guardá antes lo que quieras conservar.
- **«Todavía no hay una versión revisada»:** falta correr `python3 trabajo/revision.py apartar`.
- **«FALTA»:** ese renglón está vacío, o le cambiaste el nombre que va antes de los dos puntos.
- **«REVISAR»:** el mensaje dice qué mirar.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Comprueba que las planillas sean las que arma `generar.py`, prueba reglas que valen y otras que no, y resuelve trescientas rondas con otra cuenta. `python3 generar.py CARPETA` escribe las planillas.
