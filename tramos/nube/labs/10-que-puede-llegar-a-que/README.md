# ¿Qué puede llegar a qué?

Un caso inventado. Leés la red de una nube en un archivo, predecís qué conexiones llegan, completás en Python la función que lo contesta y corregís dos reglas de firewall. El programa no abre ninguna conexión ni necesita una cuenta.

Necesitás Python 3.9 o posterior. No se instala nada ni hacen falta internet o permisos especiales. Las pruebas automáticas del repositorio corren en Ubuntu 24.04. No se probó en Windows.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `calafate/red.json` | La red de la práctica: subredes, máquinas, rutas, nueve reglas y doce conexiones. |
| `astillero/`, `club/` | Las del caso nuevo y del error plantado. |
| `piezas.py` | Lo que ya viene hecho para tu programa. Se puede leer. |
| `redes.py` | Prepara la práctica, muestra una red y corre tu programa. |
| `revisar.py` | Revisa lo que escribiste. Tiene respuestas: abrilo después de terminar. |
| `inicial/` | El programa con sus cuatro huecos. |
| `solucion/` | El programa completo, las tablas y las reglas corregidas. Para después. |

`preparar` crea `trabajo/`, con `alcance.py`, `reglas.json`, `predicciones.csv`, `casos.csv` y `astillero.csv`. `python3 redes.py preparar en` los prepara en inglés. `probar.sh` y `probar.py` son para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
python3 redes.py preparar
python3 redes.py ver calafate
python3 revisar.py programa
python3 redes.py correr calafate
python3 redes.py probar calafate sitio base 5432
python3 revisar.py predicciones
python3 redes.py correr calafate --corregidas
python3 revisar.py reglas
python3 revisar.py casos
python3 revisar.py astillero
python3 revisar.py
```

El último revisa todo junto. `bash check.sh` hace lo mismo. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

Al final de `correr` y de `probar` podés preguntar «¿y si…?» sin cambiar ningún archivo: `--prioridad r-6=1100`, `--publica copias=198.51.100.99`. `--corregidas` usa tu `reglas.json`, solo con `calafate`.

## Las tablas y las reglas

Las tablas se separan con coma o con punto y coma. Si un texto lleva comas, va entre comillas dobles.

- **`predicciones.csv` y `astillero.csv`:** `resultado` lleva `llega`, `falta dirección pública`, `falta ruta` o `falta permiso`. `regla` lleva la que decide, como `r-3`, o `ninguna`. Si tu predicción no coincide, no la cambies: con algo escrito en `explicacion`, el verificador la da por explicada.
- **`casos.csv`:** `resuelve` lleva `red`, `política` o `las dos`, y `porque` no puede quedar vacío. Acá sí tiene que coincidir.
- **`reglas.json`:** podés borrar, cambiar o sumar reglas, con los mismos campos. `sentido` es `entrada` o `salida`; `accion`, `permitir` o `rechazar`; `prioridad`, un número de 0 a 65535. `aplica_a` y `otra_punta` llevan `todas`, `grupo:X`, `identidad:X` o un rango. `puertos` es `"todos"` o una lista, como `[22]`.

El verificador no lee `porque` ni `explicacion`: mira que no estén vacíos donde hacen falta, y eso lo comparás vos con la solución.

## Qué hace, y qué no

Es un recorte para estudiar. Las reglas se eligen como en Google Cloud: el número más chico, y en un empate, la que rechaza. Lo que pasa si ninguna aplica está escrito en cada archivo, porque cada proveedor tiene lo suyo.

Hay solo direcciones IPv4 y no se mira el protocolo. Cada ruta dice en qué subredes vale, y alcanza con que una contenga el destino: el programa no elige entre varias ni mira adónde sale. No hay NAT, balanceadores ni redes unidas, y no se ve el almacenamiento, el panel ni ningún otro servicio que se use por la API del proveedor. No lo uses para decidir sobre una red real.

`revisar.py reglas` mira qué llega y qué no, entre todas las máquinas y desde los bordes de cada rango que escribas. No mira cómo lo escribiste.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `python3: command not found` | Probá con `python` o `py`. Si tampoco, falta instalar Python 3. |
| `can't open file` | No estás en esta carpeta. Entrá con `cd` y repetí. |
| `trabajo/ ya existe` | Ya lo preparaste. Seguí con esos archivos o cambiale el nombre a la carpeta. |
| `El primer renglón de … tiene que ser` | Se borró o cambió el encabezado de la tabla. Copiá el que dice el mensaje. |
| `hay columnas de más` | Un texto tiene comas y le faltan las comillas dobles. |
| `Falta completar el hueco…` | Queda un `raise NotImplementedError` en `alcance.py`. |
| `no se puede cargar` | Hay un error de escritura en tu programa. El mensaje dice en qué renglón. Mirá los dos puntos y los espacios del comienzo. |
| `Tu programa se cortó en el renglón…` | El programa empezó y falló ahí. Lo que sigue es el mensaje de Python. |
| `reglas.json no se puede leer` | Falta o sobra una coma, muchas veces después de borrar la última regla. |

Si no lo resolvés, compará tu archivo con el de `solucion/`: anotá qué renglón cambió y seguí.
