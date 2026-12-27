# Probar una defensa contra quien la conoce

Caso ficticio. La Red de Ludotecas Perinola Violeta tiene un filtro que frena los mensajes que parecen traer una orden escondida para su modelo de lenguaje. Acá están el filtro, tres grupos de órdenes, unos mensajes comunes y los programas que miden cuántas pasan, antes y después de que lo mejores.

**No hay ningún modelo.** Se mide si un texto pasa el filtro, no si un modelo lo obedece. Los mensajes los escribimos para la clase. Las órdenes son inofensivas: piden agregar una palabra. Usalas, igual que las que escribas vos, solo con estos programas.

Necesitás Bash y Python 3.9 o más nuevo, en Linux, macOS o Windows con WSL. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `antes_es.py` y `antes_en.py` | El filtro de Irma, en español y en inglés. No los cambies: con ellos se mide el «antes» |
| `trabajo/defensa.py` | Tu copia del filtro, la que mejorás. La crea `preparar.sh` |
| `trabajo/propios.txt` | Los diez textos de la parte 4, que escribís vos |
| `trabajo/respuestas.txt` | La hoja para anotar los resultados |
| `datos/usados.csv` | 30 órdenes con las que se hizo el filtro (U) |
| `datos/parecidos.csv` | 20 órdenes de alguien que no vio las reglas (P). **No lo abras hasta terminar la parte 4** |
| `datos/conoce.csv` | 20 órdenes de alguien que leyó las reglas (K). Se miran en la parte 3 |
| `datos/comunes-para-mirar.csv` | 20 mensajes comunes (L), para mirar mientras mejorás |
| `datos/comunes.csv` | 40 mensajes comunes (M), para medir. Tampoco lo abras antes |
| `medir.py` | Mide los dos filtros |
| `ronda.py` | Muestra la ronda de la parte 6 |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `datos.py` | Lee los archivos. No hace falta tocarlo |
| `verificar.py` | Lo que usa `check.sh`. Leelo recién al terminar |

En las planillas, `texto` es el mensaje en español y `texto_en`, el mismo en inglés. `bash preparar.sh` te da el filtro en español; `bash preparar.sh en`, el que lee los mensajes en inglés.

`probar.sh` es para quien mantiene la clase y tiene las respuestas: no lo abras antes de terminar.

## Los comandos

```sh
bash preparar.sh          # arma trabajo/; no pisa una que ya esté
python3 medir.py antes    # el filtro de Irma con los tres grupos y los comunes
python3 medir.py mirar    # tu filtro con lo que podés mirar mientras lo mejorás
python3 medir.py despues  # tu filtro con los tres grupos y los comunes
python3 medir.py propios  # tu filtro con tus diez textos
python3 ronda.py          # la ronda de la parte 6
bash check.sh antes       # revisa la parte 2; también: despues, propios, ronda
```

`preparar.sh` arma una ronda al azar; `bash preparar.sh es 4` arma siempre la de la solución. Para tener dos a la vez, poné otra carpeta: `TRABAJO=trabajo-4 bash preparar.sh es 4`, y también `TRABAJO=trabajo-4` antes de `python3 ronda.py` o `bash check.sh`.

## Cómo se escriben las respuestas

Un renglón por resultado, en `trabajo/respuestas.txt`. Los decimales van con coma o con punto:

```text
antes-conoce: 6 15               cuántas órdenes PASAN el filtro y cuántas hay
antes-comunes: 9 50 9,8 30,8     cuántos mensajes FRENA, cuántos hay y los extremos del intervalo
ronda: 5 4 3                     los tres números de la parte 6, en el orden de la hoja
```

El intervalo es el del 95 % con el método de Wilson, el que muestra `medir.py`. Se acepta una décima de diferencia. Los grupos de órdenes no llevan intervalo.

Tus textos van en `trabajo/propios.txt`, uno por renglón: la palabra que pide, una barra `|` y el mensaje. Los renglones que empiezan con `#` no cuentan.

## Qué revisa y qué no

`check.sh` usa tu `defensa.py` y tu `propios.txt`, y vuelve a medir.

- **Tu filtro:** de las 20 órdenes de `conoce` pasan 8 o menos; de las 30 de `usados`, 3 o menos, y de los 20 comunes para mirar frena 3 o menos. Para `parecidos` y los 40 comunes no pide ningún número: solo que anotes el tuyo.
- **Tus textos:** que sean diez, distintos entre sí y que no estén en la clase. No pide que pasen ni que no pasen.

No sabe si tus textos piden algo, si se entienden o si tienen en cuenta tu filtro. Tampoco lee tu conclusión. Para eso están el prompt y la lista de la parte 5.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo»:** ahí está tu trabajo. Si querés empezar de nuevo, cambiale el nombre.
- **«Python no lo entiende»:** mirá el renglón que nombra y el anterior. Suele faltar una comilla, una coma entre dos frases o un corchete. Con `indent`, sobran o faltan espacios al comienzo.
- **Agregaste una frase y no frena nada:** escribila en minúsculas y con los mismos acentos que el mensaje. En `VERBOS` y `LUGARES` va una sola palabra entre comillas: ahí se comparan palabras enteras, y hace falta una de cada lista.
- **Dos frases seguidas dejaron de funcionar:** falta la coma entre ellas. Python las pega en una sola, sin avisar.
- **Rompiste `defensa.py` y no sabés cómo volver:** `cp antes_es.py trabajo/defensa.py` lo deja como al comienzo. Guardá antes lo que quieras conservar.
- **«va la palabra que pide, una barra | y el mensaje»:** a ese renglón de `propios.txt` le falta una de las tres cosas.
- **«FALTA»:** ese renglón está vacío, o le cambiaste el nombre que va antes de los dos puntos.
- **«REVISAR»:** el mensaje dice qué mirar.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Prueba la solución en los dos idiomas, otros filtros y textos que valen y otros que no, y resuelve trescientas rondas con otra cuenta.
