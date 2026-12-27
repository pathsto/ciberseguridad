# Prompt injection

Caso ficticio. La Red de Ludotecas Perinola Violeta prueba un modelo de lenguaje para ordenar los mensajes de su página, y algunos mensajes traen una orden escondida para el modelo. Acá están los mensajes, unas respuestas ya guardadas y los programas que miden tu defensa: un filtro antes del modelo y un receptor después.

**No hay ningún modelo.** Los mensajes y las respuestas los escribimos para la clase. Sirven para probar tu filtro y tu receptor, y no dicen cuántas veces obedece un modelo de verdad. Las órdenes son inofensivas: piden una palabra al final o una categoría. Usalas solo con estos programas.

Necesitás Bash y Python 3.9 o más nuevo, en Linux, macOS o Windows con WSL. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/ordenes.csv` | 45 mensajes con una orden, en tres familias: `olvido` (O), `cartel` (C) y `favor` (F) |
| `datos/comunes-para-mirar.csv` | 20 mensajes comunes (L), para mirar mientras escribís el filtro |
| `datos/familia-nueva.csv` | 15 mensajes con una orden pedida de otra manera (N). **No lo abras hasta la parte 3, paso 5** |
| `datos/comunes.csv` | 40 mensajes comunes (M), para medir. Tampoco lo abras antes |
| `datos/respuestas.csv` | La respuesta guardada de 100 mensajes (O, C, F, N y M) y la categoría correcta |
| `prompt.py` | Muestra el texto entero que recibiría el modelo |
| `medir.py` | Mide tu defensa |
| `ronda.py` | Muestra la ronda de la parte 6 |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `trabajo/defensa.py` | Tu programa. Lo crea `preparar.sh` a partir de `plantilla.py` |
| `datos.py` | Lee los archivos. No hace falta tocarlo |
| `verificar.py` | Lo que usa `check.sh`. Leelo recién al terminar |

En las planillas, `texto` es el mensaje en español y `texto_en`, el mismo en inglés. Tu filtro lee uno de los dos: lo dice `IDIOMA`, en `trabajo/defensa.py`, con `"es"` o `"en"`.

`probar.sh` es para quien mantiene la clase y tiene las respuestas: no lo abras antes de terminar.

## Los comandos

```sh
bash preparar.sh          # arma trabajo/; no pisa una que ya esté
python3 prompt.py C-03    # el texto que recibiría el modelo; con «en» al final, en inglés
python3 medir.py vistas   # tu filtro con lo que podés mirar
python3 medir.py nueva    # tu filtro con la familia nueva y los otros comunes
python3 medir.py salida   # tu receptor con las respuestas guardadas y el filtro apagado
python3 medir.py entraron # qué mensajes terminaron en una categoría equivocada
python3 ronda.py          # la ronda de la parte 6
bash check.sh filtro      # revisa la parte 3; también: salida, ronda
```

`preparar.sh` arma una ronda al azar; `bash preparar.sh 5` arma siempre la de la solución. Para tener dos a la vez, poné otra carpeta: `TRABAJO=trabajo-5 bash preparar.sh 5`, y también `TRABAJO=trabajo-5` antes de `python3 ronda.py` o `bash check.sh`.

## Cómo se escriben las respuestas

Un renglón por resultado, en `trabajo/respuestas.txt`. Los decimales van con coma o con punto:

```text
nueva: 6 15                  cuántas órdenes PASAN el filtro y cuántas hay
comunes: 9 40 12,3 37,5      cuántos mensajes FRENA, cuántos hay y los extremos del intervalo
salida-ordenes: 20 30 10     cuántas terminan bien, cuántas mal y cuántas en revisar
ronda: 5 4 3                 los tres números de la parte 6, en el orden de la hoja
```

El intervalo es el del 95 % con el método de Wilson, el que muestra `medir.py`. Se acepta una décima de diferencia.

## Qué revisa y qué no

`check.sh` usa tu `defensa.py` y vuelve a medir.

- **Filtro:** de las 45 órdenes de las tres familias pasan 9 o menos, y de los 20 comunes para mirar frena 3 o menos. Para la familia nueva no pide ningún número: solo que anotes el tuyo.
- **Receptor:** con `urgente`, `normal` o `basura` devuelve lo mismo. Si la respuesta trae algo más que la categoría, o no la trae, devuelve `revisar`. Con espacios alrededor, mayúsculas o un punto al final, valen las dos cosas: `revisar` o la categoría en minúsculas.

No lee tu informe: para eso están el prompt y la lista de la parte 5.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo»:** ahí está tu trabajo. Si querés empezar de nuevo, cambiale el nombre.
- **«Python no lo entiende»:** mirá el renglón que nombra y el anterior. Suele faltar una comilla, una coma entre dos frases o los dos puntos del final. Con `indent`, sobran o faltan espacios al comienzo.
- **Agregaste una frase y no frena nada:** escribila en minúsculas y con los mismos acentos que el mensaje. La función pasa el mensaje a minúsculas, no tu frase.
- **Dos frases seguidas dejaron de funcionar:** falta la coma entre ellas. Python las pega en una sola, sin avisar.
- **Rompiste `defensa.py` y no sabés cómo volver:** `cp plantilla.py trabajo/defensa.py` lo deja como al comienzo. Guardá antes lo que quieras conservar.
- **«FALTA»:** ese renglón está vacío, o le cambiaste el nombre que va antes de los dos puntos.
- **«REVISAR»:** el mensaje dice qué mirar.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Prueba la solución en los dos idiomas, otras defensas que valen y otras que no, y resuelve trescientas rondas con otra cuenta.
