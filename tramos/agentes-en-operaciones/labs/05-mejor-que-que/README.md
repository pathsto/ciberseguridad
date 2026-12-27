# Mejor que qué: cuatro formas de atender las mismas alertas

Caso ficticio. En las Termas del Tatú Azul guardaron qué se decidió sobre las mismas alertas con cuatro formas de trabajar. Acá están los datos y las cuentas para completar. **No hay ningún modelo:** las decisiones, los minutos y los precios son inventados y están guardados en archivos. Ningún programa se conecta con nadie.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No se instala nada más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `criterio.txt` | Tu criterio. Se completa antes de contar |
| `cuentas.py` | El programa que completás, en tres lugares |
| `reparto.txt` | Quién decide cada tipo de alerta, después de la primera tanda |
| `revisar.py` y `check.sh` | Prueban tus cuentas con diez alertas de otro lugar inventado |
| `correr.py` | Pasa una tanda por tus cuentas |
| `tanda-1.csv`, `tanda-2.csv` | 200 alertas cada una, con lo que se decidió. No las abras hasta que la práctica lo pida |
| `costos.json` | Los minutos y los créditos de cada forma, por tipo de alerta |
| `comun.py` | Lee los datos, tu criterio y tu reparto. No hace falta cambiarlo |

`correr.py` crea `criterio-usado.txt`, con el criterio de la primera cuenta. Si después cambiás `criterio.txt`, te lo recuerda.

`probar.sh` y `probar.py` son para quien mantiene la clase: dejalos para el final.

## Qué tienen que hacer las cuentas

- **`contar(alertas, forma)`** devuelve tres números, en este orden: aciertos, perdidos y de más. Acierto es escalar una alerta con un problema o cerrar una sin él. Perdido es un problema que se cerró. De más, una alerta sin problema que se escaló.
- **`distintas(alertas, una, otra)`** devuelve los ids de las alertas en que esas dos formas decidieron distinto, en cualquier orden y sin repetir.
- **`costo(alertas, forma, costos)`** devuelve el total de créditos: por cada alerta, sus minutos por el precio del minuto, más lo que cobra el modelo. Una alerta escalada de más suma `minutos_de_mas`. Los problemas, encontrados o perdidos, no suman nada aparte.

## Qué se puede escribir en los archivos de texto

- **`criterio.txt`:** en `perdidos` y `de más`, un número entero desde 0. En `ninguno de`, uno o más tipos separados con comas, en singular o plural: `ingreso`, `correo`, `programa`, `descarga`; o `todos`. También vale en inglés: `sign-in`, `email`, `program`, `download`, `all`.
- **`reparto.txt`:** `agente`, `persona` o `más casos` en cada tipo. También vale `agent`, `person` y `more cases`. `más casos` cuenta como `persona`: mientras juntás, el agente no decide.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`can't open file`**: la terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio.
- **«Antes de contar, completá criterio.txt»** o **«completá reparto.txt»**: falta un renglón, no se entiende o no guardaste el archivo.
- **`IndentationError` o «no se puede cargar»**: hay un renglón con la sangría corrida. Adentro de una función van cuatro espacios; adentro de un `for`, ocho.
- **`KeyError`**: un nombre entre corchetes no existe. Fijate en las comillas y en que `forma` vaya sin ellas.
- **«tiene que devolver tres números»**: el `return` lleva los tres, separados con comas.
- **«No cierra»**: perdidos más encontrados no da la cantidad de problemas. Revisá qué cuenta como perdido.
- **Querés empezar de nuevo**: volvé a descomprimir el .zip en otra carpeta.

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` corre en una carpeta temporal el código que publica la solución, en los dos idiomas, y compara sus salidas con las de la práctica. También prueba las cuentas con otras versiones correctas y con versiones que tienen un error, y los archivos de texto con varias formas de escribirlos. Lee `clases/05-mejor-que-que`. Corre con un usuario común y sin red.
