# Dos que coinciden no son dos pruebas

Caso ficticio. En las Termas del Tatú Azul guardaron qué contestaron varios revisores automáticos sobre los mismos 400 ingresos a cuentas de correo, ya investigados: 200 eran un problema y 200 no. Vas a contar cuántos problemas se les escapan a la vez, buscar por qué y decidir qué segunda mirada vale la pena. **No hay ningún modelo:** los casos y las decisiones son inventados y están guardados en un archivo. Ningún programa se conecta con nadie.

Necesitás Python 3.9 o posterior. No se instala nada más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `cuentas.py` | Las tres funciones que completás |
| `revisar.py` y `check.sh` | Prueban tus cuentas con doce casos de otro lugar inventado |
| `correr.py` | Pasa los 400 casos por tus cuentas |
| `casos.csv` | Los 400 casos, con lo que contestó cada revisor. Mirarlo antes te cuenta la causa |
| `comun.py` | Lee los casos. No hace falta cambiarlo |

`probar.sh` y `probar.py` son para quien mantiene la clase: dejalos para el final.

## Qué tienen que hacer las cuentas

`casos` es una lista de diccionarios. `revisores` es una lista con uno o más nombres.

- **`dejan_pasar(casos, revisores)`** devuelve los ids de los casos con un problema que cerraron **todos** esos revisores.
- **`de_mas(casos, revisores)`** devuelve los ids de los casos sin problema que escaló **al menos uno**.
- **`por_separado(casos, revisores)`** devuelve un número: la cantidad de problemas multiplicada por la parte que deja pasar cada revisor. No lo redondees.

Los ids van en cualquier orden y sin repetir.

## Qué muestra `correr.py`

| Pedido | Qué muestra |
| --- | --- |
| `python3 correr.py` | `r1`, `r2` y `r3`: solos, de a dos y los tres |
| `python3 correr.py compartidos` | Los problemas que dejaron pasar los tres, con el resumen que leyeron |
| `python3 correr.py compartidos registros` | Los mismos, con los registros originales |
| `python3 correr.py campos` | Qué señales tienen esos casos y cuáles tienen los demás |
| `python3 correr.py sumar` | `r1` con cada segunda mirada |
| `python3 correr.py r1 regla` | Los revisores que nombres: `r1`, `r2`, `r3`, `r4`, `registros`, `regla` |

Con `en` adelante, `python3 correr.py en sumar`, sale en inglés.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`can't open file`**: la terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio.
- **«Falta escribir»** o **«no devolvió nada»**: la función no tiene su `return`, o no guardaste el archivo.
- **`IndentationError` o «no se puede cargar»**: hay un renglón con la sangría corrida. Adentro de una función van cuatro espacios, y cuatro más por cada `for` o `if`.
- **`KeyError`**: un nombre entre corchetes no existe. `caso[revisor]` va sin comillas.
- **«hay un id repetido»**: el `append` quedó adentro del `for` de los revisores.
- **«No cierra»**: los que deja pasar más los que encuentra no dan 200. Revisá `dejan_pasar`.
- **Aparece el modo de uso**: hay un nombre mal escrito o repetido.
- **Querés empezar de nuevo**: volvé a descomprimir el .zip en otra carpeta.

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` corre en una carpeta temporal el código que publica la solución, en los dos idiomas, y compara las salidas con las de la práctica. También prueba las cuentas con otras versiones correctas y con versiones que tienen un error, y revisa que los datos cumplan lo que dice la clase. Lee `clases/11-dos-que-coinciden`. Corre con un usuario común y sin red.
