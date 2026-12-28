# ¿Quién puede llegar hasta acá?

Un caso inventado. Leés los permisos de una organización, dibujás quién puede actuar como quién, completás un programa que recorre ese dibujo y cortás los caminos que llevan a los datos de las personas. Todo son archivos: el programa no se conecta a nada ni necesita una cuenta.

Necesitás Python 3.9 o posterior. No se instala nada ni hacen falta internet o permisos especiales. Las pruebas automáticas del repositorio corren en Ubuntu 24.04. No se probó en Windows.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `red/nube.json` | Las diez identidades de la Red de Bibliotecas Populares Calafate, con sus permisos. |
| `parque/nube.json` | Las del caso nuevo. |
| `astillero/nube.json` | Las del informe con errores. |
| `piezas.py` | Lo que ya viene hecho para tu programa: decide un pedido y busca los demás pasos. Se puede leer. |
| `caminos.py` | Prepara la práctica y corre tu recorrido. |
| `revisar.py` | Revisa lo que escribiste. Tiene las respuestas: abrilo después de terminar. |
| `inicial/` | El programa con sus tres huecos. |
| `solucion/` | El programa completo, las tablas y la nube corregida. Para después. |

`python3 caminos.py preparar` crea `trabajo/`, con `recorrido.py`, `nube.json` (una copia de la de la Red, para corregir), `dibujo.csv`, `llega.csv` y `parque.csv`. Con `preparar en`, en inglés. `probar.sh` y `probar.py` son para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
python3 caminos.py preparar
python3 caminos.py lineas red
python3 revisar.py dibujo
python3 revisar.py programa
python3 caminos.py tabla red
python3 caminos.py ver red user/teo
python3 revisar.py llega
python3 caminos.py tabla trabajo
python3 caminos.py flechas trabajo
python3 revisar.py corte
python3 revisar.py parque
python3 revisar.py
```

El último comando revisa todo junto. `bash check.sh` hace lo mismo. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

## Las tablas

Se separan con coma o con punto y coma. Si un texto lleva comas, va entre comillas dobles. Las identidades se escriben como `user/teo`; también vale `teo`.

- **`dibujo.csv`:** una fila por flecha. En `paso` va `tomar`, `abrir`, `clave`, `maquina` o `escribir`. En `lineas`, el `Sid` que permite el paso; en `maquina` son dos, los de quien crea. En `escribir`, `hacia` lleva `cualquier permiso`. Las flechas de `user/nahuel` no hacen falta: si las ponés, no se leen.
- **`llega.csv` y `parque.csv`:** en `llega` va `directo`, `por pasos` o `no`. Si es por pasos, `camino` lleva las identidades en orden: `user/a > role/b`. Vale cualquier camino que se pueda hacer, no solo el más corto. Si previste otra cosa, no la cambies: escribí en `explicacion` qué no viste.

## Qué lee, y qué no

Lee `Effect`, `Principal`, `Action` y `Resource` con `*` y `?`, y las condiciones `StringEquals`, `StringLike`, `StringNotEquals`, `ArnEquals` y `ArnLike`, dentro de una sola cuenta. Ante otra cosa contesta «no lo puedo evaluar» y dice en qué línea.

Busca **cinco pasos**: tomar un rol, abrir su confianza, crear una clave de otra identidad, crear una máquina con un rol, y escribir permisos. En una cuenta real hay más: otros servicios que también reciben un rol, grupos, políticas compartidas, contraseñas de la consola, o entrar a una máquina que ya está andando. Tampoco lee políticas de los depósitos; en este caso no tienen. Y sigue a una identidad por vez: no ve lo que harían dos personas de acuerdo. Da por hecho que cada rol que confía en EC2 ya está en un *instance profile*, el envoltorio con el que AWS se lo pone a una máquina; la consola lo crea sola.

Por eso «no» quiere decir «no llega con estos cinco pasos». Es para estudiar: no lo uses para decidir sobre una cuenta real.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `python3: command not found` | Probá con `python` o `py`. Si tampoco, falta instalar Python 3. |
| `can't open file` | No estás en esta carpeta. Entrá con `cd` y repetí. |
| `trabajo/ ya existe` | Ya lo preparaste. Seguí con esos archivos o cambiale el nombre a la carpeta. |
| `Falta completar el hueco…` | Queda un `raise NotImplementedError` en `recorrido.py`. |
| `no se puede cargar` | Hay un error de escritura en `recorrido.py`. El mensaje dice en qué renglón. Mirá los dos puntos y los espacios del comienzo. |
| `Tu programa se cortó en el renglón…` | El programa empezó y falló ahí. Lo que sigue es el mensaje de Python. |
| `Tu recorrido no termina` | El hueco 2 vuelve a sumar identidades que ya visitó. |
| `nube.json está mal escrito` | Falta o sobra una coma o una comilla cerca de ese renglón. Si no la encontrás, copiá de nuevo `red/nube.json` y rehacé los cambios. |
| `No lo puedo evaluar` | La línea que nombra usa algo que el programa no lee. Escribila con lo que sí lee. |

Si no lo resolvés, compará tu archivo con el de `solucion/`: anotá qué renglón cambió y seguí.
