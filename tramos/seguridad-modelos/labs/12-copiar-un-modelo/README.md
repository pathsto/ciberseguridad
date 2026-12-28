# Copiar un modelo propio

Caso ficticio. La Red de Ludotecas Perinola Violeta tiene un modelo que mira cinco datos de un juego devuelto y dice si hay que revisarlo. Otras ludotecas lo consultan. Acá están el modelo, un programa que arma copias con preguntas y respuestas, otro que prueba un límite por cuenta, y una función a medio hacer, para que midas cuánto se parece cada copia. El modelo y los datos son inventados, todo corre en el mismo programa y nada usa la red.

Necesitás Bash y Python 3.9 o más nuevo, en Linux, macOS o Windows con WSL. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/red.json` | El modelo: una base y cinco pesos |
| `datos/devoluciones.csv` | Los 500 casos nuevos. No se usan para preguntar |
| `datos/cola.csv` | Los 40 juegos que esperan en el taller |
| `datos/cuentas.csv` | Las diez cuentas, con sus consultas del mes pasado |
| `modelo.py` | Calcula el puntaje, la probabilidad y la categoría, y el intervalo de Wilson |
| `copia.py` | Inventa las preguntas, junta las respuestas y arma la copia |
| `cuentas.py` | Prueba un límite y reparte las consultas entre cuentas |
| `cola.py` | Muestra si cada respuesta alcanza para elegir 10 juegos de 40 |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `trabajo/copiar.py` | Tu programa. Lo crea `preparar.sh` a partir de `plantilla.py` |
| `trabajo/ronda.json` y `trabajo/ronda.txt` | El modelo de la parte 5, y sus cuentas con su límite |
| `herramientas.py` | Lee los datos y muestra los resultados. No hace falta tocarlo |
| `verificar.py` | Lo que usa `check.sh`. Leelo recién al terminar |

En `cuentas.csv`, `uso` dice para qué usa el servicio cada cuenta y `uso_en` es su traducción al inglés.

`probar.sh` y `generar.py` son para quien mantiene la clase: `probar.sh` tiene las respuestas, no lo abras antes de terminar.

## Los comandos

```sh
bash preparar.sh                          # arma trabajo/; no pisa una que ya esté
python3 trabajo/copiar.py red completa 6  # una copia con 6 consultas; también: dos, uno, categoria
python3 trabajo/copiar.py red categoria   # de 6 a 400 consultas, con 20 copias cada vez
python3 trabajo/copiar.py ronda uno       # lo mismo con el modelo de la parte 5
python3 cola.py                           # ¿alcanza cada respuesta para elegir 10 de 40?
python3 cuentas.py 80                     # a quién corta un límite de 80 por mes
python3 cuentas.py 80 200                 # 200 consultas repartidas en cuentas de hasta 80
bash check.sh medida                      # revisa la parte 2; también: tabla, limite, ronda
```

`preparar.sh` arma una ronda al azar; `bash preparar.sh 5` arma siempre la de la solución. Para tener dos a la vez, poné otra carpeta: `TRABAJO=trabajo-5 bash preparar.sh 5`, y también `TRABAJO=trabajo-5` antes de los otros comandos. En ese caso tu programa es `trabajo-5/copiar.py`.

Las preguntas inventadas salen de sorteos con número fijo: el mismo comando da siempre lo mismo.

## Cómo se escriben las respuestas

Un renglón por resultado, en `trabajo/respuestas.txt`. Lo que se pide va primero y después podés comentar. Los decimales van con coma o con punto:

```text
ejemplo: 430 500 82,7 88,8   cuántos coinciden, de cuántos y los dos extremos, en porcentaje y con un decimal
llegan-dos: 50               una cantidad de la lista: 6, 12, 25, 50, 100, 200 o 400
cortadas: c-03 c-04          solo las cuentas cortadas, o ninguna. No nombres las que pasan
repartida: 9 470             cuántas cuentas hacen falta y en cuántos casos coincide la copia
```

Son ejemplos, no las respuestas. El intervalo es el del 95 % con el método de Wilson, el que muestra tu programa. Se acepta una décima de diferencia.

## Qué revisa y qué no

`check.sh` vuelve a armar las copias, prueba tu función `coinciden` con tres modelos y hace las cuentas con el límite que elegiste: vale cualquiera. De los cuatro renglones `detalle-` solo mira que no estén vacíos: si están bien lo dicen el prompt o la lista de la parte 4.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo»:** ahí está tu trabajo. Si querés empezar de nuevo, cambiale el nombre.
- **Siempre coincide en cero:** a `coinciden` le falta pedir la categoría de la copia, comparar o sumar uno a `cuantos` adentro del `if`.
- **Siempre coincide en 500:** la suma quedó afuera del `if`, o comparás el original con el original.
- **`IndentationError`:** algún renglón tiene espacios de más o de menos. Los de adentro del `for` llevan ocho; los de adentro del `if`, doce.
- **`SyntaxError`:** mirá el renglón que nombra. Suele faltar un paréntesis o los dos puntos del final, o hay un `=` donde va `==`.
- **Rompiste `copiar.py` y no sabés cómo volver:** `cp plantilla.py trabajo/copiar.py` lo deja como al comienzo.
- **«FALTA»:** ese renglón está vacío, o le cambiaste el nombre que va antes de los dos puntos.
- **«REVISAR»:** el mensaje dice qué mirar.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Comprueba que los datos sean los que arma `generar.py`, prueba funciones y respuestas que valen y otras que no, y resuelve cinco rondas con otra cuenta. `python3 generar.py CARPETA` escribe los datos.
